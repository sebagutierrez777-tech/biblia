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
                elif k in('hair','beard','brow'): s.O.append((o,'r',v,None))
                else:
                    nm='tunic' if 'tunic' in M else 'body'; d,j=cKDTree(M[nm+'_b']).query(v,k=6); w=1/(d+.004)**2; w/=w.sum(1,keepdims=True); X=np.einsum('tnkc,nk->tnc',M[nm][:,j].astype(np.float32),w); s.O.append((o,'m',v,X))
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
