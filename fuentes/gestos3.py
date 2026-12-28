# gestos.py: el que habla mueve brazos, manos y cabeza en 3D de verdad. gestos(k,m) con la escena armada y ya pasada por pases(); deja pas/k_m_ges3.npz; anim.py lo compone en su lugar
import sys;sys.path.insert(0,'/home/claude/b3')
import numpy as np,cv2,os,json
B='/home/claude/b3/'
PESO={'orator':3,'jspeak':3,'raise':2.4,'jopen':2.4,'jbless':2.2,'sitspeak':2.4,'dance':3,'womalza':2.2,'jreach':1.8,'pull':1.6,'siembra':3,'womda':1.4,'abrazo':1.4,'jpray':1.3,'manC':1.0,'manB':.8}
ESC={'manB','womA','manA','manC'}
def elige3(k,m,cuantos=7):
    d=np.load(f'{B}pas/{k}_{m}.npz'); idx=d['idx']; L=[]
    for i,n in enumerate(d['names']):
        n=str(n); q=(idx>=1000+i*10)&(idx<1010+i*10); a=q.sum()
        if a<700: continue
        L.append((float(a),i,n,float(np.nonzero(q)[1].mean())))
    if not L: return []
    H=[z for z in L if z[2] in('orator','jspeak','jopen','jreach','jbless','sitspeak','raise')]; o=max(H or L,key=lambda z:z[0]*(2 if z[2] in('orator','jspeak') else 1)); R=[]
    for a,i,n,x in sorted(L,key=lambda z:-z[0]*(3 if z is o else 1)):
        f=f'{B}mov3/{n}.npz'
        if n in ESC and i!=o[1]: f=f"{B}mov3/{n}_{'L' if x<o[3] else 'R'}.npz"
        if not os.path.exists(f): f=f'{B}mov2/{n}.npz'   # sin movimiento largo: el gesto corto de siempre
        if os.path.exists(f): R.append((i,n,f))
    return R[:cuantos]
def elige(k,m,cuantos=2):
    d=np.load(f'{B}pas/{k}_{m}.npz'); idx=d['idx']; L=[]
    for i,n in enumerate(d['names']):
        n=str(n); q=(idx>=1000+i*10)&(idx<1010+i*10); a=q.sum()
        if n not in PESO or a<900 or (idx==1005+i*10).sum()>8 or not os.path.exists(f'{B}mov2/{n}.npz'): continue
        L.append((PESO[n]*float(a)**.8,i,n))
    L.sort(reverse=True); return [(i,n) for w,i,n in L[:cuantos] if w>.28*L[0][0]]
def adjuntos(s,i,e,f3,F,amp):
    # turbante, corona, rollo…: siguen a la parte del cuerpo que tienen más cerca
    from andar3 import rig; from mathutils import Matrix; from scipy.spatial import cKDTree
    Z=np.load(f3); b=Z['body_b']; X=Z['body'].astype(np.float32)*amp; T=cKDTree(b); E=np.array(e.matrix_world); Ei=np.linalg.inv(E); top=b[np.argsort(-b[:,2])[:900]]; R=[]
    for o in s.objects:
        if o.get('att') is None or int(o['att'])!=i or o.type!='MESH' or not len(o.data.vertices): continue
        M0=o.matrix_world.copy(); v=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); w=v.reshape(-1,3)@np.array(M0)[:3,:3].T+np.array(M0)[:3,3]; c=(w@Ei[:3,:3].T+Ei[:3,3]).mean(0)
        j=np.argsort(-b[:,2])[:900] if c[2]>top[:,2].min()-.05 else T.query(c,k=260)[1]; L=[]
        for t in range(F.K):
            R_,c0,c1=rig(b[j],b[j]+X[t][j]); Q=np.eye(4); Q[:3,:3]=R_; Q[:3,3]=c1-R_@c0; L.append(Matrix((E@Q@Ei@np.array(M0)).tolist()))
        R.append((o,M0,L))
    return R
def gestos(k,m):
    from andar3 import Fig,bpy,S,render,INST; from bpy_extras.object_utils import world_to_camera_view as wc; from mathutils import Vector
    E=elige3(k,m)
    if not E: print('SINGESTO',k,m); return False
    s=S(); im=s.render.image_settings; r=s.render; vis=[(o,o.visible_camera) for o in s.objects]
    for o,_ in vis: o.visible_camera=False
    hid=[o for o in s.objects if o.type=='CURVES' and not o.hide_render]; [setattr(o,'hide_render',True) for o in hid]
    im.file_format='PNG'; im.color_mode='RGBA'; im.color_depth='8'; r.film_transparent=True; s.cycles.samples=10; s.cycles.use_denoising=True; r.use_persistent_data=True; W,H=r.resolution_x,r.resolution_y; D={}; J=[]; bpy.context.view_layer.update()
    XY=[(q.matrix_world.translation.x,q.matrix_world.translation.y) for _,q in INST]
    for i,n,f3 in E:
        e=INST[i][1]; dv=min([abs(a-XY[i][0]) for j,(a,b) in enumerate(XY) if j!=i and abs(b-XY[i][1])<.75 and abs(a-XY[i][0])>.2]+[3.]); amp=float(np.clip(.52+.48*(dv-.85)/.75,.52,1)); F=Fig(n,e,f3,amp); obs=list(bpy.data.collections[e['c']].objects); [(setattr(o,'visible_camera',True),setattr(o,'hide_render',False)) for o in obs]; u=[];v=[]; M=e.matrix_world.copy(); AT=adjuntos(s,i,e,f3,F,amp); [setattr(o,'visible_camera',True) for o,_,_ in AT]
        for o,q,b,X in F.O:
            if q!='m': continue
            for t in range(0,F.K,3):
                P=(b+X[t])[::max(1,len(b)//160)]; P=P@np.array(M.to_3x3()).T+np.array(M.to_translation())
                for p in P: w=wc(s,s.camera,Vector(p)); u.append(w.x); v.append(w.y)
        for o,_,X in AT:   # turbante, corona, rollo: también entran en el recorte
            vv=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',vv); vv=vv.reshape(-1,3)[::max(1,len(o.data.vertices)//60)]
            for t in range(0,F.K,6):
                mm=np.array(X[t])
                for p in vv@mm[:3,:3].T+mm[:3,3]: w=wc(s,s.camera,Vector(p)); u.append(w.x); v.append(w.y)
        px,py=14/W,10/H; v.append(max(v)+16/H)
        r.use_border=True; r.use_crop_to_border=True; r.border_min_x=max(0,min(u)-px); r.border_max_x=min(1,max(u)+px); r.border_min_y=max(0,min(v)-py); r.border_max_y=min(1,max(v)+py); A=[]
        t0=__import__('time').time()
        for t in range(48): F.pon(t); [setattr(o,'matrix_world',X[t%len(X)]) for o,_,X in AT]; f=f'/tmp/gs_{k}_{m}.png'; render(f); A.append(cv2.imread(f,cv2.IMREAD_UNCHANGED))
        print('  ges',n,round((__import__('time').time()-t0)/48,2),'s/cuadro',flush=True)
        [(setattr(o,'visible_camera',False),setattr(o,'hide_render',True) if o.type=='CURVES' else 0) for o in obs]; [(setattr(o,'visible_camera',False),setattr(o,'matrix_world',M0)) for o,M0,_ in AT]; D[f's{i}']=np.stack(A); J.append(dict(i=i,n=n,X0=int(round(r.border_min_x*W)),Y0=int(round((1-r.border_max_y)*H))))
    r.use_border=False; r.use_crop_to_border=False; [setattr(o,'visible_camera',v) for o,v in vis]; [setattr(o,'hide_render',False) for o in hid]
    np.savez_compressed(f'{B}pas/{k}_{m}_ges3.npz',j=json.dumps(J),**D); print('GESTO',k,m,[j['n'] for j in J],flush=True); return True
def entre(A,B_,n,gx,gy):
    """cuadros intermedios entre dos dibujos RGBA (premultiplicados) siguiendo el movimiento"""
    g=lambda Q:cv2.cvtColor(np.clip((Q[...,:3]+(1-Q[...,3:])*np.float32([.9,.1,.9]))*255,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY); a,b=g(A),g(B_); fl=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl.setFinestScale(0); F1=fl.calc(a,b,None); F2=fl.calc(b,a,None); F1=cv2.GaussianBlur(F1,(0,0),1.2); F2=cv2.GaussianBlur(F2,(0,0),1.2); R=[]
    for i in range(n):
        t=i/n
        if i==0: R.append(A); continue
        P=cv2.remap(A,gx-t*F1[...,0],gy-t*F1[...,1],1); Q=cv2.remap(B_,gx-(1-t)*F2[...,0],gy-(1-t)*F2[...,1],1); R.append(P*(1-t)+Q*t)
    return R
class Gestos:
    paso=1.
    def __init__(s,k,m,zc,env,act,tono,fase=0):
        z=np.load(f'{B}pas/{k}_{m}_ges3.npz'); s.L={}
        for w in json.loads(str(z['j'])):
            A=z[f"s{w['i']}"].copy(); H_,W_=zc.shape; e_=6   # el recorte de Blender deja negro el filo que toca el borde del cuadro
            if w['X0']<=1: A[:,:,:e_]=A[:,:,e_:e_+1]
            if w['X0']+A.shape[2]>=W_-1: A[:,:,-e_:]=A[:,:,-e_-1:-e_]
            if w['Y0']+A.shape[1]>=H_-1: A[:,-e_:]=A[:,-e_-1:-e_]
            if w['Y0']<=1: A[:,:e_]=A[:,e_:e_+1]
            A=A.astype(np.float32)/255; N=len(A); al=A[...,3:]; C=np.stack([tono(a[...,:3]) for a in A]); Q=np.concatenate([C*al,al],-1); h,wd=al.shape[1:3]; gy,gx=np.mgrid[0:h,0:wd].astype(np.float32); R=[]
            for t in range(N): R+=entre(Q[t],Q[(t+1)%N],4,gx,gy)
            h=min(h,H_-w['Y0']); wd=min(wd,W_-w['X0']); R=[q[:h,:wd] for q in R]   # un pixel de mas en el borde dejaba la escena sin movimiento
            s.L[w['i']]=dict(w,Q=[q.astype(np.float16) for q in R],h=h,w=wd)
    def listo(s,i,zi,zc,env):
        g=s.L[i]; y,x=g['Y0'],g['X0']; e=(env[y:y+g['h'],x:x+g['w']]&(zc[y:y+g['h'],x:x+g['w']]<zi-.10)).astype(np.float32); g['v']=(1-cv2.GaussianBlur(e,(0,0),.7))[...,None]
        # lo que queda pegado detrás de una piedra o un muro sale negro (no le llega luz): ahí manda el objeto
        E2=env[y:y+g['h'],x:x+g['w']]&(zc[y:y+g['h'],x:x+g['w']]<zi+.9)
        if E2.sum()>30:
            for n,q in enumerate(g['Q']):
                q=q.astype(np.float32); al=q[...,3]; dk=(E2&(al>.3)&(q[...,:3].max(-1)<.09*al+.004)).astype(np.uint8)
                if dk.sum()<12: continue
                dk=cv2.dilate(dk,np.ones((5,5),np.uint8))&E2.astype(np.uint8); g['Q'][n]=(q*(1-cv2.GaussianBlur(dk.astype(np.float32),(0,0),.8))[...,None]).astype(np.float16)
    def pinta(s,c,i,t):
        g=s.L[i]; Q=g['Q']; T=t*s.paso*len(Q)/192+i*31; j=int(np.floor(T+1e-6)); u=T-j; q=Q[j%len(Q)].astype(np.float32); q=q if u<.01 else q*(1-u)+Q[(j+1)%len(Q)].astype(np.float32)*u; y,x=g['Y0'],g['X0']; S_=slice(y,y+g['h']),slice(x,x+g['w']); a=q[...,3:]*g['v']; c[S_]=c[S_]*(1-a)+q[...,:3]*g['v']; return c
