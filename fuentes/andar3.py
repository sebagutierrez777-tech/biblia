# andar.py: caminantes y gestos en 3D de verdad. Mueve las mallas de un actor cuadro a cuadro y lo pinta solo (RGBA, con la luz de la escena) recortado
import sys;sys.path.insert(0,'/home/claude/b3')
from env import *
import numpy as np,cv2,os
from scipy.spatial import cKDTree
class Fig:
    """prepara un actor (nombre,e) con un archivo de desplazamientos"""
    def __init__(s,n,e,f,amp=1.0):
        s.e=e; s.n=n; M=np.load(f); M={q:(M[q].astype(np.float32)*amp if not q.endswith('_b') and M[q].ndim==3 else M[q]) for q in M}; s.K=M['body'].shape[0]; s.D={}; c=bpy.data.collections[e['c']]; s.obs=list(c.objects); bb=M['body_b']; B=M['body'].astype(np.float32); s.O=[]
        T=cKDTree(bb); hd=None
        cab=next((o for o in s.obs if o.name.split('.')[0].endswith('_eye_l')),None)
        if cab is not None: v=co(cab); j=T.query(v.mean(0),k=900)[1]
        else: j=np.argsort(-bb[:,2])[:900]
        s.RT=[rig(bb[j],bb[j]+B[t][j]) for t in range(s.K)]
        for o in s.obs:
            k=o.name.split('.')[0][len(n)+1:]
            if o.type=='CURVES':
                a=o.data.attributes['position'].data; v=np.zeros(len(a)*3,np.float32); a.foreach_get('vector',v); s.O.append((o,'c',v.reshape(-1,3),None))
            elif o.type=='MESH':
                v=co(o)
                if k in M and len(M[k][0])==len(v): s.O.append((o,'m',v,M[k].astype(np.float32)))
                elif k in('hair','beard','brow') or (cab is not None and len(v) and v[:,2].mean()>co(cab)[:,2].mean()-.02): s.O.append((o,'r',v,None))
                else:
                    nm='tunic' if 'tunic' in M else 'body'; d,j=cKDTree(M[nm+'_b']).query(v,k=6); w=1/(d+.004)**2; w/=w.sum(1,keepdims=True); X=np.einsum('tnkc,nk->tnc',M[nm][:,j].astype(np.float32),w); s.O.append((o,'m',v,X))
        s.tapa()
    def tapa(s):
        # la ropa de encima manda: lo que en reposo iba debajo del manto o de la túnica no puede asomar al moverse
        def busca(q): return next((i for i,z in enumerate(s.O) if z[1]=='m' and z[0].name.split('.')[0][len(s.n)+1:]==q),None)
        ib,it,ia,iv=[busca(q) for q in('body','tunic','aba','veil')]; s.asoma=[]
        for dentro,fuera in((it,ia),(it,iv),(ib,it),(ib,ia)):
            if dentro is None or fuera is None: continue
            oi,_,vi,Xi=s.O[dentro]; of,_,vf,Xf=s.O[fuera]; Xi=Xi.copy(); me=of.data; me.calc_loop_triangles(); tr=np.zeros(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',tr); tr=tr.reshape(-1,3)
            def nor(P):
                c=np.cross(P[tr[:,1]]-P[tr[:,0]],P[tr[:,2]]-P[tr[:,0]]); N=np.zeros_like(P); [np.add.at(N,tr[:,j],c) for j in range(3)]; return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
            e=np.sort(np.concatenate([tr[:,[0,1]],tr[:,[1,2]],tr[:,[2,0]]]),1); u,n_=np.unique(e,axis=0,return_counts=True); bor=np.zeros(len(vf),bool); bor[u[n_==1].ravel()]=True
            N0=nor(vf); cb=s.O[ib][2] if ib is not None else vi; r_=vf-cb[cKDTree(cb).query(vf)[1]]; sg=np.where((r_*N0).sum(1)<0,-1.,1.)[:,None]
            d,j=cKDTree(vf).query(vi); sd=((vi-vf[j])*N0[j]*sg[j]).sum(1); deb=(sd<0)&(d<.14)&~bor[j]; ii=np.nonzero(deb)[0]; a0=a1=0
            for t in range(s.K):
                F_=vf+Xf[t]; N=nor(F_)*sg; T=cKDTree(F_)
                for w in range(2):
                    P=(vi+Xi[t])[ii]; dd,jj=T.query(P,k=3); g=1/(dd+.004)**2; g/=g.sum(1,keepdims=True); q=(F_[jj]*g[...,None]).sum(1); nn=(N[jj]*g[...,None]).sum(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; h=((P-q)*nn).sum(1); m=(h>-.012)&(dd[:,0]<.09)
                    if w==0: a0+=int((h[m]>0).sum())
                    Xi[t][ii[m]]-=((h[m]+.014)[:,None]*nn[m]).astype(np.float32)
                P=(vi+Xi[t])[ii]; dd,jj=T.query(P); h=((P-F_[jj])*N[jj]).sum(1); a1+=int(((h>0)&(dd<.09)).sum())
            s.asoma.append((oi.name,of.name,a0//s.K,a1//s.K)); s.O[dentro]=(oi,'m',vi,Xi)
        print('  tapa',s.asoma,flush=True)
    def pon(s,t):
        i=int(t)%s.K
        for o,q,v,X in s.O:
            if q=='m': o.data.vertices.foreach_set('co',(v+X[i]).ravel()); o.data.update()
            else:
                R,c0,c1=s.RT[i]; P=(v-c0)@R.T+c1
                if q=='c': o.data.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel()); o.data.update_tag()
                else: o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); o.data.update()
def co(o): v=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3)
def rig(A,B):
    a,b=A.mean(0),B.mean(0); U,_,V=np.linalg.svd((A-a).T@(B-b)); R=V.T@np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))])@U.T; return R,a,b
