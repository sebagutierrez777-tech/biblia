# an14.py m…: arma el video de Éxodo 14 con las capas de los carros, el polvo y la arena que vuela
import sys; sys.path.insert(0,'/home/claude/b3')
import numpy as np,cv2,anim3,grade,os
from anim3 import nz
W,H=1200,480; N=192
def bola(i,s=128):
    r=np.random.RandomState(40+i); y,x=np.mgrid[-1:1:s*1j,-1:1:s*1j].astype(np.float32); n=sum(nz((s,s),q,i*9+j)*a for j,(q,a) in enumerate(((44,.5),(20,.28),(9,.15),(4,.07)))); d=np.hypot(x*1.0,y*1.12)+(.5-n)*1.0; a=np.clip((.86-d)/.62,0,1)**1.35; a*=np.clip((1-np.hypot(x,y))/.18,0,1)
    gx=cv2.GaussianBlur(n,(0,0),2.2); lz=np.clip(.80+(np.roll(gx,3,0)-np.roll(gx,-3,0))*-2.2+(np.roll(gx,3,1)-np.roll(gx,-3,1))*1.4-.16*y,.5,1.25); return a.astype(np.float32),lz.astype(np.float32)
BO=[bola(i) for i in range(10)]
class Polvo:
    def __init__(s,P,m):
        r=np.random.RandomState(5); s.L=[]; s.c=np.float32((.60,.74,.86) if m=='d' else (.36,.30,.30))   # BGR
        for i,x,y,h in P:
            if not(-160<x<W+160) or h<8: continue
            rue=len(s.L)%6 in(0,1); n=7 if i==0 else 5 if i<4 else 3
            for j in range(n): s.L.append(dict(i=int(i),x=x+r.normal(0,.10)*h,y=y+r.normal(0,.03)*h,h=h,f=(j+r.rand())/n,v=int(r.choice((2,3))),b=int(r.randint(10)),vx=r.uniform(.45,1.0),vy=r.uniform(.12,.42),r0=r.uniform(.14,.24),r1=r.uniform(.55,.95),a=r.uniform(.30,.52)*(1 if i<4 else .8),g=r.uniform(-40,40)))
        s.G=[]   # terrones y arena que salta
        for i,x,y,h in P:
            if i>3 or not(-60<x<W+60): continue
            for j in range(16 if i==0 else 8): s.G.append(dict(i=int(i),x=x,y=y,h=h,f=r.rand(),v=int(r.choice((8,8,16))),vx=r.uniform(-.10,.75),vy=r.uniform(.35,1.0),r=r.uniform(.006,.016)*h))
    def pinta(s,c,t,ids):
        for p in s.L:
            if p['i'] not in ids: continue
            u=(t/N*p['v']+p['f'])%1.; q=u**.75; R=p['h']*(p['r0']+(p['r1']-p['r0'])*q); X=p['x']+p['vx']*p['h']*q; Y=p['y']-p['vy']*p['h']*q-R*.25; al=p['a']*min(1,u/.12)*(1-u)**1.25
            if al<.01: continue
            d=int(2*R)+2; x0,y0=int(X-R),int(Y-R*.82); a,l=BO[p['b']]; M=cv2.getRotationMatrix2D((64,64),p['g']*u,1); a=cv2.warpAffine(a,M,(128,128)); a=cv2.resize(a,(d,max(2,int(d*.82))),interpolation=cv2.INTER_AREA)*al; l=cv2.resize(l,(a.shape[1],a.shape[0]))
            X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+a.shape[1]),min(H,y0+a.shape[0])
            if X1<=X0 or Y1<=Y0: continue
            A=a[Y0-y0:Y1-y0,X0-x0:X1-x0,None]; c[Y0:Y1,X0:X1]=c[Y0:Y1,X0:X1]*(1-A)+s.c*l[Y0-y0:Y1-y0,X0-x0:X1-x0,None]*A
        for p in s.G:
            if p['i'] not in ids: continue
            u=(t/N*p['v']+p['f'])%1.
            if u>.62: continue
            w=u/.62; X=p['x']+p['vx']*p['h']*w*.6; Y=p['y']-p['h']*(p['vy']*w-p['vy']*w*w)*.8; cv2.circle(c,(int(X*8),int(Y*8)),int(max(.6,p['r'])*8),tuple(float(v)*.62 for v in s.c),-1,cv2.LINE_AA,3)
        return c
def velo(m):   # arena fina que corre a ras de suelo
    n=(nz((H,W*2),70,3)*.5+nz((H*3,W*2),26,4)[::3]*.32+nz((H*3,W*2),11,5)[::3]*.18); n=cv2.resize(n,(W*2,H)); n=np.minimum(n,1); f=np.linspace(0,1,W,dtype=np.float32); T=n[:,:W].copy(); T=n[:,:W]*f+n[:,W:]*(1-f); return np.concatenate([T,T],1).astype(np.float32)
for m in sys.argv[1:]:
    k='exodo14c'; P=np.load(f'pas/{k}_{m}_polvo.npy'); D=Polvo(P,m); V=velo(m); C={cp:[cv2.imread(f'/tmp/c14{m}/{cp}{t:02d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255 for t in range(48)] for cp in 'ab'}; T={}
    yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None]; suelo=np.clip((yy-168)/60,0,1)*np.clip((xx-430)/260,0,1)*np.clip((470-yy)/90,.25,1); lej=(0,)
    def capa(c,cp,t,g):
        q=(cp,t%48)
        if q not in T: L=C[cp][t%48]; a=L[...,3:]; T[q]=(grade.tono(L[...,:3],g),a)
        r,a=T[q]; return c*(1-a)+r*a
    def fn(t,c,g):
        c=np.ascontiguousarray(c.astype(np.float32)); c=D.pinta(c,t,range(5,13)); c=capa(c,'a',t,g); c=D.pinta(c,t,range(1,5)); s=int(round(t/N*W)); v=np.clip((V[:,W-s:2*W-s]-.50)*2.2,0,1)*suelo*(.42 if m=='d' else .30); c=c*(1-v[...,None])+D.c*v[...,None]; c=capa(c,'b',t,g); return D.pinta(c,t,(0,))
    import shutil; shutil.copy(f'/tmp/ges14/n_{m}.npz',f'pas/{k}_{m}_ges3.npz')
    print('AN14',m,anim3.anima(k,m,frames=192,reps=2,base_fn=fn,crf=30),flush=True)
