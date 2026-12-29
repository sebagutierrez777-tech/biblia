# galope14.py m etapa: Éxodo 14:5-9, los carros de Faraón al galope. La cámara corre junto a ellos y el suelo pasa (18 m cada 48 cuadros, vuelta perfecta)
# etapas: prueba <pct> <cuadro> | fondo (todo menos Faraón) | faraon | arma
import sys,os,time; sys.path.insert(0,'/home/claude/b3')
import numpy as np
m=sys.argv[1]; et=sys.argv[2]; k='exodo14v5c'; D=f'/tmp/g14{m}'; os.makedirs(D,exist_ok=True); PER=18.; K=48
CR=[(0,0,1.06),(3.9,2.9,1.),(-2.4,4.2,1.),(7.6,1.2,1.),(1.9,7.2,1.),(6.6,6.4,1.),(11.2,4.6,1.),(-1.8,10.6,1.),(4.4,11.6,1.),(9.6,10.4,1.),(14.5,9.0,1.),(1.6,16.5,1.),(8.0,17.0,1.),(14.0,16.0,1.)]
if et!='arma':
    from guion import *; import guion as G, corcel as Q, bpy, math; from corcel import lineal
    night=m=='n'; t0=time.time(); reset(); s=S(); s.frame_start=0
    (skynight(moon=(24,26),mst=1.1,low='#33456e',high='#060b1f',stars=1.6,cloud=.4) if night else cielo(night,16,-118,.55,5.4,'#e8c898',a=260,scol=(1,.83,.58))); HAZE[0]=HZ(night,'#dcc29a',a=150,s=.75)
    # suelo que se repite cada 18 m: dos ruidos corridos un período y mezclados según x
    def suelo_mat():
        mt,t,n,l=nt('earth'); p=mats_P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; sx=n.new('ShaderNodeSeparateXYZ'); l.new(tc,sx.inputs[0]); w=n.new('ShaderNodeMath'); w.operation='DIVIDE'; w.inputs[1].default_value=PER; w.use_clamp=True; l.new(sx.outputs[0],w.inputs[0]); of=n.new('ShaderNodeVectorMath'); of.operation='SUBTRACT'; l.new(tc,of.inputs[0]); of.inputs[1].default_value=(PER,0,0)
        def N(sc,de,ro):
            a=noise(n,l,sc,de,ro,tc).outputs[0]; b=noise(n,l,sc,de,ro,of.outputs[0]).outputs[0]; x=n.new('ShaderNodeMix'); x.data_type='FLOAT'; l.new(w.outputs[0],x.inputs[0]); l.new(a,x.inputs[2]); l.new(b,x.inputs[3]); return x.outputs[0]
        r=ramp(n,l,N(.5,8,.65),[(.36,'#8a6a4a'),(.64,'#c8a474')]); q=ramp(n,l,N(11,7,.7),[(.32,.55),(.68,1.2)]); f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; l.new(r.outputs[0],f.inputs[6]); l.new(q.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.95; p.inputs['Specular IOR Level'].default_value=.15
        b1=bump(n,l,N(3,9,.65),.7,.12); b2=bump(n,l,N(34,5,.7),.6,.02,b1); l.new(b2.outputs[0],p.inputs['Normal']); return haze(mt)
    from mats import P as mats_P
    def per(F):   # vuelve periódica en x una función de altura
        return lambda X,Y:(lambda w:F(X,Y)*(1-w)+F(X-PER,Y)*w)(np.clip(X/PER,0,1))
    h=per(lambda X,Y:(fbm(X*.25+2,Y*.25,14,6)-.5)*(.05+.9*np.clip((Y-20)/20,0,1))+(fbm(X*1.5,Y*1.5,7,5)-.5)*.045)
    def rod(X,Y):
        d=np.zeros_like(X)
        for x,y,sc in CR[:6]:
            for w_ in(-.74,.74): e=np.abs(Y-(y+w_*sc)-.05*np.sin(X*2*np.pi/PER*2+y)); d+=-.045*np.exp(-(e/.055)**2)+.026*np.exp(-((e-.12)/.055)**2)
            for w_,ph in((-.52,0),(-.28,.5),(.28,.25),(.52,.75)): c=((X/.60+ph)%1-.5)*.60; e=np.hypot(c,Y-(y+w_*sc)); d+=-.045*np.exp(-(e/.075)**2)+.02*np.exp(-((e-.13)/.045)**2)
        return d
    E0=bpy.data.objects.new('suelo',None); link(E0); mt=suelo_mat(); T_=[]
    a=grid(0,PER,-7,16,900,900,lambda X,Y:h(X,Y)+rod(X,Y),mt); b=grid(0,PER,16,110,120,300,h,mt); T_=[a,b]; antes=set(bpy.context.scene.objects); rocks(60,(0,PER,-6,-2.2),h,rock('#7a5a44','#a8825f',1.1,.2),(.02,.07),6); rocks(30,(0,PER,24,80),h,rock('#7a5a44','#a8825f',1.1,.2),(.15,.55),8); rocks(500,(0,PER,-4.5,14),h,rock('#8a6a4e','#b8946c',2.0,.1),(.008,.03),7)
    P_=[o for o in bpy.context.scene.objects if o not in antes and o.type=='MESH']; bpy.context.view_layer.update(); mts={}
    for o in P_: mts.setdefault(o.data.materials[0].name if o.data.materials else '',[]).append(o)
    for nm,os_ in mts.items():   # todas las piedras de un material en una sola malla
        V=[];F=[];n_=0
        for o in os_:
            v=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); M_=np.array(o.matrix_world); V.append(v.reshape(-1,3)@M_[:3,:3].T+M_[:3,3]); F+=[tuple(i+n_ for i in p.vertices) for p in o.data.polygons]; n_+=len(o.data.vertices)
        q=mesh('piedras',np.concatenate(V),F,os_[0].data.materials[0]); T_.append(q)
    for o in P_: bpy.data.objects.remove(o)
    for i in range(-6,8):
        for o in T_:
            if o.name.startswith(('b','rock')) and False: pass
            q=o if i==0 else bpy.data.objects.new(o.name,o.data)
            if i: link(q); q.rotation_euler=o.rotation_euler; q.scale=o.scale; q.location=o.location
            q.parent=E0; q.location.x=o.location.x*0+i*PER if o.location.x==0 or i==0 else o.location.x+i*PER
    # el objeto original (i=0) también cuelga del suelo
    for t_,x_ in((-1,-PER/K),(K+1,PER*(1+1/K))): E0.location=(x_,0,0); E0.keyframe_insert('location',frame=t_)
    lineal(E0); montes(('#8a6a4a','#bc9468','#7a5f44'),.05,34,y0=112,z0=-3)
    llave((-3.2,-4.2,4.4),(0,0,1.3),260); light('AREA',(-6,-5,5),(1,0,1.1),700 if not night else 520,(1,.87,.62) if not night else (.72,.84,1),3)
    if night: light('AREA',(2,8,9),(4,10,1),1800,(.6,.75,1),7)
    frente(night,240,150); camara(-.45,9.6,1.12,-4.4,1.75)
    Q.nuevo(); Q.MODO[0]='galope'; W=[]
    for i,(x,y,sc) in enumerate(CR):
        a=set(bpy.context.scene.objects)
        if (et=='faraon' and i) or (et=='fondo' and i==0 and False): W.append([]); continue
        z_=.0; Q.carro_real(Matrix.Translation((x,y,z_))@Matrix.Rotation(math.radians(-90),4,'Z')@Matrix.Scale(sc,4),(0,1,2,3)[i%4],(i*5)%12,i<3,True,i,i==0,'oro',None,True)
        if i==0: crown([q for n_,q in INST if n_=='guerrero'][-1],'#f0b93a')
        W.append([o for o in bpy.context.scene.objects if o not in a])
    print('arma',round(time.time()-t0),len(s.objects),flush=True); r=s.render; r.use_motion_blur=True; r.motion_blur_shutter=.55; s.cycles.use_denoising=True; im=r.image_settings; im.file_format='PNG'
    def cuadro(t):
        s.frame_set(t)
        for c in Q.CORCELES: Q.pose(c,t)
    mueven={o for o in s.objects if o.parent is not None}
    for o in s.objects:
        if o not in mueven:
            try: o.cycles.use_motion_blur=False
            except Exception: pass
    if et=='mide':
        s.cycles.samples=18
        for pd,mb in((False,True),(True,True),(True,True),(True,True)):
            r.use_persistent_data=pd; r.use_motion_blur=mb; t1=time.time(); cuadro(3+int(t1)%7); t2=time.time(); render('/tmp/mide.png'); print('MIDE',pd,mb,round(t2-t1,1),round(time.time()-t2,1),flush=True)
        r.resolution_percentage=10; s.cycles.samples=1; t2=time.time(); cuadro(9); render('/tmp/mide.png'); print('solo armar',round(time.time()-t2,1)); sys.exit()
    if et=='prueba': r.resolution_percentage=int(sys.argv[3]); s.cycles.samples=12; cuadro(int(sys.argv[4])); render(f'/tmp/g14_{m}.png'); print('prueba',round(time.time()-t0)); sys.exit()
    s.cycles.samples=11 if et=='fondo' else 3; s.cycles.use_denoising=et=='fondo'; r.use_persistent_data=True
    if et=='faraon':
        from bpy_extras.object_utils import world_to_camera_view as wc
        car=set(W[0]); [setattr(o,'visible_camera',o in car) for o in s.objects]; r.film_transparent=True; im.color_mode='RGBA'
        P=[]
        for i,(x,y,sc) in enumerate(CR):
            for a_,b_ in((-.74,.95),(.74,.95),(-.4,-1.1),(.4,-1.1),(-.4,-2.0),(.4,-2.0)): # local -> mundo con giro de -90
                X_,Y_=x+b_*sc,y-a_*sc; q=wc(s,s.camera,Vector((X_,Y_,.06))); u=wc(s,s.camera,Vector((X_,Y_,1.06))); v=wc(s,s.camera,Vector((X_+1,Y_,.06))); P.append((i,q.x*1200,(1-q.y)*480,(u.y-q.y)*480,(v.x-q.x)*1200,(q.y-v.y)*480,*[f_ for f_ in((lambda w:(w.x*1200,(1-w.y)*480))(wc(s,s.camera,Vector((X_+7,Y_,.06)))))]))
        np.save(f'/home/claude/b3/pas/{k}_{m}_polvo.npy',np.array(P))
    if et=='faraon': s.cycles.max_bounces=0
    for t in range(K):
        f=f'{D}/{et}{t:02d}.png'
        if os.path.exists(f): continue
        cuadro(t); render(f)
    print('LISTO',et,round(time.time()-t0),flush=True)
if et=='arma':
    import cv2,grade,subprocess,json; from an14 import BO,bola; from anim3 import nz
    W,H=1200,480; night=m=='n'; P=np.load(f'/home/claude/b3/pas/{k}_{m}_polvo.npy'); C=np.float32((.60,.76,.90) if not night else (.33,.45,.55)); r=np.random.RandomState(8); L=[]; GR=[]
    for kk,(i,x,y,h,vx,vy,x7,y7) in enumerate(P):
        if h<8: continue
        rue=kk%6<2; n=(16 if rue else 7) if i==0 else (11 if rue else 4) if i<6 else 5
        if i>=6 and not rue: continue
        for j in range(n): L.append(dict(i=int(i),x=x+r.normal(0,.12)*h,y=y+r.normal(0,.04)*h,h=h,dx=(x7-x)/7,dy=(y7-y)/7,f=(j+r.rand())/n,v=int(r.choice((1,2,2))),b=int(r.randint(10)),up=r.uniform(.10,.75) if rue else r.uniform(.05,.35),r0=r.uniform(.10,.20),r1=r.uniform(.75,1.45) if rue else r.uniform(.4,.8),a=r.uniform(.40,.72) if rue else r.uniform(.35,.6),g=r.uniform(-60,60),q=r.uniform(.72,.92)))
        if i<4:
            for j in range(12 if i==0 else 5): GR.append(dict(i=int(i),x=x,y=y,h=h,dx=(x7-x)/7,dy=(y7-y)/7,f=r.rand(),up=r.uniform(.25,.95),q=r.uniform(.35,.8),r=r.uniform(.005,.013)*h))
    def polvo(c,t,ids):
        for p in L:
            if p['i'] not in ids: continue
            u=(t/K*p['v']+p['f'])%1.; d=u*(PER/p['v'])*p['q']; e=min(1.,.045*d); X=p['x']+p['dx']*d; Y=p['y']+p['dy']*d-p['up']*p['h']*u**.7; R=p['h']*(1-e*.35)*(p['r0']+(p['r1']-p['r0'])*u**.6); al=min(.93,p['a']*1.4)*min(1,u/.06)*(1-u)**1.3; Y-=R*.25
            if al<.012 or X-R>W or X+R<0: continue
            dd=int(2*R)+2; x0,y0=int(X-R),int(Y-R*.8); a,l=BO[p['b']]; a=cv2.warpAffine(a,cv2.getRotationMatrix2D((64,64),p['g']*u,1),(128,128)); a=cv2.resize(a,(dd,max(2,int(dd*.8))),interpolation=cv2.INTER_AREA)*al; l=cv2.resize(l,(a.shape[1],a.shape[0])); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+a.shape[1]),min(H,y0+a.shape[0])
            if X1<=X0 or Y1<=Y0: continue
            A=a[Y0-y0:Y1-y0,X0-x0:X1-x0,None]; c[Y0:Y1,X0:X1]=c[Y0:Y1,X0:X1]*(1-A)+C*l[Y0-y0:Y1-y0,X0-x0:X1-x0,None]*A
        for p in GR:
            if p['i'] not in ids: continue
            u=((t/K*4+p['f'])%1.); X=p['x']+p['dx']*4.5*p['q']*u; Y=p['y']+p['dy']*4.5*p['q']*u-p['h']*p['up']*(u-u*u)*2.2; cv2.circle(c,(int(X*8),int(Y*8)),int(max(.55,p['r']*.8)*8),tuple(float(v)*.80 for v in C),-1,cv2.LINE_AA,3)
        return c
    pr=len(sys.argv)>3; ts=[int(q) for q in sys.argv[3:]] or range(K); g=None; FR=[]
    for t in ts:
        S_=cv2.imread(f'{D}/fondo{t:02d}.png').astype(np.float32)/255; ma=cv2.imread(f'{D}/faraon{t:02d}.png',cv2.IMREAD_UNCHANGED)[...,3:].astype(np.float32)/255
        if g is None: g=grade.gam(S_,night,None)
        S_=np.ascontiguousarray(grade.tono(S_,g).astype(np.float32)); c=polvo(S_.copy(),t,range(6,14)); c=polvo(c,t,range(1,6)); c=c*(1-ma)+S_*ma; c=polvo(np.ascontiguousarray(c),t,(0,)); FR.append((np.clip(c,0,1)*255+.5).astype(np.uint8))
        if pr: cv2.imwrite(f'/tmp/ga_{m}{t}.png',FR[-1])
    if pr: sys.exit()
    o=f'web/img/esc/{k}-{m}'; p_=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1200x480','-r','20','-i','-','-c:v','libx264','-preset','slower','-tune','animation','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart','-an',o+'.mp4'],stdin=subprocess.PIPE)
    for t in range(192): p_.stdin.write(FR[t%K].tobytes())
    p_.stdin.close(); p_.wait(); cv2.imwrite(o+'.webp',FR[0],[cv2.IMWRITE_WEBP_QUALITY,82]); print('ARMADO',m,os.path.getsize(o+'.mp4')//1024)
