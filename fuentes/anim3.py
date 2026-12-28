import sys,os,subprocess,json,importlib,zlib
import numpy as np,cv2
from scipy.spatial import cKDTree
from scipy.ndimage import distance_transform_edt as edt
from scipy.signal import resample
import grade
B='/home/claude/b3/'; F=96; FPS=20
PN={0:'body',1:'tunic',2:'aba',3:'veil'}
MC={}
def mov(n):
    if n not in MC:
        f=f'{B}mov/{n}.npz'; MC[n]=suave(dict(np.load(f))) if os.path.exists(f) else None
    return MC[n]
def suave(M):
    for k in list(M):
        if k.endswith('_b'): continue
        D=M[k].astype(np.float32); c=.13 if k in('body','eye_l','eye_r') else .062; L=np.linalg.norm(D,axis=-1,keepdims=True)+1e-6; D*=np.tanh(L/c)*c/L; M[k]=D.astype(np.float16)
    return M
def fill(img,mask):
    i=edt(~mask,return_distances=False,return_indices=True); return img[i[0],i[1]]
def destizna(P,act,S):
    # el fondo sin gente trae manchas negras justo donde la gente tapaba toda la luz; se rellenan con lo de al lado
    if not act.any(): return P
    L=P.max(-1); z=cv2.dilate(act.astype(np.uint8),np.ones((9,9),np.uint8))>0; ref=cv2.blur(L,(61,61)); bad=(z&(L<.28*ref)&(L<.16)).astype(np.uint8); bad=cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); bad=cv2.dilate(bad,np.ones((5,5),np.uint8))
    if bad.sum()<20 or bad.mean()>.12: return P
    Q=cv2.inpaint((np.clip(P,0,1)*255).astype(np.uint8),bad,5,cv2.INPAINT_TELEA).astype(np.float32)/255; w=cv2.GaussianBlur(bad.astype(np.float32),(0,0),1.)[...,None]; return P*(1-w)+Q*w*.93
def nz(shape,s,seed):
    r=np.random.RandomState(seed); a=r.rand(int(shape[0]/s)+3,int(shape[1]/s)+3).astype(np.float32); return cv2.resize(a,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC)
def anima(k,m,tgt=None,out=None,frames=F,amp=1.0,base_fn=None,reps=1,post=None,crf=32):
    d=np.load(f'{B}pas/{k}_{m}.npz'); idx=d['idx']; pos=d['pos'].astype(np.float64); vm=d['vm']; f=float(d['f']); H,W=idx.shape; night=m=='n'
    S=cv2.imread(f'{B}out/{k}_{m}.png').astype(np.float32)/255; g=grade.gam(S,night,tgt); S=grade.tono(S,g); pf=f'{B}pas/{k}_{m}_plato.png'; P=grade.tono(cv2.imread(pf).astype(np.float32)/255,g) if os.path.exists(pf) else S.copy()
    zc=-(pos@vm[2,:3]+vm[2,3]); act=idx>=1000; P=destizna(P,act,S); env=(idx>0)&~act; sky=idx==0; zc[sky]=1e6
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    # base: imagen original lejos de las figuras, fondo limpio debajo
    if act.any(): a=np.clip((edt(~act)-2.0)/3.0,0,1).astype(np.float32)[...,None]; ia_=edt(~act,return_distances=False,return_indices=True); da=zc[ia_[0],ia_[1]]; FR=(env&(zc<da-.06)).astype(np.float32); a=np.maximum(a,cv2.GaussianBlur(FR,(0,0),.5)[...,None]*FR[...,None]); base=S*a+P*(1-a)
    else: base=S
    # ---- entorno
    fx=[];r=zlib.crc32(k.encode())%1000
    def soft(q,s=2.5): return cv2.GaussianBlur(q.astype(np.float32),(0,0),s)
    lv,gr,tl,sl,wa=[(idx==i) for i in range(1,6)]
    wl=soft(lv,3); wg=soft(gr,2.5); wt=soft(tl,4); ws=soft(sl,6); ww=soft(wa&(edt(wa)>2),2) if wa.any() else None
    wo=soft(idx==7,3); kw=2.3 if k=='creacion' else 1.0; to=(idx==6)|(idx==8); wto=np.clip(cv2.GaussianBlur((edt(to)>1).astype(np.float32),(0,0),3)*1.1,0,1)[...,None] if to.any() else None; vto=(34.,-7.) if (idx==6).any() else (0.,15.) if k=='marrojo3' else (3.,-30.); tof=fill(base,to&(edt(to)>2)) if to.any() else None
    ph1=nz((H,W),60,r)*6.28; ph2=nz((H,W),16,r+1)*6.28; ph3=nz((H,W),34,r+2)*6.28
    ske=None
    if not night and sky.mean()>.05:
        ys=np.where(sky.any(0),H-1-np.argmax(sky[::-1],0),0); T=base.copy(); 
        top=fill(base,sky&(edt(sky)>3)); ske=(top,np.clip((edt(sky)-1)/5,0,1).astype(np.float32)[...,None])
    def entorno(t):
        w=2*np.pi*t; dx=wl*(1.5*np.sin(w+ph1)+.9*np.sin(3*w+ph2)+.4*np.sin(5*w+ph2*2))+wg*(1.0*np.sin(w+xx*.012+ph1)+.8*np.sin(2*w+ph2))+wt*(1.3*np.sin(w+ph1+xx*.02))+ws*(1.6*np.sin(w+yy*.02))+wo*(2.1*np.sin(w+ph1*1.6)+.8*np.sin(2*w+ph3)); dy=wo*(1.5*np.sin(w+ph1*1.6+1.2))+wl*(.6*np.sin(2*w+ph2+1))+wg*.3*np.sin(2*w+ph2)+ws*.8*np.sin(w+1)
        if ww is not None: dx=dx+kw*ww*(1.6*np.sin(w*2+yy*.55+ph3)); dy=dy+kw*ww*(.9*np.sin(w*2+xx*.05+yy*.35+ph2))
        b=base
        if ske is not None:
            v=16.; A=cv2.remap(ske[0],(xx-v*t+v/2).astype(np.float32),yy,1,borderMode=cv2.BORDER_REPLICATE); C=cv2.remap(ske[0],(xx-v*(t-1)+v/2-v).astype(np.float32) if False else (xx-v*(t+1)+v/2+v-v*0).astype(np.float32) if False else (xx-v*(t-1)+v/2-0).astype(np.float32),yy,1,borderMode=cv2.BORDER_REPLICATE); q=t; b=base*(1-ske[1])+ske[1]*(A*(1-q)+C*q)
        if wto is not None:
            A=0.;sw=0.
            for h in range(3):
                q=(t*2+h/3)%1.; pz=np.sin(np.pi*q)**2; X=cv2.remap(tof,(xx-vto[0]*(q-.5)+2.5*np.sin(yy*.06+w)).astype(np.float32),(yy-vto[1]*(q-.5)).astype(np.float32),1,borderMode=cv2.BORDER_REFLECT); A=A+X*pz; sw+=pz
            b=b*(1-wto)+wto*(A/sw)
        return cv2.remap(b,(xx-dx).astype(np.float32),(yy-dy).astype(np.float32),1,borderMode=cv2.BORDER_REPLICATE)
    # ---- figuras
    acts=[]
    for i,n in enumerate(d['names']):
        q=(idx>=1000+i*10)&(idx<1010+i*10); M=mov(str(n))
        if q.sum()<40 or M is None: 
            if q.sum()>=40: acts.append((float(np.median(zc[q])),None,q,i))
            continue
        ys,xs=np.nonzero(q); mg=34; y0,y1,x0,x1=max(ys.min()-mg,0),min(ys.max()+mg+1,H),max(xs.min()-mg,0),min(xs.max()+mg+1,W); MW=d['mats'][i]; IM=np.linalg.inv(MW); pt=idx[ys,xs]-1000-i*10; W0=pos[ys,xs]; Lc=W0@IM[:3,:3].T+IM[:3,3]
        KT=next(iter(v.shape[0] for a,v in M.items() if a=='body')); Dp=np.zeros((KT,len(ys),3),np.float32); body=cKDTree(M['body_b'])
        for p in np.unique(pt):
            s=pt==p; nm=PN.get(int(p))
            if nm in M and p!=0: dd,j=cKDTree(M[nm+'_b']).query(Lc[s],k=4); wgt=1/(dd+.004)**2; wgt/=wgt.sum(1,keepdims=True); Dp[:,s]=np.einsum('tnkc,nk->tnc',M[nm][:,j].astype(np.float32),wgt)
            elif p==5: dd,j=body.query(Lc[s]); c=j[dd<=np.quantile(dd,.12)+.004]; Dp[:,s]=M['body'][:,c].astype(np.float32).mean(1)[:,None]
            else: dd,j=body.query(Lc[s],k=3); wgt=1/(dd+.003)**2; wgt/=wgt.sum(1,keepdims=True); Dp[:,s]=np.einsum('tnkc,nk->tnc',M['body'][:,j].astype(np.float32),wgt)
        # solo pelo: rígido con la cabeza
        Dw=Dp@MW[:3,:3].T.astype(np.float32)*amp; RV=vm[:3,:3]; P0=W0@RV.T+vm[:3,3]; Dv=Dw@RV.T.astype(np.float32); Pt=P0[None]+Dv; u=lambda Q:np.stack([f*Q[...,0]/-Q[...,2],-f*Q[...,1]/-Q[...,2]],-1); D2=(u(Pt)-u(P0)[None]).astype(np.float32)
        D2=np.roll(D2,(i*7+r)%KT,0); D2=np.tile(resample(D2,frames//reps,axis=0).astype(np.float32),(reps,1,1))
        qq=q[y0:y1,x0:x1]; zi=float(np.median(zc[q])); front=np.zeros_like(qq); cz=zc[y0:y1,x0:x1]; ia=idx[y0:y1,x0:x1]
        near=edt(~qq); I=edt(~qq,return_distances=False,return_indices=True); zf=cz[I[0],I[1]]
        oc=act[y0:y1,x0:x1]&~qq&(cz<zf-.04)&(near<13); al=(qq|oc); er=cv2.erode(qq.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
        if er.sum()<10: er=qq
        col=S[y0:y1,x0:x1].copy(); C=fill(S[y0:y1,x0:x1],er); col[~qq]=C[~qq]; alp=np.clip(cv2.GaussianBlur(al.astype(np.float32),(0,0),.85)*1.25-.12,0,1)
        blk=(env[y0:y1,x0:x1]&(cz<zf-.06)); blk=1-cv2.GaussianBlur(blk.astype(np.float32),(0,0),.7)
        im=np.full(qq.shape,-1,np.int32); im[qq]=np.arange(len(ys)); im=im[I[0],I[1]]
        fall=np.clip(1-(near-26)/8,0,1).astype(np.float32)
        acts.append((zi,dict(b=(y0,y1,x0,x1),D=D2,im=im,col=col,alp=alp,blk=blk,fall=fall,inn=np.clip((edt(al)-4)/3,0,1).astype(np.float32)),q,i))
    acts.sort(key=lambda a:-a[0]); PS=None; GS=None
    if os.path.exists(f'{B}pas/{k}_{m}_ges3.npz'):
        import gestos3; GS=gestos3.Gestos(k,m,zc,env,act,lambda q:grade.tono(q,g))
        for z_,a_,q_,i_ in acts:
            if i_ in GS.L: GS.listo(i_,z_,zc,env)
    if os.path.exists(f'{B}pas/{k}_{m}_pas.npz'):
        import pasea; PS=pasea.Paseo(k,m,d,zc,act,lambda q:grade.tono(q,g)); nr=int(round(PS.T/4.8)); frames,reps=96*nr,nr; 
        for z_,a_,q_,i_ in acts:
            if a_ is not None: a_['D']=np.tile(a_['D'],(nr,1,1))
    if GS and GS.L:   # el gesto dura 192 cuadros: el video debe contener ciclos completos o salta al volver a empezar
        if frames<192:
            v=-(-192//frames)
            for z_,a_,q_,i_ in acts:
                if a_ is not None: a_['D']=np.tile(a_['D'],(v,1,1))
            frames*=v; reps*=v
        GS.paso=max(1,round(frames/192))*192/frames
    out=out or f'{B}web/img/esc/{k}-{m}.mp4'; pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slower','-tune','animation','-crf',str(crf),'-pix_fmt','yuv420p','-movflags','+faststart','-an',out],stdin=subprocess.PIPE)
    mx=0
    for t in range(frames):
        c=entorno((t*reps/frames)%1.)
        if base_fn: c=base_fn(t,c,g)
        zp=1e9
        for z,a,q,i in acts:
            if PS: c=PS.pinta(c,t/FPS,z,zp); zp=z
            if GS and i in GS.L: c=GS.pinta(c,i,t); continue
            if a is None: qf=cv2.GaussianBlur(q.astype(np.float32),(0,0),.8)[...,None]; c=c*(1-qf)+S*qf; continue
            y0,y1,x0,x1=a['b']; dd=a['D'][t][a['im']]*a['fall'][...,None]; dd=cv2.GaussianBlur(dd,(0,0),1.6); mx=max(mx,abs(dd).max()); h,w=dd.shape[:2]; X,Y=xx[:h,:w],yy[:h,:w]; sx,sy=X.copy(),Y.copy()
            for _ in range(4): e=cv2.remap(dd,sx,sy,1,borderMode=cv2.BORDER_REPLICATE); sx=X-e[...,0]; sy=Y-e[...,1]
            e=cv2.remap(dd,sx,sy,1,borderMode=cv2.BORDER_REPLICATE); rr=np.hypot(sx+e[...,0]-X,sy+e[...,1]-Y); ok=np.clip(2.2-rr,0,1); inn=cv2.remap(a['inn'],sx,sy,1,borderValue=0); ok=np.maximum(ok,inn)
            L=cv2.remap(a['col'],sx,sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); al=cv2.remap(a['alp'],sx,sy,1,borderValue=0)*a['blk']*cv2.GaussianBlur(ok.astype(np.float32),(0,0),.7); al=al[...,None]; c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-al)+L*al
        if PS: c=PS.pinta(c,t/FPS,0,zp)
        if post: c=post(t,c)
        c8=(np.clip(c,0,1)*255+.5).astype(np.uint8); pr.stdin.write(c8.tobytes())
        if (PS or GS) and t==0: cv2.imwrite(f'{B}web/img/esc/{k}-{m}.webp',c8,[cv2.IMWRITE_WEBP_QUALITY,82])
        if t in (0,frames//4,frames//2): cv2.imwrite(f'/tmp/an_{t*4//frames}.png',c8)
    pr.stdin.close(); pr.wait(); return round(float(mx),1),os.path.getsize(out)//1024
if __name__=='__main__':
    import time
    T={}
    for q in ('t18','t20','t21'):
        try: T.update(importlib.import_module(q).TG)
        except Exception as e: print(e)
    for a in sys.argv[1:]:
        k,md=a.split(':')
        for m in md:
            t=time.time()
            try: print('ANIM',k,m,anima(k,m,T.get(k+m)),round(time.time()-t),flush=True)
            except Exception:
                import traceback; traceback.print_exc()
