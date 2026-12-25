import sys,numpy as np,cv2,anim,grade,os,time
from anim import nz
m=sys.argv[1]; D=f'/home/claude/b3/nab_{m}/'; H,W=480,1200; N=240; night=m=='n'
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); CA={}
def rd(n,g):
    if n not in CA:
        a=grade.tono(cv2.imread(D+n).astype(np.float32)/255,g)
        if n[0]=='f' and n!='f': return a
        CA[n]=a
    return CA[n]
mk=(cv2.imread(D+'mascara.png',0)>40); mk=cv2.morphologyEx(mk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); q_=cv2.connectedComponentsWithStats(mk); mk=(q_[1]==1+int(np.argmax(q_[2][1:,4]))).astype(np.float32); base_y=np.where(mk.any(0),H-1-np.argmax(mk[::-1]>0,0),0).astype(np.float32); base_y=cv2.GaussianBlur(np.maximum(base_y,310)[None],(0,0),20)[0]
def feather(x0,x1,w=14): r=np.ones(W,np.float32); 
def reg(x0,x1,w=12):
    a=np.clip((np.arange(W)-x0*W)/w,0,1) if x0>0 else np.ones(W); b=np.clip((x1*W-1-np.arange(W))/w,0,1) if x1<1 else np.ones(W); return (a*b).astype(np.float32)[None,:,None]
R1,R2=reg(.60,1),reg(.40,.86); e=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
# polvo
rs=np.random.RandomState(5); SP=[]
for k in range(6):
    q=192; y,x=np.mgrid[-1:1:q*1j,-1:1:q*1j]; r=np.hypot(x,y); n=sum(nz((q,q),s,k*9+i)*a for i,(s,a) in enumerate(((48,.5),(22,.3),(10,.2)))); a=np.clip(1-r,0,1)**1.1*np.clip((n-.28)*2.4,0,1); SP.append(cv2.GaussianBlur(a.astype(np.float32),(0,0),1.5))
FX,FY=776,345; PU=[]
def puff(t0,dur,x,y,vx,vy,s0,s1,al,wind=0): PU.append((t0,dur,x,y,vx,vy,s0,s1,al,wind,rs.randint(6),rs.uniform(0,360)))
for i in range(26): puff(75+rs.uniform(0,3),rs.uniform(26,48),FX+rs.normal(0,14),FY+rs.uniform(-6,6),rs.normal(-.7,1.7),rs.uniform(-1.3,-.1),22,rs.uniform(70,130),rs.uniform(.45,.8))
for i in range(44): t=rs.uniform(84,112); puff(t,rs.uniform(34,58),FX+rs.normal(-8,48),FY+rs.uniform(-12,8),rs.normal(-.4,1.3),rs.uniform(-1.0,-.1),30,rs.uniform(90,170),rs.uniform(.35,.65),.05)
for i in range(40): t=rs.uniform(108,132); puff(t,rs.uniform(26,44),FX+rs.normal(0,55),FY-rs.uniform(0,90),rs.uniform(-7,-3.5),rs.uniform(-1.2,.1),26,rs.uniform(90,170),rs.uniform(.28,.5),.12)
for i in range(56): t=rs.uniform(114,160); puff(t,rs.uniform(24,40),rs.uniform(470,1190),338+rs.uniform(-10,8),rs.normal(0,.7),rs.uniform(-1.3,-.3),30,rs.uniform(90,150),rs.uniform(.35,.6))
DC=np.array((.60,.72,.83) if not night else (.62,.50,.44),np.float32)
def dust(c,t):
    A=np.zeros((H,W),np.float32)
    for (t0,du,x,y,vx,vy,s0,s1,al,wd,k,ro) in PU:
        u=(t-t0)/du
        if not 0<u<1: continue
        q=t-t0; X=x+vx*q-wd*q*q*.35; Y=y+vy*q; s=s0+(s1-s0)*u**.6; a=al*np.sin(np.pi*min(1,u**.55))*(1-u)**.5; M=cv2.getRotationMatrix2D((96,96),ro+q*.8,s/96); M[0,2]+=X-96; M[1,2]+=Y-96; w=cv2.warpAffine(SP[k],M,(W,H),flags=1)*a; A=A+w-A*w
    if A.max()<.004: return c
    A=np.clip(A,0,.93)[...,None]; sh=1.0+.10*np.sin(yy*.03+xx*.01)[...,None]*0; return c*(1-A)+DC*sh*A
gl=np.exp(-(((xx-FX)/120)**2+((yy-FY)/70)**2))[...,None]
def base_fn(t,c,g):
    t=t-44
    calm=c
    if 44<=t<76: f=rd(f'f{t:03d}.png',g); c=c*(1-R1)+f*R1
    elif t>=76:
        v=rd('vacio.png',g); 
        # el resto del cuadro conserva el movimiento de hojas y cielo; solo se vacía la zona de la estatua
        RV=reg(.40,.86,40); c=c*(1-RV)+v*RV; f=None
        if t<134: f=rd(f'f{t:03d}.png',g); c=c*(1-R2)+f*R2
        if t>=114:
            s=float(e((t-114)/52)); s=max(s,.01); 
            my=(base_y[None]-(base_y[None]-yy)/s).astype(np.float32); L=cv2.remap(rd('monte.png',g),xx,my,1,borderMode=cv2.BORDER_REPLICATE); a=cv2.remap(mk,xx,my,1,borderValue=0)*mk; a[my<-1]=0; a=cv2.GaussianBlur(a,(0,0),.7)[...,None]
            if f is not None: d=np.abs(f-v).max(-1); fg=cv2.GaussianBlur(np.clip((d-.05)*12,0,1),(0,0),.8)[...,None]*R2; a=a*(1-fg)
            c=c*(1-a)+L*a
    c=dust(c,t)
    if 75<=t<84: k=(1-(t-75)/9)**2; c=1-(1-c)*(1-gl*k*np.array((.55,.8,1),np.float32))
    if t>=182: k=float(e((t-182)/13.5)); c=c*(1-k)+calm*k
    return c
def post(t,c):
    t=t-44
    k=max(0,1-(t-76)/16) if t>=76 else 0
    if k<=0: return c
    dx,dy=4.2*k*np.sin(t*2.6),3.4*k*np.cos(t*3.3); M=np.float32([[1.01,0,dx-6],[0,1.01,dy-2.4]]); return cv2.warpAffine(c,M,(W,H),flags=1,borderMode=cv2.BORDER_REPLICATE)
t=time.time(); print('NABUCO',m,anim.anima('nabuco',m,base_fn=base_fn,post=post,frames=N,reps=2,crf=28),round(time.time()-t))
