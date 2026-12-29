# carrofuego.py m etapa: 2 Reyes 2, los caballos de fuego al galope. etapas: capa (48 cuadros con transparencia) | arma (llamas, chispas y video)
# antes: CARROFUEGO=sin PASEA=1 python3 rp3.py 26 2reye2c:m  (fondo con Eliseo, sin el carro)
import sys,os,time; sys.path.insert(0,'/home/claude/b3')
import numpy as np
m=sys.argv[1]; et=sys.argv[2]; k='2reye2c'; D=f'/tmp/cf{m}'; os.makedirs(D,exist_ok=True); K=48
if et=='capa':
    os.environ['CARROFUEGO']='mueve'
    import bpy,math; from env import S,render; import guion as G,corcel as Q
    from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    antes=set(); _c=G.cosa; W=[]
    def cosa(n,*a):
        if n!='carrofuego': return _c(n,*a)
        a0=set(bpy.data.objects); _c(n,*a); W.extend(o for o in bpy.data.objects if o not in a0)
    G.cosa=cosa; G.__dict__[k](m=='n'); s=S(); r=s.render; car=set(W); print('piezas',len(car),flush=True)
    for o in s.objects:
        if o not in car and o.type!='LIGHT':
            o.visible_camera=False
            if o.type in('CURVES',) or o.name.startswith(('hierba','pasto')): o.hide_render=True
    r.film_transparent=True; im=r.image_settings; im.file_format='PNG'; im.color_mode='RGBA'; s.cycles.samples=22; s.cycles.use_denoising=True; r.use_persistent_data=True; r.use_motion_blur=True; r.motion_blur_shutter=.45
    r.use_border=True; r.use_crop_to_border=False; r.border_min_x=.36; r.border_max_x=.92; r.border_min_y=.22; r.border_max_y=1.
    mts=[q for q in bpy.data.materials if q.node_tree and 'FUEGO4D' in q.node_tree.nodes]; t0=time.time(); L=range(K) if len(sys.argv)<4 else [int(q) for q in sys.argv[3:]]
    for t in L:
        s.frame_set(t); w=2*math.pi*t/K
        for c in Q.CORCELES: Q.pose(c,t)
        for q in mts: n=q.node_tree.nodes; n['FUEGO4D'].inputs['W'].default_value=.55*math.cos(w); n['FUEGOMAP'].inputs['Location'].default_value=(0,.55*math.sin(w),.25*math.sin(w))
        render(f'{D}/c{t:02d}.png'); print('cuadro',t,round(time.time()-t0),flush=True)
else:
    import cv2,json,grade,importlib; import anim3; from anim3 import nz
    H,WW=480,1200; night=m=='n'; g=grade.gam(cv2.imread(f'out/{k}_{m}.png').astype(np.float32)/255,night,None); C=[]
    for t in range(K):
        a=cv2.imread(f'{D}/c{t:02d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; al=a[...,3:]; c=grade.tono(np.ascontiguousarray(a[...,:3]),g).astype(np.float32); mx=c.max(-1); mn=c.min(-1); fu=((mx-mn)/(mx+1e-3)>.55)&(c[...,2]>.35); fu[:140,530:662]=False; fu=cv2.morphologyEx(fu.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); fu[:140,530:662]=0; C.append((c,al,cv2.GaussianBlur(fu.astype(np.float32)*al[...,0],(0,0),1.6)))
    # ruido que se repite en 256 px, para que el fuego fluya y vuelva al comienzo sin salto
    def ruido(s,seed):
        n=256//s; r=np.random.RandomState(seed).rand(n,n).astype(np.float32); r=np.pad(r,2,mode='wrap'); r=cv2.resize(r,((n+4)*s,)*2,interpolation=cv2.INTER_CUBIC); return r[2*s:2*s+256,2*s:2*s+256]
    N=sum(ruido(s,i+3)*w for i,(s,w) in enumerate(((64,.42),(32,.30),(16,.18),(8,.10)))); N=(N-N.min())/(N.max()-N.min()); yy,xx=np.mgrid[0:H,0:WW].astype(np.float32)
    def flujo(dx,dy,e=1.): return cv2.remap(np.pad(N,1,mode='wrap'),((xx*e-dx)%256+1).astype(np.float32),((yy*e-dy)%256+1).astype(np.float32),1)
    r=np.random.RandomState(5); CH=[(r.uniform(.0,1),r.uniform(0,1),r.uniform(.6,1.5),r.uniform(-1,1),int(r.choice((1,2)))) for _ in range(90)]
    def fuego(c,t):
        u=(t%K)/K; w=2*np.pi*(t%192)/192; ox,oy=9*np.sin(w),6*np.sin(2*w+.6)-2; im,al,F=C[t%K]; M=np.float32([[1,0,ox],[0,1,oy]]); im,al,F=[cv2.warpAffine(q,M,(WW,H)) for q in(im,al,F)]; al=al[...,None] if al.ndim==2 else al
        n1=flujo(-512*u,-256*u,1.6); n2=flujo(-768*u,-512*u,2.7); n3=flujo(-256*u,-256*u,1.); heat=np.zeros((H,WW),np.float32); P=16
        for q in range(P):   # estela: el fuego se va hacia atrás y sube
            f=q/P; X=xx+f*86+(n1-.5)*70*f; Y=yy+f*34+(n3-.5)*80*f+(n2-.5)*18*f; heat=np.maximum(heat,cv2.remap(F,X,Y,1)*(1-f)**.8)
        fl=np.clip((heat*1.55-(.30+.95*(.6*n1+.4*n2)))*2.1+.18*heat,0,1); fl=cv2.GaussianBlur(fl,(0,0),1.1)
        col=np.stack([np.interp(fl,(0,.35,.7,1),(.00,.02,.16,.62)),np.interp(fl,(0,.35,.7,1),(.05,.30,.66,.93)),np.interp(fl,(0,.35,.7,1),(.55,.95,1.,1.))],-1).astype(np.float32); A=np.clip(fl*1.7,0,1)[...,None]*.93
        gl=cv2.GaussianBlur(cv2.resize(F,(300,120)),(0,0),14); gl=cv2.resize(gl,(WW,H))[...,None]*(1+.10*np.sin(2*np.pi*3*u)+.06*np.sin(2*np.pi*5*u+1)); k_=(.34 if night else .16); c=c+gl*np.float32((.04,.36,.95))*k_*(1-c*.6)
        su=cv2.warpAffine(gl,np.float32([[1,0,-10],[0,.35,300]]),(WW,H))[...,None]; c=c+su*np.float32((.02,.30,.80))*(.30 if night else .12)*(1-c)
        c=c*(1-A)+col*A; c=c*(1-al)+im*al; lam=A*.17*np.clip(F*1.6-.5,0,1)[...,None]; c=c*(1-lam)+col*lam; c=np.ascontiguousarray(c.astype(np.float32))
        for a,b,v,d,q in CH:
            z=(u*q+a)%1; x0=505+b*430+ox; y0=70+130*((a*7.3)%1)+oy; X=x0-z*150*v; Y=y0-z*70*v+10*np.sin(6.28*z+a*9)*d; b_=np.sin(np.pi*z)**.7*(.95 if night else .8); rr=.9+1.1*((b*5.1)%1); p=(int(X*8),int(Y*8))
            ov=c.copy(); cv2.circle(ov,p,int(rr*8),(.25,.72,1.),-1,cv2.LINE_AA,3); x1,y1=int(X)-5,int(Y)-5
            if x1<0 or y1<0: continue
            c[y1:y1+11,x1:x1+11]=c[y1:y1+11,x1:x1+11]*(1-b_)+ov[y1:y1+11,x1:x1+11]*b_
        return np.clip(c,0,1)
    if et=='prueba':
        b=grade.tono(cv2.imread(f'out/{k}_{m}.png').astype(np.float32)/255,g); cv2.imwrite(f'/tmp/cf_{m}.jpg',np.vstack([fuego(b.copy(),int(t))*255 for t in sys.argv[3:]])); sys.exit()
    print(anim3.anima(k,m,post=lambda t,c:fuego(c.astype(np.float32),t),crf=28)); v=cv2.VideoCapture(f'web/img/esc/{k}-{m}.mp4'); f=v.read()[1]; print(int(v.get(7))); cv2.imwrite(f'web/img/esc/{k}-{m}.webp',f,[cv2.IMWRITE_WEBP_QUALITY,84])
