from sc9 import *
def monte_sinai(night,cx=6,cy=300,H=78,col=('#6a4a38','#a07a5a'),fuego=False,f0=60):
    r2=rock(*col,.035,.14); hs=lambda X,Y:-6+H*np.exp(-((np.abs(X-cx)/88)**1.7+((Y-cy)/80)**2)*1.15)*(.50+.85*fbm(X*.014,Y*.014,8,9,True))+(fbm(X*.05,Y*.05,3,6,True)-.5)*15*np.clip((Y-f0-50)/60,0,1); grid(-330,360,f0,500,560,360,hs,r2); return hs
def desierto(night,seed=3,col=('#8a6a4a','#b8956c')):
    h=lambda X,Y:(fbm(X*.22+2,Y*.22,seed,6)-.5)*.6+(fbm(X*1.4,Y*1.4,7,5)-.5)*.12; grid(-40,40,-9,90,460,440,h,earth(*col,'#6d6440',.03,.8)); rk=rock('#7a5a44','#a8825f',1.1,.2); rocks(200,(-10,10,-5,14),h,rk,(.03,.3),seed+2); return h
def dorado(o,rug=.24): o.data.materials.clear(); o.data.materials.append(simple('#d2a138',rug,.96))
def becerro_oro(x,y,z,rz,s):
    a=set(bpy.context.scene.objects); animal('buey',x,y,z,rz,s,'#d2a138',0)
    for o in list(bpy.context.scene.objects):
        if o not in a: dorado(o); o.name='idolo'
def losas(M,s=1,txt=True):
    st=rock('#b7ab98','#d8cebc',3,.08); ln=simple('#4a4036',.9)
    for a in (-1,1):
        V=[(-.19,0),(-.19,.44)]+[(-.19*math.cos(t),.44+.15*math.sin(t)) for t in np.linspace(0,math.pi,14)][1:-1]+[(.19,.44),(.19,0)]; n=len(V); W=[(x,-.03,z) for x,z in V]+[(x,.03,z) for x,z in V]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
        N=M@Matrix.Translation((a*.21,0,0))@Matrix.Rotation(a*.05,4,'Y')@Matrix.Scale(s,4); mesh('losa',W,F,st,False).data.transform(N)
        for i in range(5):
            for q in range(5): b=box((-.125+.062*q,-.033,.10+.082*i),(.034,.008,.026 if (i+q)%3 else .040),ln,0); b.data.transform(N); b.name='letra'
def zarza3(night=False):
    reset(); HAZE[0]=HZ(night,'#c9b8a4','#1f2947',260,.66)
    if night: w=skynight(moon=(24,-128),mst=.7,low='#2c4470',high='#070c1e',stars=1.4,milky=.7)
    else: w,*_=skyday(elev=16,rot=-128,cloud=.55,sun=4.0,scol=(1,.76,.5),grad=[(0,'#f0c08c'),(.10,'#d9b0a0'),(.34,'#8fa0c0'),(1,'#456094')],ccol='#ffdcc0',cdark='#9a8a98',seed=4.4)
    h0=desierto(night,3); monte_sinai(night,-30,260,50); z=seat(h0); rk=rock('#7a5a44','#a8825f',1.1,.25)
    bx,by=1.75,.75; zz=z(bx,by); boulder((bx+1.3,by+1.9,zz+.15),(1.2,.7,.7),rk,4,10,5,.5); boulder((bx-1.3,by+2.0,zz+.1),(.8,.6,.4),rk,8,10,5,.5); [boulder((bx+dx,by+dy,zz),(.2,.16,.11),rk,i,5,4,.5) for i,(dx,dy) in enumerate(((-.9,-.3),(.95,-.3)))]
    for i,(dx,s) in enumerate(((0,1),(-.38,.8),(.42,.85))): tree((bx+dx,by+.05*i,zz-.05),2.5*s,1.9*s,5+i,leaf='#6f8a3a',leaf2='#b0b858',bark='#4a3626',leaves=12000,ls=.05,tw=.45,gnarl=.9,lw=.3)
    r=np.random.RandomState(4)
    for i in range(21): a=r.uniform(-1.05,1.05); u=r.uniform(.05,1.0); flame((bx+a*(1-.35*u),by-.35+r.uniform(-.15,.3),zz+.45+1.35*u),r.uniform(.35,.62),1,light_=False)
    light('POINT',(bx,by-.5,zz+1.0),e=330 if night else 210,col=(1,.52,.18),size=.45); light('POINT',(bx,by+.7,zz+1.2),e=120,col=(1,.5,.16),size=.4); mark('zarza',(bx,by,zz+.95))
    who('kneelpray',-.95,-.10,68,z(-.95,-.1),0,tunic='#c9b48c',aba='#6d3a2a',haircol='#3a2c22',tone='#9a6846',hd=.95)
    so=simple('#5a3a24',.7); [boulder((-1.75+.22*i,-.75,z(-1.7,-.75)+.03),(.06,.14,.03),so,i,0,4,.2) for i in range(2)]; o=lathe([(.016,-.9),(.018,.3),(.024,.72),(.012,.82)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),12); o.data.transform(Matrix.Translation((-.35,-1.05,z(-.3,-1)+.05))@Matrix.Rotation(1.1,4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    rebano([(-3.0,.6,60,1,0),(-3.7,-.3,75,1,1),(-2.75,1.8,40,1,0),(-4.4,.9,65,1,0),(-3.6,2.4,85,1,1),(-5.2,-.1,58,1,0),(4.3,.1,-60,1,1)],h0)
    light('AREA',(-3,-7,3.6),(-.5,0,.8),70 if night else 150,(.8,.87,1) if night else (1,.9,.78),3)
    cam((0,-8.6,1.5),(.05,0,1.22),42,8.9,6.3)
def pascua3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22335a',a=260)
    if night: w=skynight(moon=(30,-126),mst=1.05,low='#2a4877',high='#070e22',stars=1.3); moon(w,(-.33,1,.17),.99986,5); glow(w,(-.33,1,.17),'#a9c4f2',300,.6)
    else: w=dusk(-34); HAZE[0]=('#a8808a',260,.6,.6)
    mark('luna',(-330,1000,170)); h=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.16+(fbm(X*2,Y*2,7,4)-.5)*.04; grid(-34,34,-9,70,400,360,h,earth('#8f7450','#b8996c','#6d6440',.06,.9)); z=seat(h); ad=ashlar('#a88a62',.62,.28,.02,.35,var=.16); pl=plaster('#b5966c'); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    # casa de adobe con la puerta abierta
    y0=1.6; x0=.55
    for a,b in ((-3.4,x0-.72),(x0+.72,4.9)): box(((a+b)/2,y0,1.5),(b-a,.42,3.0),ad,.03)
    box((x0,y0,2.72),(1.5,.42,.56),ad,.02); box((.75,y0+2.4,3.05),(8.7,5.2,.16),pl,.03); [box((x,y0-.35,2.86),(.12,.6,.12),wd,.02) for x in np.arange(-3.1,4.9,.62)]; box((.75,y0+4.8,1.5),(8.5,.3,3),pl,0); box((-3.4,y0+2.4,1.5),(.4,4.8,3),ad,.02); box((4.9,y0+2.4,1.5),(.4,4.8,3),ad,.02)
    for s in (-1,1): box((x0+s*.72,y0-.20,1.2),(.17,.20,2.4),wd,.015)
    box((x0,y0-.20,2.46),(1.75,.22,.20),wd,.015); bl=simple('#5a0f0c',.5)
    r=np.random.RandomState(3)
    for (cx,cz,w_,hh,n) in ((x0,2.46,1.5,.15,16),(x0-.72,1.75,.12,1.1,12),(x0+.72,1.75,.12,1.1,12)):
        for _ in range(n): o=boulder((cx+r.uniform(-.5,.5)*w_,y0-.312,cz+r.uniform(-.5,.5)*hh),(r.uniform(.02,.07) if w_>1 else r.uniform(.012,.03),.004,r.uniform(.012,.03) if w_>1 else r.uniform(.03,.09)),bl,int(r.randint(99)),0,3,.6)
    # adentro: mesa y familia
    box((x0+.05,y0+1.9,.62),(1.9,.8,.07),wd,.01); [box((x0+.05+a*.85,y0+1.9+b*.3,.3),(.07,.07,.6),wd,.01) for a in(-1,1) for b in(-1,1)]; [boulder((x0-.5+.42*i,y0+1.8,.68),(.16,.14,.035),plaster('#d0a868'),i,0,4,.3) for i in range(3)]; lampobj((x0+.2,y0+2.05,.66),2.0,True,60); light('POINT',(x0,y0+1.2,2.3),e=60,col=(1,.68,.34),size=.2)
    for n,x,y,rz,k in (('manC',-.05,2.5,14,7),('womA',.75,2.7,-6,3),('childB',.95,1.2,-10,2)): who(n,x0+x*.9,y0+y,rz,0,k)
    who('womA',x0+.28,y0+.35,-8,0,1,tunic='#b8805a',veil='#6a7a8a')
    e=who('raise',x0-1.12,y0-.75,150,z(0,0),0,tunic='#d6c49c',belt='#6b2f2a',haircol='#2a1a10',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w_=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.05,.07))); ATT[0]=e['ii']; q=np.random.RandomState(2)
    for i in range(26): d=Vector((q.normal(0,.35),q.normal(0,.35),1)).normalized(); o=lathe([(.004,0),(.003,.2),(.009,.27),(.001,.32)],(0,0,0),simple('#6f7f3f' if i%3 else '#7a2018',.8),5); o.data.transform(Matrix.Translation(w_)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    ATT[0]=None; lathe([(.001,.0),(.12,.0),(.17,.10),(.18,.16),(.165,.16),(.12,.03),(.001,.03)],(x0-1.75,y0-1.05,z(0,0)),plaster('#a5633a'),36); mesh('sg',[(x0-1.75+.16*math.cos(a),y0-1.05+.16*math.sin(a),z(0,0)+.12) for a in np.linspace(0,6.283,25)[:-1]],[tuple(range(24))],simple('#5a0f0c',.12))
    who('childA',x0-2.35,y0-1.35,115,z(-2,0),2); who('womA',-2.55,-.55,120,z(-2.5,-.5),4,tunic='#c9b48c',veil='#7a3b52'); rebano([(2.55,-.25,-70,.8,0),(3.3,.35,-40,.8,1)],h); who('manB',3.35,-.35,-150,z(3.3,-.3),5); 
    for x,y,s in ((-9,9,5),(-12.5,15,6),(9.5,7,5.4),(12,13,6.4)): palm3(x,y,s,z(x,y)-.1)
    for i,(x,y,w1) in enumerate(((-9,13,5),(-15,20,6),(-5.5,24,6),(9,19,6),(16,26,7),(2,34,7))): house(x,y,w1,4.5,3.1,ad,.4,6*(i%3-1),[(1.4,2.1,.5,.5)]); box((x+.4,y-2.29,1.05),(.9,.1,2.0),simple('#000000',1,0,'#ffae58',3.2),0)
    lampobj((x0+1.35,y0-.42,1.55),2.2,True,60); box((x0+1.35,y0-.32,1.50),(.36,.22,.05),wd,.01); torchpole(-3.75,.25,z(-3.7,.2),1.8,110); light('AREA',(-1,-7,3.6),(0,.5,1.2),110 if night else 130,(1,.80,.58),3)
    cam((-.25,-9.6,1.65),(-.25,0,1.62),42,10.6,6.3)
def becerro3(night=False):
    reset(); HAZE[0]=HZ(night,'#c4b09c','#241f33',300,.62)
    if night: skynight(moon=(28,-130),mst=.8,low='#2b3f68',high='#080c1c',stars=1)
    else: skyday(elev=26,rot=-124,cloud=.8,cs=.8,sun=4.6,scol=(1,.82,.58),seed=3.7,cdark='#5a5a66')
    h=desierto(night,5); hs=monte_sinai(night,-14,300,56); HAZE[0]=None; light('POINT',(-14,268,46),e=420000 if night else 200000,col=(1,.5,.18),size=6); mark('cumbre',(-14,300,45)); HAZE[0]=HZ(night,'#c4b09c','#241f33',300,.62); z=seat(h); st=rock('#8a7660','#b5a084',1.4,.25)
    for i in range(3): [boulder((.35+(-.75+.5*j)+.1*(i%2),1.0,z(.3,1)+.18+.32*i),(.32,.5,.20),st,i*5+j,0,4,.4) for j in range(4)]
    box((.35,1.0,z(.3,1)+1.10),(1.9,1.1,.12),st,.04); zb=z(.3,1)+1.16; becerro_oro(.35,1.05,zb,-72,.66); mark('oro',(.35,1,zb+.6)); light('AREA',(-1.2,-2.4,4.6),(.35,1,zb+.4),130,(1,.88,.66),.8)
    for i,(n,x,y,rz,k) in enumerate([('dance',-1.2,.1,20,0),('dance',2.1,-.1,-28,1),('raise',-2.05,.75,48,4),('dance',-.35,-.75,160,2),('bow',1.15,-.75,170,3),('womA',2.85,.65,-52,6),('manC',-1.05,1.65,28,7),('dance',3.3,-.85,-40,4),('raise',1.75,1.95,-30,9),('womA',-3.0,-.05,66,1),('raise',-2.9,1.5,40,2),('dance',-3.75,.75,30,5),('raise',.55,2.4,0,8),('manB',-1.95,2.5,20,5)]): who(n,x,y,rz,z(x,y),k)
    e=who('raise',4.55,1.0,-66,z(4.5,1)+.62,0,tunic='#d8cbae',aba='#6d3a2a',haircol='#b5aea3',belt='#6d3a2a',tone='#9a6846',hd=.95) if False else None
    boulder((4.05,1.45,z(4.0,1.4)+.05),(1.0,.8,.50),rock('#7a5a44','#a8825f',1.1,.25),6,15,5,.5); zz=z(4.0,1.4)+.48; e=who('raise',3.95,1.3,-58,zz,0,tunic='#d8cbae',belt='#6d3a2a',haircol='#b5aea3',tone='#9a6846',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w=e.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.06,.02))); ATT[0]=e['ii']; losas(Matrix.Translation(w)@Matrix.Rotation(math.radians(-20),4,'Z'),1.05); ATT[0]=None; mark('tablas',tuple(w))
    ms=[fabric(c,weave=.8) for c in ('#8a6a4a','#5a4636','#a3835c')]; [tent(x,y,rz,ms[i%3],z(x,y),s) for i,(x,y,rz,s) in enumerate(((-7.2,6.5,18,1.05),(-3.0,12,6,1.1),(6.5,9.5,-14,1.1),(3.6,16,-6,1.2),(-10,14,14,1.2),(11,16,-12,1.2)))]
    if night: brazier(-1.35,1.05,z(-1.3,1),1.15,150); brazier(1.95,1.05,z(1.9,1),1.15,150); light('AREA',(0,-7,4),(0,0,1.2),120,(1,.74,.46),3)
    else: brazier(-1.35,1.05,z(-1.3,1),1.15,15); light('AREA',(0,-7,4),(0,0,1.2),220,(1,.92,.8),4)
    cam((.35,-9.2,1.75),(.35,0,1.62),42,9.6,6.3)
def sinai3(night=False):
    reset(); HAZE[0]=HZ(night,'#a89c98','#1e2238',320,.62)
    if night: w,*_=skyday(elev=14,rot=-136,cloud=.96,cs=.7,sun=1.4,scol=(.6,.72,1),grad=[(0,'#4a3f58'),(.14,'#1c2440'),(1,'#060a16')],ccol='#343a58',cdark='#090d19',seed=6.1,cloudst=.85)
    else: w,*_=skyday(elev=22,rot=-130,cloud=.96,cs=.7,sun=3.8,scol=(1,.82,.58),grad=[(0,'#c99a78'),(.12,'#8a7a80'),(.4,'#4a5064'),(1,'#242a38')],ccol='#8a8288',cdark='#2c2c38',seed=6.1,cloudst=.85)
    glow(w,(.10,1,.17),'#ff9a45',30,.9 if night else .55)
    h=desierto(night,7); monte_sinai(night,30,300,62,('#5a4034','#94705a')); HAZE[0]=None; light('POINT',(30,264,52),e=700000 if night else 420000,col=(1,.48,.16),size=8); mark('cumbre',(30,300,50)); mark('falda',(20,280,26)); z=seat(h); HAZE[0]=HZ(night,'#a89c98','#1e2238',320,.62)
    rk=rock('#7a5a44','#a8825f',1.1,.25); boulder((-2.0,.5,z(-2,.5)+.05),(1.7,1.1,.62),rk,6,15,5,.45); boulder((-3.9,1.2,z(-3.9,1.2)+.3),(1.3,.9,1.0),rk,9,15,5,.5)
    e=who('jread',-1.95,.25,24,z(-2,.3)+.56,0,tunic='#d8cbae',aba='#6d3a2a',haircol='#b5aea3',belt='#6d3a2a',tone='#9a6846',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w_=e.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.10,-.36))); ATT[0]=e['ii']; losas(Matrix.Translation(w_)@Matrix.Rotation(math.radians(24),4,'Z')@Matrix.Rotation(-.22,4,'X'),.95); ATT[0]=None; mark('tablas',tuple(w_)); light('AREA',(-3.4,-3,4.6),(-1.95,.2,1.6),110,(1,.92,.76),.9)
    for i,(n,x,y,rz,k) in enumerate([('bow',.65,-.55,-118,1),('kneelpray',1.55,.25,-108,4),('raise',2.45,-.15,-104,6),('womkneel',.95,.95,-120,2),('manC',3.2,.65,-100,7),('womA',2.35,1.35,-110,3),('bow',2.0,-1.0,-110,5),('raise',4.1,-.2,-98,9),('kneelpray',3.3,-1.0,-100,8),('womA',4.75,.95,-98,1),('raise',3.75,1.9,-104,2),('childA',1.65,-.35,-112,3),('manB',5.4,.25,-96,5)]): who(n,x,y,rz,z(x,y),k)
    r=np.random.RandomState(8); ms=[fabric(c,weave=.8) for c in ('#8a6a4a','#5a4636','#a3835c')]; [tent(x,y,rz,ms[i%3],z(x,y),1.15) for i,(x,y,rz) in enumerate(((6.5,10,-14),(1.5,16,-4),(10,17,-10),(-4.5,20,8),(5.5,25,-6)))]
    [who(n,x,y,180+r.uniform(-14,14),z(x,y),i,lo=True) for i,(n,x,y) in enumerate((('raise',1.0,9),('manA',2.2,10.5),('womA',3.4,9.4),('raise',-.8,11.5),('manA',-2.2,10),('raise',4.6,12)))]
    if night: torchpole(-.55,.75,z(-.5,.7),1.8,110); torchpole(3.85,-1.3,z(3.8,-1.3),1.8,110); light('AREA',(1,-7,4),(0,0,1),120,(1,.76,.5),3)
    else: light('AREA',(1,-7,4),(0,0,1),240,(1,.9,.78),4)
    cam((.3,-9.0,1.75),(.3,0,1.66),41,9.4,6.3)
def amalec3(night=False):
    reset(); HAZE[0]=HZ(night,'#cdb49a','#26304e',240,.7)
    if night: w=dusk(-20); HAZE[0]=('#7a6070',240,.7,.6)
    else: w,*_=skyday(elev=30,rot=-122,cloud=.5,sun=5,scol=(1,.86,.62),seed=8.1)
    e_=earth('#8a6a4a','#b8956c','#6d6440',.05,.8); h=lambda X,Y:(fbm(X*.3+2,Y*.3,4,6)-.5)*.5+(fbm(X*1.4,Y*1.4,7,5)-.5)*.12-np.clip((Y-2.4)/9,0,1)**.8*4.2; grid(-46,46,-9,150,460,520,h,e_); rk=rock('#7a5a44','#a8825f',1.1,.25); rocks(220,(-10,10,-5,2.6),h,rk,(.03,.35),5); z=seat(h); hm=lambda X,Y:-12+fbm(X*.012+4,Y*.012,5,8,True)**1.4*46*np.clip((Y-110)/90,0,1); grid(-330,330,100,460,380,220,hm,rock('#7a5a48','#a88468',.04,.14))
    boulder((0,.62,z(0,.6)+.20),(.62,.46,.34),rk,3,20,5,.4); e=who('sitraise',0,.40,0,z(0,.4)+.07,0,tunic='#d8cbae',aba='#6d3a2a',haircol='#b5aea3',belt='#6d3a2a',tone='#9a6846',hd=.95); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.05,.08))); ATT[0]=e['ii']; o=lathe([(.016,-.75),(.018,.3),(.024,.72),(.03,.78),(.012,.82)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),12); o.data.transform(Matrix.Translation(w)@Matrix.Rotation(1.25,4,'Y')); ATT[0]=None; mark('moises',tuple(w))
    who('raise',-.92,.62,30,z(-.9,.6)-.12,0,tunic='#efe2c4',belt='#2f3b46',haircol='#8f887c',tone='#a06f4a',hd=.95); who('raise',.92,.62,-30,z(.9,.6)-.12,1,tunic='#b9a27a',belt='#4a3020',haircol='#2a1a10',tone='#9a6440',hd=.95)
    for n,x,y,rz,k in (('womA',-3.0,.6,120,3),('manC',3.0,.75,-150,7),('kneelpray',2.35,-.35,-160,4),('childA',-2.35,.05,140,2)): who(n,x,y,rz,z(x,y),k)
    r=np.random.RandomState(6)
    for i in range(18):
        x=-15+1.75*i+r.uniform(-.5,.5); y=18+r.uniform(-3,5); izq=i%2==0; guerrero(x,y,z(x,y),(80 if izq else -80)+r.uniform(-14,14),1.15,i,'#8d9096' if izq else '#6a4a2e',tun='#b89a68' if izq else '#5a2a22',lo=True,lanza=i%3!=0,escudo=i%3==0,grebas=False)
    mark('polvo',(0,20,-3.6)); light('AREA',(-3,-7,4),(0,0,1.2),200,(1,.9,.76) if not night else (1,.78,.56),4)
    if night: torchpole(-1.95,.95,z(-1.9,.9),1.8,110); torchpole(2.0,1.0,z(2,1),1.8,110)
    cam((0,-7.9,3.0),(0,0,1.45),41,8.2,6.3)
def moisesnilo3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfd3c6',a=300,s=.7)
    if night: w=dusk(-40); HAZE[0]=('#a07a84',300,.6,.6)
    else: w,*_=skyday(elev=34,rot=-126,cloud=.4,sun=5,scol=(1,.9,.7),seed=4.9)
    f=lambda X,Y:.12-1.2*np.clip((Y-.55-.35*np.sin(X*.7))/1.1,0,1)**.8+1.5*np.clip((Y-34)/6,0,1)+(fbm(X*.5,Y*.5,3,6)-.5)*.20+(fbm(X*1.8,Y*1.8,7,4)-.5)*.06; grid(-60,60,-9,90,420,460,f,earth('#8d7650','#c0a878','#66763a',.35,.7)); z=seat(f); grid(-60,60,.2,40,460,260,lambda X,Y:-.16+(fbm(X*.6,Y*1.5,4,5)-.5)*.05,water('#3a6a5c' if not night else '#2a3f58',.05,2.2,.4,.06,(1,2,1)))
    grass(2300,(-10,10,-6,-.1),f,'#6f8438',.12,5,col2='#b0ac58'); juncos([(-4.6,1.5,-.3,.55),(-3.5,2.4,-.4,.6),(4.7,1.4,-.3,.6),(3.7,2.6,-.5,.6),(5.9,1.9,-.4,.6),(-6.0,2.0,-.4,.6),(1.9,3.3,-.6,.5),(-1.4,3.7,-.6,.5)],95,2.0); juncos([(-2.6,-1.75,0,.35),(3.4,-1.9,0,.35)],60,1.1,9)
    st=plaster('#c9b08a'); 
    for x,y,s in ((-95,520,42),(-10,600,54),(66,680,48)): mesh('pir',[(x-s,y-s,1),(x+s,y-s,1),(x+s,y+s,1),(x-s,y+s,1),(x,y,s*1.15)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],st,False)
    ms=ashlar('#cdb084',2,1,.02,.6); [box((x,44,3.6),(3.6,3.2,6.6),ms,.1) for x in (12,18)]; box((15,44.6,3),(4,1.6,5),ms,.05); [egcol(20.5+1.8*i,43,4.6,.42,(st,plaster('#7a9a6a'),st)) for i in range(4)]; [palm3(x,y,s,1.2) for x,y,s in ((-14,37,4.2),(-9.5,41,5),(3,39,4.4),(7.5,44,5.2),(24,40,5),(-22,43,5))]
    palm3(-7.0,-.2,4.0,z(-7,-.2)-.1)
    # canastilla y niño
    cx,cy=.50,.72; bk=ashlar('#8a6a38',.10,.035,.006,.35,var=.3); o=lathe([(.001,-.08),(.24,-.08),(.33,.05),(.36,.18),(.33,.18),(.30,.05),(.22,-.05),(.001,-.05)],(0,0,0),bk,44); o.data.transform(Matrix.Translation((cx,cy,.06))@Matrix.Diagonal((1.35,.85,1,1))); sw=fabric('#efe6d0'); boulder((cx+.05,cy,.17),(.26,.13,.09),sw,4,0,5,.2); boulder((cx-.24,cy-.01,.23),(.066,.066,.066),skin('#b8805a'),1,0,5,.05); mark('nino',(cx,cy,.1))
    e=who('womkneel',-.30,.05,146,z(-.3,.05),0,tunic='#f2ece0',veil='#f0e6cf',belt='#c9962e',haircol='#0f0a08',tone='#a8704a',hd=.95) if False else who('jose',-.42,.12,124,z(-.4,.1),0,tunic='#f2ece0',belt='#c9962e',haircol='#0f0a08',tone='#a8704a',hd=1) if False else who('womA',-.42,.10,118,z(-.4,.1),0,tunic='#f4eee0',veil='#e8d8ac',belt='#c9962e',haircol='#0f0a08',tone='#a8704a',hd=.95); crown(e,'#d2a138')
    who('womkneelb',1.55,.05,-128,z(1.5,.05),1,tunic='#d8c8a4',veil='#4f8a86',haircol='#0f0a08',tone='#8a5a3a'); who('womA',-1.65,-.35,112,z(-1.6,-.3),2,tunic='#cfe0d8',veil='#8a4a3a'); who('womA',2.65,-.45,-120,z(2.6,-.4),3,tunic='#e0d0a8',veil='#5a6a8a'); who('womA',-2.55,.05,100,z(-2.5,0),5,tunic='#d8c8b8',veil='#b98a3a')
    who('childB',3.75,.55,-112,z(3.7,.5),0,tunic='#a8704a',s=1.05)
    if night: torchpole(-1.95,.55,z(-1.9,.5),1.8,100); light('AREA',(0,-7,3.6),(0,0,.9),120,(1,.8,.6),3)
    else: light('AREA',(0,-7,3.6),(0,0,.9),260,(1,.95,.86),4)
    cam((.2,-8.2,1.6),(.2,0,1.22),41,8.5,6.3)
def faraon3(night=False):
    reset(); HAZE[0]=None; H=5.4
    if night: skynight(mst=.0,low='#2a4a7c',high='#0a1230')
    else: skyday(elev=38,rot=-62,st=.16,cloud=.3,sun=9,scol=(1,.86,.64),ang=.008)
    sd='#d2b27a'; B=[(0,'#b4925e'),(.10,'#2b5f86'),(.13,sd),(.32,'#2f6f73'),(.335,'#e0c48c'),(.35,'#a8472f'),(.365,sd),(.56,'#2b5f86'),(.575,'#e0c48c'),(.59,'#a8472f'),(.61,sd),(.70,'#c9962e'),(.72,'#a8472f'),(.74,'#2f6f73')]
    ms=(egmat(B,sd,H),egmat([(0,'#2f6f73'),(.80,'#d9b04a'),(.83,'#2b5f86'),(.90,'#a8472f'),(.93,'#d9b04a')],sd,H),plaster(sd)); fl=ashlar('#8f7a5e',1.2,1.2,.008,.6,axis='xy',var=.07); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.20; grid(-14,14,-9,14,2,2,lambda X,Y:X*0,fl)
    for x in (-5.4,-2.5,5.2,8.0):
        for y in ((3.4,6.6) if x!=5.2 else (6.6,)): egcol(x,y,H,.46,ms)
    wm=egmat([(0,'#7a3f2e'),(.18,'#d9b04a'),(.195,'#2b5f86'),(.21,'#d6b888'),(.74,'#2b5f86'),(.755,'#d9b04a'),(.77,'#a8472f'),(.79,'#d9b04a'),(.80,'#2f6f73')],sd,H); box((0,9,H/2),(18,.6,H),wm,.02); [box((-9,y,H/2),(.7,1.5,H),wm,.02) for y in (-7,-3.8,-.6,2.6,5.8,9)]; box((-9,2,H-.4),(.7,16,.8),wm,0); box((9.4,2,H/2),(.6,14,H),wm,0); box((0,2,H+.2),(19,18,.4),plaster('#7a5c3c'),0)
    # frisos: figuras sencillas de papiro y disco
    gd=simple('#d2a138',.3,.95)
    for i in range(3): box((2.9,2.5+.18*i,.11+.22*i),(3.6-.45*i,3.0-.5*i,.22),ms[2] if i%2 else plaster('#b8443a' if False else '#c0a070'),.02)
    zt=.66; th=simple('#b8862e',.3,.9); rd=fabric('#8a2f28'); lp=simple('#2b5f86',.35)
    box((3.05,2.95,zt+.42),(.92,.78,.10),th,.02); box((3.05,2.92,zt+.49),(.82,.70,.07),rd,.03); box((3.05,3.32,zt+1.05),(.92,.09,1.35),th,.03); box((3.05,3.26,zt+1.0),(.74,.04,1.1),lp,.02); [box((3.05+a*.42,2.95+b*.32,zt+.2),(.10,.10,.42),th,.02) for a in(-1,1) for b in(-1,1)]; [box((3.05+a*.45,2.88,zt+.78),(.08,.70,.08),th,.02) for a in (-1,1)]
    e=who('sitking',3.05,2.80,-34,zt+.05,0,tunic='#f2ece0',belt='#c9962e',haircol='#0c0908',tone='#9a6440',hd=.4); crown(e,'#d2a138'); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']
    nm=egmat([(0,'#d9b04a')],sd,1); V=[];F=[];n=26
    for i in range(n):
        a=math.pi*(-.10+1.20*i/(n-1)); 
        for k in range(12): t=k/11; rr=.118+.075*math.sin(min(t*1.4,1)*1.57); zz=.205-.36*t; V.append((hp.x+rr*math.cos(a)*(1.0 if t>.2 else .6+2*t),hp.y+.02+(.115+.02*t)*math.sin(a),hp.z+zz*(1)))
    F=[(i*12+k,(i+1)*12+k,(i+1)*12+k+1,i*12+k+1) for i in range(n-1) for k in range(11)]; o=mesh('neme',V,F,ashlar('#d9b04a',9,.028,.010,.12,var=.0)); o.modifiers.new('s','SOLIDIFY').thickness=.008; o.data.transform(e.matrix_world); ATT[0]=None; mark('faraon',(3.05,2.8,zt+1.5))
    e=who('raise' if False else 'orator',-1.05,.15,66,0,0,tunic='#d8cbae',aba='#6d3a2a',haircol='#8f887c',belt='#6d3a2a',tone='#9a6846',hd=.95); staff(e,'L',1.9); who('jspeak',-.25,1.0,58,0,1,tunic='#efe2c4',aba='#4a5a6a',belt='#2f3b46',haircol='#a39c90',tone='#a06f4a',hd=.95)
    for x,y,rz,k in ((1.35,3.1,-20,0),(4.75,3.0,-46,1),(-3.6,1.5,70,2)): g=guerrero(x,y,0,rz,1.02,k,'#a8803a',tun='#f0e6d0',escudo=(k!=0),tone='#8a5a3a',grebas=False)
    for n,x,y,rz,k,t in (('jose',4.6,1.35,-62,1,'#f2ece0'),('jose',5.35,.55,-68,2,'#efe6d2'),('publican',1.0,4.6,-12,3,'#f0e8d8'),('manC',-4.5,.4,72,7,'#efe2c4'),('jose',-2.6,3.9,40,5,'#f2ece0')): who(n,x,y,rz,0,k,tunic=t,haircol='#0c0908',tone='#9a6440')
    brazier(1.05,1.55,0,1.2,190 if night else 40,1.1); brazier(5.0,2.0,0,1.2,190 if night else 40,1.1); brazier(-3.0,2.5,0,1.2,190 if night else 30,1.1)
    if night: light('AREA',(-.5,-6,3.8),(.5,1,1.2),260,(1,.72,.42),4)
    else: light('AREA',(-7.5,-3,4.2),(1,1,1),300,(1,.88,.7),4); light('AREA',(0,-7,3.6),(.5,1,1.2),260,(1,.92,.82),5)
    cam((.55,-8.8,1.75),(.55,.4,1.55),41,9.8,6.3)
