from sc4 import *
def galilea(night,rot=-120,elev=24,seed=2.6,green=.5):
    HAZE[0]=('#a9bfd6' if not night else '#1b2d52',420,.7,.74 if not night else .5)
    if night: w=skynight(moon=(34,-130),mst=1.0,low='#2b487a',high='#070e22',stars=1.2)
    else: w,*_=skyday(elev=elev,rot=rot,st=.12,cloud=.5,sun=4.8,scol=(1,.85,.62),seed=seed)
    grid(-900,900,60,900,2,2,lambda X,Y:X*0-24,water('#2d6a86' if not night else '#0d2a44',.10,.12,.4,.4))
    hm=lambda X,Y:-30+fbm(X*.006+3,Y*.006,5,8)**1.5*120*np.clip((Y-640)/140,0,1); grid(-800,800,620,1000,320,90,hm,earth('#8d8260','#a89a72','#6d7a4a',.4,.03)); return w
def ladera(green=.5,seed=3,drop=9,y0=5):
    e=earth('#7d6a42','#a8925f','#6f7a34',green,.8); h=lambda X,Y:(fbm(X*.2+5,Y*.2,seed,6)-.5)*.75+(fbm(X*1.5,Y*1.5,7,4)-.5)*.10-np.clip((Y-y0)/30,0,1)**1.3*drop*2.4; grid(-46,46,-9,62,460,420,h,e); rocks(110,(-9,9,-5,8),h,rock('#84786a','#b9ab96',1.1,.15),(.03,.26),seed); grass(4200,(-11,11,-6,11),h,'#74803a',.15,seed+2,col2='#bfae62'); return h
def flores(h,n=420,cs=('#c8372e','#e8d9e8','#d9b23a')):
    r=np.random.RandomState(4); ms=[simple(c,.6) for c in cs]
    for m in ms:
        V=[];F=[]
        for _ in range(n//3):
            x,y=r.uniform(-9,9),r.uniform(-5,6); z=float(h(np.array(x),np.array(y)))+r.uniform(.07,.17); s=r.uniform(.012,.022); i=len(V); V+=[(x+s*math.cos(a),y+s*math.sin(a),z+(.006 if k%2 else 0)) for k,a in enumerate(np.linspace(0,5.24,6))]; F.append(tuple(range(i,i+6)))
        mesh('fl',V,F,m,False)
def doce(night=False):
    reset(); galilea(night,-122,22,2.6); h=ladera(.55,3); flores(h); z=seat(h); rk=rock('#84786a','#b9ab96',1.1,.15)
    boulder((-.25,.72,z(-.25,.7)+.22),(.62,.46,.30),rk,3,20,5,.45); zz=z(-.25,.35)
    who('sitspeak',-.25,.5,12,zz+.07,0,**JES)
    for n,x,y,r,k in [('kneelpray',-1.65,-.35,70,8),('bowup',-2.3,.55,62,2),('sitblind',-2.95,-.35,66,3),('manB',-3.3,1.1,58,5),('publican',-2.35,1.6,45,9),('sitblind',1.25,-.35,-66,6),('bowup',1.95,.4,-60,4),('sitblind',2.75,-.25,-68,1),('manC',2.7,1.3,-52,7),('kneelpray',3.5,.45,-70,0),('orator',4.25,1.2,-64,2),('manB',-4.35,.4,70,3)]: who('manA' if n=='orator' else n,x,y,r,z(x,y),k)
    tree((5.4,3.4,z(5.4,3.4)),4.4,3.4,7,leaves=60000,ls=.055,tw=.36,gnarl=.5,lw=.26)
    if night: x,y=.55,-.95; rocks(10,(x-.3,x+.3,y-.3,y+.3),h,rk,(.07,.12),9); [lathe([(.03,-.22),(.025,.22)],(0,0,0),simple('#2a1c12',.9),8).data.transform(Matrix.Translation((x,y,z(x,y)+.06))@Matrix.Rotation(k*.9,4,'Z')@Matrix.Rotation(1.35,4,'X')) for k in range(7)]; flame((x,y,z(x,y)+.07),.40,110); light('AREA',(-3,-7,4.5),(-.5,0,.8),190,(.66,.78,1),3)
    cam((-.05,-9.4,1.75),(0,0,1.42),44,9.6,6.3)
def oveja(M,mats,rng,down=False):
    w,f=mats; import bmesh
    def blob(c,s,m,amp,fr,det=4,seed=0):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=det,radius=1); off=Vector((seed*3.1,seed*1.7,seed))
        for v in bm.verts: d=v.co.normalized(); q=1+amp*(1-abs(mn.noise(d*fr+off))*2)+amp*.6*mn.noise(d*fr*2.2+off); v.co=Vector((d.x*s[0]*q,d.y*s[1]*q,d.z*s[2]*q))+Vector(c)
        me=bpy.data.meshes.new('ov'); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(m); me.transform(M); return link(bpy.data.objects.new('ov',me))
    sd=rng.randint(99); dz=-.39 if down else 0; blob((0,.03,.60+dz),(.19,.40,.20),w,.075,7,5,sd); blob((0,-.30,.72+dz),(.13,.16,.17),w,.08,6,4,sd+1); hz=rng.uniform(-.10,.10)+dz; blob((0,-.41,.80+dz+(hz-dz)*.6),(.10,.15,.135),w,.07,7,4,sd+5); blob((0,-.36,.73+dz),(.12,.15,.15),w,.07,7,4,sd+6)
    blob((0,-.52,.86+hz),(.066,.125,.075),f,.02,2,4,sd+2); blob((0,-.45,.915+hz),(.085,.085,.06),w,.10,7,4,sd+3); blob((0,-.625,.835+hz),(.045,.05,.042),f,.02,2,3,sd)
    for s in (-1,1): blob((s*.115,-.445,.875+hz),(.065,.022,.030),f,.0,1,3,sd)
    if not down:
        for sx in (-1,1):
            for yy in (-.22,.27): o=lathe([(.022,0),(.028,.04),(.020,.08),(.022,.24),(.05,.46)],(sx*.11,yy+rng.uniform(-.04,.04),0),f,12); o.data.transform(M)
def rebano(P_,h,seed=1):
    r=np.random.RandomState(seed); wo=fabric('#e6dcc6',weave=0); wo2=fabric('#d4c5a8',weave=0); fa=simple('#d8c4a4',.7); fb=simple('#4a3a2e',.7); z=seat(h)
    for i,(x,y,rz,s,dn) in enumerate(P_): oveja(Matrix.Translation((x,y,z(x,y)+.01))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4),((wo,wo2)[i%3==2],(fa,fb)[i%4==3]),r,dn)
def pastor(night=False):
    reset(); galilea(night,-124,20,4.4); h=ladera(.6,6); flores(h); z=seat(h)
    e=who('walk',-.85,.1,52,z(-.85,.1),0,**JES); staff(e,'R',1.8)
    r=np.random.RandomState(3); L=[(.15,-.45,-110,1,0),(.75,.55,-120,1.05,0),(1.45,-.35,-95,.98,0),(2.15,.75,-105,1.05,0),(2.55,-.75,-80,1,0),(3.25,.15,-100,1.02,0),(1.75,1.7,-120,1,0),(3.4,1.6,-95,1,0),(4.3,-.35,-90,1,0),(4.5,1.1,-110,1,0),(-2.15,-.45,75,1,0),(-2.75,.75,95,1.03,0),(-3.6,-.25,60,1,0),(.55,2.4,-60,1,0),(-1.65,1.75,40,1,0),(-4.4,.95,85,1,0),(-.15,-1.2,-150,.62,0),(-1.45,-1.05,130,.60,0),(1.15,-1.5,-70,1,1),(5.4,.2,-85,1,0),(2.6,3.1,-80,1,0),(-3.4,2.6,70,1,0)]
    rebano(L,h); tree((-5.3,3.8,z(-5.3,3.8)),4.6,3.5,5,leaves=60000,ls=.055,tw=.36,gnarl=.5,lw=.26)
    # aprisco de piedra al fondo
    rk=rock('#8a7c68','#b8a88c',1.2,.1); q=np.random.RandomState(2)
    for i in range(110): t=q.uniform(0,1); x=3.2+7*t; y=5.6+.5*math.sin(t*3); boulder((x,y,z(x,y)+q.uniform(.05,.85)),(q.uniform(.14,.26),.2,q.uniform(.10,.17)),rk,i,q.uniform(0,90),3,.4)
    if night: light('AREA',(-4,-6,4),(0,0,.6),160,(.66,.78,1),3); x,y=-1.95,-1.35; rocks(9,(x-.28,x+.28,y-.28,y+.28),h,rk,(.06,.11),9); flame((x,y,z(x,y)+.05),.38,90)
    cam((-.05,-9.2,1.35),(0,0,1.32),44,9.3,6.3)
def sinagoga(night=False):
    reset(); HAZE[0]=None
    if night: skynight(mst=0,low='#24406e',high='#070e22')
    else: skyday(elev=42,rot=-108,st=.15,cloud=.3,sun=8,scol=(1,.88,.68),ang=.008)
    bs=ashlar('#8f8674',.95,.44,.014,.5,var=.12); lm=ashlar('#d2bd94',9,9,0,.8,plain=True,var=.02); fl=ashlar('#a59a84',.85,.85,.014,.5,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.4; grid(-10,10,-10,9,2,2,lambda X,Y:X*0,fl)
    box((0,6.2,2.8),(16,.5,5.6),bs,.02); [box((7.0,y,2.8),(.5,16,5.6),bs,.02) for y in (0,)]; [box((-7.0,y,z_),(.5,d,hh),bs,.02) for y,d,z_,hh in ((-6,5,2.8,5.6),(-1.0,2.2,2.8,5.6),(4.4,3.8,2.8,5.6),(-2.8,1.6,1.4,2.8),(1.3,2.4,1.4,2.8),(-2.8,1.6,5.2,.9),(1.3,2.4,5.2,.9))]
    for x in (-4.1,-1.9,1.9,4.1): column(x,3.6,4.4,.27,lm,0,'ion')
    box((0,3.6,4.72),(15,.6,.5),lm,.03); wd=ashlar('#5f3f26',.3,9,.02,.4); [box((x,0,5.35),(.24,13,.3),wd,.02) for x in np.arange(-6.4,6.6,1.6)]; box((0,0,5.6),(15,14,.2),ashlar('#6a4a2e',.22,9,.01,.4,axis='xy'),.0)
    for i in range(2): box((0,5.5-.5*i,.22+.0*i+(.22 if i==0 else 0)),(13.4,.5,.44 if i else .88),lm,.02)
    # nicho para los rollos
    box((0,5.75,2.0),(1.7,.5,2.4),lm,.03); box((0,5.48,1.95),(1.2,.06,2.0),fabric('#3a2a5e'),.01); mesh('fr',[(-1.1,5.4,3.2),(1.1,5.4,3.2),(0,5.4,3.85),(-1.1,5.8,3.2),(1.1,5.8,3.2),(0,5.8,3.85)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],lm,False)
    box((-.3,1.1,.16),(3.0,2.0,.32),lm,.02)
    e=who('jread',-.45,.75,16,.33,0,**JES); scroll(e,.40,.44)
    for n,x,y,r,k,zz in [('manC',.75,1.35,-30,2,.33),('sitting',-3.0,4.75,10,3,.44),('sitting',-1.9,4.75,5,5,.44),('sitting',1.95,4.75,-8,7,.44),('sitting',3.05,4.75,-10,9,.44),('sitting',4.2,4.75,-14,1,.44),('bowup',-2.35,-.55,62,2,0),('sitblind',-3.3,.35,60,8,0),('manB',-4.35,-.35,66,6,0),('sitblind',-1.75,-1.55,115,4,0),('kneelpray',2.05,-.4,-66,1,0),('sitblind',2.85,.45,-60,0,0),('sitblind',1.6,-1.5,-112,5,0),('manA',3.95,-.15,-68,3,0),('manB',4.75,.85,-62,9,0),('bowup',3.3,-1.35,-95,7,0),('sitblind',-4.4,1.6,52,1,0)]: who(n,x,y,r,zz,k)
    gd=simple('#a8783a',.35,.9)
    for x in (-3.0,3.0):
        lathe([(.012,0),(.012,1.75)],(x,1.9,2.95),gd,8); lathe([(.02,-.05),(.26,.0),(.30,.05),(.27,.05),(.02,.02)],(x,1.9,2.9),gd,32); [lampobj((x+.24*math.cos(a),1.9+.24*math.sin(a),2.95),1.2,True,14 if night else 4,gd,math.degrees(a)+90) for a in (0.3,1.55,2.8,4.05,5.3)]
    light('AREA',(0,-7,4),(0,1,1),190 if night else 520,(1,.74,.46) if night else (1,.95,.88),5); mark('rollo',(-.4,.4,1.5))
    cam((0,-9.0,1.75),(0,0,1.62),42,9.2,6.3)
def ninos(night=False):
    reset(); HAZE[0]=('#b8c6d6' if not night else '#1a2a4e',230,.6,.7 if not night else .5)
    if night: skynight(moon=(42,-130),mst=1.2,low='#2a4877',high='#070e22')
    else: skyday(elev=32,rot=-122,st=.12,cloud=.42,sun=5,scol=(1,.86,.63),seed=8.1)
    h=lambda X,Y:(fbm(X*.35,Y*.35,5,5)-.5)*.16+(fbm(X*1.8,Y*1.8,7,4)-.5)*.05; grid(-20,20,-9,60,480,440,h,earth('#a58a60','#c8ac7c','#7c7a40',.12,1)); z=seat(h); A=ashlar('#c8ae82',.85,.40,.018,.5); C=plaster('#d6c19a'); D=plaster('#c9ae80')
    house(-6.6,6.0,6,5,3.4,C,1.3,8,[(-1.1,2.2,.5,.6)]); house(-1.4,10.5,5,5,3.8,A,None,-3,[(-.8,2.6,.5,.6),(1.0,2.6,.5,.6)]); house(5.9,6.8,6,5,3.6,D,-1.2,-7,[(1.2,2.4,.5,.6)]); house(11,15,6,6,4,C); house(-12,16,6,6,4.4,A)
    grass(420,(-9,9,-4,6),h,'#7c8040',.14,5,mask=lambda x,y:.25+.75*(abs(x)>3)); rk=rock('#8a7c68','#b8a88c',1.1,.15); rocks(60,(-8,8,-4,4),h,rk,(.03,.16),4)
    tree((2.2,3.7,z(2.2,3.7)),5.0,4.0,9,'#5b7034','#93a552',leaves=80000,ls=.062,tw=.36,gnarl=.38,lw=.5)
    box((.15,.72,.24+z(.15,.7)),(1.7,.55,.42),A,.04); who('sitspeak',.15,.42,-8,z(.15,.5)+.02,0,**JES)
    cs=['#d9b36a','#8fa6b8','#c98a6a','#a8b07a','#d8c8a8','#b87a7a','#8a9a8a']
    for i,(n,x,y,r,s) in enumerate([('childA',-.55,-.55,38,.98),('childB',.85,-.55,-40,1.0),('childsit',.15,-1.25,-172,.95),('childA',1.45,.15,-68,.86),('childB',-1.25,.05,64,.84),('childsit',-1.15,-1.15,140,.92),('childA',2.15,-.75,-70,1.0)]): who(n,x,y,r,z(x,y),i,s,tunic=cs[i],belt='#6b4a30',haircol=['#1d130c','#2f1d10','#15100c'][i%3])
    for n,x,y,r,k in [('womA',-2.05,.35,58,1),('womkneel',-1.95,-.75,70,3),('womA',2.75,.45,-60,4),('womkneel',2.95,-.55,-72,0),('manB',-3.1,.95,60,5),('manC',-3.95,.2,66,7),('womA',3.65,.95,-62,2),('publican',4.4,.2,-70,9),('manA',-4.7,1.1,64,3),('childB',3.35,-.2,-65,2)]: who(n,x,y,r,z(x,y),k)
    if night: torchpole(-2.6,1.7,z(-2.6,1.7),1.95,90); torchpole(3.15,1.6,z(3.15,1.6),1.95,90); light('AREA',(0,-5,3.4),(0,.3,.8),45,(1,.74,.46),2.5)
    cam((.1,-8.4,1.5),(.1,0,1.22),44,8.7,6.3)
def aposentoalto(night=False,orar=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.25,low='#2a4877',high='#070e22',stars=1.2)
    else: w=dusk(12); HAZE[0]=None
    pl=plaster('#b8966a'); st=ashlar('#bfa077',.8,.38,.014,.5); fl=ashlar('#8f7350',.75,.75,.014,.5,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.42; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl)
    for a,b in ((-9,-4.2),(-2.9,-.8),(.8,2.9),(4.2,9)): box(((a+b)/2,4.4,2.0),(b-a,.5,4.0),pl,.02)
    for a,b in ((-4.2,-2.9),(-.8,.8),(2.9,4.2)): box(((a+b)/2,4.4,.62),(b-a,.5,1.24),pl,.02); box(((a+b)/2,4.4,3.55),(b-a,.5,.9),pl,.02); box(((a+b)/2,4.3,1.27),(b-a+.2,.7,.08),st,.02); [box(((a+b)/2+s*((b-a)/2+.07),4.12,2.2),(.14,.12,1.9),st,.01) for s in(-1,1)]; box(((a+b)/2,4.12,3.17),(b-a+.4,.12,.18),st,.01)
    for x in (-6.6,6.6): box((x,0,2),(.4,14,4),pl,.02)
    wd=ashlar('#54371f',.32,9,.02,.4,var=.12); [box((x,0,3.72),(.24,12,.26),wd,.02) for x in np.arange(-6,6.4,1.5)]; box((0,0,3.92),(14,13,.12),ashlar('#6a4a2e',.24,9,.012,.4,axis='xy'),0)
    hm=lambda X,Y:-16+fbm(X*.02,Y*.02,12,7)*16; HAZE[0]=('#b98a86' if not night else '#22365e',200,.6,.6 if not night else .5); grid(-200,200,9,300,120,160,hm,earth('#8f7a50','#b89f6e','#6a6f3a',.4,.05)); r=np.random.RandomState(2); cs=[plaster('#c9b08a'),plaster('#b59a70')]; [box((x,yy,-7+hh/2),(s,s,hh),cs[i%2],0) for i in range(110) for x,yy,s,hh in [(r.uniform(-60,60),r.uniform(26,110),r.uniform(3,6),r.uniform(3,9.5))]]; HAZE[0]=None
    # mesa baja
    if orar:
        rg=fabric('#7a2f36','#c9a24c',5); box((0,.6,.012),(6.2,3.0,.02),rg,.005); clay=plaster('#a5633a')
        for i,(n,x,y,r) in enumerate([('raise',-.35,1.15,8),('womkneel',.75,.55,-22),('kneelpray',-1.35,.35,38),('kneelpray',1.75,.15,-48),('womA',-2.05,1.5,30),('raise',1.65,1.7,-26),('bow',-.25,-.45,55),('kneelpray',-2.65,.05,62),('womkneel',2.75,.45,-58),('manB',-3.05,1.6,42),('manA',2.75,1.85,-36),('raise',3.55,1.1,-48),('womkneel',-3.75,.55,64),('bow',1.05,-.75,-62),('publican',-1.15,2.3,18),('womA',.75,2.35,-10),('kneelpray',3.75,-.25,-74),('raise',-4.2,1.5,55),('publican',4.35,1.5,-55),('bowup',-1.75,-.75,80)]): who(n,x,y,r,0,i)
        for x,y in ((-4.9,2.6),(4.95,2.6)): lathe([(.2,0),(.16,.05),(.03,.12),(.025,1.25),(.05,1.3),(.13,1.35)],(x,y,0),simple('#a8783a',.35,.9),24); lampobj((x,y,1.37),1.9,True,60,clay,20)
        lathe([(.012,0),(.012,1.2)],(0,1.4,2.7),simple('#a8783a',.35,.9),8); lathe([(.02,-.05),(.26,0),(.30,.05),(.27,.05),(.02,.02)],(0,1.4,2.66),simple('#a8783a',.35,.9),32); [lampobj((.24*math.cos(a),1.4+.24*math.sin(a),2.71),1.3,True,16,clay,math.degrees(a)+90) for a in (.3,1.55,2.8,4.05,5.3)]
        light('AREA',(0,-5.5,3.2),(0,1,.9),120,(1,.74,.46),3.5); light('AREA',(0,1,3.5),(0,1,.6),70,(1,.78,.5),2.4); mark('luz',(0,1.4,2.7)); cam((0,-7.6,1.7),(0,.2,1.35),40,8.2,6.3); return
    tw=ashlar('#6a4426',2.6,.24,.008,.5,axis='xy'); box((0,.55,.60),(7.4,1.15,.08),tw,.02); [box((x,.55+s*.42,.28),(.10,.10,.56),tw,.01) for x in (-3.5,-1.2,1.2,3.5) for s in (-1,1)]; cl=fabric('#e2d6ba',weave=.5); grid(-3.5,3.5,-.05,1.15,150,30,lambda X,Y:.652-.20*np.clip((.02-Y)/.05,0,1)+.004*np.sin(X*9),cl)
    clay=plaster('#a5633a'); br=plaster('#b98246',.6); r=np.random.RandomState(6)
    for x in np.arange(-3.1,3.2,.62):
        lathe([(.001,.012),(.05,0),(.10,.02),(.115,.05),(.105,.045),(.05,.012),(.001,.016)],(x,.35+r.uniform(-.05,.05),.655),clay,28)
        if int(round((x+3.1)/.62))%2==0: lathe([(.001,.0),(.085,.0),(.10,.025),(.07,.05),(.001,.058)],(x+.26,.62,.655),br,24)
        else: lathe([(.03,0),(.012,.02),(.010,.05),(.04,.075),(.045,.12),(.040,.12),(.03,.08),(.001,.07)],(x+.27,.52,.655),clay,24)
    lathe([(.04,0),(.014,.02),(.012,.06),(.055,.09),(.062,.15),(.056,.15),(.04,.10),(.001,.09)],(.10,.36,.655),simple('#b98a3a',.3,.9),32); lathe([(.001,0),(.10,0),(.125,.03),(.085,.065),(.001,.075)],(-.28,.42,.655),br,28)
    for x in (-2.3,-.95,.95,2.3): lampobj((x,.78,.655),1.5,True,26 if night else 18,clay)
    lathe([(.07,0),(.15,.1),(.17,.24),(.12,.38),(.06,.46),(.075,.52),(.06,.52)],(3.35,.85,.655),clay,32)
    who('sitspeak',0,1.18,0,.06,0,**JES)
    k=0
    for n,x,y,rr in [('sitspeak',-.92,1.42,30),('sitting',-1.72,1.35,38),('sitting',-2.55,1.45,46),('manB',-3.25,1.8,45),('sitting',.95,1.42,-30),('sitspeak',1.78,1.35,-40),('sitting',2.6,1.45,-48),('manA',3.35,1.85,-45),('publican',-1.35,2.35,24),('manB',1.4,2.4,-24),('kneelpray',-4.15,.55,82)]:
        k+=1; who(n,x,y,rr,.06 if n.startswith('sit') else 0,k,haircol=['#1d130c','#33200f','#15100c','#5a5048'][k%4] if n=='sitting' else ['#1d130c','#33200f','#15100c','#2a1a10'][k%4])
    jt=lathe([(.10,0),(.22,.16),(.25,.36),(.18,.58),(.09,.68),(.11,.76),(.09,.76)],(-4.9,-.2,0),clay,36); lathe([(.001,.03),(.12,0),(.24,.09),(.26,.13),(.23,.12),(.001,.05)],(-4.2,-.75,0),simple('#a8783a',.35,.9),36); box((-3.95,-.55,.03),(.5,.3,.05),cl,.02,20)
    light('AREA',(0,-5.5,3.2),(0,1,.9),85 if night else 95,(1,.72,.44),3.5); light('AREA',(0,1.0,3.5),(0,1.2,.6),70,(1,.76,.46),2.4); mark('jesus',(0,1.18,1.25))
    cam((0,-7.2,1.75),(0,.2,1.28),40,8.2,6.3)
def pan(night=False):
    reset(); galilea(night,-122,20,6.6); h=ladera(.6,4,8,7); flores(h); z=seat(h)
    e=who('jbless',-.35,.25,18,z(-.35,.25)+.12,0,**JES); c=bpy.data.collections[e['c']]; bpy.context.view_layer.update(); br=plaster('#c08a4a',.6)
    m=(Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.12,-.05)); p=e.matrix_world@m; ATT[0]=e['ii']; lathe([(.001,0),(.10,0),(.125,.03),(.085,.065),(.001,.075)],tuple(p),br,28); ATT[0]=None
    bk=ashlar('#9a6f3e',.09,.045,.006,.45,var=.2)
    def cesta(x,y,s=1):
        zz=z(x,y); lathe([(.001,.02),(.17*s,.0),(.22*s,.14*s),(.25*s,.28*s),(.27*s,.29*s),(.23*s,.28*s),(.19*s,.12*s),(.001,.06)],(x,y,zz),bk,36); r=np.random.RandomState(int(x*10)+90)
        for i in range(8): a=r.uniform(0,6.28); q=r.uniform(0,.14)*s; o=lathe([(.001,0),(.07,0),(.088,.022),(.06,.046),(.001,.052)],(0,0,0),br,18); o.data.transform(Matrix.Translation((x+q*math.cos(a),y+q*math.sin(a),zz+(.22+.03*(i%3))*s))@Matrix.Rotation(r.uniform(-.4,.4),4,'X'))
    for x,y in ((.65,-.75),(-1.35,-.95),(1.45,-1.15)): cesta(x,y,1.05)
    fi=simple('#8a98a4',.25,.4); [lathe([(.001,-.13),(.018,-.09),(.030,-.02),(.022,.06),(.008,.10),(.028,.14)],(0,0,0),fi,14).data.transform(Matrix.Translation((-.45+.13*i,-1.05,z(-.45,-1.05)+.04))@Matrix.Rotation(.3+.2*i,4,'Z')@Matrix.Rotation(1.5708,4,'X')) for i in range(2)]
    for n,x,y,r,k in [('manB',-1.65,.75,45,5),('publican',1.05,.95,-40,9),('kneelpray',-2.35,-.15,66,8),('womkneel',1.95,-.05,-64,1),('childA',.75,.15,-60,2),('sitblind',2.75,-.7,-75,3),('womA',3.05,.65,-58,4),('sitblind',-3.15,-.75,72,6),('bowup',-3.35,.55,62,2),('sitblind',3.75,.15,-70,7),('womkneel',-4.15,-.05,68,3),('manC',4.4,.9,-62,2),('childsit',2.25,-1.3,-90,1),('raise',-4.6,1.0,58,4)]: who(n,x,y,r,z(x,y),k)
    # multitud en grupos ladera atrás
    r=np.random.RandomState(8); pool=['sitblind','bowup','womkneel','womA','manB','publican','sitblind','kneelpray','raise','childA']
    for gx0,gy,nn in ((-5.6,6.2,6),(-1.2,7.6,6),(3.4,6.4,6),(7.4,8.5,5)):
        for i in range(nn): a=i/nn*6.28; x,y=gx0+1.25*math.cos(a)+r.uniform(-.2,.2),gy+1.0*math.sin(a); who(pool[r.randint(10)],x,y,r.uniform(-60,60),z(x,y),r.randint(10),hd=.06,lo=True)
    if night: torchpole(-2.75,.85,z(-2.75,.85),1.95,100); torchpole(2.35,.95,z(2.35,.95),1.95,100); light('AREA',(0,-6,3.6),(0,0,.9),60,(1,.74,.46),3)
    cam((0,-9.0,1.95),(0,0,1.32),44,9.3,6.3)
