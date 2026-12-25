from sc2 import *
def dusk(rot=-100,**k): 
    w=skynight(moon=(8,rot),mst=3.4,mcol=(1,.62,.36),low='#8a7ba8',high='#1b2c5e',glow='#f7a868',stars=.25,amb=1.25,**k); glow(w,(math.sin(math.radians(rot)),math.cos(math.radians(rot)),.05),'#ff9a55',6,.6); return w
def portico(x0,x1,y,H,n,m,mr,axis='x',z=0,r=.24,roofw=2.6,back=1):
    for i in range(n):
        t=x0+(x1-x0)*i/(n-1); c=(t,y) if axis=='x' else (y,t); column(c[0],c[1],H,r,m,z,'ion')
    L=abs(x1-x0)+1.0; mx=(x0+x1)/2
    for dz,h,w in ((.22,.44,.6),(.56,.24,.8)):
        box((mx,y,z+H+dz) if axis=='x' else (y,mx,z+H+dz),(L,w,h) if axis=='x' else (w,L,h),m,.03)
    c=(mx,y+back*roofw/2) if axis=='x' else (y+back*roofw/2,mx); box((*c,z+H+.76),(L+.4,roofw+1,.16) if axis=='x' else (roofw+1,L+.4,.16),mr,.02)
def betesda(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(40,-128),mst=1.5,low='#294775',high='#070e22')
    else: skyday(elev=38,rot=-128,st=.13,cloud=.42,sun=5.2,scol=(1,.9,.74),seed=2.4)
    ms=ashlar('#d2bd94',9,9,.0,.8,plain=True,var=.02); mr=plaster('#a8674a'); wl=ashlar('#c9b086',1.2,.5,.012,.55)
    fl=ashlar('#c2ac84',1.1,1.1,.012,.55,axis='xy',var=.08); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.55
    # losa con hueco del estanque: x -2.2..5.6 , y 1.6..6.2
    for (x0,x1,y0,y1) in ((-14,14,-9,1.5),(-14,-2.6,1.5,6.4),(6.2,14,1.5,6.4),(-14,14,6.4,16)): box(((x0+x1)/2,(y0+y1)/2,-.25),(x1-x0,y1-y0,.5),fl,.015)
    for i in range(3): q=.28*(i+1); box((1.8,1.5+q/2,-.18*(i+1)-.3),(8.8,q,.6),fl,.015); box((1.8,6.4-q/2,-.18*(i+1)-.3),(8.8,q,.6),fl,.015)
    for x in (-2.6,6.2): box((x+(.15 if x<0 else -.15),3.95,-.9),(.3,4.9,1.4),fl,.01)
    grid(-2.6,6.2,1.5,6.4,2,2,lambda X,Y:X*0-.30,water('#1f5a5c' if not night else '#0e2a3c',.04,1.7,.30,.05))
    portico(-6.2,7.8,7.2,3.5,8,ms,mr,'x',0,.25,3,1); box((0,10.2,2.2),(20,.5,4.4),wl,.02); portico(1.8,9.0,-4.6,3.5,4,ms,mr,'y',0,.27,3,-1); box((-7.9,4,2.2),(.5,16,4.4),wl,.02)
    HAZE[0]=('#b4c4d6' if not night else '#1b2b4e',300,.6,.7 if not night else .5)
    box((6,34,3.5),(46,3,11),ashlar('#cdb58c',1.6,.7,.012,.55),.05); [box((x,33.8,9.5),(1.5,3.4,1.3),ashlar('#cdb58c',1.6,.7),.05) for x in np.arange(-15,30,2.8)]; box((15,36,7),(8,8,21),ashlar('#d2bb92',1.6,.7),.05); HAZE[0]=None
    mt=fabric('#7a5a3c','#a8875c',None); b=box((-.02,-.35,.02),(1.9,.85,.035),mt,.015,8)
    who('recline',.42,-.35,-66,.035,3,tunic='#a08a68',belt='#5a4230',hd=.9)
    who('jspeak',-1.45,-.25,48,0,0,**JES)
    for n,x,y,r,k,z in [('sitblind',3.2,.35,-35,6,0),('womA',4.1,.75,-55,1,0),('womsleep',-3.3,1.6,30,4,0),('manC',-4.0,.4,62,5,0),('publican',-4.9,1.4,70,9,0),('bow',2.6,7.5,10,3,0),('manB',4.6,7.6,-20,6,0),('sitblind',.7,7.9,0,8,0),('womA',-1.0,7.8,15,4,0),('kneelpray',6.9,3.8,-90,7,0),('manC',5.1,-.55,-70,2,0)]: who(n,x,y,r,z,k,haircol='#8f887c' if n=='manC' else '#1d130c')
    if night: brazier(-2.75,-.05,0,1.1,110); brazier(2.35,.95,0,1.1,90)
    mark('agua',(1.8,2.6,-.3))
    cam((.1,-9.6,1.9),(.1,0,1.45),44,9.5,6.3)
def house(x,y,w,d,h,m,door=None,rz=0,win=(),wood=None):
    o=box((x,y,h/2),(w,d,h),m,.05,rz); M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rz),4,'Z'); dk=simple('#140e0a',.9)
    for s in (-1,1):
        q=box((0,s*d/2*.97,h+.16),(w,.22,.36),m,.04); q.data.transform(M); q=box((s*w/2*.97,0,h+.16),(.22,d,.36),m,.04); q.data.transform(M)
    for (wx,wz,ww,wh) in win: q=box((wx,-d/2-.0,wz),(ww,.06,wh),dk,.0); q.data.transform(M); q=box((wx,-d/2-.04,wz-wh/2-.05),(ww+.25,.16,.1),m,.02); q.data.transform(M)
    if door: q=box((door,-d/2,1.05),(1.0,.06,2.1),wood or simple('#4a3220',.8),.0); q.data.transform(M); q=box((door,-d/2-.05,2.2),(1.4,.22,.24),m,.03); q.data.transform(M)
def ciego(night=False):
    reset(); HAZE[0]=('#b8c6d6' if not night else '#1a2a4e',230,.6,.7 if not night else .5)
    if night: skynight(moon=(44,-130),mst=1.4,low='#2a4877',high='#070e22')
    else: skyday(elev=36,rot=-118,st=.12,cloud=.4,sun=5.2,scol=(1,.87,.66),seed=6.1)
    fl=ashlar('#b49c74',.9,.62,.02,.45,axis='xy',var=.14); grid(-14,14,-9,60,560,520,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.07+np.clip(Y-6,0,99)*.055,fl)
    A=ashlar('#c8ae82',.95,.42,.016,.5); B=ashlar('#d4bd94',.8,.36,.016,.5); C=plaster('#d9c7a2')
    house(-7.4,3.4,6,6,4.6,A,1.6,8,[(-.6,3.2,.55,.7)]); house(-5.7,11,5,6,6.2,C,.8,4,[(1.2,4.3,.5,.7),(-.8,4.3,.5,.7)]); house(7.3,3.7,6.2,6,5.0,B,-1.7,-9,[(.4,3.5,.55,.75)]); house(6.3,11,5,6,6.6,A,-1,-5,[(-1.4,4.7,.5,.7),(.4,4.7,.5,.7)])
    # arco de piedra
    V=[];F=[]; R,T,D=2.25,.62,1.1; n=28
    for i in range(n+1):
        a=math.pi*i/n
        for (rr,yy) in ((R,7.2),(R+T,7.2),(R+T,7.2+D),(R,7.2+D)): V.append((rr*math.cos(a),yy,2.35+rr*math.sin(a)))
    for i in range(n):
        for k in range(4): F.append((i*4+k,i*4+(k+1)%4,i*4+4+(k+1)%4,i*4+4+k))
    mesh('arco',V,F,ashlar('#cdb48a',.7,.4,.016,.5),False); [box((s*(R+T/2),7.75,1.17),(T+.1,D+.1,2.4),B,.03) for s in (-1,1)]
    XX=np.linspace(-3.2,3.2,2)
    # templo al fondo
    gm=ashlar('#e6dcc4',2.2,1.0,.01,.75,var=.05); gd=simple('#d9a93a',.3,.9); haze(gd); TY=300; box((0,TY,14),(150,40,17),gm,.1); box((0,TY,30),(30,30,18),gm,.1); box((0,TY-15.4,30),(6,.6,13),simple('#4a2f1a',.6),.05); box((0,TY-15.2,39),(30.4,.8,1.6),gd,.05); [box((x,TY-15.6,30),(2.0,1.2,17),gd if abs(x)<8 else gm,.1) for x in (-12,-6,6,12)]; [box((x,TY-20,19),(1.6,1.6,7),gm,.1) for x in np.arange(-70,71,5)]
    who('jreach',-.95,.12,68,0.02,0,**JES); who('sitblind',.35,-.05,-72,0.02,3,tunic='#8f7a5c',belt='#54402c',hd=.9)
    stf=lathe([(.016,0),(.013,1.25)],(0,0,0),simple('#6b4a2c',.8),10); stf.data.transform(Matrix.Translation((.15,-.95,.05))@Matrix.Rotation(1.52,4,'Y')@Matrix.Rotation(0,4,'X'))
    lathe([(.001,.02),(.06,.0),(.10,.045),(.105,.06),(.09,.055),(.05,.02),(.001,.018)],(1.15,-.75,.03),plaster('#8a5638'),24)
    for n,x,y,r,k in [('manB',-2.55,.5,66,5),('manC',-3.3,-.35,72,7),('publican',-2.05,1.5,50,9),('womA',2.15,.9,-55,1),('orator',2.9,.1,-72,6),('manB',3.75,.75,-70,3),('womA',.9,3.6,-10,4),('manC',-.4,5.4,12,2),('kneelpray',1.55,1.25,-52,8)]: who(n,x,y,r,.0+max(0,(y-6)*.055),k)
    if night: torchpole(-1.75,.85,0,1.9,75); torchpole(3.05,1.25,0,1.9,75); light('AREA',(-.5,-5,3.4),(-.3,0,.9),35,(1,.72,.45),2)
    cam((-.1,-9.4,1.6),(0,0,1.42),44,9.2,6.3)
def virgenes(night=False):
    reset(); HAZE[0]=('#1a2a4e' if night else '#a87a80',240,.6,.5)
    if night: skynight(moon=(38,-140),mst=1.05,low='#2c4a7c',high='#060c1e',stars=1.3)
    else: dusk(-128)
    fl=ashlar('#a8906a',1.0,.7,.02,.45,axis='xy',var=.14); grid(-14,14,-9,40,480,420,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.07,fl)
    A=ashlar('#c4aa80',.95,.42,.016,.5); C=plaster('#cdb992'); wd=ashlar('#5a3a22',.22,9,.012,.4,var=.12)
    # casa de bodas con portal iluminado a la derecha
    W=A; x0=4.0; box((1.25,4.2,2.5),(2.7,.7,5),W,.04); box((7.6,4.2,2.5),(4.0,.7,5),W,.04); box((4.1,4.2,4.0),(3.2,.7,2.0),W,.04); box((4.1,4.0,3.0),(3.4,.9,.32),ashlar('#d6c096',3,.5),.04)
    [box((x,4.0,1.45),(.34,.9,2.9),ashlar('#d6c096',.9,.5),.04) for x in (2.6,5.6)]; box((4.1,8.4,2.5),(5,.4,5),plaster('#c79a5c'),.02); box((1.9,6.4,2.5),(.4,4,5),plaster('#c79a5c'),0); box((6.3,6.4,2.5),(.4,4,5),plaster('#c79a5c'),0)
    q=box((2.05,3.35,1.4),(1.2,.10,2.75),wd,.02); 
    light('AREA',(4.1,6.6,3.6),(4.1,2,.2),300,(1,.62,.28),1.8); light('POINT',(4.1,5.6,2.3),e=120,col=(1,.6,.26),size=.3); mark('puerta',(4.1,4.2,1.5))
    for n,x,y,r,k in [('manB',3.6,6.2,20,6),('womA',4.75,6.4,-10,4)]: who(n,x,y,r,0,k)
    house(-6.6,7.2,6.4,6,4.4,C,1.4,6,[(-1.2,3.0,.5,.65)]); house(-1.6,13,5,5,5.2,A,None,0,[(.6,3.8,.5,.6)])
    box((8.9,2.6,1.6),(.6,4,3.2),A,.04)
    tree((-3.9,4.3,0),4.6,3.4,5,leaves=36000,ls=.06,tw=.24,lw=.28)
    lm=plaster('#a8683e')
    def L(n,x,y,r,k,**q):
        e=who(n,x,y,r,0,k,**q); ATT[0]=e['ii']; c=bpy.data.collections[e['c']]; bpy.context.view_layer.update(); w=Vector(c['wrist.R' if n=='lampA' else 'wrist.L']); d=(w-Vector((0,0,w.z))).normalized(); p=e.matrix_world@(w+d*.115+Vector((0,0,.035))); lampobj(tuple(p),1.25,True,26 if night else 14,lm,r); ATT[0]=None
    cs=['#efe6d2','#e6d3b0','#f0e4d8','#dfd3bd','#efe0c0']; vs=['#8d3b36','#3f5a6e','#b98a3e','#6d4a6a','#5d6f45']
    for i,(n,x,y,r) in enumerate([('lampA',-.15,.35,62),('lampB',1.0,-.35,70),('lampA',1.95,.75,58),('lampB',-1.35,-.15,58),('lampA',2.95,-.1,150)]): L(n,x,y,r,i,tunic=cs[i],veil=vs[i],belt=vs[(i+2)%5])
    for i,(x,y,r) in enumerate([(-2.6,.95,25),(-3.5,.5,40),(-4.35,1.0,15),(-3.05,1.75,10)]): who('womsleep',x,y,r,0,i,tunic=['#a99a80','#9a8a78','#b0a088','#a39079'][i],veil=['#5a5f6a','#6b5548','#4f5d58','#6a4a4a'][i]); lampobj((x+.55,y-.55,.03),1.25,False,0,lm,30*i)
    cam((-.05,-8.8,1.55),(.0,0,1.38),44,8.9,6.3)
def publicano(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(40,-120),mst=1.4,low='#2a4877',high='#070e22')
    else: skyday(elev=34,rot=-122,st=.11,cloud=.42,sun=5.4,scol=(1,.87,.66),seed=7.2)
    ms=ashlar('#dccbA6'.lower(),9,9,.0,.8,plain=True,var=.02); fl=ashlar('#cbb68e',1.5,1.5,.010,.6,axis='xy',var=.08); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.42
    grid(-300,300,-9,500,2,2,lambda X,Y:X*0,fl); mr=plaster('#8a6242'); wl=ashlar('#d6c39c',1.7,.75,.010,.6,var=.08)
    # columnata en sombra a la derecha y al fondo
    for y in (-2.6,.9,4.4,7.9,11.4): column(3.55,y,5.6,.42,ms,0,'ion'); column(7.0,y,5.6,.42,ms,0,'ion')
    box((5.3,4,6.0),(4.6,20,.8),ms,.04); box((5.3,4,6.5),(5.4,21,.2),mr,.02); box((9.2,4,3),(.6,22,6),wl,.02)
    # santuario
    for i in range(6): box((-3.6,13.2+i*.38+4,.11+.2*i),(15-.2*i,9-0*i,.22),ms,.02)
    Z=1.25; HAZE[0]=('#c8d2dc' if not night else '#1a2a4e',90,.35,.75 if not night else .45); wh=ashlar('#e9dfc8',2,.9,.009,.72,var=.05); gd=simple('#d0a03a',.32,.9); haze(gd)
    box((-3.6,21.5,Z+5.5),(11.5,7,11),wh,.05); [column(-3.6+x,17.3,7.2,.52,wh,Z,'ion') for x in (-5,-2.6,2.6,5)]; box((-3.6,17.3,Z+7.8),(12.2,1.4,1.2),wh,.05); box((-3.6,16.7,Z+8.0),(12.3,.3,.35),gd,.02); box((-3.6,17.95,Z+2.9),(3.0,.3,5.8),gd,.03); box((-3.6,17.78,Z+2.8),(2.4,.12,5.4),fabric('#5a2f6a'),.02)
    house(-13,9,8,12,7.5,wl,None,0,[]) if False else box((-14,9,3.5),(6,18,7),wl,.03)
    HAZE[0]=None
    lathe([(.9,0),(.9,.1),(.35,.2),(.3,.8),(.8,1.0),(1.15,1.35),(1.1,1.38),(.75,1.1),(.001,1.05)],(-6.6,9.5,0),simple('#a0672e',.35,.9),48)
    # altar con humo
    box((.8,10.6,.8),(2.0,2.0,1.6),wl,.03); [box((.8+a*.88,10.6+b*.88,1.75),(.24,.24,.34),wl,.03) for a in(-1,1) for b in(-1,1)]; flame((.8,10.6,1.6),.8,240 if night else 60); mark('humo',(.8,10.6,2.3))
    who('pharisee',-1.75,-.1,158 if False else 40,0,0,tunic='#ece4d2',aba='#27406a',veil='#f2ecdc',belt='#7a2f3a',haircol='#4a4540',hd=.9,astripe=('#d9d2c0',3.2) if False else None)
    who('publican',2.05,.35,-48,0,3,tunic='#8a6f50',belt='#4a3626',hd=.9)
    for n,x,y,r,k in [('manB',-4.35,2.6,130,6),('womA',-3.5,3.0,150,1),('manC',.4,5.4,170,2),('kneelpray',-1.2,6.6,175,8),('jpray',-2.6,8.2,180,5),('womA',5.0,5.8,120,4),('manC',-5.4,6.4,120,7)]: who(n,x,y,r,0,k)
    if night: brazier(-3.05,.7,0,1.2,130); brazier(3.0,-.75,0,1.2,55); light('AREA',(-1,-6,3.6),(0,0,1),50,(1,.75,.5),3)
    cam((.05,-9.2,1.6),(.05,0,1.5),42,9.1,6.3)
def oracion17(night=False):
    reset(); HAZE[0]=('#22355c' if night else '#b98a86',330,.65,.5 if night else .6)
    if night: w=skynight(moon=(26,-24),mst=.8,mcol=(.66,.8,1),low='#2c4a7a',high='#070e24',stars=1.2,amb=1.15); moon(w,(-.10,1,.125),.99975,5); glow(w,(-.10,1,.125),'#8fb0e8',300,.55)
    else: w=dusk(-62)
    e=earth('#7d6648','#a68c62','#5f6632',.35,.8); h=lambda X,Y:(fbm(X*.2+5,Y*.2,3,6)-.5)*.8+(fbm(X*1.5,Y*1.5,7,4)-.5)*.10-np.clip((Y-6)/26,0,1)**1.3*17
    grid(-40,40,-9,70,460,420,h,e); rk=rock('#84786a','#b0a08c',1.1,.15); rocks(130,(-9,9,-5,8),h,rk,(.03,.26),5); grass(3000,(-10,10,-6,9),h,'#6c7238',.14,6,col2='#a89a5a')
    # muralla y templo al otro lado del Cedrón
    hv=lambda X,Y:-26+np.clip((Y-90)/140,0,1)*15+(fbm(X*.03,Y*.03,3,6)-.5)*7; grid(-360,360,40,430,260,200,hv,earth('#7a6a4c','#a08a62','#59603a',.3,.08))
    wl=ashlar('#cdb58a',3.2,1.5,.02,.55); box((10,236,-2),(330,5,18),wl,.1); [box((x,233.4,7.6),(2.0,1.2,1.7),wl,.05) for x in np.arange(-150,172,4.2)]; [box((x,234,0),(10,10,24),wl,.1) for x in (-92,-42,2,66,122)]
    wh=ashlar('#eee2c8',2.6,1.2,.012,.72,var=.05); gd=simple('#d9a93a',.3,.85); haze(gd); X0=34; Q=set(bpy.data.objects); box((X0,185,20),(80,50,12),wh,.1); box((X0,185,34),(30,30,34),wh,.1); box((X0,169.4,50),(30.5,1,2),gd,.05); [box((X0+x,169,33),(2.1,1.4,24),wh,.1) for x in (-12,-7,7,12)]; box((X0,169.3,30),(7,.8,18),gd,.05)
    [o.data.transform(Matrix.Translation((0,100,-9))) for o in set(bpy.data.objects)-Q]
    r=np.random.RandomState(3); hl=[plaster(c) for c in ('#cdb992','#bda57c')]
    for i in range(120): x,y=r.uniform(-170,170),r.uniform(252,340); s=r.uniform(6,11); box((x,y,5+r.uniform(-1,4)+(y-250)*.04),(s,s*.9,8),hl[i%2],0) if abs(x-X0)>46 else None
    if night:
        for i in range(46): x=r.uniform(-160,160); y=246; box((x,y,r.uniform(10,14)),(.8,.3,1.1),simple('#000000',1,0,'#ffb45a',9),0) if abs(x-X0)>46 else None
    z=seat(h); tree((-4.7,3.0,z(-4.7,3)),4.6,3.6,3,leaves=70000,ls=.055,tw=.42,gnarl=.5,lw=.26); tree((5.6,4.4,z(5.6,4.4)),4.8,3.8,7,leaves=70000,ls=.055,tw=.40,gnarl=.5,lw=.26); tree((9.2,12,z(9.2,12)),5,4,9,leaves=22000,ls=.07,lw=.26)
    J=dict(JES); who('jpray',-1.05,-.5,30,z(-1.05,-.5),0,**J)
    for n,x,y,r_,k in [('kneelpray',1.15,.35,-58,8),('bowup',2.0,-.35,-66,2),('publican',2.75,.65,-62,3),('kneelpray',3.45,-.25,-70,5),('manB',4.15,.8,-65,6),('bow',1.75,1.45,-50,1),('manC',3.6,1.9,-50,7),('orator',-3.1,.9,48,9),('kneelpray',-2.95,-.35,62,7),('publican',-3.95,.25,66,4),('bowup',.35,1.7,-25,0)]:
        if n!='orator': who(n,x,y,r_,z(x,y),k)
    light('AREA',(-1.0,-3.2,5.6),(-1.0,-.4,1.3),190 if night else 70,(.86,.92,1) if night else (1,.9,.74),1.2)
    if night: light('AREA',(-3,-7,5),(1.5,.5,.7),260,(.62,.76,1),3)
    if night: x,y=.35,-.9; zz=z(x,y); lampobj((x,y,zz+.03),1.6,True,22)
    mark('jesus',(-1.05,-.5,z(-1,-.5)+1.55))
    cam((-.05,-9.4,1.5),(0,0,1.62),44,9.0,6.3)
