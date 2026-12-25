from sc19 import *
def red3(x0,y0,z,w=2.0,d=.9,N=26,Mx=12,seed=0):
    rm=simple('#b89a68',.8); V=[];F=[]
    def tb(p,q,rr=.010):
        p,q=np.array(p),np.array(q); e=q-p; L=np.linalg.norm(e)+1e-6; e=e/L; a=np.cross(e,[.3,.2,1]); a/=np.linalg.norm(a); b=np.cross(e,a); i=len(V)
        for c_ in (p,q): V.extend([c_+rr*(math.cos(t)*a+math.sin(t)*b) for t in (0,2.09,4.19)])
        F.extend([(i+k,i+(k+1)%3,i+3+(k+1)%3,i+3+k) for k in range(3)])
    G=np.zeros((N,Mx,3))
    for i in range(N):
        for j in range(Mx): x=x0+w*i/(N-1)+.10*math.sin(j*.9+seed); y=y0+d*j/(Mx-1)+.08*math.sin(i*.8+seed); G[i,j]=(x,y,z(x,y)+.05+.12*abs(math.sin(i*.7+j*.9+seed)))
    for i in range(N-1):
        for j in range(Mx-1): tb(G[i,j],G[i+1,j+1]); tb(G[i+1,j],G[i,j+1])
    mesh('red',V,F,rm,False)
def ciudad(night,cam_=None,seed=8.7,rot=-122,day='#cfcfc2'):
    HAZE[0]=HZ(night,day,a=220,s=.62)
    if night: w=dusk(-42); HAZE[0]=('#9a7484',220,.6,.6)
    else: w,*_=skyday(elev=40,rot=rot,cloud=.42,sun=5,scol=(1,.89,.68),seed=seed)
    return w
def pescadores3(night=False):
    reset(); w=coast(night,-124,26,3.1); HAZE[0]=HZ(night,'#cfd6d6',a=420,s=.6); h=sand(col=('#a88a62','#d6bd92')); sea(-.42,2.4,night,'#2a7484'); z=seat(h); rocks(120,(-9,9,-5,2.3),h,rock(),(.03,.24),5); hm=lambda X,Y:-10+fbm(X*.007+4,Y*.007,5,8)**1.5*90*np.clip((Y-380)/140,0,1); grid(-700,700,370,860,320,110,hm,earth('#8d8260','#a89a72','#6d7a4a',.5,.03))
    who('jreach' if False else 'jopen',-1.75,.05,56,z(-1.7,0),0,**JES); mark('jesus',(-1.75,.05,1.7))
    barca(2.1,3.0,-8,.56,night,-.42,False); zc=-.42+.56*1.09; who('pull',.55,.65,-66,z(.5,.6),3,tunic='#c9b78e',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95); mark('pedro',(.55,.6,1.6)); who('jspeak',1.45,.35,-70,z(1.4,.3),6,tunic='#a98f68',aba='#4e5a3a',haircol='#2a1a10',hd=.95); mark('andres',(1.45,.3,1.7))
    who('manB',1.25,2.55,-24,zc,2); who('kneelpray',2.45,2.5,-40,zc,7); red3(-.35,-.75,z,2.2,.9)
    who('sitting',3.75,.75,-54,z(3.7,.7)+.02,4,tunic='#d8ccb0',aba='#6a4a3a',haircol='#a39c90',hd=.95); boulder((3.85,1.0,z(3.8,1)+.18),(.45,.36,.30),rock('#7c7468','#b5ab98',1.1,.2),4,8,5,.35); red3(3.0,-.35,z,1.5,.7,20,9,2); 
    [who(n,x,y,rz,z(x,y),k) for n,x,y,rz,k in (('manC',-3.05,.55,58,1),('womA',-3.75,.2,62,2),('childA',-2.75,-.55,64,3))]; barca(-6.6,8.8,14,.56,night,-.5,True); barca(8.8,12,-14,.56,night,-.5,True)
    r=np.random.RandomState(4); pz=[simple(c,.22,.55) for c in ('#b9c4c9','#8fa3ad','#d0cdb8')]; lathe([(.001,0),(.22,0),(.32,.20),(.29,.20),(.001,.03)],(2.55,-.55,z(2.5,-.5)),ashlar('#8a6a38',.10,.035,.006,.35,var=.3),34)
    for i in range(22): o=lathe([(.001,-.15),(.02,-.11),(.042,-.02),(.04,.05),(.024,.10),(.012,.125),(.04,.17),(.001,.15)],(0,0,0),pz[i%3],10); o.data.transform(Matrix.Translation((2.55+r.normal(0,.10),-.55+r.normal(0,.08),z(2.5,-.5)+.19+.004*i))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(1.4,4,'X')@Matrix.Diagonal((.55,1,1,1)))
    if night: torchpole(-.75,1.3,z(-.7,1.3),1.8,120)
    frente(night,270,190); cam((.35,-8.2,1.65),(.35,0,1.28),41,8.8,6.3)
def roca3(night=False):
    reset(); HAZE[0]=HZ(night,'#9aa6b0','#1d2b4c',160,.75)
    w,*_=skyday(elev=16,rot=-136,cloud=.97,cs=.7,sun=1.4 if night else 3,scol=(.6,.72,1) if night else (1,.92,.8),grad=[(0,'#3f4a70' if night else '#aab2b6'),(.14,'#1c2648' if night else '#76818c'),(1,'#060a18' if night else '#2c3642')],ccol='#343f60' if night else '#8b949c',cdark='#0a1020' if night else '#363f4a',seed=6.1,cloudst=.9)
    rk=rock('#5f5a54','#a39a8c',1.1,.3); f=lambda X,Y:-1.35+3.3*np.exp(-(np.abs((X+1.65)/2.75)**3.2+np.abs((Y-2.4)/2.3)**3.2))+(fbm(X*.8,Y*.8,3,7,True)-.5)*.75*np.exp(-(((X+1.65)/3.2)**4+((Y-2.4)/2.8)**4))+(fbm(X*2.5,Y*2.5,5,5)-.5)*.10; grid(-6,3.2,-2.2,7,420,420,f,rk); z=seat(f)
    f2=lambda X,Y:-.95+.45*np.exp(-(((X-4.4)/2.2)**2+((Y-3.2)/2)**2))+(fbm(X*.6,Y*.6,3,6)-.5)*.2+1.6*np.clip((Y-12)/8,0,1); grid(-46,46,-9,60,360,320,f2,earth('#6a5a40','#9a8460','#4f5c34',.3,.8)); z2=seat(f2)
    # río crecido
    fl=lambda X,Y:-.62+.20*np.sin(X*1.3+Y*.9)*np.sin(Y*1.1-X*.4)+(fbm(X*.9,Y*1.2,4,6)-.5)*.34+(fbm(X*3,Y*3,6,4)-.5)*.10; grid(-46,46,-9,13,620,300,fl,water('#77765e' if not night else '#33404e',.16,2.4,.6,.09,(1,2,1))); fm=simple('#eef2f0',.7); r=np.random.RandomState(3)
    for i in range(420): a=r.uniform(0,6.283); q=r.uniform(.96,1.16); x,y=-1.65+3.0*q*math.cos(a),2.3+2.7*q*math.sin(a); s=r.uniform(.03,.11); boulder((x,y,float(fl(np.array(x),np.array(y)))+.06),(s*1.6,s*1.2,s*.6),fm,i%19,0,2,.5)
    # casa firme sobre la roca
    A_=ashlar('#d0b88c',.62,.30,.018,.5,var=.16); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16); hx,hy=-1.65,2.6; zz=1.90; box((hx,hy,zz+.98),(2.7,2.2,2.2),A_,.03); box((hx,hy,zz+2.14),(3.0,2.5,.16),plaster('#c9b48c'),.03); [box((hx+x,hy-1.18,zz+2.02),(.10,.4,.10),wd,.01) for x in np.arange(-1.2,1.3,.4)]; box((hx+.55,hy-1.12,zz+.78),(.72,.06,1.5),wd,.02); gl=simple('#e8a050',.9,0,'#ffb45a',6); box((hx-.62,hy-1.12,zz+1.25),(.52,.05,.52),gl,.01); [box((hx-.62+a,hy-1.15,zz+1.25+b),(.05 if a else .62,.06,.62 if a else .05),wd,.01) for a,b in ((-.29,0),(.29,0),(0,.29),(0,-.29),(.001,0))]; light('POINT',(hx-.62,hy-1.7,zz+1.25),e=70,col=(1,.66,.32),size=.2); mark('casa',(hx,hy-1.2,zz+1.2)); mark('ventana',(hx-.62,hy-1.15,zz+1.25))
    for i in range(3): box((hx+.55,hy-1.32-.26*i,zz-.10-.17*i),(.9,.3,.18),A_,.02)
    # casa sobre la arena que se derrumba
    hx,hy=4.25,3.0; pl=plaster('#b8a07a'); n0=set(bpy.context.scene.objects); box((-.75,0,.65),(1.1,1.8,1.9),A_,.03); box((.70,0,.35),(1.3,1.8,1.3),A_,.03); box((.05,0,1.55),(2.7,2.0,.14),pl,.03); box((.1,-.93,.7),(.6,.06,1.2),wd,.02)
    for o in bpy.context.scene.objects:
        if o not in n0 and o.type=='MESH': o.data.transform(Matrix.Translation((hx,hy,-.35))@Matrix.Rotation(.24,4,'Y')@Matrix.Rotation(.08,4,'X'))
    bloques([(hx+r.normal(.5,.9),hy-1+r.normal(0,.6),r.uniform(-.55,.9),*(r.uniform(.14,.36,3))) for _ in range(36)],A_,5); [lathe([(.05,-.8),(.05,.8)],(0,0,0),rock('#4a3020','#6a4a30',6,.2),8).data.transform(Matrix.Translation((x,y,-.45))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(1.4,4,'X')) for x,y,a in ((2.6,1.0,.5),(3.6,.4,1.6),(5.4,.9,2.3))]; mark('ruina',(hx,hy-1,.3))
    # palmeras dobladas y montes
    [palm3(x,y,q,-.2) for x,y,q in ((8.0,7,4.6),(-8.2,8,4.8))]; montes(('#5a5c50','#84847a','#4a5a3a'),.3,56,z0=-8)
    light('AREA',(-3,-7,5),(-1,1,1.4),340 if night else 900,(.72,.84,1) if night else (.94,.96,1),4); cam((.75,-10.6,2.5),(.75,0,1.92),36,12,6.3)
def simeon3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(mst=.3,low='#2a4877',high='#070e22')
    else: skyday(elev=46,rot=-64,st=.15,cloud=.3,sun=8,scol=(1,.88,.66),ang=.01)
    mb=ashlar('#d8c8a4',9,9,0,.8,plain=True,var=.03); st=ashlar('#c4ac80',1.4,.7,.014,.5,var=.1); gd=simple('#d2a138',.3,.95); fl=ashlar('#b8a078',1.0,1.0,.010,.55,axis='xy',var=.14); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.18; grid(-12,12,-9,14,2,2,lambda X,Y:X*0,fl); H=5.4
    [column(x,y,H,.36,mb,0,'ion',gd) for x in (-5.4,-2.7,2.7,5.4) for y in (3.4,6.8)]; box((-5.4,9.6,H/2),(7.4,.6,H),st,.02); box((5.4,9.6,H/2),(7.4,.6,H),st,.02); box((0,9.6,H-.5),(3.5,.6,1.0),st,.02); dr=ashlar('#a8782c',.8,.8,.02,.6,var=.05); P(dr.node_tree.nodes).inputs['Metallic'].default_value=.8; P(dr.node_tree.nodes).inputs['Roughness'].default_value=.35; [box((s*.88,9.4,2.2),(1.7,.14,4.4),dr,.02) for s in (-1,1)]; [box((s*7.4,2,H/2),(.5,16,H),st,.02) for s in (-1,1)]
    for i in range(3): box((0,8.3+.35*i,.09+.18*i),(7-.6*i,2.2-.5*i,.18),mb,.02)
    e=who('jopen',-.42,.20,34,0,0,tunic='#e8dcc0',aba='#3f4f78',belt='#c9962e',haircol='#d0c8bc',tone='#a8744c',hd=.95); mark('simeon',(-.42,.2,1.7)); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; a=e.matrix_world@Vector(c['wrist.L']); b=e.matrix_world@Vector(c['wrist.R'])
    # niño envuelto sobre un paño, en alto entre las manos de Simeón y María
    bx,by,bz=.18,-.10,1.20; sw=fabric('#f6efe0'); boulder((bx,by,bz),(.19,.095,.080),sw,4,0,5,.12); boulder((bx-.19,by-.07,bz+.05),(.066,.072,.072),skin('#c89470'),1,0,5,.05); boulder((bx-.205,by-.045,bz+.075),(.067,.064,.056),simple('#3a2416',.8),2,0,4,.05); mark('nino',(bx,by,bz)); light('POINT',(bx,by-.7,bz+.7),e=30,col=(1,.93,.74),size=.3); light('AREA',(bx-.6,-.6,5.2),(0,.1,1),170,(1,.94,.76),.9)
    who('womA' if False else 'womA',.78,.08,-58,0,1,tunic='#d9b8b0',veil='#2f5f8a',belt='#e6d8b8',haircol='#20130b',tone='#b98660',hd=.9); mark('maria',(.78,.1,1.5)); j=who('manA',1.65,.45,-52,0,2,tunic='#a98f68',aba='#5a4a3a',haircol='#2a1a10',hd=.95)
    jl=box((1.95,-.35,.16),(.42,.32,.30),ashlar('#8a6a38',.10,.035,.006,.35,var=.3),.02); [paloma((1.88+.14*k,-.35,.36),.26,20-50*k,.2) for k in range(2)]
    who('womA',-1.55,.35,52,0,3,tunic='#6a5a6a',veil='#d8ccb0',belt='#3a2a30',haircol='#d0c8bc',tone='#a8744c',hd=.95); mark('ana',(-1.55,.3,1.5))
    for n,x,y,rz,k in (('manC',-2.75,1.35,46,5),('jpray',-3.55,.55,58,8),('womA',-4.4,1.1,54,1),('publican',2.85,1.35,-46,9),('manC',3.75,.65,-58,7),('womA',4.55,1.25,-54,2),('raise',-.9,4.2,8,4),('manB',.9,4.4,-8,6),('childB',2.95,.25,-58,3)): who(n,x,y,rz,0,k)
    [brazier(x,2.4,0,1.35,200 if night else 60,1.1) for x in (-2.0,2.0)]
    light('AREA',(0,-7,3.7),(0,.3,1.1),290 if night else 330,(1,.80,.55) if night else (1,.93,.80),4); cam((0,-7.6,1.6),(0,0,1.40),41,8.3,6.3)
def viuda3(night=False):
    reset(); ciudad(night,seed=5.2); mb=ashlar('#d8c8a4',9,9,0,.8,plain=True,var=.03); st=ashlar('#cbb48a',1.4,.7,.014,.5,var=.12); gd=simple('#c9962e',.32,.95); fl=ashlar('#c0a67c',1.0,1.0,.010,.55,axis='xy',var=.16); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.30; grid(-16,16,-9,14,2,2,lambda X,Y:X*0,fl)
    box((0,4.9,2.6),(18,.5,5.2),st,.03); [column(x,3.3,4.9,.34,mb,0,'ion',mb) for x in (-6,-3,0,3,6)]; box((0,3.3,5.1),(18,.9,.5),mb,.03)
    # arcas de las ofrendas con boca de trompeta
    wd=ashlar('#6a4426',1.2,.3,.012,.5,var=.12)
    for i,x in enumerate((-3.6,-2.2,-.8,.6,2.0,3.4)): box((x,2.75 if i not in (2,3) else 1.15,.42),(.72,.58,.84),wd,.03); yy=2.75 if i not in(2,3) else 1.15; lathe([(.045,.84),(.05,.95),(.08,1.08),(.17,1.22),(.19,1.24),(.16,1.22),(.06,1.05),(.001,1.0)],(x,yy,0),gd,34); [box((x,yy-.30,q),(.76,.02,.05),gd,.004) for q in (.2,.64)]
    mark('arca',(-.8,1.1,1.2)); v=who('womA',-1.32,.42,58,0,1,tunic='#5a5058',veil='#4a424a',belt='#2a2428',haircol='#7a7068',tone='#a8744c',hd=.95) if False else who('debora',-1.45,.62,8,0,1,tunic='#5a5058',veil='#4a424a',belt='#2a2428',haircol='#7a7068',tone='#a8744c',hd=.95); v.scale=(-1,1,1); mark('viuda',(-1.45,.6,1.5)); bpy.context.view_layer.update(); c=bpy.data.collections[v['c']]; q=[v.matrix_world@Vector(c['wrist.'+k]) for k in 'LR']; q=max(q,key=lambda p:p.x); bz=simple('#b8702a',.3,.9); [lathe([(.001,0),(.022,0),(.022,.005),(.001,.005)],(q.x+.12+.03*k,q.y-.05,q.z-.06-.09*k),bz,14) for k in range(2)]; mark('moneda',(q.x+.12,q.y,q.z-.08)); light('POINT',(-1.3,-.6,2.0),e=24,col=(1,.9,.66),size=.3); light('AREA',(-2.2,-1.2,4.8),(-1.3,.5,1),70,(1,.93,.76),.8)
    r=who('jreach',1.55,.65,-62,0,2,tunic='#f0e2c0',aba='#6a2450',belt='#d2a138',haircol='#2a1a10',hd=.95); turbante(r,'#e8dcc0'); bpy.context.view_layer.update(); c=bpy.data.collections[r['c']]; w_=r.matrix_world@Vector(c['wrist.R']); boulder((w_.x-.10,w_.y-.05,w_.z-.10),(.09,.09,.11),fabric('#8a5a2a'),3,0,4,.3); 
    for x,y,rz,k,a in ((2.65,.95,-58,3,'#28406e'),(3.45,.45,-64,5,'#7a5a1a')): e=who('manC',x,y,rz,0,k,tunic='#f0e2c0',aba=a,belt='#d2a138'); turbante(e,'#d8b25a' if k==3 else '#e8dcc0')
    sb=ashlar('#7a5432',.3,9,.012,.45); box((-4.15,.95,.22),(.9,.55,.44),sb,.03); who('sitspeak',-4.0,.70,56,.05,0,**JES); mark('jesus',(-4.0,.7,1.4)); [who(n,x,y,rz,z_,k) for n,x,y,rz,z_,k in (('manC',-3.05,1.55,40,0,1),('kneelpray',-3.05,-.15,70,0,8),('manB',-4.9,1.55,52,0,3),('publican',-2.35,1.95,30,0,5))]
    for n,x,y,rz,k in (('womA',4.5,1.35,-54,2),('manC',.35,2.6,-4,7),('raise',5.2,.5,-60,4),('childA',4.05,-.45,-70,2)): who(n,x,y,rz,0,k)
    if night: [torchpole(x,2.6,0,2.2,120) for x in (-1.5,2.75)]
    frente(night,280,200); cam((-.35,-8.2,1.65),(-.35,0,1.45),41,8.9,6.3)
def bartimeo3(night=False):
    reset(); ciudad(night,seed=9.4,day='#d2cbb0'); h,z=campo(earth('#a88a60','#cfb488','#77783e',.10,.8),amp=.14,piedras=120,hier=500)
    A_=ashlar('#cbb288',.95,.42,.016,.5); C_1=plaster('#dac8a4'); wl=ashlar('#b8986a',1.2,.55,.02,.5,var=.18); box((6.6,5.4,2.6),(6.2,1.4,5.2),wl,.05); box((-.2,5.4,4.35),(3.0,1.4,1.7),wl,.05); box((-1.95,5.4,2.6),(1.2,1.4,5.2),wl,.05); box((2.4,5.4,2.6),(2.4,1.4,5.2),wl,.05); [box((x,4.9,5.5),(.7,.5,.65),wl,.03) for x in np.arange(-2.2,9.5,1.25)]; mark('jerico',(-.2,5,3)); [palm3(x,y,q,z(x,y)-.1) for x,y,q in ((-5.2,5.2,5.4),(-8.4,8,6.2),(-3.4,11,6.4),(-11,11,6),(9.6,4.0,5.6))]; [house(x,y,5,5,3.8,(A_,C_1)[i%2],.6,5-8*i,[(-1,2.6,.6,.8)]) for i,(x,y) in enumerate(((-.8,14),(-7,18)))]; montes(H=52)
    who('jspeak',.85,.10,-58,z(.8,.1),0,**JES); mark('jesus',(.85,.1,1.7)); e=who('pull',-.70,.0,66,z(-.7,0),1,tunic='#8f7a58',belt='#4a3826',haircol='#3a2c22',tone='#9a6440',hd=.95); mark('bartimeo',(-.75,0,1.6)); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; o=tubo3([(hp.x+.098*math.cos(a),hp.y+.022+.108*math.sin(a),hp.z+.058) for a in np.linspace(0,6.283,30)],lambda t:.020,fabric('#d8ccb0'),8); o.data.transform(e.matrix_world); ATT[0]=None
    # la capa que arrojó, su manto y la escudilla
    boulder((-1.75,-.35,z(-1.7,-.3)+.07),(.46,.30,.10),fabric('#6a5438'),5,0,5,.7); lathe([(.001,0),(.10,0),(.15,.07),(.14,.075),(.001,.03)],(-2.35,-.55,z(-2.3,-.5)),plaster('#a5633a'),28); o=lathe([(.016,-.7),(.02,.7)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),8); o.data.transform(Matrix.Translation((-1.55,-.85,z(-1.5,-.8)+.04))@Matrix.Rotation(.4,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    for n,x,y,rz,k in (('manC',1.85,.55,-56,1),('manB',2.55,.0,-64,3),('womA',3.15,.75,-58,2),('manC',3.85,.2,-64,7),('publican',2.35,1.5,-42,9),('womA',4.55,.85,-60,4),('manC',-1.95,.75,58,5),('womA',-2.75,.45,62,3),('publican',-3.5,.95,60,8),('manA',-4.25,.35,66,2),('raise',-.15,2.3,-6,6),('womA',-.55,2.0,12,1),('childA',1.55,-.65,-70,2),('childB',-3.05,-.45,66,1),('manB',1.35,2.35,-16,4)): who(n,x,y,rz,z(x,y),k)
    for i in range(10): x,y=-1.3+.28*i,3.6+.5*(i%3); who(('manA','womA','manC')[i%3],x,y,(-1)**i*10,z(x,y),i,lo=True)
    if night: torchpole(-1.35,1.6,z(-1.3,1.6),2,130); torchpole(3.2,1.7,z(3.2,1.7),2,130)
    frente(night,280,200); cam((.1,-7.9,1.6),(.1,0,1.42),41,8.6,6.3)
def adultera3(night=False):
    reset(); ciudad(night,seed=2.7); mb=ashlar('#d8c8a4',9,9,0,.8,plain=True,var=.03); st=ashlar('#cbb48a',1.4,.7,.014,.5,var=.12); fl=ashlar('#c4aa80',1.0,1.0,.012,.55,axis='xy',var=.16); grid(-20,20,-9,40,300,260,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.03,fl); box((0,8.4,2.7),(24,.5,5.4),st,.03); [column(x,6.6,5.0,.36,mb,0,'ion',mb) for x in np.arange(-10.5,11,3)]; box((0,6.6,5.25),(24,1.0,.5),mb,.03); box((0,7.6,5.6),(24,2.6,.2),plaster('#b0563a'),.03)
    du=earth('#c2a274','#d8be92','#a08a60',0,2); o=grid(-1.5,1.6,-1.1,.65,120,70,lambda X,Y:.006+.012*np.clip(1-((X)/1.5)**4-((Y+.2)/.9)**4,0,1)+.004*(fbm(X*4,Y*4,3,4)-.5),du)
    who('jwash',-.62,.05,62,0,0,**JES); mark('jesus',(-.62,.05,1.0)); lt=simple('#8a6a44',1); [tubo3([(-.05+.16*k+.045*math.cos(a*2+k),-.42+.10*math.sin(a+k*1.3),.022) for a in np.linspace(0,4.2,14)],lambda t:.008,lt,5) for k in range(5)]; mark('escribe',(.2,-.42,.02))
    e=who('womkneel',.95,.35,-58,0,1,tunic='#a8604a',veil='#d8c8a4',belt='#5a3a24',haircol='#2a1810',tone='#b98660',hd=.95); mark('mujer',(.95,.35,1.1)); light('AREA',(-.8,-1.8,4.6),(.2,.2,.7),120,(1,.93,.78),.9)
    rk=rock('#7c7468','#b5ab98',1.3,.2)
    for i,(n,x,y,rz,k,a) in enumerate((('manC',2.35,.65,-60,1,'#28406e'),('publican',3.05,.15,-66,2,'#6a2450'),('manC',3.35,1.15,-54,5,'#7a5a1a'),('manC',-2.45,.75,58,7,'#28406e'),('manC',-3.15,.2,64,3,'#5a2f1f'),('publican',-2.65,1.65,46,9,'#6a2450'),('manC',1.75,1.75,-34,4,'#4e5a3a'))): e=who(n,x,y,rz,0,k,tunic='#efe6d0',aba=a,belt='#c9a45c',haircol=('#8f887c','#2a1a10','#5a5048')[i%3]); (turbante(e,'#efe6d0','#efe6d0') if n=='manC' and i%2==0 else None)
    # los que se van, y las piedras que soltaron
    for n,x,y,rz,k in (('walk',4.35,.9,96,6),('walk',5.0,1.9,110,3),('walk',-4.3,1.2,-98,8),('walk',-4.9,.3,-90,2),('manB',.2,2.6,0,6),('womA',-.75,2.5,8,2),('manA',1.0,3.1,-8,5),('womA',-1.6,3.0,16,4)): who(n,x,y,rz,0,k)
    r=np.random.RandomState(5); [boulder((x,y,.07),(s,s*.85,s*.75),rk,i,0,4,.35) for i,(x,y,s) in enumerate(((2.05,-.35,.11),(2.5,-.55,.09),(2.95,-.45,.12),(3.75,-.1,.10),(-2.2,-.35,.11),(-2.75,-.5,.09),(-3.6,-.35,.12),(1.7,-.75,.08),(-1.75,-.75,.08),(4.1,.1,.09)))]
    if night: [torchpole(x,2.4,0,2.2,130) for x in (-2.0,2.75)]
    frente(night,280,200); cam((.1,-7.9,1.6),(.1,0,1.32),41,8.6,6.3)
def hermosa3(night=False):
    reset(); ciudad(night,seed=7.1); mb=ashlar('#dccca8',9,9,0,.8,plain=True,var=.03); st=ashlar('#cbb48a',1.4,.7,.014,.5,var=.12); bz=ashlar('#b8742c',.62,.62,.03,.5,var=.06); P(bz.node_tree.nodes).inputs['Metallic'].default_value=.85; P(bz.node_tree.nodes).inputs['Roughness'].default_value=.32; gd=simple('#d2a138',.28,.95); fl=ashlar('#c0a67c',1.0,1.0,.010,.55,axis='xy',var=.16); grid(-20,20,-9,40,2,2,lambda X,Y:X*0,fl)
    for i in range(5): box((0,3.6+.36*i,.09+.18*i),(8.6-.3*i,1.9-.1*i,.18),mb,.02)
    Y=6.0; zt=.9; box((-5.6,Y,3.6),(6.2,.8,7.2),st,.03); box((5.6,Y,3.6),(6.2,.8,7.2),st,.03); box((0,Y,6.6),(5.2,.8,1.4),st,.03); [column(s*2.55,Y-.75,5.0,.36,mb,zt,'ion',gd) for s in (-1,1)]; box((0,Y-.72,zt+5.2),(6.4,.9,.5),mb,.03); box((0,Y-1.18,zt+5.2),(6.2,.03,.26),gd,.01)
    for s in (-1,1): o=box((0,0,2.45),(1.9,.16,4.9),bz,.03); o.data.transform(Matrix.Translation((s*2.15,Y-.1,zt))@Matrix.Rotation(s*.95,4,'Z')@Matrix.Translation((-s*.95,0,0))); [boulder((s*(1.0+.28*k),Y-.85+.20*k,zt+1+1.1*j),(.09,.05,.09),gd,2,0,3,.05) for k in (0,2) for j in range(4)]
    mark('puerta',(0,Y-.3,zt+2.4)); light('POINT',(0,Y+2.2,zt+3),e=500 if not night else 300,col=(1,.88,.62),size=.8); box((0,Y+7,4),(9,.4,8),st,.02)
    e=who('jreach',-.85,.15,62,0,0,tunic='#c9b78e',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95); mark('pedro',(-.85,.15,1.7)); who('jspeak',-1.65,.65,56,0,1,tunic='#e0d2b0',aba='#7a4a2a',belt='#3a2416',haircol='#2a1a10',tone='#b07c52',hd=.6); mark('juan',(-1.65,.6,1.7))
    who('bowup',.35,-.10,-62,0,2,tunic='#8f7a58',belt='#4a3826',haircol='#20130b',tone='#9a6440',hd=.95); mark('cojo',(.35,-.1,1.1)); o=grid(-.7,.7,-.42,.42,40,24,lambda X,Y:.012*np.sin(X*9)*np.sin(Y*7)+.015,fabric('#8a5a3a','#d8c49a',7)); o.data.transform(Matrix.Translation((.95,-.15,.02))); lathe([(.001,0),(.10,0),(.15,.07),(.14,.075),(.001,.03)],(1.35,-.55,0),plaster('#a5633a'),28); [lathe([(.022,-.55),(.026,.5),(.05,.56)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),10).data.transform(Matrix.Translation((1.35+.12*k,.35,.04))@Matrix.Rotation(.5+.3*k,4,'Z')@Matrix.Rotation(1.5708,4,'Y')) for k in range(2)]; light('POINT',(-.2,-.8,1.7),e=20,col=(1,.9,.66),size=.3)
    for n,x,y,rz,k in (('manC',2.35,.65,-54,1),('womA',3.05,.25,-60,2),('publican',3.75,.85,-56,9),('manC',-2.75,.35,60,7),('womA',-3.45,.85,56,3),('raise',4.45,.35,-62,4),('manB',-4.2,.3,62,5),('womA',1.55,1.6,-30,4),('childA',2.35,-.35,-64,2),('manA',-.35,2.3,6,6),('womA',.65,2.5,-8,1)): who(n,x,y,rz,0,k)
    [who(n,x,y,rz,.09+.18*int((y-2.75)/.36)*(y>2.9)+(.0),k) for n,x,y,rz,k in ()]; [who(('manA','womA','manC')[i%3],-2.0+.55*i,5.05,176+(-1)**i*10,.9,i,lo=True) for i in range(8)]
    if night: [torchpole(x,2.6,0,2.4,150) for x in (-3.4,3.4)]
    frente(night,280,200); cam((.1,-8.2,1.75),(.1,0,1.72),40,9.0,6.3)
