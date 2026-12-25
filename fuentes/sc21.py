from sc20 import *
def esteban3(night=False):
    reset(); w=ciudad(night,seed=6.6,day='#d2cbb6'); sd=(-.20,1,.36); glow(w,sd,'#fff0c0',26,1.6 if not night else .8); mark('cielo',(-200,1000,360)); h,z=campo(earth('#a08458','#c8ac7c','#77783e',.10,.8),amp=.22,piedras=220,hier=500); wl=ashlar('#b8986a',1.2,.55,.02,.5,var=.18)
    for x0,x1 in ((1.2,5.2),(7.2,20)): box(((x0+x1)/2,9.5,2.6),(x1-x0,1.4,5.2),wl,.05)
    box((6.2,9.5,4.4),(2.0,1.4,1.6),wl,.05); [box((x,9.0,5.5),(.7,.5,.65),wl,.03) for x in np.arange(1.6,19,1.25)]; box((1.2,9.2,3.2),(2.2,2.4,6.4),wl,.05); [box((.4+.8*k,8.2,6.7),(.5,.45,.6),wl,.03) for k in range(3)]; montes(H=48,g=.3)
    who('kneelpray',-.55,.05,-30,z(-.5,0),0,tunic='#efe6d2',aba='#8a4a3a',belt='#5a3a24',haircol='#2a1a10',tone='#b07c52',hd=.6); mark('esteban',(-.55,.05,1.35)); light('SPOT' if False else 'AREA',(-1.6,-1.0,7),(-.5,.1,.6),330 if not night else 260,(1,.93,.72),1.0)
    rk=rock('#7c7468','#b5ab98',1.3,.2); r=np.random.RandomState(6)
    def piedra(e,sd='R'): bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; q=e.matrix_world@(Vector(c['wrist.'+sd])+Vector((0,-.05,.09))); ATT[0]=e['ii']; boulder(tuple(q),(.095,.085,.08),rk,3,0,4,.3); ATT[0]=None
    for i,(n,x,y,rz,k,t) in enumerate((('raise',1.75,.55,-62,1,'#c9b48c'),('raise',2.75,.15,-66,3,'#a98f68'),('raise',2.35,1.45,-50,5,'#d8ccb0'),('raise',-2.55,.55,56,4,'#b8a27c'),('raise',-3.35,1.2,52,6,'#cdbf9f'))): piedra(who(n,x,y,rz,z(x,y),k,tunic=t))
    for n,x,y,rz,k in (('manC',3.75,.85,-58,7),('publican',-4.2,.5,60,9),('manC',-1.75,2.3,20,2),('manC',1.0,2.7,-14,8),('manB',3.4,2.1,-42,5)): who(n,x,y,rz,z(x,y),k)
    who('jfold',4.55,.15,-66,z(4.5,.1),0,tunic='#e0d4b8',belt='#2f4f78',haircol='#1d130c',tone='#a8744c',hd=.9); mark('saulo',(4.55,.15,1.7)); [boulder((4.15+.22*k,-.55+.06*k,z(4.2,-.5)+.09+.03*k),(.30,.22,.09),fabric(c),k+2,0,5,.6) for k,c in enumerate(('#28406e','#7a3a2a','#5a5a3a'))]
    [boulder((-.55+r.normal(0,1.1),-.1+r.normal(0,.5),z(-.5,0)+.05),(r.uniform(.05,.11),)*3,rk,i,0,4,.35) for i in range(22)]; olivo(-6.2,3.0,z(-6.2,3),1.2,5)
    if night: torchpole(-2.9,2.0,z(-2.9,2),2,130); torchpole(3.1,1.8,z(3.1,1.8),2,130)
    frente(night,240,180); cam((.35,-8.4,1.6),(.35,0,1.58),40,9.2,6.3)
def pedrocarcel3(night=False):
    reset(); HAZE[0]=None; skynight(moon=(24,16),mst=.5,low='#2a4877',high='#070e22',stars=1.2)
    H=4.2; st=ashlar('#8a7a68' if not night else '#776a5c',.95,.48,.024,.5,var=.2); fl=ashlar('#7a6a58',.9,.7,.02,.5,axis='xy',var=.16); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.4; grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl); ir=simple('#4a4c52',.38,.9)
    box((-4.6,4.4,H/2),(6.0,.6,H),st,.03); box((5.0,4.4,H/2),(5.0,.6,H),st,.03); box((.45,4.4,H-.5),(4.2,.6,1.0),st,.03); [box((s*6.6,0,H/2),(.6,14,H),st,.03) for s in (-1,1)]; box((0,0,H+.05),(14,14,.2),st,0)
    # reja abierta y calle
    n0=set(bpy.context.scene.objects); [lathe([(.022,0),(.022,3.1)],(.12+.21*i,0,.05),ir,10) for i in range(9)]; [box((.95,0,q),(1.95,.06,.07),ir,.01) for q in (.15,1.6,3.05)]
    for o in bpy.context.scene.objects:
        if o not in n0: o.data.transform(Matrix.Translation((2.45,4.05,0))@Matrix.Rotation(-1.05,4,'Z')@Matrix.Translation((-2.0,0,0)))
    [box((x,4.1,1.6),(.12,.14,3.2),ir,.01) for x in (-1.55,2.5)]; [lathe([(.022,0),(.022,3.1)],(-1.45+.21*i,4.1,.05),ir,10) for i in range(9)]; [box((-.6,4.1,q),(1.9,.06,.07),ir,.01) for q in (.15,1.6,3.05)]; jeru(True,24,100,-60,60,-6,120,5,muro=False,templo=False)
    A=dict(tunic='#fffaf0',belt='#ffe2a0',haircol='#8a5a30',tone='#e8bc94',hd=.8); who('jreach' if False else 'jopen',.95,.75,-52,0,1,1.06,aba='#fff4dc',**A); mark('angel',(.95,.75,1.6)); light('POINT',(.75,-.2,2.3),e=130,col=(1,.93,.74),size=.35); light('POINT',(1.3,2.0,2.0),e=260,col=(1,.93,.74),size=.4)
    box((-.75,.95,.20),(2.0,.8,.40),st,.03); paja((-.75,.8,.42),(1.5,.6,.12),500,3); e=who('sitraise' if False else 'sitspeak',-.55,.62,48,.0,0,tunic='#c9b78e',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95); mark('pedro',(-.55,.6,1.3))
    # cadenas caídas
    r=np.random.RandomState(4); 
    for (x0,y0,a) in ((-.75,-.15,.4),(-.05,-.05,-.5)):
        for k in range(16): x=x0+.075*k*math.cos(a)+.05*math.sin(k*.9); y=y0-.045*k*abs(math.sin(a))-.05*math.cos(k*.7); tubo3([(x+.038*math.cos(b)*(1.3 if k%2 else .7),y+.026*math.sin(b),.02+.012*(k%2)) for b in np.linspace(0,6.283,12)],lambda t:.009,ir,6)
        tubo3([(x0-.08+.07*math.cos(b),y0+.05*math.sin(b),.03) for b in np.linspace(.4,6.0,16)],lambda t:.016,ir,8)
    mark('cadenas',(-.3,-.2,.1))
    # guardias dormidos
    kw=dict(tun='#6a2f2a',lanza=False,grebas=False)
    for x,y,rz,k in ((-2.45,.55,64,1),(2.75,.55,-60,2)): e=who('sitblind',x,y,rz,.02,k,tunic='#7a2f2a',belt='#4a3020',hd=.95); coraza if False else None; boulder((x+(.5 if x<0 else -.5),y-.45,.16),(.17,.19,.15),simple('#8d9096',.3,.9),3,0,5,.04)
    acostado('jfold',-3.55,-.35,.0,70,4,1,.15,tunic='#7a2f2a',haircol='#1d130c',hd=.95); acostado('jfold',4.15,-.15,.0,-72,5,1,.15,tunic='#7a2f2a',haircol='#1d130c',hd=.95); [lathe([(.016,0),(.016,1.9),(.034,1.95),(.001,2.2)],(0,0,0),simple('#5a4128',.6),8).data.transform(Matrix.Translation((x,4.0 if abs(x)>5 else 3.9,.02))@Matrix.Rotation(.10*(1 if x<0 else -1),4,'Y')) for x in (-3.3,-3.0,4.2)]
    torchpole(-4.5,3.6,0,2.2,70); torchpole(5.2,3.6,0,2.2,70); light('AREA',(-2,-6.5,3.4),(0,.4,.9),110 if night else 230,(.80,.86,1),3); cam((.1,-7.6,1.6),(.1,0,1.38),41,8.3,6.3)
def eutico3(night=False):
    reset(); w=ciudad(True,seed=4) if False else None; HAZE[0]=HZ(True,n='#22365e',a=200,s=.55); w=skynight(moon=(28,-128),mst=1.1 if night else 2.0,low='#2a4877' if night else '#4a5f94',high='#070e22' if night else '#141f48',stars=1.4,cloud=.2); moon(w,(-.40,1,.32),.99988,5); glow(w,(-.40,1,.32),'#a9c4f2',300,.5); mark('luna',(-400,1000,320))
    fl=ashlar('#8a7a64',.95,.72,.018,.45,axis='xy',var=.14); grid(-20,20,-9,40,300,260,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); A_=ashlar('#b89c72',.95,.42,.016,.5,var=.16); pl=plaster('#c4a577'); wd=ashlar('#4f3420',.22,9,.012,.4,var=.16); Y=2.6
    # casa de tres pisos con la ventana iluminada arriba
    wx=1.5; X0,X1=-1.4,6.0; box(((X0+wx-.62)/2,Y+.4,3.6),(wx-.62-X0,.8,7.2),A_,.03); box(((wx+.62+X1)/2,Y+.4,3.6),(X1-wx-.62,.8,7.2),A_,.03); box((wx,Y+.4,1.75),(1.3,.8,3.5),A_,.03); box((wx,Y+.4,6.2),(1.3,.8,2.0),A_,.03); box((wx,Y+1.5,4.4),(2.4,.1,2.4),pl,0); [box((wx+s*.66,Y-.06,4.35),(.13,.16,1.75),wd,.01) for s in (-1,1)]; box((wx,Y-.10,3.46),(1.6,.34,.12),wd,.02); box((wx,Y-.06,5.26),(1.5,.2,.14),wd,.02); light('POINT',(wx,Y+.6,5.0),e=90,col=(1,.68,.34),size=.2); light('POINT',(wx,Y-.8,4.7),e=26,col=(1,.68,.34),size=.2); mark('ventana',(wx,Y,4.4))
    who('womA',wx-.28,Y+.42,-6,2.62,1,tunic='#8a5a6a',veil='#d8c8a4'); who('manB',wx+.28,Y+.50,-14,2.62,3); [box((wx+dx,Y-.03,1.0+2.0),(1.7,.06,.10),wd,.01) for dx in (0,)]
    for (x,q) in ((3.9,2.4),(3.9,4.7),(-.6,4.7)): box((x,Y-.02,q),(.75,.05,.95),simple('#e8a050',.9,0,'#ffae58',2.4),0); [box((x+a,Y-.06,q+b),(.06 if a else .85,.06,1.05 if a else .06),wd,.01) for a,b in ((-.4,0),(.4,0),(.001,0) if False else (0,.5),(0,-.5))]
    box((-.35,Y-.03,1.05),(1.0,.08,2.1),simple('#e09a4a',.9,0,'#ffae58',1.6),0); [box((-.35+s*.56,Y-.08,1.08),(.14,.14,2.16),wd,.01) for s in (-1,1)]; box((-.35,Y-.08,2.2),(1.3,.16,.14),wd,.01)
    house(-6.8,6.5,5.6,5,4.0,A_,1.4,8,[(-.7,2.8,.6,.8)]); house(-3.2,13,5,5,4.6,pl,.8,5,[(-1,3.2,.6,.8)]); [box((x,y,2.4),(.55,.05,.7),simple('#e8a050',.9,0,'#ffae58',2.4),0) for x,y in ((-7.0,3.95),(-3.8,10.4))]
    # Pablo abrazando al joven, vivo
    acostado('jfold',.35,-.12,.0,82,2,1,.15,tunic='#d8c49a',belt='#5a3a24',haircol='#20130b',tone='#b98660',hd=.2); mark('eutico',(.35,-.1,.4)); who('jwash',.55,.42,-20,0,0,tunic='#d8cbae',aba='#5a4a6a',belt='#4a2f1c',haircol='#5a5048',tone='#a8744c',hd=.95); mark('pablo',(.5,.4,1.0)); light('POINT',(-.1,-.9,1.6),e=30,col=(1,.80,.5),size=.25)
    la=who('jreach',-1.05,.15,58,0,3,tunic='#a98f68',haircol='#2a1a10'); bpy.context.view_layer.update(); c=bpy.data.collections[la['c']]; q=la.matrix_world@Vector(c['wrist.R']); lampobj((q.x+.05,q.y-.05,q.z+.03),1.8,True,60)
    for n,x,y,rz,k in (('womkneel',1.55,.15,-62,2),('womA',2.35,.55,-54,4),('manC',2.95,.15,-60,7),('raise',3.65,.75,-56,5),('womA',-1.75,.65,54,1),('manC',-2.45,.2,60,3),('publican',-3.2,.75,58,9),('childB',-1.65,-.45,62,2),('womA',4.35,.35,-62,3),('raise',.0,1.55,4,8),('manA',-3.9,.3,62,6)): who(n,x,y,rz,0,k)
    torchpole(-2.0,1.7,0,2.2,130); torchpole(3.1,1.7,0,2.2,130); light('AREA',(-2,-7,4),(0,0,.8),230 if night else 400,(.78,.86,1),3); cam((.3,-10.6,2.7),(.3,0,2.02),37,11.4,6.3)
def malta3(night=False):
    reset(); w,*_=skyday(elev=14,rot=-134,cloud=.95,cs=.7,sun=1.5 if night else 3.4,scol=(.6,.72,1) if night else (1,.9,.78),grad=[(0,'#3f4a70' if night else '#c4beb8'),(.14,'#1c2648' if night else '#8b949e'),(1,'#060a18' if night else '#46525e')],ccol='#343f60' if night else '#9fa6ac',cdark='#0a1020' if night else '#4a545e',seed=5.1,cloudst=.85); HAZE[0]=HZ(night,'#aab2b8','#1d2b4c',340,.66)
    h=sand(col=('#8a7252','#b89a70')); o=grid(-90,90,2.3,120,420,360,lambda X,Y:-.46+(.10+.28*np.clip((Y-5)/14,0,1))*(np.sin(Y*1.25+X*.12)*.6+(fbm(X*.35,Y*.8,4,6)-.5)*2.2),water('#3a5f66' if not night else '#1a2c40',.10,2.2,.5,.08,(1,2,1))); z=seat(h); rocks(220,(-9,9,-5,3),h,rock('#5f5a54','#9a9184',1.2,.25),(.04,.42),5)
    # nave quebrada a lo lejos
    M=barco(-5.2,24,24,.95,night,-.6); boulder((-3,22,-.3),(2.2,1.4,.8),rock('#5f5a54','#9a9184',1.2,.25),3,8,5,.5)
    x0,y0=.35,.15; zz=z(x0,y0); [lathe([(.05,-.5),(.035,.5)],(0,0,0),rock('#4a3322','#6f5038',7,.2),9).data.transform(Matrix.Translation((x0,y0,zz+.16))@Matrix.Rotation(k*.7,4,'Z')@Matrix.Rotation(1.15,4,'X')) for k in range(9)]; rocks(16,(x0-.6,x0+.6,y0-.4,y0+.4),h,rock(),(.07,.13),6); [flame((x0+dx,y0-.05,zz+.16),q,1,light_=False) for dx,q in ((-.2,.5),(0,.78),(.2,.55),(-.08,.6))]; light('POINT',(x0,y0-.3,zz+1.0),e=330 if night else 200,col=(1,.54,.2),size=.25); mark('humo',(x0,y0,zz+.9))
    e=who('jreach',-.85,.30,64,z(-.8,.3),0,tunic='#d8cbae',aba='#5a4a6a',belt='#4a2f1c',haircol='#5a5048',tone='#a8744c',hd=.95); mark('pablo',(-.85,.3,1.7)); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; q=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.08,0))); vb=simple('#4a3a1c',.4); serpiente([(q.x+.05*math.cos(t*7)*(1-t*.3),q.y-.02+.05*math.sin(t*7)*(1-t*.3),q.z+.05-.62*max(0,t-.35)) for t in np.linspace(0,1,34)][::-1],vb,.024); mark('vibora',(q.x,q.y,q.z-.15))
    lf=who('manB',-1.75,.6,56,z(-1.7,.6),1,tunic='#a98f68'); 
    for n,x,y,rz,k,t in (('jspeak',1.55,.45,-60,2,'#c8a878'),('womA',2.25,.85,-52,4,'#8a5a3a'),('raise',2.85,.35,-60,3,'#b98f5a'),('womA',3.65,.75,-58,1,'#7a5a4a'),('childA',1.85,-.45,-66,2,'#a8704a'),('manC',4.35,.35,-62,5,'#c9b48c')): who(n,x,y,rz,z(x,y),k,tunic=t)
    guerrero(-2.65,.65,z(-2.6,.6),52,1,1,'#8d9096',tun='#7a2a24',grebas=False)
    for n,x,y,rz,k in (('manC',-3.35,.15,62,7),('sitblind',-2.35,-.35,66,8),('manB',-4.15,.75,58,3),('sitblind',1.0,1.75,-14,6),('manA',.05,1.95,2,5),('womA',-.75,1.95,14,2)): who(n,x,y,rz,z(x,y),k)
    [lathe([(.04,-.45),(.03,.45)],(0,0,0),rock('#4a3322','#6f5038',7,.2),8).data.transform(Matrix.Translation((-.55+.1*i,-.75+.05*i,z(-.5,-.7)+.05+.04*(i%2)))@Matrix.Rotation(.3*i,4,'Z')@Matrix.Rotation(1.5708,4,'Y')) for i in range(6)]
    [palm3(x,y,q,z(x,y)-.1) for x,y,q in ((7.2,1.9,4.8),(-8.0,1.6,4.6))]
    light('AREA',(-1,-7,3.8),(0,.2,1),140 if night else 330,(.86,.9,1),4); cam((.2,-8.0,1.65),(.2,0,1.42),41,8.7,6.3)
def patmos3(night=False):
    reset(); w=coast(night,-60,14,7.7,None if night else [(0,'#ffd7a4'),(.10,'#e8b8a4'),(.32,'#9fb0d4'),(1,'#4a66a8')]); HAZE[0]=HZ(night,'#d9c4b4',a=420,s=.6); f=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.30+(fbm(X*1.7,Y*1.7,7,5,True)-.5)*.14-2.6*np.clip((Y-3.4-.5*np.sin(X*.6))/1.3,0,1)**1.2; rk=rock('#6f6252','#ab9a80',.9,.3); grid(-14,14,-9,6.5,520,360,f,rk); z=seat(f); rocks(170,(-9,9,-4,3.2),f,rk,(.04,.34),5); sea(-1.3,3,night,'#2a5f7a')
    hm=lambda X,Y:-10+fbm(X*.007+9,Y*.007,5,8)**1.5*80*np.clip((Y-420)/140,0,1); grid(-700,700,400,860,300,90,hm,earth('#8d8260','#a89a72','#6d7a4a',.3,.03)); glow(w,(.02,1,.12),'#ffe6ae',14,1.0 if not night else .5)
    gd=simple('#d8a83a',.22,.97)
    for i in range(7):
        a=(i-3)*.40; x=.55+3.1*math.sin(a); y=2.7-1.7*(math.cos(a)-1)*-1*0-1.1*(1-math.cos(a))*2.2; zz=z(x,y); lathe([(.20,0),(.17,.05),(.05,.11),(.032,.22),(.032,.7),(.06,.75),(.032,.8),(.030,1.38),(.06,1.42),(.11,1.50),(.12,1.55),(.001,1.52)],(x,y,zz),gd,28); flame((x,y,zz+1.54),.24,26)
    J=who('jopen',.55,1.35,-8,z(.5,1.3)+.04,0,1.08,tunic='#fffdf4',aba='#fff6e0',belt='#d8a83a',haircol='#f4f2ee',tone='#e0b48c',hd=.95); mark('jesus',(.55,1.35,1.5)); bpy.context.view_layer.update(); c=bpy.data.collections[J['c']]; hp=Vector(c['head']); ATT[0]=J['ii']; o=tubo3([(hp.x+.165*math.sin(a),hp.y+.02-.155*math.cos(a),hp.z-.40+.02*math.cos(a)) for a in np.linspace(0,6.283,40)],lambda t:.035,gd,10) if False else None; ATT[0]=None; light('POINT',(.55,.3,2.3),e=130,col=(1,.95,.80),size=.4); light('POINT',(.55,2.4,1.9),e=360,col=(1,.95,.80),size=.5)
    who('bow',-1.15,-.05,56,z(-1.1,0),0,tunic='#c9b48c',aba='#4a6a5a',belt='#4a2f1c',haircol='#c8c0b4',tone='#a8744c',hd=.95); mark('juan',(-1.15,-.05,.6)); 
    # rollo, tintero y pluma
    pp=plaster('#e6d3a6'); boulder((-2.55,-.25,z(-2.5,-.2)+.14),(.42,.32,.24),rk,3,10,5,.4); zz=z(-2.5,-.2)+.37; o=grid(-.26,.26,-.13,.13,40,6,lambda X,Y:.012*np.sin(X*8)**2,pp); o.data.transform(Matrix.Translation((-2.55,-.28,zz+.03))@Matrix.Rotation(.2,4,'Z')); [lathe([(.026,-.16),(.026,.16)],(0,0,0),pp,16).data.transform(Matrix.Translation((-2.55+s*.27*math.cos(.2),-.28+s*.27*math.sin(.2),zz+.05))@Matrix.Rotation(.2,4,'Z')@Matrix.Rotation(1.5708,4,'X')) for s in (-1,1)]; lathe([(.001,0),(.04,0),(.045,.05),(.025,.07),(.02,.07),(.001,.03)],(-2.15,-.25,zz-.02),simple('#2a1a14',.4),20)
    olivo(-5.6,1.6,z(-5.6,1.6),1.1,5); arbusto(5.2,1.1,z(5.2,1.1),.9,4,'#6a7a48','#a0a06a')
    light('AREA',(-3,-7,3.8),(0,.3,1),170 if night else 250,(.86,.9,1) if night else (1,.90,.78),3.5); cam((0,-7.8,1.6),(0,0,1.38),41,8.4,6.3)
def cuevasaul3(night=False):
    reset(); w=cielo(night,40,-124,.45,6.4,'#d6c6a8'); rk=rock('#7a644c','#b89a74',.7,.35); h=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.28+(fbm(X*2,Y*2,7,4)-.5)*.06-2.2*np.clip((-2.2-X)/1.6,0,1)**1.3*np.clip((Y+3)/2,0,1); grid(-20,10,-9,14,480,340,h,earth('#8a6e50','#bc9c70','#6d6a40',.05,.9)); z=seat(h); rocks(150,(-2.4,8,-4,3),h,rk,(.04,.32),5)
    cx,cz=2.9,1.35; hu=lambda X,Z:np.clip(1.12-np.sqrt(((X-cx)/1.9)**2+((Z-cz)/1.7)**2),0,.6)/.6
    wall(-.8,10,-.6,8,lambda X,Z:(fbm(X*.5,Z*.5,21,7)-.5)*1.9+(fbm(X*2.2,Z*2.2,12,5,True)-.5)*.35+4.2*hu(X,Z)**.7+np.clip((.9-X)/1.5,0,1)**2*3,rk,600,420,2.2); light('POINT',(cx,4.6,1.5),e=60,col=(1,.60,.28),size=.3)
    mt=rock('#7a5c42','#b8946a',.035,.12); hs=lambda X,Y:-20+66*fbm(X*.013+2,Y*.013,8,9,True)*np.clip((Y-50)/120,0,1); grid(-380,240,30,520,480,320,hs,mt)
    d=who('jreach' if False else 'jopen',1.35,.30,-62,z(1.3,.3),0,tunic='#b8965e',aba='#4a5a3a',belt='#4a2f1c',haircol='#7a4222',tone='#b07c52',hd=.7); mark('david',(1.35,.3,1.7)); bpy.context.view_layer.update(); c=bpy.data.collections[d['c']]; q=d.matrix_world@Vector(c['wrist.R']); o=grid(-.13,.13,-.42,.02,16,34,lambda X,Y:.03*np.sin(X*22+Y*5)+.03*np.sin(Y*9),fabric('#6a2450')); o.data.transform(Matrix.Translation((q.x-.03,q.y-.07,q.z-.02))@Matrix.Rotation(1.5708,4,'X')); mark('orilla',(q.x,q.y-.1,q.z-.2)); ATT[0]=None
    s=who('kneelpray' if False else 'bowup',-.55,.05,60,z(-.5,0),0,tunic='#d8c49a',aba='#6a2450',belt='#c9962e',haircol='#3a2c22',tone='#a06c48',hd=.95) if False else who('jspeak',-.65,.05,58,z(-.6,0),0,tunic='#d8c49a',aba='#6a2450',belt='#c9962e',haircol='#3a2c22',tone='#a06c48',hd=.95); crown(s); mark('saul',(-.65,.05,1.7))
    for n,x,y,rz,k in (('manB',2.45,.95,-54,3),('guer',3.05,.35,-62,1),('raise',3.55,1.15,-48,5),('kneelpray',2.35,-.25,-66,6),('guer',4.15,.65,-60,4)):
        if n=='guer': guerrero(x,y,z(x,y),rz,1,k,'#8a6a3a',tun='#7a5a3a',grebas=False)
        else: who(n,x,y,rz,z(x,y),k)
    for x,y,rz,k in ((-1.65,.65,54,1),(-1.95,-.35,64,2)): guerrero(x,y,z(x,y),rz,1,k,'#8d9096',tun='#6a2450',escudo=k==1,grebas=False)
    [guerrero(-7.5+.55*i,11+.5*(i%3),-1.4,30,1,i,'#8d9096',lo=True,grebas=False) for i in range(8)] if False else None; arbusto(-1.4,1.7,z(-1.4,1.7),.8,4,'#6a7a48','#a0a06a',5000); torchpole(4.9,1.4,z(4.9,1.4),2,90)
    frente(night,260,190,(1,.90,.76)); cam((.75,-8.0,1.65),(.75,0,1.48),41,8.7,6.3)
def dagon3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(30,-60),mst=.9,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=26,rot=-60,st=.12,cloud=.3,sun=9,scol=(1,.80,.54),ang=.01)
    H=5.2; st=ashlar('#b09468',1.3,.62,.016,.5,var=.16); mb=ashlar('#c9ae7e',9,9,0,.8,plain=True,var=.05); rd=ashlar('#8a3a2a',9,9,0,.8,plain=True,var=.05); fl=ashlar('#8f7a5c',1.0,1.0,.012,.55,axis='xy',var=.16); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.26; grid(-12,12,-9,12,2,2,lambda X,Y:X*0,fl)
    box((0,7,H/2),(16,.5,H),st,.03); box((7,1,H/2),(.5,14,H),st,.03); [box((-7,y,H/2),(.6,1.6,H),st,.02) for y in (-6,-2.8,.4,3.6,6.8)]; box((-7,1,H-.4),(.6,15,.8),st,0); box((0,1,H+.1),(15,13,.2),ashlar('#5a3a24',.5,9,.012,.45,axis='xy'),0); [column(x,4.0,H-.1,.36,mb,0,'ion',rd) for x in (-4.6,-1.9,1.9,4.6)]; box((0,6.72,3.4),(15,.06,.5),rd,.01)
    # pedestal vacío y arca intacta
    [box((-1.55,2.9+.2*i,.12+.24*i),(2.4-.4*i,1.8-.4*i,.24),mb,.02) for i in range(2)]; box((1.35,1.75,.20),(2.0,1.3,.40),mb,.03); arkmodel((1.35,1.75,.40),0,1.15); mark('arca',(1.35,1.75,1.3)); light('POINT',(1.35,.7,2.6),e=80,col=(1,.88,.6),size=.35); light('POINT',(1.35,2.8,2.2),e=120,col=(1,.88,.6),size=.35)
    # la imagen caída sobre su rostro, quebrada
    si=rock('#8a8478','#b8b0a0',1.6,.05); sc=1.35; n0=set(bpy.context.scene.objects)
    e=who('jpray',0,0,0,0,0,1.35,tunic='#a8a294',aba='#9a9486',belt='#8a8478',haircol='#8f897c',tone='#a8a294',hd=.95); e.matrix_world=Matrix.Translation((-.55,.50,.34))@Matrix.Rotation(math.radians(96),4,'Z')@Matrix.Rotation(-.22,4,'Y')@Matrix.Rotation(1.5708,4,'X')@Matrix.Scale(1.35,4)@Matrix.Translation((0,0,-.95)); bpy.context.view_layer.update()
    tubo3([(-1.05,.48,.34),(-1.6,.52,.33),(-2.15,.52,.27),(-2.6,.40,.20),(-2.95,.20,.16)],lambda t:.37*(1-t)**.75+.06,si,22); [boulder((-3.1+.06*s,.08+.20*s,.16),(.34,.14,.06),si,3+s,0,4,.12) for s in (-1,1)]
    for k in range(5):
        for q in range(5): boulder((-1.15-.26*k,.50-.30*math.cos(.5+q*.5)*(1-.13*k),.34+.30*math.sin(.5+q*.5)*(1-.13*k)),(.10,.09,.05),si,k+q,0,3,.05)
    r=np.random.RandomState(4); bloques([(r.normal(-.3,1.0),r.normal(-.1,.5),.05,*(r.uniform(.05,.14,3))) for _ in range(34)],si,6); mark('imagen',(-.6,.4,.4))
    C=('#5a2f6a','#8a2f3a','#2f5a6a')
    for i,(n,x,y,rz,k) in enumerate((('raise',-3.35,.55,58,4),('manC',-3.95,-.05,64,7),('publican',-2.65,1.65,44,9),('raise',3.05,.55,-60,5),('manC',3.65,.05,-64,1),('bow',2.55,-.35,-76,3),('womA',4.35,.65,-60,2),('publican',4.1,1.6,-46,8),('manC',-4.6,.8,60,3))): who(n,x,y,rz,0,k,**(dict(tunic='#e6d8b4',aba=C[i%3],belt='#d2a138') if n in('manC','publican','bow') else {}))
    [brazier(x,2.7,0,1.35,200 if night else 60,1.15) for x in (-3.3,3.6)]
    light('AREA',(-.5,-6.8,3.7),(0,.4,.9),270 if night else 310,(1,.78,.52) if night else (1,.92,.80),4); cam((.1,-7.9,1.75),(.1,0,1.36),41,8.6,6.3)
