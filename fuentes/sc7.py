from bes import *
def debora3(night=False):
    reset(); HAZE[0]=('#97a4b0' if not night else '#1a2a4a',430,.75,.6 if not night else .5)
    if night: skynight(moon=(34,-122),mst=1.2,low='#2b4675',high='#070d20',stars=.8)
    else: w,*_=skyday(elev=24,rot=-118,st=.12,cloud=.98,sun=5.2,scol=(1,.82,.56),seed=6.2,ccol='#8d95a0',cdark='#2c333e',cs=.7,cloudst=.8)
    h0=ladera(.6,3,5,4.5); h=h0; z=seat(h)
    hv=lambda X,Y:-5.2+fbm(X*.02,Y*.02,3,6)*3.0+47*np.exp(-((np.abs(X-44)/66)**2.3+((Y-290)/70)**2))*(.9+.2*fbm(X*.03,Y*.03,8,6))+26*np.exp(-(((X+150)/90)**2+((Y-330)/80)**2)); grid(-120,120,13,60,240,60,lambda X,Y:hv(X,Y)-.05,earth('#7f7448','#a3965f','#5f7038',.55,.10)); grid(-380,380,40,560,520,400,hv,earth('#7f7448','#a3965f','#5f7038',.55,.10))
    # arroyo de Cisón
    wt=water('#3c5a63' if not night else '#12283a',.08,1.2,.4,.1); V=[];F=[]
    for i in range(80): t=i/79; x=-60+150*t; y=70+5*math.sin(t*7)+t*10; zz=float(hv(np.array(x),np.array(y)))+.25; V+=[(x,y-2.6,zz),(x,y+2.6,zz)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(79)]; mesh('rio',V,F,wt)
    for i in range(46): r=np.random.RandomState(i+50); x,y=r.uniform(-120,140),r.uniform(110,240); boulder((x,y,float(hv(np.array(x),np.array(y)))+1.2),(2.4,2.4,2.0),plaster('#4f5c2f') if i==0 else bpy.data.materials['pl'],i%6,0,3)
    z2=lambda x,y:float(hv(np.array(float(x)),np.array(float(y))))
    for i,(x,y,rz,s) in enumerate([(1.5,44,-62,1.7),(8.2,50,-70,1.7),(5.2,37,-66,1.7),(14.5,46,-72,1.7),(-4.5,55,-66,1.7),(20,56,-70,1.7)]): carro(x,y,z2(x,y)-.05,rz,s,(('#4a2f20','#6b4630'),('#2f2420','#5a3a26'),('#7a6a58','#4a3426'))[i%3],.8 if i%2 else -.7,k=i)
    palm3(-3.75,1.75,3.15,z(-3.75,1.75)-.1); palm3(-6.0,4.6,4.0,z(-6.0,4.6)-.1)
    db=who('debora',-2.45,-.45,14,z(-2.45,-.45),0,tunic='#e4d3ac',veil='#8a2f3a',belt='#c9962e',haircol='#1d120a',tone='#a8754f',hd=.9); db.scale=(-1,1,1); bpy.context.view_layer.update()
    guerrero(-.95,-.05,z(-.95,-.05),-34,1.02,3,'#9aa0a8',tun='#3f5a7a',cresta='#a02c28')
    for x,y,rz,k in [(2.75,-.65,28,1),(3.65,.15,22,4),(4.45,-.65,30,0),(5.4,.75,24,2),(4.7,1.5,24,3)]: guerrero(x,y,z(x,y),rz-60 if k%2 else rz-52,.99,k,'#8d9096' if k%2 else '#a07a44',escudo=(k%2==0))
    for n,x,y,r,k in [('womA',-4.1,.4,34,3),('manC',-3.6,1.5,20,7),('manB',-5.2,-.3,48,2)]: who(n,x,y,r,z(x,y),k)
    if night: torchpole(-1.75,.95,z(-1.75,.95),1.9,120); torchpole(3.9,.95,z(3.9,.95),2.0,110); light('AREA',(26,40,14),(24,56,-11),9000,(.7,.82,1),14); light('AREA',(-2,-7,4),(-1,0,1),75,(1,.76,.5),3)
    else: light('AREA',(-3.5,-7.5,3.2),(-1,0,1.4),330,(1,.90,.76),4)
    mark('nube',(30,200,60)); cam((-.05,-9.6,2.35),(.15,0,1.62),40,9.6,6.3)
def goliat3(night=False):
    reset(); HAZE[0]=('#b3bfcb' if not night else '#1b2b4e',420,.65,.72 if not night else .5)
    if night: skynight(moon=(36,-126),mst=1.35,low='#2c4a7a',high='#070e22',stars=1.2)
    else: skyday(elev=33,rot=-126,st=.12,cloud=.5,sun=5.2,scol=(1,.86,.62),seed=2.8)
    e=earth('#8a7146','#b3965f','#6f7638',.32,.7); h=lambda X,Y:(fbm(X*.18+5,Y*.18,3,6)-.5)*.7+(fbm(X*1.5,Y*1.5,7,4)-.5)*.10+np.clip((Y-9)/40,0,1)**1.4*13*(np.clip(np.abs(X-1)/16,0,1))*(.62+.8*fbm(X*.07+3,Y*.07,14,6))-.42*np.exp(-((Y-(3.0+.55*np.sin(X*.55)))/.62)**4); grid(-60,60,-9,80,480,440,h,e); rk=rock('#84786a','#b5a48c',1.1,.15); rocks(150,(-9,9,-5,9),h,rk,(.03,.24),5); grass(2300,(-11,11,-6,14),h,'#7d7f42',.14,6,col2='#c0a964')
    hm=lambda X,Y:-6+fbm(X*.012+2,Y*.012,5,8)**1.4*62*np.clip((Y-80)/110,0,1)*(.35+.65*np.clip(np.abs(X)/70,0,1)); grid(-320,320,76,480,420,280,hm,earth('#8d7d52','#b0a070','#5f7038',.5,.08))
    z=seat(h); mesh('rio',[(-14,1.4,-.22),(14,1.4,-.22),(14,4.6,-.22),(-14,4.6,-.22)],[(0,1,2,3)],water('#4a6f78' if not night else '#152c40',.07,3,.35,.03)); rocks(110,(-10,10,2.0,4.1),h,rk,(.06,.22),12)
    e=who('david',-2.55,.45,64,z(-2.55,.45),0,tunic='#c9b083',belt='#5a3a24',haircol='#4a2614',tone='#b8835c',hd=1); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; wr=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.02,.10))); mark('honda',tuple(wr))
    ATT[0]=e['ii']; bg=boulder((0,0,0),(.12,.07,.13),simple('#7a5230',.8),3,0,4,.4); bg.data.transform(e.matrix_world@Matrix.Translation((-.21,-.02,.86))); ATT[0]=None
    gg=guerrero(2.35,.15,z(2.35,.15),-62,1.66,0,'#b98237',tun='#5a2a2a',lanza=False,haircol='#15100c',tone='#a06c48'); w=gg.matrix_world@(Vector(bpy.data.collections[gg['c']]['wrist.R'])+Vector((.0,-.05,-.09))); z0=z(w.x,w.y); lathe([(.034,0),(.034,3.35)],(w.x,w.y,z0),rock('#5a3d26','#7a5a3a',6,.2),14); lathe([(.034,3.30),(.082,3.44),(.05,3.62),(.001,3.95)],(w.x,w.y,z0),simple('#8f959c',.28,.95),14)
    ec=guerrero(.95,.75,z(.95,.75),-60,.98,1,'#9a7038',tun='#8a6a42',lanza=False,escudo=False); ATT[0]=ec['ii']; o=lathe([(.001,.10),(.10,.09),(.14,.05),(.56,.01),(.60,-.02),(.56,-.04),(.001,.02)],(0,0,0),simple('#a8752f',.36,.9),48); o.data.transform(ec.matrix_world@Matrix.Translation((.06,-.52,.86))@Matrix.Rotation(1.52,4,'X')); ATT[0]=None
    r=np.random.RandomState(6)
    for i in range(9): x,y=-5.6-i*1.05+r.uniform(-.3,.3),7.6+(i%3)*1.7; guerrero(x+1.6,y,z(x+1.6,y),58+r.uniform(-12,12),1,i,'#8d9096',lo=True,lanza=i%2==0,escudo=i%3==0,grebas=False)
    for i in range(11): x,y=4.6+i*.95+r.uniform(-.3,.3),7.2+(i%3)*1.8; guerrero(x,y,z(x,y),-58+r.uniform(-12,12),1,(i*2+1),'#a07a44',tun=('#6a2f28','#5a3a2a')[i%2],lo=True,lanza=i%2==0,escudo=i%3==1,grebas=False)
    if night: torchpole(-4.3,1.4,z(-4.3,1.4),1.9,120); torchpole(4.7,1.5,z(4.7,1.5),2.0,130); light('AREA',(-1,-7,4.4),(0,0,1.3),210,(1,.78,.52),3)
    light('AREA',(-4,-7.5,3.6),(1,0,1.6),0 if night else 260,(1,.92,.8),4); cam((-.1,-10.2,1.55),(.05,0,1.66),43,10,6.3)
def marrojo3(night=False):
    reset(); HAZE[0]=('#9fc0cc' if not night else '#1c3558',110,.75,.78 if not night else .55)
    if night: w=skynight(moon=(32,-150),mst=.7,low='#2a4a78',high='#070e22',stars=1); glow(w,(0,1,.06),'#7f9ad0',30,.10)
    else: w,*_=skyday(elev=30,rot=-150,st=.11,cloud=.82,sun=4.2,scol=(1,.88,.68),seed=3.9,cdark='#6a7480'); glow(w,(.02,1,.10),'#ffe6b0',18,.6)
    e=earth('#8f7a56','#bda579','#6a7a5a',.12,.9,.6); h=lambda X,Y:(fbm(X*.35+5,Y*.35,3,6)-.5)*.34+(fbm(X*2,Y*2,7,4)-.5)*.07+np.clip((np.abs(X)-3.9)/2,0,1)*.4; grid(-9,9,-9,120,200,900,h,e); rk=rock('#5f6a62','#9aa392',1.3,.15); rocks(260,(-4.4,4.4,-5,40),h,rk,(.03,.20),5)
    r=np.random.RandomState(5); co=[simple(c,.6) for c in ('#b8604a','#c99a5a','#6a8a6a','#8a5a78')]
    for i in range(60):
        s=r.choice([-1,1]); x,y=s*r.uniform(3.2,4.5),r.uniform(-4,30); zz=float(h(np.array(x),np.array(y)))
        for q in range(5): o=lathe([(.03,0),(.022,.16),(.03,.26),(.001,.29)],(0,0,0),co[i%4],8); o.data.transform(Matrix.Translation((x,y,zz))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.uniform(.1,.8),4,'X')@Matrix.Scale(r.uniform(.5,1.2),4))
    # paredes de agua
    m,t,n,l=nt('water'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); l.new(g,sp.inputs[0]); dv=n.new('ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=9.5; l.new(sp.outputs[2],dv.inputs[0]); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,.55,.10); l.new(g,mp.inputs[0]); n1=noise(n,l,2.2,10,.66,mp.outputs[0],.7); ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.42; l.new(n1.outputs[0],ad.inputs[0]); l.new(dv.outputs[0],ad.inputs[2])
    rr=ramp(n,l,ad.outputs[0],[(.16,'#0c3a48' if not night else '#081f33'),(.50,'#1d6f80' if not night else '#103a55'),(.86,'#4fb0b4' if not night else '#235f7c'),(1.12 if False else .99,'#c9ecec' if not night else '#7fa6c0')]); mp2=n.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1,1.6,.16); l.new(g,mp2.inputs[0]); fo=ramp(n,l,noise(n,l,3.4,12,.72,mp2.outputs[0],.5).outputs[0],[(.56,0.),(.74,1.)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; ml=n.new('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.62; l.new(fo.outputs[0],ml.inputs[0]); l.new(ml.outputs[0],mx.inputs[0]); l.new(rr.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('#eef8f8' if not night else '#9fbccf'); l.new(mx.outputs[2],p.inputs['Base Color']); l.new(mx.outputs[2],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.16 if not night else .10; p.inputs['Roughness'].default_value=.12; p.inputs['Specular IOR Level'].default_value=.6; b=bump(n,l,n1.outputs[0],.9,.35); b=bump(n,l,noise(n,l,9,8,.65,mp2.outputs[0]).outputs[0],.6,.06,b); l.new(b.outputs[0],p.inputs['Normal']); haze(m)
    ny,nz=520,120; Y,T=np.meshgrid(np.linspace(-9,118,ny),np.linspace(0,1,nz)); fm=simple('#f2f8f8' if not night else '#a9c2d4',.7); haze(fm)
    for s in (-1,1):
        H=9.2+(fbm(Y*.16+3*s,Y*0+s,9,5)-.5)*3.2; Z=T*H-.2; d=(fbm(Y*.30,T*1.6+s*4,21,6)-.5)*1.5+(fbm(Y*1.6,T*2.2+s,31,5)-.5)*.40; cur=2.3*np.clip((T-.72)/.28,0,1)**2.2; X=s*(4.75+1.1*T**.8+d-cur); V=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(ny*nz).reshape(nz,ny); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); 
        if s>0: F=F[:,::-1]
        o=mesh('pared',V,F,m)
        # cresta de espuma y rocío
        q=np.random.RandomState(8+s); K=2600; j=q.randint(0,ny,K); tp=V.reshape(nz,ny,3)[-1][j]; C=tp+np.stack([-s*np.abs(q.normal(0,.35,K)),q.normal(0,.3,K),q.normal(-.02,.24,K)],1); R=q.uniform(.015,.065,K); vv=[];ff=[]; ic=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float); fc=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
        for c_,r_ in zip(C,R): b0=len(vv); vv+=list(c_+ic*r_); ff+=[tuple(b0+a for a in f_) for f_ in fc]
        mesh('esp',vv,ff,fm)
        # base espumosa
        C=np.stack([s*(4.95-np.abs(q.normal(0,.42,1500))),q.uniform(-8,60,1500),q.uniform(.12,.34,1500)],1); vv=[];ff=[]
        for c_,r_ in zip(C,q.uniform(.015,.055,1500)): b0=len(vv); vv+=list(c_+ic*r_); ff+=[tuple(b0+a for a in f_) for f_ in fc]
        mesh('esp',vv,ff,fm)
    z=seat(h); boulder((-1.95,.15,z(-1.95,.15)+.18),(.75,.55,.42),rk,3,20,5,.5)
    e_=who('raise',-1.95,.05,34,z(-1.95,.1)+.50,0,tunic='#d8cbae',aba='#6d3a2a',haircol='#b5aea3',belt='#6d3a2a',tone='#9a6846',hd=.9); bpy.context.view_layer.update(); c=bpy.data.collections[e_['c']]; w=e_.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.05,.09))); ATT[0]=e_['ii']; o=lathe([(.016,-1.0),(.018,.3),(.024,.72),(.03,.78),(.012,.82)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),12); o.data.transform(Matrix.Translation(w)@Matrix.Rotation(.35,4,'Y')); ATT[0]=None
    L=[('walk',.35,-.35,172),('womA',1.15,.35,178),('walk',2.05,-.25,186),('childA',.75,.05,176),('manB',-.45,1.4,170),('walk',1.65,1.7,182),('womA',2.75,1.0,188),('childB',2.4,.35,184),('walk',-1.1,2.9,172),('manA',.5,3.2,180),('womA',1.7,3.9,184),('walk',-.4,5.0,176),('publican',2.4,5.4,186),('walk',.8,6.6,180),('womA',-1.3,7.0,174),('walk',1.6,8.4,182),('manB',-.2,9.2,178),('walk',.9,11.2,180),('womA',-1.0,12.4,176),('walk',2.0,13.2,184),('walk',.1,15.6,180),('womA',1.2,17.8,182)]
    for i,(n_,x,y,rz) in enumerate(L): who(n_,x,y,rz,z(x,y),i,lo=i>9,hd=.45 if i<9 else .1)
    animal('asno',-2.9,2.6,z(-2.9,2.6),172,.78,'#8a8078',.5,'#2a2420'); animal('buey',3.0,3.2,z(3.0,3.2),186,.88,'#7a4a2e',.45); rebano([(-2.6,-.9,165,1,0),(-3.1,-.1,175,1,0),(3.2,-.75,190,1,0),(-2.3,4.6,175,1,0),(-2.8,5.6,170,1,0)],h)
    light('AREA',(0,60,13),(0,4,1),26000 if not night else 8500,(1,.90,.68) if not night else (.62,.78,1),9); mark('luz',(0,90,9)); 
    if night: light('AREA',(1.5,-8.5,5.2),(0,2,1.4),720,(1,.62,.28),3.2); light('AREA',(0,14,12),(0,6,2),1500,(.6,.8,1),7)
    else: light('AREA',(0,-8,5),(0,1,1.5),260,(1,.95,.86),5)
    cam((0,-9.6,2.0),(0,2,2.75),33,11,8)
def paja(c,s,n=900,seed=1,col=('#c9a252','#e0c47a')):
    r=np.random.RandomState(seed); V=[];F=[]
    for _ in range(n):
        p=np.array(c)+r.normal(0,.42,3)*np.array(s); d=r.normal(0,1,3)*[1,1,.28]; d/=np.linalg.norm(d); L=r.uniform(.05,.14); u=np.cross(d,[0,0,1.]); u=u/(np.linalg.norm(u)+1e-6)*.0045; i=len(V); V+=[p-d*L-u,p-d*L+u,p+d*L+u,p+d*L-u]; F.append((i,i+1,i+2,i+3))
    m,t,nn,l=nt('paja'); P_=P(nn); g=nn.new('ShaderNodeNewGeometry'); q=ramp(nn,l,g.outputs['Random Per Island'],[(0,col[0]),(1,col[1])]); l.new(q.outputs[0],P_.inputs['Base Color']); P_.inputs['Roughness'].default_value=.6; mesh('pj',V,F,m,False)
def pesebre3(night=False):
    reset(); HAZE[0]=('#22355c' if night else '#8a6a7a',260,.6,.5 if night else .55)
    if night: w=skynight(moon=(30,-30),mst=.45,low='#294877',high='#070e22',stars=1.4,amb=1.1)
    else: w=dusk(-24)
    sd=(.205,1,.125); glow(w,sd,'#bcd2ff',900,.55); mark('estrella',(205,1000,125))
    fl=earth('#7a6040','#a3845a','#6a6038',.05,1.6); h=lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.12; grid(-9,9,-9,7,360,300,h,fl); z=seat(h)
    st=ashlar('#8f7a5c',.62,.30,.035,.38,var=.2); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16); bk=rock('#4a3220','#6d4c30',5,.15)
    # establo: muro bajo, postes, vigas y techo de ramas, abierto al fondo
    box((-5.2,4.2,1.5),(4.6,.6,3.0),st,.05); box((-7.2,0,1.5),(.6,9,3.0),st,.05); box((5.9,4.2,1.1),(3.4,.6,2.2),st,.05); box((.9,4.2,.42),(6.8,.5,.84),st,.05)
    def palo(a,b,r=.09): a,b=Vector(a),Vector(b); d=b-a; o=lathe([(r*1.05,0),(r*.92,d.length*.5),(r,d.length)],(0,0,0),bk,14); o.data.transform(Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    for x in (-2.75,4.2): palo((x,3.9,0),(x,3.9,3.35),.12); palo((x,1.0,0) if x>0 else (x-.0,3.6,0),(x,1.0,3.5) if x>0 else (x,3.6,3.35),.12)
    palo((-7.2,3.9,3.3),(7.2,3.9,3.3),.13); palo((-7.2,.2,3.72),(7.2,.2,3.72),.13); [palo((x,4.6,3.38),(x+.1,-2.2,4.0),.07) for x in np.arange(-6.6,7,.95)]; o=box((0,1.2,3.95),(14.6,7.4,.10),ashlar('#6a5232',.10,9,.02,.4,axis='xy',var=.25),0); o.data.transform(Matrix.Translation((0,1.2,3.92))@Matrix.Rotation(-.095,4,'X')@Matrix.Translation((0,-1.2,-3.92)))
    # colinas de Belén
    hm=lambda X,Y:-7+fbm(X*.02+2,Y*.02,5,7)*20*np.clip((Y-20)/60,0,1); grid(-170,170,8,260,300,220,hm,earth('#7d6b48','#a08c60','#5a6438',.35,.08)); cs=[plaster('#c9b08a'),plaster('#b59a70')]; r=np.random.RandomState(5)
    for i in range(46): x,y=r.uniform(-32,46),r.uniform(74,118); s=r.uniform(4,7); zz=float(hm(np.array(x),np.array(y))); box((x,y,zz+s*.35),(s,s,s*.9),cs[i%2],0,r.uniform(-12,12)); box((x+r.uniform(-1,1),y-s*.52,zz+s*.35),(.7,.1,.9),simple('#000000',1,0,'#ffb45a',7),0) if i%2 else None
    HAZE[0]=None
    # pesebre
    cx,cy=.35,.15
    for s in (-1,1): o=box((0,0,0),(1.15,.045,.42),wd,.012); o.data.transform(Matrix.Translation((cx,cy+s*.24,.62))@Matrix.Rotation(-s*.42,4,'X')); 
    for sx in (-1,1):
        o=box((cx+sx*.55,cy,.60),(.05,.50,.36),wd,.012)
        for s in (-1,1): palo((cx+sx*.52,cy-s*.30,z(cx,cy)),(cx+sx*.52,cy+s*.30,.86),.032)
    paja((cx,cy,.72),(1.05,.52,.16),2600,3); paja((cx,cy,.12),(3.2,1.7,.08),3200,4); paja((-3.6,2.6,.35),(2.0,1.2,.6),3600,5); paja((4.6,2.2,.12),(2.6,1.6,.10),2600,6)
    sw=fabric('#f2ead6',weave=.8); sk=skin('#c4926c'); o=boulder((0,0,0),(.115,.27,.095),sw,4,0,5,.18); o.data.transform(Matrix.Translation((cx+.03,cy,.835))@Matrix.Rotation(1.5708,4,'Z')@Matrix.Rotation(.10,4,'X'))
    for i in range(7): o=lathe([(.100-.004*abs(i-3),-.012),(.108-.004*abs(i-3),0),(.100-.004*abs(i-3),.012)],(0,0,0),sw,26); o.data.transform(Matrix.Translation((cx-.13+.05*i,cy,.838))@Matrix.Rotation(.25*(-1)**i,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    o=boulder((0,0,0),(.066,.072,.078),sk,1,0,5,.05); o.data.transform(Matrix.Translation((cx-.285,cy-.01,.885))); o=boulder((0,0,0),(.082,.088,.070),sw,2,0,5,.05); o.data.transform(Matrix.Translation((cx-.315,cy+.012,.893)))
    light('POINT',(cx-.1,cy-.30,1.28),e=34,col=(1,.80,.50),size=.16); light('POINT',(cx,cy+.1,1.65),e=40,col=(1,.78,.46),size=.25); mark('nino',(cx-.15,cy,.9))
    who('womkneel',-.62,.05,64,z(-.62,.05),0,tunic='#c9a7a0',veil='#3f5f94',belt='#e2d3b0',haircol='#241409',tone='#b98660',hd=.9)
    e=who('manC',1.30,.75,-48,z(1.3,.75),0,tunic='#b39a6e',aba='#5f4a36',belt='#3f2c1c',haircol='#2a1a10',tone='#a06f4a',hd=.9)
    for n,x,y,r_,k in [('kneelpray',2.15,-.35,-72,8),('bowup',2.95,.45,-66,2),('walk',3.55,.75,-70,3),('kneelpray',-2.35,-.35,74,4),('childA',-1.75,.95,58,2)]:
        q=who(n,x,y,r_,z(x,y),k); staff(q,'R',1.75) if n=='walk' else None
    animal('buey',-3.75,1.7,z(-3.7,1.7),64,.86,'#8a5a3a'); animal('asno',-1.35,2.7,z(-1.3,2.7),40,.76,'#8f8780',0,'#2a2420'); rebano([(3.1,-.75,-70,.85,0),(-3.05,-1.0,70,.7,0)],h)
    lampobj((-2.75,3.72,1.75),2.2,True,60); lampobj((4.2,.86,1.9),2.2,True,50); light('AREA',(0,-6,3.6),(0,.4,.9),55 if night else 70,(1,.80,.56),3); light('AREA',(2.4,6.5,3.4),(1,1,.8),90,(.62,.76,1),2)
    cam((.25,-7.6,1.42),(.25,0,1.24),40,7.7,5.6)
def calvario3(night=False):
    reset(); HAZE[0]=('#6f6a70' if not night else '#141d33',330,.8,.42 if not night else .35)
    if night: w,*_=skyday(elev=12,rot=-140,cloud=.95,cs=.6,sun=1.5,scol=(.58,.70,1),grad=[(0,'#3a3f5e'),(.14,'#1c2542'),(1,'#060a16')],ccol='#2c3654',cdark='#090d19',seed=4.6,cloudst=.8); glow(w,(-.10,1,.07),'#8a6a7a',9,.40)
    else: w,*_=skyday(elev=14,rot=-138,cloud=.98,cs=.75,sun=2.6,scol=(1,.74,.48),grad=[(0,'#a8683c'),(.10,'#5a4a4c'),(.30,'#2b303b'),(1,'#14171f')],ccol='#4c484e',cdark='#15171f',seed=4.6,cloudst=.8); glow(w,(-.10,1,.06),'#ffb060',26,.8)
    e=earth('#5f4c38','#8a705050'[:7],'#55502f',.08,.9); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.55+(fbm(X*1.6,Y*1.6,7,5)-.5)*.14+1.05*np.exp(-((X/6.5)**2+((Y-3.2)/3.2)**2)*1.3)-np.clip((Y-7)/30,0,1)*9; grid(-44,44,-9,60,520,460,h,e); rk=rock('#5a4d40','#8a7a66',1,.25); rocks(220,(-9,9,-5,8),h,rk,(.03,.32),5); grass(520,(-10,10,-5,8),h,'#6a6238',.14,6)
    hv=lambda X,Y:-14+fbm(X*.02,Y*.02,3,6)*9; grid(-260,260,40,420,240,180,hv,earth('#5a4c38','#7a6a4e','#4a4a30',.2,.08)); wl=ashlar('#a08c6c',3.2,1.5,.02,.55); box((-34,190,0),(190,5,17),wl,.1); [box((x,187.4,9.2),(2.0,1.2,1.7),wl,.05) for x in np.arange(-126,60,4.2)]; [box((x,188,3),(10,10,24),wl,.1) for x in (-96,-52,-6,40)]; cs=[plaster('#a08c6c'),plaster('#8a765a')]; r=np.random.RandomState(3); [box((x,y,3+(y-200)*.05),(s,s,9),cs[i%2],0) for i in range(80) for x,y,s in [(r.uniform(-120,60),r.uniform(204,270),r.uniform(6,11))]]; box((-58,250,12),(46,34,16),wl,.1); box((-58,250,28),(20,20,22),plaster('#b8a688'),.1)
    HAZE[0]=None; z=seat(h); wd=ashlar('#4a3322',.30,9,.012,.45,var=.2); wb=rock('#4a3424','#6d5038',4,.35)
    def cruz(x,y,rz,k,al,**q):
        zz=z(x,y); M=Matrix.Translation((x,y,zz))@Matrix.Rotation(math.radians(rz),4,'Z')
        for c_,s_ in (((0,.10,al*.5+.55),(.21,.17,al+1.35)),((0,.06,al+.60),(2.15,.15,.20))): o=box(c_,s_,wb,.02); o.data.transform(M)
        e_=who('cruz',x,y,rz,zz+al-.86,k,**q); p_=M@Vector((0,0,0)); 
        for o in list(bpy.data.collections[e_['c']].objects):
            if 'belt' in o.name: bpy.data.objects.remove(o)
        bpy.context.view_layer.update(); c=bpy.data.collections[e_['c']]; hz=(e_.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2)); d=(M@Vector((0,0,al+.60))).z-hz.z; e_.location.z+=d; q_=M@Vector((0,-.02,0)); hy=e_.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2); dv=(M@Vector((0,-.05,0)))-hy; e_.location.x+=dv.x; e_.location.y+=dv.y; bpy.context.view_layer.update(); return M
    M=cruz(0,3.1,0,0,2.05,belt='#d8cbb0',tunic='#e0d4bc',haircol='#2e1c10',tone='#b08260',hd=1); o=box((0,-.01,3.22),(.62,.04,.26),plaster('#cdbb92'),.01); o.data.transform(M); rot=[('JESÚS NAZARENO',.075,.055),('REY DE LOS JUDÍOS',.066,-.045)]
    for tx,sz,dz in rot:
        cu=bpy.data.curves.new('t','FONT'); cu.body=tx; cu.size=sz; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.002; oo=bpy.data.objects.new('t',cu); S().collection.objects.link(oo); cu.materials.append(simple('#2a1a10',.9)); oo.matrix_world=M@Matrix.Translation((0,-.034,3.22+dz))@Matrix.Rotation(math.pi/2,4,'X')
    mark('cruz',(0,3.1,z(0,3.1)+2.7))
    cruz(-3.15,3.7,14,1,1.85,tunic='#a08e70',haircol='#1d130c'); cruz(3.15,3.8,-14,3,1.85,tunic='#94826a',haircol='#15100c')
    for n,x,y,rz,k,q in [('womA',-1.55,1.05,146,0,dict(tunic='#b39a90',veil='#33507e')),('orator',-2.25,.75,150,0,dict(tunic='#cdbf9c',aba='#4f6a4a',haircol='#3a2414')),('womkneel',-.75,.55,166,1,dict(tunic='#8a4a3c',veil='#8a4236')),('womA',-3.15,.35,140,4,dict(veil='#6a5a4a')),('womkneel',-3.95,-.15,138,3,dict(veil='#8a7a62',tunic='#8a7a62'))]: who(n if n!='orator' else 'publican',x,y,rz,z(x,y),k,**q)
    guerrero(1.55,.65,z(1.55,.65),-168,1.0,0,'#a8854a',tun='#8a2a24',cresta='#a02c28',lanza=False); guerrero(2.75,.25,z(2.75,.25),-150,1.0,1,'#8d9096',tun='#7a2f28',escudo=False); guerrero(3.75,1.2,z(3.75,1.2),-150,1.0,2,'#8d9096',tun='#7a2f28')
    light('AREA',(-1.0,-4.5,8.2),(0,3.1,2.4),620 if not night else 520,(1,.86,.66) if not night else (.80,.88,1),1.6); light('AREA',(0,-7,4),(0,1,1.4),70 if not night else 60,(1,.82,.62) if not night else (.7,.82,1),4)
    if night: torchpole(2.25,-.55,z(2.25,-.55),1.8,80); torchpole(-4.75,.75,z(-4.75,.75),1.8,70)
    cam((0,-9.4,1.35),(0,0,2.35),38,12,8)
