from sc21 import *
def mano(e,sd='R',d=(0,-.05,.08)):
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; return e.matrix_world@(Vector(c['wrist.'+sd])+Vector(d))
def pegado(e,f):
    ATT[0]=e['ii']; r=f(); ATT[0]=None; return r
def lira(e,s=1,col='#8a5a2c'):
    """kinnor (arpa de David) apoyado en las piernas, entre las dos manos"""
    a,b=mano(e,'L',(0,-.04,.02)),mano(e,'R',(0,-.04,.02)); m=(a+b)/2; ATT[0]=e['ii']; wd=rock(col,'#b98a4c',4,.1); gd=simple('#d2a138',.3,.95); x=(a-b); x.z=0; x=x.normalized(); up=Vector((0,0,1)); o0=m-up*.40*s+x*.10
    P_=lambda u,v:o0+x*u*s+up*v*s
    tubo3([P_(-.15,0),P_(-.21,.16),P_(-.20,.32),P_(-.25,.47)],lambda t:.017*s,wd,8,'lira'); tubo3([P_(.15,0),P_(.21,.16),P_(.18,.34),P_(.22,.52)],lambda t:.017*s,wd,8,'lira'); tubo3([P_(-.29,.465),P_(.27,.525)],lambda t:.015*s,wd,8,'lira'); tubo3([P_(-.17,0),P_(-.08,-.05),P_(.08,-.05),P_(.17,0),P_(.08,.045),P_(-.08,.045),P_(-.17,0)],lambda t:.026*s,wd,8,'lira')
    sg=simple('#f0e2b8',.4); [tubo3([P_(-.12+.04*i,.02),P_(-.17+.057*i,.475+.008*i)],lambda t:.0028*s,sg,5,'lira') for i in range(7)]; [boulder(tuple(P_(q,r_)),(.022*s,)*3,gd,1,0,3,.02) for q,r_ in ((-.29,.465),(.27,.525))]; ATT[0]=None; return m
def pablocarta3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(26,14),mst=.6,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=44,rot=-58,st=.14,cloud=.3,sun=9,scol=(1,.86,.62),ang=.008)
    st=ashlar('#a38f74',.95,.46,.022,.5,var=.2); fl=ashlar('#8a765c',.85,.7,.02,.5,axis='xy',var=.16); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.36; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl); H=4.0; ir=simple('#4a4c52',.38,.9); wd=ashlar('#5a3a22',2.2,.2,.01,.5,axis='xy'); wv=ashlar('#54371f',.24,9,.012,.4,var=.18)
    wx0,wx1=-3.0,-1.5; box(((-8+wx0)/2,3.6,H/2),(wx0+8,.6,H),st,.03); box(((wx1+8)/2,3.6,H/2),(8-wx1,.6,H),st,.03); box(((wx0+wx1)/2,3.6,.75),(wx1-wx0,.6,1.5),st,.03); box(((wx0+wx1)/2,3.6,3.55),(wx1-wx0,.6,.9),st,.03); [lathe([(.024,0),(.024,1.7)],(wx0+.18+.23*i,3.5,1.45),ir,10) for i in range(6)]; [box(((wx0+wx1)/2,3.5,q),(1.5,.05,.05),ir,.01) for q in (1.95,2.7)]
    [box((s*6.2,0,H/2),(.6,14,H),st,.03) for s in (-1,1)]; [box((x,0,H-.1),(.24,12,.26),wv,.02) for x in np.arange(-5.6,6,1.4)]; box((0,0,H+.1),(13,13,.12),wv,0); jeru(night,24,95,-60,60,-6,110,5,muro=False,templo=False)
    box((3.2,3.24,1.25),(1.25,.10,2.5),wv,.02); [box((3.2+s*.7,3.2,1.3),(.18,.2,2.6),st,.02) for s in (-1,1)]; box((3.2,3.2,2.66),(1.6,.22,.2),st,.02)
    # Pablo escribe
    box((-.35,.98,.23),(.72,.55,.46),ashlar('#6a4426',2,.2,.01,.5),.03); e=who('sitwrite',-.35,.72,-12,.05,0,tunic='#e0d2b0',aba='#5a4a6a',belt='#4a2f1c',haircol='#8a8278',tone='#a8744c',hd=.95); mark('pablo',(-.35,.7,1.3)); a,b=mano(e,'L',(0,0,0)),mano(e,'R',(0,0,0)); zt=min(a.z,b.z)-.075; tx,ty=(a.x+b.x)/2,min(a.y,b.y)-.02
    box((tx,ty-.05,zt-.03),(1.75,.72,.06),wd,.012); [box((tx+p*.78,ty-.05+q*.28,(zt-.06)/2),(.08,.08,zt-.06),wd,.01) for p in(-1,1) for q in(-1,1)]
    pp=plaster('#ead8ac'); o=grid(-.30,.30,-.15,.15,40,6,lambda X,Y:.004+.05*np.clip((np.abs(X)-.22)/.08,0,1)**2,pp); o.data.transform(Matrix.Translation((b.x+.02,b.y-.05,zt+.004))); ink=simple('#2a1a10',.9); r=np.random.RandomState(3); [box((b.x-.14+.02*r.rand(),b.y+.05-.028*i,zt+.0085),(.16+.09*r.rand(),.006,.001),ink,0) for i in range(6)]
    [lathe([(.001,-.16),(.028,-.16),(.028,.16),(.001,.16)],(0,0,0),pp,18).data.transform(Matrix.Translation((tx+x,ty+y,zt+.028+dz))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(1.5708,4,'Y')) for x,y,rz,dz in ((.60,.05,.2,0),(.62,.12,-.1,0),(.61,.085,.05,.05),(-.66,.10,1.2,0))]; lathe([(.001,0),(.036,0),(.04,.05),(.022,.065),(.016,.065),(.001,.03)],(b.x+.26,b.y+.06,zt),simple('#2a1a14',.4),20); pegado(e,lambda:tubo3([(b.x+.01,b.y-.07,b.z-.03),(b.x+.06,b.y-.02,b.z+.17)],lambda t:.004+.006*t,simple('#c9b480',.7),6,'pluma'))
    lampobj((tx-.62,ty+.02,zt),1.9,True,60); mark('lampara',(tx-.62,ty,zt+.1)); light('POINT',(tx-.3,ty-.35,zt+.55),e=20,col=(1,.74,.42),size=.12)
    # guardia encadenado a él
    g=guerrero(1.55,1.35,0,-24,1,1,'#8d9096',tun='#7a2a24',grebas=False); q0,q1=mano(e,'L',(0,.02,-.02)),mano(g,'R',(0,.02,-.05)) if g else (1.3,1.1,.9)
    n=40; L=[Vector((q0.x+(q1.x-q0.x)*t,q0.y+(q1.y-q0.y)*t-.12*math.sin(math.pi*t),q0.z+(q1.z-q0.z)*t-.52*math.sin(math.pi*t))) for t in np.linspace(0,1,n)]
    for i in range(n-1):
        p,d=L[i],(L[i+1]-L[i]).normalized(); o=lathe([(.013,-.004),(.018,0),(.013,.004)],(0,0,0),ir,12); o.data.transform(Matrix.Translation(p)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Rotation(1.5708*(i%2),4,'X')@Matrix.Diagonal((1.5,.9,1,1)))
    # los que lo acompañan
    j=who('jread',-2.05,.35,46,0,0,tunic='#c9b48c',aba='#4e5a3a',belt='#3a2416',haircol='#2a1a10',tone='#b07c52',hd=.6); scroll(j); mark('timoteo',(-2.05,.35,1.7)); m_=who('jspeak',2.75,.55,-54,0,3,tunic='#d8ccb0',aba='#7a4a2a',haircol='#2a1a10',hd=.95); who('womA',-3.0,1.05,44,0,2,tunic='#b8805a',veil='#d8c8a4'); who('sitblind',-3.75,.15,60,.02,5,tunic='#a98f68'); who('manC',3.65,.95,-52,0,7,tunic='#e0d4b8',aba='#2f5a6a')
    boulder((2.25,.05,.17),(.24,.20,.18),fabric('#8a5a3a'),4,0,5,.4); jar(4.35,1.5,0,.95); jar(4.75,1.0,0,.7,'#8a6a4a'); jar(-4.6,1.7,0,1.0); boulder((-4.15,.75,.12),(.55,.34,.12),fabric('#6a5a48'),5,0,5,.5); box((-4.9,2.95,2.0),(1.2,.35,.08),wd,.01); [lathe([(.001,-.17),(.034,-.17),(.034,.17),(.001,.17)],(0,0,0),pp,18).data.transform(Matrix.Translation((-5.3+.11*i,2.92,2.08+.06*(i%2)))@Matrix.Rotation(1.5708,4,'X')) for i in range(8)]
    lampobj((3.2+1.15,3.2,1.75),2.2,True,60)
    if night: light('AREA',(-2.6,3.0,3.0),(-1,.6,.6),60,(.72,.84,1),1.0); light('AREA',(-.5,-6.5,3.4),(0,.4,.9),210,(1,.74,.46),3)
    else: light('AREA',(-2.3,3.2,3.1),(-.4,.4,.5),330,(1,.92,.74),1.1); light('AREA',(-.5,-6.5,3.4),(0,.4,.9),290,(1,.88,.72),3)
    cam((0,-7.4,1.55),(0,0,1.28),41,8.1,6.3)
def iglesiacasa3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(28,12),mst=.5,low='#2a4877',high='#070e22',stars=1.3)
    else: dusk(16); HAZE[0]=None
    pl,st=cuarto(night,'#c0a076','#8f7350',[(-4.9,-3.4,1.4,3.0),(3.4,4.9,1.4,3.0)],H=4.2); fr=plaster('#8a3f2a'); box((0,4.12,.55),(13,.04,1.1),fr,.005); box((0,4.11,1.13),(13,.05,.06),plaster('#e0c890'),.005); tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); clay=plaster('#a5633a')
    box((0,1.3,.012),(5.6,3.6,.02),fabric('#7a3a30'),.004); box((0,1.3,.018),(5.1,3.1,.02),fabric('#a5753f'),.004); box((0,1.3,.024),(4.8,2.8,.02),fabric('#7a3a30'),.004)
    r=who('reader',-.10,1.15,0,.03,0,tunic='#e6dcc4',aba='#3f4f78',belt='#4a2f1c',haircol='#a39c90',tone='#a8744c',hd=.95); scroll(r); mark('lector',(-.1,1.15,1.7)); light('AREA',(-.6,-.4,3.7),(-.1,1.1,1.2),70,(1,.84,.56),.7)
    for n,x,y,rz,z_,k,kw in (('sitblind',-1.35,.55,48,.02,3,{}),('womsit',-2.15,1.25,46,.05,1,{}),('childsit',-.95,-.15,66,.02,2,{}),('womkneel',-1.95,-.25,62,.02,4,{}),('sitting',-3.05,1.0,54,.05,5,dict(haircol='#d0c8bc')),('manC',-2.75,2.35,34,0,7,{}),('womA',-1.65,2.65,20,0,2,{}),('sitblind',1.25,.45,-50,.02,6,{}),('childsit',.85,-.25,-60,.02,1,{}),('sitspeak',2.15,1.25,-46,.05,4,{}),('womkneel',1.95,-.3,-64,.02,3,{}),('womsit',3.05,.95,-54,.05,2,{}),('manB',2.65,2.35,-32,0,8,{}),('jpray',1.5,2.65,-18,0,1,{}),('womA',3.65,1.95,-42,0,5,{}),('publican',-3.75,1.9,46,0,9,{}),('childA',-3.45,.1,58,0,2,{}),('manC',4.15,.6,-58,0,3,dict(aba='#6a2f5a',tunic='#efe6d0')),('womA',-4.25,.75,58,0,1,{})):
        if n in('womsit','sitting','sitspeak'): box((x,y+.22,.22),(.74,.54,.44),tw,.03)
        who(n,x,y,rz,z_,k,**kw)
    box((.0,3.45,.70),(3.2,.7,.07),tw,.015); [box((a*1.45,3.45+b*.27,.34),(.09,.09,.68),tw,.01) for a in(-1,1) for b in(-1,1)]; box((0,3.45,.74),(2.4,.5,.015),fabric('#efe6d0'),.004); [boulder((-.35+.36*i,3.4,.79),(.17,.14,.055),plaster('#c89a58'),i,0,4,.35) for i in range(3)]; copa(.95,3.4,.75,simple('#b8702a',.3,.9),1.5); jar(-1.0,3.45,.745,.42)
    lampobj((-1.25,3.5,.745),1.9,True,46); [lampobj((x,4.05,2.35),2.2,True,64) for x in (-2.4,2.4)]; [box((x,4.08,2.30),(.5,.3,.07),tw,.01) for x in (-2.4,2.4)]; jar(-5.6,2.8,0,1.1); jar(5.7,2.5,0,1.0,'#8a6a4a')
    light('AREA',(0,-6.4,3.4),(0,.6,.9),260 if night else 330,(1,.80,.55),3); cam((0,-7.4,1.75),(0,0,1.42),41,8.1,6.3)
def estatua(x,y,z,rz,s=1.2,n='jopen',pose=None):
    mb=plaster('#e2d8c4'); e=who(n,x,y,rz,z,0,s,tunic='#e6dcc8',aba='#ded2bc',belt='#d8ccb4',haircol='#d8ccb8',tone='#e2d6c0',hd=.3); return e
def agora3(night=False):
    reset(); ciudad(night,seed=3.9,rot=-126,day='#c9d3da'); mb=ashlar('#e2d6bc',9,9,0,.8,plain=True,var=.04); st=ashlar('#d2c09a',1.2,.55,.014,.5,var=.12); rf=plaster('#a85a3a'); fl=ashlar('#cdb891',1.0,1.0,.012,.55,axis='xy',var=.14); grid(-20,20,-9,60,2,2,lambda X,Y:X*0,fl)
    # stoas a los lados y templo sobre la colina
    [column(x,5.2,4.0,.27,mb,0,'ion') for x in (-9.2,-7.4,-5.6,-3.8)]; box((-6.5,5.2,4.25),(6.6,.7,.5),mb,.03); box((-6.5,6.7,4.6),(7.0,4.0,.2),rf,.03); box((-6.5,8.2,2.1),(6.6,.4,4.2),plaster('#b8503a'),.02)
    [column(x,5.4,4.0,.27,mb,0,'ion') for x in (4.4,6.2,8.0,9.8)]; box((7.1,5.4,4.25),(6.6,.7,.5),mb,.03); box((7.1,6.9,4.6),(7.0,4.0,.2),rf,.03); box((7.1,8.4,2.1),(6.6,.4,4.2),plaster('#3f6a86'),.02)
    hl=lambda X,Y:np.clip(1.25-np.sqrt(((X-4)/40)**2+((Y-120)/34)**2),0,.6)/.6*9+(fbm(X*.05,Y*.05,3,7)-.5)*7-3; grid(-160,160,56,230,340,220,hl,earth('#8f8058','#b8a674','#66743a',.5,.06)); X0,Y0,Z0=4,112,7.2; k=2.2; [box((X0,Y0,Z0+.4*i),((22-1.6*i),(15-1.6*i),.4),mb,.03) for i in range(3)]; [column(X0-8.4+2.4*i,Y0-5.4,8,.72,mb,Z0+1) for i in range(8)]; [column(X0+s*8.4,Y0-5.4+2.4*j,8,.72,mb,Z0+1) for s in(-1,1) for j in range(1,5)]; box((X0,Y0,Z0+5),(13,8,8),plaster('#c9b48c'),0); box((X0,Y0,Z0+9.8),(19,13,1.6),mb,.05); zz=Z0+10.6; mesh('ro',[(X0-10,Y0-7,zz),(X0+10,Y0-7,zz),(X0+10,Y0+7,zz),(X0-10,Y0+7,zz),(X0,Y0-7,zz+3.4),(X0,Y0+7,zz+3.4)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],rf,False); r=np.random.RandomState(5); cs=[plaster('#e0d2b4'),plaster('#cbb48c')]
    for i in range(60): x,y=r.uniform(-60,64),r.uniform(58,88); s=r.uniform(3,5); z_=float(hl(np.array(x),np.array(y))); box((x,y,z_+s*.4),(s*1.2,s,s*.9),cs[i%2],0,r.uniform(-9,9)); box((x,y,z_+s*.88),(s*1.32,s*1.1,.3),rf,0,0)
    # pedestal con estatua y fuente
    box((-2.35,3.2,.55),(1.05,1.05,1.1),mb,.03); box((-2.35,3.2,1.14),(1.25,1.25,.12),mb,.02); estatua(-2.35,3.2,1.2,16,1.18,'jbless')
    lathe([(1.0,0),(1.05,.1),(.95,.16),(1.0,.5),(1.08,.56),(.9,.56),(.86,.3),(.001,.3)],(2.9,3.4,0),mb,48); grid(2.05,3.75,2.55,4.25,30,30,lambda X,Y:.46+.01*np.sin(X*9)*np.sin(Y*8),water('#4a8a96',.05,5,.5,.03)); lathe([(.16,.3),(.10,.5),(.08,1.1),(.34,1.25),(.38,1.32),(.001,1.24)],(2.9,3.4,0),mb,32); mark('fuente',(2.9,3.4,1.3))
    [box((-.95,1.15+.35*i,.10+.2*i),(1.7,1.1-.35*i,.2),mb,.02) for i in range(2)]; e=who('jspeak',-.95,1.35,18,.40,0,tunic='#e0d2b0',aba='#5a4a6a',belt='#4a2f1c',haircol='#5a5048',tone='#a8744c',hd=.95); mark('pablo',(-.95,1.35,2.1)); who('jspeak' if False else 'jfold',-2.05,.85,34,0,1,tunic='#c9b48c',belt='#3a2416',haircol='#2a1a10',hd=.6)
    C=('#efe8d8','#d8dfe0','#e6d8b4','#c8d2c0','#e8d0b8'); V=('#a83a2e','#2f5f86','#5a7a3a','#8a4a7a','#c98a2e')
    for i,(n,x,y,rz,k_) in enumerate((('manC',.65,.55,-58,1),('publican',1.45,.95,-54,3),('manC',2.25,.35,-64,5),('womA',1.15,1.65,-38,2),('jspeak',3.15,.8,-60,7),('womA',3.85,.25,-66,4),('sitblind',.35,-.35,-46,6),('childA',1.65,-.4,-60,1),('manC',-3.05,.35,58,2),('womA',-3.75,.85,56,3),('publican',-4.45,.35,62,9),('sitblind',-1.95,-.35,40,8),('manB',4.45,1.35,-54,5))): who(n,x,y,rz,.02 if n.startswith('sit') else 0,k_,**({} if n.startswith('child') else dict(tunic=C[i%5],belt='#c9a45c',**({'veil':V[i%5]} if n=='womA' else {'aba':V[(i+2)%5]} if n!='manB' else {}))),haircol=('#2a1a10','#5a4030','#8f887c')[i%3])
    for i in range(12): x,y=-5+.95*i,8.6+1.1*(i%3); who(('manC','womA','walk')[i%3],x,y,(-1)**i*50,0,i,lo=True,tunic=C[i%5])
    # puesto del mercado
    wd=ashlar('#6a4426',1.2,.3,.012,.5); o=grid(-1.3,1.3,-.9,.9,50,26,lambda X,Y:.10*np.sin(X*3.4)**2,fabric('#b8503a','#efe2c4',8),'tent'); o.data.transform(Matrix.Translation((5.4,2.5,2.35))@Matrix.Rotation(-.18,4,'X')); [lathe([(.035,0),(.035,2.3)],(5.4+a*1.2,2.5+b*.8,0),wd,9) for a in(-1,1) for b in(-1,1)]; box((5.4,2.1,.75),(2.3,.8,.08),wd,.01); fruta((5.0,2.0,.82),30,('#c94a2a','#d89a2a','#7a8a34'),.05,3,(.3,.2,.08)); jar(5.8,2.05,.79,.4); jar(6.1,2.1,.79,.34,'#8a5a3a')
    if night: [torchpole(x,2.0,0,2.2,130) for x in (-3.4,1.95)]
    frente(night,280,200,(1,.94,.84)); cam((.05,-8.2,1.75),(.05,0,1.62),41,9.0,6.3)
def carrera3(night=False):
    reset(); w=cielo(night,34,-124,.42,7.9,'#d2d3c4'); tr=earth('#c9a878','#e0c698','#b09058',0,1.2); h=lambda X,Y:(fbm(X*1.6,Y*1.6,5,5)-.5)*.05+np.clip((Y-6.6)/8,0,1)*4.4; grid(-30,30,-9,15.2,320,260,h,tr); z=seat(h); mb=ashlar('#dccfae',9,9,0,.8,plain=True,var=.05); st=ashlar('#cdb992',1.4,.5,.014,.5,var=.12)
    [box((0,6.8+1.0*i,.35+.5*i),(34,1.05,.7),st,.03) for i in range(8)]; box((0,15.6,3.4),(36,.6,7.6),st,.03); r=np.random.RandomState(4)
    # público en las gradas
    V=('#a83a2e','#2f5f86','#5a7a3a','#8a4a7a','#c98a2e','#efe8d8')
    for i in range(30): row=i%5; x=-7+14*r.random(); who(('raise','sitting','womA','sitting','raise','manC')[int(r.randint(6))],x,6.75+1.0*row,r.uniform(-14,14),.72+.5*row,i,lo=True,aba=V[i%6],tunic=('#e6dcc4','#d8ccb0','#c9b48c')[i%3])
    montes(H=60,y0=60,z0=2,g=.35)
    # calles de cal y meta
    wh=simple('#f2ecdc',.9); [box((0,y,.035),(30,.05,.02),wh,0) for y in (-1.55,-.25,1.05,2.35)]; ax=2.35; box((ax,.4,.04),(.12,4.2,.02),wh,0); [lathe([(.10,0),(.07,.08),(.055,1.9),(.09,1.98),(.001,2.05)],(ax,y,0),mb,20) for y in (-1.8,2.6)]
    # corredor que llega, y los que vienen detrás
    A=dict(belt='#c9a45c',hd=.7); who('run',.55,.05,68,z(.5,0)+.02,0,tunic='#efe6d2',haircol='#2a1a10',tone='#b07c52',**A); mark('corredor',(.55,.05,1.6)); 
    for i,(x,y,t,hc,tn) in enumerate(((-1.05,1.45,'#a83a2e','#4a3020','#a8744c'),(-2.15,-.75,'#2f5f86','#1a100a','#8a5a3a'),(-3.15,.85,'#5a7a3a','#3a2416','#b98660'),(-4.3,-.15,'#c98a2e','#20130b','#a8744c'))): who('run',x,y,74,z(x,y)+.02,i+1,tunic=t,haircol=hc,tone=tn,**A)
    # juez con la corona de olivo, y ancianos de la fe
    j=who('jreach',3.55,.35,-68,z(3.5,.3),0,tunic='#f4eee0',aba='#6a2450',belt='#d2a138',haircol='#c8c0b4',tone='#a8744c',hd=.95); q=mano(j,'R',(0,-.13,.02)); lf=simple('#6f8a3a',.55); mark('corona',tuple(q))
    def cor():
        for i in range(26): a=6.283*i/26; o=boulder((0,0,0),(.045,.016,.012),lf,i%5,0,2,.1); o.data.transform(Matrix.Translation((q.x+.13*math.cos(a),q.y+.13*math.sin(a),q.z+.03*math.sin(a*2)))@Matrix.Rotation(a+1.2+.7*(-1)**i,4,'Z')@Matrix.Rotation(.4*(-1)**i,4,'X'))
        tubo3([(q.x+.13*math.cos(a),q.y+.13*math.sin(a),q.z+.03*math.sin(a*2)) for a in np.linspace(0,6.283,24)],lambda t:.008,simple('#5a4a2a',.8),6,'cor')
    pegado(j,cor); light('POINT',(q.x,q.y-.6,q.z+.4),e=14,col=(1,.88,.6),size=.2)
    for n,x,y,rz,k in (('raise',4.35,.75,-58,4),('womA',4.75,.05,-66,2),('raise',3.15,2.2,-40,6),('manC',4.0,2.4,-44,7),('publican',-4.6,2.9,40,9)): who(n,x,y,rz,z(x,y),k)
    mark('polvo',(-.1,0,.1)); mark('polvo2',(-2.3,-.6,.1))
    if night: [torchpole(x,2.9,z(x,2.9),2.4,150) for x in (-2.6,1.2)]
    frente(night,290,210,(1,.93,.80)); cam((.35,-7.9,1.4),(.35,0,1.42),40,8.7,6.3)
def armadura3(night=False):
    reset(); w=cielo(night,12,-46,.6,6.3,'#d9b89a',scol=(1,.74,.46)) if not night else cielo(True,noche='luna'); glow(w,(-.28,1,.07),'#ffc27a',12,.9 if not night else .12); mark('alba',(-280,1000,70)); h,z=campo(earth('#84704e','#b59d72','#6a7440',.25,.8),amp=.28,piedras=200,hier=1300); montes(('#6a5a50','#9a866c','#6a6a48'),.08,70,z0=-4,s=9)
    wl=ashlar('#a8906c',1.3,.6,.026,.5,var=.2); box((6.3,4.6,3.2),(4.2,2.0,6.4),wl,.06); [box((4.6+1.1*i,3.7,6.7),(.65,.5,.7),wl,.04) for i in range(4)]; box((12,5.4,2.4),(9,1.6,4.8),wl,.06); torchpole(4.0,2.9,z(4,2.9),2.0,110)
    # el soldado de Dios: yelmo, coraza, cinto, escudo, espada y calzado
    g=guerrero(-.25,.05,z(-.2,0),6,1.12,1,'#b08a3a',tun='#7a2a24',lanza=False,escudo=True,grebas=True,cresta='#a8241c'); mark('soldado',(-.25,0,1.8)); g=g or INST[-1][1]
    q=mano(g,'R',(0,-.05,.08)); sw=simple('#e8eef4',.10,.98); gd=simple('#d2a138',.3,.95)
    def esp():
        M=Matrix.Translation(q)@Matrix.Rotation(-.34,4,'Y')@Matrix.Rotation(.10,4,'X'); [o.data.transform(M) for o in (box((0,0,.52),(.060,.014,.86),sw,.004),mesh('p',[(-.03,-.007,.95),(.03,-.007,.95),(.03,.007,.95),(-.03,.007,.95),(0,0,1.10)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],sw,False),box((0,0,.075),(.24,.05,.04),gd,.01),lathe([(.017,-.12),(.017,.07)],(0,0,0),simple('#5a2a1a',.6),10),boulder((0,0,-.13),(.03,.03,.03),gd,1,0,3,.03))]
    pegado(g,esp); mark('espada',(q.x-.30,q.y,q.z+.85)); mark('escudo',(-.75,-.1,1.2)); light('AREA',(-3.2,-2.4,3.6),(-.2,0,1.2),120,(1,.88,.66),1.0)
    # Pablo, que lo explica, y los hermanos que oran alrededor
    who('jspeak',-2.05,.45,52,z(-2,.4),0,tunic='#e0d2b0',aba='#5a4a6a',belt='#4a2f1c',haircol='#5a5048',tone='#a8744c',hd=.95); mark('pablo',(-2.05,.4,1.7))
    for n,x,y,rz,k in (('kneelpray',1.25,.25,-56,1),('womkneel',2.05,-.25,-62,3),('jpray',2.45,.85,-50,5),('womA',3.15,.35,-56,2),('kneelpray',-2.95,-.15,58,4),('jpray',-3.35,.85,50,8),('womkneel',-3.95,.15,60,1),('childA',1.65,-.75,-60,2),('manC',3.85,.95,-52,7)): who(n,x,y,rz,z(x,y),k)
    for i,(x,y,rz) in enumerate(((-1.45,2.2,14),(1.15,2.3,-14),(2.55,2.6,-20),(-2.9,2.7,20))): guerrero(x,y,z(x,y),rz,1.02,i,'#8d9096',tun='#5a2a24',escudo=i%2==0,grebas=False)
    for i in range(3): r=np.random.RandomState(i+3); a=(-5.0+3.2*i,-1.2+.2*i,.1); lathe([(.008,-.36),(.008,.36)],(0,0,0),simple('#5a4128',.8),6).data.transform(Matrix.Translation((a[0]+1.4,a[1],z(a[0]+1.4,a[1])+.03))@Matrix.Rotation(1.2+.7*i,4,'Z')@Matrix.Rotation(1.5,4,'X'))
    olivo(-6.6,3.0,z(-6.6,3),1.15,5); light('AREA',(-1,-7,3.6),(0,.1,1.1),170 if night else 260,(.84,.90,1) if night else (1,.86,.70),4); cam((0,-7.4,1.45),(0,0,1.40),41,8.2,6.3)
def alfarero3(night=False):
    reset(); HAZE[0]=None
    if night: dusk(14); HAZE[0]=None
    else: skyday(elev=42,rot=-64,st=.14,cloud=.35,sun=8,scol=(1,.87,.64),ang=.009)
    pl,st=cuarto(night,'#b99a70','#94795a',[(-5.2,-2.7,.05,3.0),(3.6,4.7,1.5,2.8)],H=4.1,rug=.6); tw=ashlar('#6a4426',2.0,.2,.01,.5,axis='xy'); cl=plaster('#a5623a'); wt=simple('#8a5236',.28)
    for zz in (1.05,1.75,2.45): box((.65,3.9,zz),(4.4,.42,.07),tw,.01)
    r=np.random.RandomState(6)
    for j,zz in enumerate((1.09,1.79,2.49)): [jar(-1.2+.46*i,3.86,zz,r.uniform(.42,.58),('#a5633a','#b8784a','#8a5a3a','#c08a5a')[(i+j)%4]) for i in range(9)]
    # torno: rueda baja de pie y plato alto
    e=who('sitwrite',-.25,.62,-8,.05,0,tunic='#b9a27a',aba='#7a5a3a',belt='#4a3020',haircol='#a39c90',tone='#a06c48',hd=.95); box((-.25,.90,.23),(.62,.46,.46),tw,.03); mark('alfarero',(-.25,.6,1.35)); a,b=mano(e,'L',(0,-.02,0)),mano(e,'R',(0,-.02,0)); cx,cy=(a.x+b.x)/2,(a.y+b.y)/2-.10; zt=min(a.z,b.z)-.13
    lathe([(.001,.10),(.55,.10),(.58,.14),(.58,.20),(.55,.24),(.05,.25),(.045,zt-.05),(.24,zt-.04),(.26,zt-.02),(.26,zt),(.001,zt)],(cx,cy-.03,0),rock('#8a7c6a','#b8aa92',2,.06),56); o=lathe([(.001,0),(.10,0),(.135,.05),(.165,.13),(.15,.21),(.105,.255),(.10,.27),(.115,.285),(.10,.285),(.088,.262),(.13,.2),(.001,.04)],(cx,cy-.03,zt),wt,60); mark('vasija',(cx,cy,zt+.18)); light('POINT',(cx-.3,cy-.7,zt+.6),e=18,col=(1,.84,.6),size=.2)
    # Jeremías mira
    who('jspeak',-1.75,.35,52,0,0,tunic='#d8cbae',aba='#6a3a3a',belt='#3a2416',haircol='#6a6055',tone='#a06c48',hd=.95); mark('jeremias',(-1.75,.35,1.7)); who('manB',-2.6,.95,48,0,3); who('childB',1.05,.15,-58,0,2); who('womA',1.95,.75,-52,0,1,tunic='#b8805a',veil='#c9d0c0'); who('jreach',2.95,1.25,-140 if False else -60,0,5,tunic='#a98f68')
    # barro, agua, vasijas que se secan y una rota
    boulder((.85,-.45,.13),(.34,.27,.16),wt,4,0,6,.5); boulder((1.25,-.25,.08),(.18,.14,.10),wt,7,0,5,.5); lathe([(.001,0),(.17,0),(.24,.16),(.22,.16),(.001,.03)],(-1.0,-.35,0),cl,36); lathe([(.001,.12),(.20,.12)],(-1.0,-.35,0),water('#6a7a74',.05,6,.3,.02),30); [jar(x,y,0,s_,c) for x,y,s_,c in ((3.35,.35,1.0,'#b8784a'),(3.85,.75,1.15,'#a5633a'),(4.3,.25,.8,'#8a5a3a'),(-3.6,.65,1.05,'#a5633a'),(-4.2,1.1,1.2,'#b8784a'),(-3.95,.15,.7,'#c08a5a'),(2.55,-.2,.6,'#a5633a'))]
    for i in range(14): o=boulder((0,0,0),(r.uniform(.05,.13),r.uniform(.04,.09),.012),cl,i,0,3,.25); o.data.transform(Matrix.Translation((-2.35+r.normal(0,.28),-.45+r.normal(0,.13),.03))@Matrix.Rotation(r.uniform(0,6),4,'Z')@Matrix.Rotation(r.uniform(-.4,.4),4,'X'))
    # horno encendido
    br=ashlar('#8a5236',.34,.16,.018,.45,var=.2); lathe([(.95,0),(.98,.6),(.86,1.15),(.52,1.55),(.30,1.7),(.30,2.0),(.24,2.0),(.24,1.65),(.001,1.6)],(4.75,2.6,0),br,48); [o.data.transform(Matrix.Translation((-.75,.2,0))) for o in [bpy.context.scene.objects[-1]]] if False else None; box((4.35,1.78,.42),(.55,.14,.62),simple('#120804',.9),.05); [flame((4.23+.12*i,1.68,.20),q,14 if i==1 else 0,light_=i==1) for i,q in enumerate((.28,.42,.30))]; light('POINT',(4.2,1.2,.6),e=60 if night else 40,col=(1,.5,.18),size=.2)
    if night: lampobj((-.9,3.86,1.09+.0),2.0,True,0) if False else None; lampobj((3.0,3.8,1.79),2.0,True,60); lampobj((-1.5,3.8,2.49),2.0,True,60); light('AREA',(-.5,-6.5,3.4),(0,.4,.9),270,(1,.76,.48),3)
    else: light('AREA',(-4.2,3.0,3.0),(-.4,.4,.6),330,(1,.92,.76),1.6); light('AREA',(0,-6.8,3.4),(0,.4,.9),290,(1,.90,.76),3)
    cam((.1,-7.4,1.5),(.1,0,1.22),41,8.0,6.3)
def bautizo3(night=False):
    reset(); HAZE[0]=HZ(night,'#bccdd2',a=180,s=.7)
    if night: w=dusk(-34); HAZE[0]=('#9a7a8a',180,.65,.6)
    else: w,*_=skyday(elev=30,rot=-126,cloud=.5,sun=4.8,scol=(1,.86,.62),seed=8.8)
    glow(w,(.04,1,.26),'#fff0c8',22,.8 if not night else .4)
    f=lambda X,Y:-1.6+1.75*np.clip((Y-3.4-.5*np.sin(X*.5))/1.6,0,1)**.8+(fbm(X*.4,Y*.4,3,6)-.5)*.5*np.clip((Y-3.2)/2,0,1)+np.clip((Y-9)/30,0,1)*1.2+(fbm(X*1.6,Y*1.6,7,4)-.5)*.10+1.9*np.clip((-3.8-Y+.4*np.sin(X*.9))/1.2,0,1); grid(-40,40,-9,70,420,420,f,earth('#8d7650','#b89f70','#66763a',.5,.7)); z=seat(f); rocks(150,(-12,12,3.4,6.5),f,rock('#84786a','#b9ab96',1.1,.15),(.05,.35),5); grass(3600,(-14,14,5.0,15),f,'#6f7c38',.22,5,col2='#b5a65c')
    grid(-40,40,-9,5.2,520,240,lambda X,Y:(fbm(X*.7,Y*1.6,4,5)-.5)*.07+.03*np.sin(9*np.sqrt(X**2+(Y-.1)**2))*np.exp(-np.sqrt(X**2+(Y-.1)**2)/1.4),water('#2f665f' if not night else '#22405a',.05,2.4,.40,.06,(1,2,1))); montes(H=54,z0=-4,g=.35)
    W=dict(tunic='#f4efe2',belt='#d8ccb0'); who('jfold',.22,.05,-14,-.92,0,haircol='#2a1a10',tone='#b98a62',hd=.6,**W); mark('bautizado',(.22,0,.8)); who('jspeak',-.66,.22,46,-.92,0,tunic='#d8cbae',aba='#5a6a7a',belt='#4a2f1c',haircol='#8f887c',tone='#a8744c',hd=.95); mark('ministro',(-.66,.2,.85)); who('jopen',1.45,.55,-46,-.94,1,tunic='#efe6d2',aba='#e0d4b8',haircol='#3a2416',tone='#a8744c'); mark('agua',(.2,.0,.03)); light('AREA',(.5,-1.4,6),(.1,.1,.4),200,(1,.94,.78),.9)
    [who(n,x,y,rz,zz_,k,**W) for n,x,y,rz,zz_,k in (('womA',-1.95,1.25,38,-.86,2),('jpray',2.45,1.35,-40,-.86,4),('womA',-2.75,2.1,40,-.72,1))]
    for n,x,y,rz,k in (('raise',-1.45,4.9,12,3),('womA',-.65,5.2,6,4),('jpray',.35,5.0,-2,5),('raise',1.25,5.1,-10,8),('manC',2.15,4.9,-16,7),('womA',3.0,5.2,-20,3),('publican',-2.35,5.1,18,9),('childA',-.15,4.7,0,2),('manB',-3.3,5.2,24,6),('raise',3.9,5.3,-26,2),('womA',-4.2,5.3,28,5)): who(n,x,y,rz,z(x,y),k)
    for i,(x,y,s) in enumerate([(-7.4,7.8,1.25),(8.2,8.6,1.3),(-12.5,13,1.6),(13,14,1.6)]): tree((x,y,z(x,y)),5.0*s,3.6*s,4+i,leaf='#5f7a3c',leaf2='#93a75c',leaves=28000,ls=.085,tw=.5,gnarl=.4,lw=.26)
    juncos([(-4.9,2.9,-.5,.5),(5.0,3.0,-.5,.6),(-7.5,3.2,-.4,.7),(7.6,3.3,-.4,.7)],100,1.6); paloma((.32,-.1,2.28),.42,14,2.4 if not night else 3.2) if False else None
    if night: torchpole(-2.8,4.8,z(-2.8,4.8),1.8,150); torchpole(2.7,4.8,z(2.7,4.8),1.8,150)
    frente(night,240,180); cam((.05,-7.4,1.4),(.05,0,1.05),41,7.9,6.3)
