# pasea.py: gente que cruza la escena caminando. sprites(k,m) se llama con la escena armada y ya pasada por pases(); deja pas/k_m_pas.npz; anim.py lo compone
import sys;sys.path.insert(0,'/home/claude/b3')
import numpy as np,cv2,os,zlib,json
B='/home/claude/b3/'; T=9.6; FPS=20
FIG=['andaH','andaM','andaJ','andaV','andaN']
def camino(k,m):
    """busca por dónde se puede cruzar detrás del grupo sin atravesar paredes: {y,q,x1,x2} (x1..x2 = tramo visible con margen)"""
    d=np.load(f'{B}pas/{k}_{m}.npz'); idx=d['idx']; pos=d['pos'].astype(np.float32); vm=d['vm']; f=float(d['f']); H,W=idx.shape; act=idx>=1000; env=(idx>0)&~act; M=d['mats']
    if len(M)==0: return None
    zc=-(pos@vm[2,:3]+vm[2,3]); zc[idx==0]=1e6; ay=np.array([q[1,3] for q in M]); az=np.array([q[2,3] for q in M]); cer=ay<ay.min()+4.5; zb=float(np.median(az[cer])); y0=float(ay[cer].max())+.7; cols=np.arange(4,W,8); prim=None
    pr=lambda x,y,z:(lambda p:(W/2+f*p[0]/-p[2],H/2-f*p[1]/-p[2],-p[2]))(vm[:3,:3]@np.array([x,y,z])+vm[:3,3])
    def prueba(y):
        xs=[];zs=[]
        for c in cols:
            p=pos[:,c]; e=env[:,c]&(np.abs(p[:,1]-y)<.3+.03*max(0,y-6))&(np.abs(p[:,2]-zb)<.9)
            if e.any(): xs.append(float(np.median(p[e,0]))); zs.append(float(np.median(p[e,2])))
        if len(xs)<9: return None
        q=np.polyfit(xs,zs,2 if len(xs)>16 else 0); 
        if np.quantile(np.abs(np.polyval(q,xs)-zs),.85)>.10+.01*max(0,y-6): return None
        D=pr(0,y,1.)[2]; xx=lambda u:(u-W/2)/f*D; V=[]
        for u in range(2,W,3):
            x=(u-pr(0,y,1.)[0])/(pr(1,y,1.)[0]-pr(0,y,1.)[0]); z=np.polyval(q,np.clip(x,min(xs)-.5,max(xs)+.5)); r=[]
            for h in(.25,.9,1.5):
                v=int(round(pr(x,y,z+h)[1]))
                r.append(1e6 if not 0<=v<H or act[v,u] else zc[v,u])
            V.append((u,x,r))
        A=np.array([r for _,_,r in V]); act_=A>=9e5; mal=False
        for h in range(3):   # pared que cruza el camino = profundidad continua que pasa por D
            c=A[:,h]; ok=~act_[:,h] if False else np.ones(len(c),bool); s=c-D
            for i in range(len(c)-1):
                if s[i]*s[i+1]<0 and abs(c[i+1]-c[i])<.55 and max(c[i],c[i+1])<9e5: mal=True
        vis=(A[:,1]>D+.05)
        if mal or vis.mean()<.10: return None
        X=[v[1] for v,o in zip(V,vis) if o]; x1,x2=min(X),max(X); lib=max(1,int(vis.mean()*100)); return dict(y=float(y),q=np.atleast_1d(q).tolist(),x1=x1-1.0,x2=x2+1.0,xm=float(np.clip(0,x1,x2)),lib=lib)
    for y in np.arange(max(y0,1.6),min(y0+16,8.6),.25):
        a=prueba(y)
        if not a: continue
        zz=np.polyval(a['q'],np.linspace(a['x1'],a['x2'],24))
        if np.ptp(zz)>.45 or abs(np.median(zz)-zb)>.4: continue
        for q_ in (.55,.2):
            b=prueba(y+q_)
            if b: a['x1']=min(a['x1'],b['x1']); a['x2']=max(a['x2'],b['x2']); a['dos']=q_>.4; return a
    return None
def plan(k,cam):
    r=np.random.RandomState(zlib.crc32(k.encode())%99991); L=[]; n=2+r.randint(2); pares=[['andaH','andaN'],['andaM','andaN'],['andaJ'],['andaV'],['andaM'],['andaH','andaM'],['andaH']]; o=r.permutation(len(pares)); tot=0
    for i in range(n):
        g=pares[o[i]]; s=(1 if i%2 else -1) if cam['dos'] else (1 if zlib.crc32(k.encode())%2 else -1); ph=(i+.15+.5*r.rand())/n
        for j,f in enumerate(g):
            L.append(dict(f=f,s=s,ph=ph-j*.105*1.0,dy=(min(.55,.33*i+j*.2) if cam['dos'] else j*.2),k=int(r.randint(10)),t=int(r.randint(24)))); tot+=1
        if tot>=4: break
    return L
def dura(c,J):
    """segundos del bucle: múltiplo de 4,8 en que todos alcanzan a cruzar a paso normal"""
    t=max((c['x2']-c['x1'])/(w['paso']/1.2) for w in J)+.4; return float(4.8*max(2,min(4,int(np.ceil(t/4.8)))))
def sprites(k,m):
    import andar; from andar import Fig,bpy,S,who,render,INST; from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    c=camino(k,'d' if False else m)
    if not c: print('SINPASO',k,m); return False
    s=S(); L=plan(k,c); im=s.render.image_settings; q0=(im.file_format,im.color_mode,im.color_depth,s.render.film_transparent,s.cycles.samples,s.render.use_persistent_data); vis=[(o,o.visible_camera) for o in s.objects]
    for o,_ in vis: o.visible_camera=False
    hid=[o for o in s.objects if o.type=='CURVES' and not o.hide_render]; [setattr(o,'hide_render',True) for o in hid]   # el pelo de los demás no hace falta aquí y pesa mucho
    im.file_format='PNG'; im.color_mode='RGBA'; im.color_depth='8'; s.render.film_transparent=True; s.cycles.samples=14; s.cycles.use_denoising=True; W,H=s.render.resolution_x,s.render.resolution_y; D={}; J=[]; cam=s.camera; s.render.use_persistent_data=True
    for i,w in enumerate(L):
        y=c['y']+w['dy']; x0=c['xm']; z=float(np.polyval(c['q'],x0)); n0=len(INST); esc=.98 if w['f']!='andaN' else 1.0
        e=who(w['f'],x0,y,90*w['s'],z,w['k'],esc,lo=True); F=Fig(w['f'],e,f'{B}anda/{w["f"]}.npz'); bpy.context.view_layer.update()
        P=[wc(s,cam,Vector((x0+a,y+b,z+h))) for a in(-.95,.95) for b in(-.4,.4) for h in(-.08,1.95)]; u=[p.x for p in P]; v=[p.y for p in P]; r=s.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x=max(0,min(u)); r.border_max_x=min(1,max(u)); r.border_min_y=max(0,min(v)); r.border_max_y=min(1,max(v))
        A=[]
        t0=__import__('time').time()
        for t in range(24): F.pon(t); f=f'/tmp/ps_{k}_{m}.png'; render(f); A.append(cv2.imread(f,cv2.IMREAD_UNCHANGED))
        print('  cam',i,w['f'],round((__import__('time').time()-t0)/24,2),'s/cuadro',flush=True); A=np.stack(A); D[f's{i}']=A; X0=int(round(r.border_min_x*W)); Y0=int(round((1-r.border_max_y)*H)); paso=float(np.load(f'{B}anda/{w["f"]}.npz')['paso'])*esc
        J.append(dict(w,x0=x0,y=y,X0=X0,Y0=Y0,paso=paso)); 
        for o in list(bpy.data.collections[e['c']].objects): bpy.data.objects.remove(o)
        bpy.data.objects.remove(e); INST.pop()
    s.render.use_border=False; s.render.use_crop_to_border=False; [setattr(o,'visible_camera',v) for o,v in vis]; [setattr(o,'hide_render',False) for o in hid]; im.file_format,im.color_mode,im.color_depth,s.render.film_transparent,s.cycles.samples,s.render.use_persistent_data=q0
    np.savez_compressed(f'{B}pas/{k}_{m}_pas.npz',j=json.dumps(dict(q=c['q'],L=J,x1=c['x1'],x2=c['x2'],T=dura(c,J))),**D); print('PASEA',k,m,len(J),'y',round(c['y'],2),flush=True); return True
class Paseo:
    """compone a los caminantes en cada cuadro"""
    def __init__(s,k,m,d,zc,act,tono):
        z=np.load(f'{B}pas/{k}_{m}_pas.npz'); j=json.loads(str(z['j'])); s.q=j['q']; s.T=j['T']; s.vm=d['vm']; s.f=float(d['f']); s.H,s.W=d['idx'].shape; s.L=[]; env=np.where(act,1e6,zc)
        izq=lambda D,sg:sg*(s.W/2/s.f)*D
        for i,w in enumerate(j['L']):
            A=z[f's{i}'].astype(np.float32)/255; al=A[...,3]; C=np.stack([tono(a[...,:3]) for a in A]); D=s.prof(w['x0'],w['y']); x1,x2=j['x1'],j['x2']; vis=np.clip((env-(D-.15))/.12,0,1).astype(np.float32); s.L.append(dict(w,A=al,C=C,D=D,a=x1 if w['s']>0 else x2,L=x2-x1,vis=cv2.GaussianBlur(vis,(0,0),.7)))
        s.L.sort(key=lambda w:-w['D'])
    def cam(s,x,y,z): p=s.vm[:3,:3]@np.array([x,y,z])+s.vm[:3,3]; return s.W/2+s.f*p[0]/-p[2],s.H/2-s.f*p[1]/-p[2],-p[2]
    def prof(s,x,y): return s.cam(x,y,1.)[2]
    def wx(s,u,D,y):
        a=s.cam(0,y,1.)[0]; b=s.cam(1,y,1.)[0]; return (u-a)/(b-a)
    def pinta(s,c,t,zmin,zmax):
        """t en segundos; dibuja los que están entre zmin y zmax de profundidad"""
        for w in s.L:
            if not(zmin<=w['D']<zmax): continue
            v=w['paso']/1.2; q=((t/s.T+w['ph'])%1)*s.T*v
            if q>w['L']: continue
            x=w['a']+w['s']*q; fr=(q/w['paso']*24+w['t'])%24; i=int(fr)
            z0=np.polyval(s.q,w['x0']); z1=np.polyval(s.q,x); u0,v0,_=s.cam(w['x0'],w['y'],z0); u1,v1,_=s.cam(x,w['y'],z1); A=w['A'][i]; h,wd=A.shape; dx=w['X0']+u1-u0; dy=w['Y0']+v1-v0; X=int(np.floor(dx)); Y=int(np.floor(dy)); M=np.float32([[1,0,dx-X],[0,1,dy-Y]])
            al=cv2.warpAffine(A,M,(wd+1,h+1)); C=cv2.warpAffine(w['C'][i],M,(wd+1,h+1),borderMode=cv2.BORDER_REPLICATE)
            fr_=float((al[max(0,-Y):,max(0,-X):][:max(0,s.H-max(Y,0)),:max(0,s.W-max(X,0))]*w['vis'][max(0,Y):max(0,Y+h+1),max(0,X):max(0,X+wd+1)]).sum()/(al.sum()+1e-6)) if Y+h>0 and X+wd>0 and X<s.W else 0.; op=float(np.clip((fr_-.07)/.08,0,1))
            if op<=0: continue
            # sombra suave al pie
            sx,sy=int(round(u1)),int(round(v1)); rx=.40*s.f/w['D']; ry=rx*.20; X0,X1,Y0,Y1=max(0,int(sx-2*rx)),min(s.W,int(sx+2*rx)),max(0,int(sy-3*ry)),min(s.H,int(sy+3*ry))
            if X1>X0 and Y1>Y0: yy,xx=np.mgrid[Y0:Y1,X0:X1]; sh=np.exp(-(((xx-u1)/rx)**2+((yy-v1)/ry)**2)*1.5)*.42*op*w['vis'][Y0:Y1,X0:X1]; c[Y0:Y1,X0:X1]*=(1-sh)[...,None].astype(np.float32)
            a0,a1,b0,b1=max(0,Y),min(s.H,Y+h+1),max(0,X),min(s.W,X+wd+1)
            if a1<=a0 or b1<=b0: continue
            q=(al[a0-Y:a1-Y,b0-X:b1-X]*w['vis'][a0:a1,b0:b1]*op)[...,None]; c[a0:a1,b0:b1]=c[a0:a1,b0:b1]*(1-q)+C[a0-Y:a1-Y,b0-X:b1-X]*q
        return c
