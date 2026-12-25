from sc15 import *
def copa(x,y,z,m,s=1): return lathe([(.001,.0),(.05*s,0),(.055*s,.012*s),(.02*s,.03*s),(.02*s,.06*s),(.06*s,.09*s),(.065*s,.15*s),(.058*s,.15*s),(.05*s,.09*s),(.001,.08*s)],(x,y,z),m,22)
def perfume3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.4,low='#2a4877',high='#070e22',stars=1.2)
    else: dusk(14); HAZE[0]=None
    pl,st=cuarto(night,'#bb966a','#8f7350',[(-5.0,-3.6,1.24,3.1),(3.5,4.9,1.24,3.1)],H=4.2); tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); clay=plaster('#a5633a'); sb=ashlar('#7a5432',.3,9,.012,.45); ch=simple('#c9962e',.3,.85)
    box((.75,2.15,.66),(4.6,1.0,.07),tw,.02); [box((.75+a*2.1,2.15+b*.38,.32),(.10,.10,.64),tw,.01) for a in(-1,1) for b in(-1,1)]; box((.75,2.15,.69),(3.2,.7,.02),fabric('#e6dcc4'),.01)
    for i in range(8): copa(-1.1+.52*i,1.95+.25*(i%2),.70,ch if i%3 else clay); boulder((-.85+.52*i,2.35-.1*(i%2),.74),(.13,.11,.045),plaster('#c08a4c'),i,0,4,.4)
    fruta((.9,2.1,.72),34,('#7a2f5a','#d89a2a','#6f8a34'),.035,3,(.5,.3,.08)); lampobj((-.4,2.35,.70),2.2,True,50); lampobj((1.9,2.35,.70),2.2,True,50)
    # Jesús sentado con los pies hacia la mujer
    box((-.45,.95,.22),(.80,.58,.44),sb,.03); who('sitspeak',-.45,.72,-34,.05,0,**JES); mark('jesus',(-.45,.7,1.3))
    e=who('jwash',-1.62,-.12,58,0,1,tunic='#8f5a6a',belt='#d2b27a',haircol='#3a2214',tone='#b98660',hd=1) if False else who('womkneel',-1.45,-.02,62,0,1,tunic='#8f5a6a',veil='#8a5666',belt='#d2b27a',haircol='#3a2214',tone='#b98660',hd=.95); al=simple('#efe6da',.18); o=lathe([(.001,0),(.05,0),(.085,.05),(.095,.12),(.07,.18),(.03,.21),(.026,.26),(.04,.27),(.001,.27)],(-.92,-.42,0),al,30); mark('frasco',(-.92,-.42,.25)); light('POINT',(-1.1,-.9,1.3),e=26,col=(1,.82,.56),size=.2)
    for n,x,y,rz,k,kw in (('sitting',1.05,.95,-20,5,dict(aba='#28406e',tunic='#e8dcc0')),('sitspeak',2.25,1.05,-38,2,{}),('sitting',3.4,1.45,-50,1,{}),('manC',.15,3.15,-4,7,{}),('womA',1.35,3.2,-10,4,{}),('publican',2.55,3.25,-24,9,{}),('manB',-2.35,2.35,34,3,{}),('manC',-3.25,1.65,46,1,{}),('womA',-3.95,2.55,44,2,{}),('manA',4.45,2.45,-44,6,{}),('publican',4.65,.95,-60,4,{})):
        if n.startswith('sit'): box((x,y+.22,.22),(.74,.54,.44),sb,.03)
        who(n,x,y,rz,.05 if n.startswith('sit') else 0,k,**kw)
    jar(-4.7,1.1,0,1.05); jar(5.4,1.7,0,.95,'#8a6a4a'); [lampobj((x,4.05,1.7),2.2,True,46) for x in (-2.6,2.5)]; [box((x,4.08,1.65),(.5,.3,.07),tw,.01) for x in (-2.6,2.5)]
    light('AREA',(-.5,-6.4,3.3),(-.2,.3,.8),260 if night else 340,(1,.84,.62),3)
    cam((-.05,-7.4,1.5),(-.05,0,1.18),41,8.0,6.3)
def paralitico3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfd3cc',a=240,s=.6)
    if night: w=dusk(-30); HAZE[0]=('#9a7484',240,.58,.6)
    else: w,*_=skyday(elev=50,rot=-126,cloud=.4,sun=5.4,scol=(1,.91,.72),seed=5.6)
    fl=ashlar('#a58a62',.75,.75,.014,.5,axis='xy',var=.12); grid(-12,12,-9,7,2,2,lambda X,Y:X*0,fl); pl=plaster('#c4a577'); st=ashlar('#b89a6c',.8,.38,.018,.45,var=.16); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16); H=2.95
    box((0,3.6,H/2),(11,.4,H),pl,.02); [box((s*5.4,.6,H/2),(.4,6.4,H),st,.02) for s in (-1,1)]; [box((x,3.36,1.75),(.8,.1,.8),simple('#e8d8b0' if not night else '#4a4a70',.9,0,'#ffe9c0' if not night else '#5a6a9a',.5),0) for x in (-3.4,3.4)]
    # techo con boquete: cortado al frente
    hx=.15; yT=(-1.2,3.8); 
    for a,b in ((-5.6,hx-1.0),(hx+1.0,5.6)): box(((a+b)/2,1.3,H+.11),(b-a,5.0,.22),pl,.03)
    box((hx,3.0,H+.11),(2.0,1.6,.22),pl,.03); [box((x,1.3,H-.07),(.12,5.0,.14),wd,.01) for x in np.arange(-5.2,5.3,.62) if abs(x-hx)>1.0]; [box((x,3.0,H-.07),(.12,1.6,.14),wd,.01) for x in (-.4,.2,.8)]; r=np.random.RandomState(3); bloques([(hx+(-1)**i*r.uniform(1.05,1.9),r.uniform(-.9,1.6),H+.27,.24,.18,.08) for i in range(26)],pl,4); box((0,3.7,H+.42),(11.4,.3,.45),st,.02)
    # camilla y cuerdas
    x0,y0,z0=hx,.62,1.28; box((x0,y0,z0),(1.95,.72,.07),fabric('#b89a68'),.02); [o.data.transform(Matrix.Translation((x0,y0+s*.38,z0))@Matrix.Rotation(1.5708,4,'Y')) for s in (-1,1) for o in [lathe([(.028,-1.12),(.028,1.12)],(0,0,0),wd,12)]]
    acostado('jfold',x0-.02,y0,z0+.03,90,4,1,.15,tunic='#d8ccb0',belt='#8a7a5a',haircol='#2a1a10',tone='#b88a68',hd=.95); mark('camilla',(x0,y0,z0+.3)); rp=simple('#c9b080',.8)
    T=[(x0-.95,y0-.36,x0-1.0,.0),(x0+.95,y0-.36,x0+1.0,.0),(x0-.95,y0+.36,x0-1.0,1.32),(x0+.95,y0+.36,x0+1.0,1.32)]
    for a,b,c_,d_ in T: A_,B_=Vector((a,b,z0)),Vector((c_,d_,H+1.52)); d=B_-A_; o=lathe([(.014,0),(.014,d.length)],(0,0,0),rp,8); o.data.transform(Matrix.Translation(A_)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    for i,(x,y,rz) in enumerate(((hx-1.62,.0,84),(hx+1.62,.0,-84),(hx-1.62,1.35,80),(hx+1.62,1.35,-80))): who('pull',x,y,rz,H+.22,i+2)
    who('jspeak',-1.45,-.15,50,0,0,**JES); mark('jesus',(-1.4,-.1,1.6))
    for n,x,y,rz,k,kw in (('manC',2.05,-.05,-64,7,dict(aba='#28406e')),('sitblind',2.95,.45,-60,6,{}),('manC',3.75,-.1,-66,1,dict(aba='#28406e')),('womA',3.0,1.75,-46,4,{}),('raise',1.75,1.95,-20,5,{}),('manB',.45,2.45,-6,3,{}),('womA',-.75,2.35,12,1,{}),('publican',-2.35,1.45,48,9,{}),('sitblind',-2.75,.15,68,8,{}),('womkneel',-3.55,.55,64,3,{}),('manA',-3.45,1.95,46,2,{}),('manC',-4.35,.35,64,5,{}),('manB',4.55,1.1,-60,2,{}),('childA',.95,-.75,-150,2,{})): who(n,x,y,rz,0,k,**kw)
    light('AREA',(hx-.4,.2,H+4.6),(hx,.6,1.2),900 if not night else 300,(1,.95,.8) if not night else (.8,.88,1),.8); lampobj((-4.7,3.3,1.75),2.2,True,70); box((-4.7,3.32,1.70),(.5,.3,.07),wd,.01); lampobj((4.7,3.3,1.75),2.2,True,70); box((4.7,3.32,1.70),(.5,.3,.07),wd,.01)
    hm=lambda X,Y:-3+fbm(X*.012+4,Y*.012,5,8)**1.4*40*np.clip((Y-60)/70,0,1); grid(-320,320,50,440,340,200,hm,earth('#8a7c50','#a8985f','#66763a',.45,.05))
    light('AREA',(0,-7.5,3.4),(0,.3,1.2),280 if night else 420,(1,.82,.6) if night else (1,.93,.8),4)
    cam((.05,-10.8,2.7),(.05,0,2.62),33,11.8,6.3)
def manto3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfcfc2',a=220,s=.62)
    if night: w=dusk(-42); HAZE[0]=('#9a7484',220,.6,.6)
    else: w,*_=skyday(elev=40,rot=-122,cloud=.42,sun=5,scol=(1,.89,.68),seed=8.7)
    fl=ashlar('#b89c70',.85,.62,.02,.45,axis='xy',var=.14); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); A_=ashlar('#cbb288',.95,.42,.016,.5); C_1=plaster('#dac8a4'); house(-7.6,5.0,5.6,5,4.0,A_,1.5,10,[(-.7,2.8,.6,.8)]); house(7.7,5.2,5.6,5,3.8,C_1,-1.5,-10,[(.7,2.6,.6,.8)]); house(-5.0,13,5,5,5.0,C_1,.8,5,[(-1,3.4,.6,.8)]); house(5.4,14,5.2,5,4.6,A_,-.8,-5,[(1,3.2,.6,.8)]); house(0,30,8,5,5.2,C_1,0,0,[(-2,3.4,.7,.9),(2,3.4,.7,.9)]); linen(-4.6,3.5,-2.6,6.4,3.3,fabric('#c9a878')) if False else None; o=grid(-1.6,1.6,-1,1,50,26,lambda X,Y:.12*np.sin(X*3.2)**2,fabric('#a8583a'),'tent'); o.data.transform(Matrix.Translation((4.7,2.5,2.65))@Matrix.Rotation(-.15,4,'Y'))
    who('jspeak',-.35,.15,24,0,0,**JES); mark('jesus',(-.35,.1,1.6)); e=who('jwash',.72,-.05,-74,0,1,tunic='#7a5a66',belt='#c9b48c',haircol='#2a1810',tone='#b98660',hd=.95) if False else who('womkneel',.62,-.10,-76,0,1,tunic='#8f6a4a',veil='#7f5a40',belt='#c9b48c',haircol='#2a1810',tone='#b98660',hd=.95); mark('mano',(.18,-.05,.75)); light('POINT',(.3,-.7,1.1),e=14,col=(1,.86,.6),size=.2)
    for i,(n,x,y,rz,k,kw) in enumerate((('manB',-1.45,.55,40,3,{}),('manC',-2.15,.0,54,7,{}),('orator',-1.25,1.45,20,2,{}),('womA',-2.95,.65,58,4,{}),('publican',-3.65,.1,64,9,{}),('raise',-2.35,1.6,38,5,{}),('manC',-4.45,.9,62,1,{}),('manC',1.55,.75,-44,1,dict(tunic='#efe6d0',aba='#6a2f5a',belt='#d2a138')),('manB',2.35,.15,-60,6,{}),('womA',3.05,.8,-58,2,{}),('publican',3.75,.05,-66,4,{}),('raise',2.25,1.75,-36,8,{}),('womA',4.55,.75,-64,5,{}),('manA',.55,1.75,-8,6,{}),('manC',-.35,2.35,2,3,{}),('womA',1.35,2.7,-14,3,{}),('manB',-1.45,2.75,14,2,{}),('childB',-1.75,-.65,70,2,{}),('childA',1.75,-.75,-70,3,{}))): who('manA' if n=='orator' else n,x,y,rz,0,k,**kw)
    for i in range(12): x,y=-3+.55*i,4.6+.4*(i%4); who(('manA','womA','manC')[i%3],x,y,(-1)**i*12,0,i,lo=True)
    if night: torchpole(-2.05,2.1,0,2.1,120); torchpole(2.95,2.0,0,2.1,120); light('AREA',(0,-7,3.8),(0,0,1),200,(1,.8,.56),3)
    else: light('AREA',(-1.5,-7,3.8),(0,0,1.1),310,(1,.94,.82),4)
    cam((0,-8.0,1.6),(0,0,1.38),41,8.4,6.3)
def ascension3(night=False):
    reset(); HAZE[0]=HZ(night,'#d6dbe2',a=280,s=.66)
    if night: w=skynight(moon=(24,-128),mst=1.0,low='#33548a',high='#070e22',stars=1.4,milky=.5)
    else: w,*_=skyday(elev=36,rot=-128,cloud=.62,sun=4.6,scol=(1,.91,.74),seed=6.7)
    glow(w,(0,1,.26),'#fff2cc',22,.6 if not night else .35); h=ladera(.5,9,5,6); z=seat(h); flores(h,700); jeru(night,80,190,-100,85,-13,130,6)
    zz=z(0,1.6)+1.62; A=dict(tunic='#f6f1e4',aba='#fbf7ec',belt='#e8d8a8',haircol='#2e1c10',tone='#b8845c',hd=.95); who('jopen',0,1.6,0,zz,0,**A); mark('jesus',(0,1.6,zz+1.25)); light('POINT',(0,.6,zz+1.5),e=80,col=(1,.95,.8),size=.4); light('POINT',(0,2.6,zz+1.4),e=150,col=(1,.95,.8),size=.5)
    mark('nube',(0,1.3,zz-.05))
    L=[('raise',-1.35,.05,-168,4),('jpray',-2.15,.65,-150,1),('womkneelb',-.65,-.35,176,1),('raise',1.25,.0,170,6),('kneelpray',.45,-.65,178,8),('raise',-3.0,.05,-146,9),('womA',5.1,.05,136,1),('raise',4.35,.3,140,2),('kneelpray',-2.35,-.65,-156,5),('manC',-3.95,.75,-138,7),('womkneelb',2.05,-.75,158,3),('raise',-4.75,.2,-136,3)]
    T=[('#d9cdb2','#35557a'),('#c9b083','#6a7a4a'),('#efe6d2','#8a4a3a'),('#b98f6a','#5a4438'),('#d8ccb0','#7a3b52')]
    for i,(n,x,y,rz,k) in enumerate(L): who(n,x,y,rz,z(x,y),k,**(dict(tunic=T[i%5][0],aba=T[i%5][1]) if n in('jpray','kneelpray','manC') else {}))
    B=dict(tunic='#fffaf0',belt='#ffe2a0',haircol='#a06a34',tone='#f0c49c',hd=.85); who('jose',2.55,1.75,-22,z(2.55,1.75),0,**B); who('jose',3.4,1.95,-26,z(3.4,1.95),1,**B); light('POINT',(3.0,.9,z(3,1)+2.0),e=34,col=(1,.94,.78),size=.3)
    olivo(-7.0,3.8,z(-7,3.8),1.15,4); olivo(8.0,4.4,z(8,4.4),1.2,8)
    light('AREA',(0,-7,3.8),(0,.3,1.3),130 if night else 240,(.88,.92,1) if night else (1,.95,.86),4)
    cam((0,-9.0,1.75),(0,0,2.12),39,10.2,6.3)
def gallo(x,y,z,rz,s=1):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); bd=simple('#7a3418',.5); nk=simple('#c8862a',.5); ng=simple('#1a2a26',.35); rj=simple('#b81c18',.45); am=simple('#d8a838',.5)
    def e_(c,q,m): o=boulder((0,0,0),q,m,2,0,4,.12); o.data.transform(M@Matrix.Translation(c)); o.name='ov'; return o
    e_((0,.02,.30),(.10,.17,.11),bd); e_((0,-.13,.42),(.065,.075,.13),nk); e_((0,-.17,.54),(.048,.055,.05),nk); e_((0,-.17,.605),(.012,.05,.035),rj); e_((0,-.215,.49),(.014,.018,.035),rj); o=lathe([(.016,0),(.001,.05)],(0,0,0),am,8); o.data.transform(M@Matrix.Translation((0,-.215,.55))@Matrix.Rotation(1.8,4,'X')); o.name='ov'
    for i in range(9):
        a=-.5+.125*i; V=[];F=[]
        for k in range(9): t=k/8; yy=.15+.30*math.sin(t*2.0); zz=.36+.42*math.sin(t*2.4)*(1-.05*i); V+=[(a*.22*t-.016*(1-t*.6),yy+.06*abs(a)*t,zz-.05*i*t*.6),(a*.22*t+.016*(1-t*.6),yy+.06*abs(a)*t,zz-.05*i*t*.6)]
        F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(8)]; o=mesh('ov',V,F,ng,False); o.data.transform(M)
    for a in (-1,1): o=lathe([(.010,0),(.012,.21)],(a*.045,.03,0),am,8); o.data.transform(M); o.name='ov'
def negacion3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22365e',a=200,s=.5)
    w=skynight(moon=(32,-126),mst=1.0 if night else 1.9,low='#2a4877' if night else '#4a6096',high='#070e22' if night else '#141f48',stars=1.4,cloud=.2); moon(w,(-.16,1,.19),.99988,5); glow(w,(-.16,1,.19),'#a9c4f2',320,.5); mark('luna',(-160,1000,190))
    fl=ashlar('#a08a66',.95,.72,.016,.45,axis='xy',var=.14); grid(-20,20,-9,40,280,260,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.04,fl); wl=ashlar('#b89c70',1.05,.48,.018,.5,var=.16); ms=ashlar('#cbb68e',9,9,0,.8,plain=True,var=.03); wd=ashlar('#5a3d24',.22,9,.012,.4,var=.16)
    # patio con galería alta a la derecha
    box((3.9,5.2,1.35),(7.6,2.6,.24),ms,.03); [box((x,4.05,.62),(.42,.42,1.25),ms,.02) for x in (.5,2.6,4.7,6.8)]; box((3.9,6.6,2.6),(7.8,.4,5.2),wl,.03); [box((6.1-2.2*i,6.36,2.9),(1.0,.1,2.1),simple('#120c08',.9) if i else simple('#5a3418',.9,0,'#ff9a40',.12),0) for i in range(2)]; box((3.9,3.95,1.95),(7.6,.10,.10),ms,.02); [box((x,3.95,1.72),(.10,.10,.46),ms,.01) for x in np.arange(.2,7.7,.55)]
    for i in range(5): box((-.35-.32*i,5.2,1.35-.26*(i+1)+.12),(.34,2.0,.26),ms,.02)
    box((-5.6,5.0,1.5),(6.4,.5,3.0),wl,.03); box((-2.0,4.95,1.7),(.6,.6,3.4),wl,.03); jeru(True,30,130,-70,30,-5,130,9)
    gallo(-3.1,4.9,3.0,-52,1.35); mark('gallo',(-3.1,4.9,3.7))
    # fuego
    [lathe([(.05,-.42),(.04,.42)],(0,0,0),simple('#2a1a10',.9),9).data.transform(Matrix.Translation((-.35,.35,.12))@Matrix.Rotation(k*.8,4,'Z')@Matrix.Rotation(1.35,4,'X')) for k in range(8)]; rocks(16,(-.95,.25,-.15,.85),lambda X,Y:X*0,rock(),(.07,.13),6); [flame((-.35+dx,.30,.12),hh,1,light_=False) for dx,hh in ((-.16,.42),(.0,.62),(.17,.45))]; light('POINT',(-.35,.05,.85),e=300,col=(1,.54,.2),size=.25); mark('humo',(-.35,.3,.7))
    e=who('jreach',-1.45,.15,66,0,0,tunic='#b99a68',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95) if False else who('jopen',-1.45,.10,58,0,0,tunic='#c9b78e',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95); mark('pedro',(-1.45,.1,1.6)); cr=who('debora',-2.75,.25,42,0,0,tunic='#a86a52',veil='#d8c49a',belt='#3f5a6a',haircol='#1d120a',tone='#a8704a',hd=.95); cr.scale=(-1,1,1); bpy.context.view_layer.update()
    for n,x,y,rz,k in (('manC',.75,.35,-60,7),('sitblind',.65,1.15,-34,6),('pull',1.35,1.25,-46,3),('womA',-1.05,1.55,14,4),('manB',-2.15,1.75,34,5)): who(n,x,y,rz,0,k)
    guerrero(2.35,.45,0,-58,1,1,'#8d9096',tun='#5a3a2a',grebas=False); guerrero(-4.05,1.35,0,48,1,2,'#8d9096',tun='#5a3a2a',grebas=False)
    # Jesús en la galería, atado, mira a Pedro
    j=who('jfold',2.35,4.45,-36,1.47,0,tunic='#e9e2d0',belt='#8a7a5a',haircol='#2e1c10',tone='#ad7a54',hd=.95); mark('jesus',(2.35,4.45,2.9)); light('AREA',(1.0,2.4,4.6),(2.35,4.4,2.5),150,(1,.92,.76),.7); guerrero(3.35,4.7,1.47,-24,1,1,'#8d9096',tun='#5a3a2a',grebas=False,escudo=False); who('manC',1.45,4.8,14,1.47,3,tunic='#efe6d0',aba='#28406e'); who('manC',4.55,4.7,-20,1.47,7,tunic='#efe6d0',aba='#6a2450')
    torchpole(5.6,3.7,0,2.3,120); torchpole(-3.4,4.4,0,2.0,90); light('AREA',(-2,-7,3.8),(-.3,.2,1),110 if night else 210,(.82,.88,1),3)
    cam((.15,-9.0,1.75),(.15,0,1.62),37,9.8,6.3)
def pazvosotros3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.3,low='#2a4877',high='#070e22',stars=1.2)
    else: dusk(12); HAZE[0]=None
    pl,st=cuarto(night,'#b8966a','#8f7350',[(-5.3,-4.1,1.5,3.0),(4.1,5.3,1.5,3.0)],H=4.2); wd=ashlar('#54371f',.24,9,.012,.4,var=.18); ir=simple('#4a4c52',.4,.9)
    # puerta cerrada con tranca
    box((0,4.12,1.45),(2.3,.14,2.9),wd,.02); [box((s*1.28,4.08,1.55),(.26,.26,3.1),st,.02) for s in (-1,1)]; box((0,4.08,3.12),(3.0,.30,.28),st,.02); box((0,3.98,1.5),(2.5,.12,.18),ashlar('#7a5232',2,.2,.01,.5),.02); [box((0,4.03,q),(2.2,.04,.09),ir,.01) for q in (.5,2.4)]
    A=dict(tunic='#f6f1e4',aba='#efe4cc',belt='#c9a45c',haircol='#2e1c10',tone='#b8845c',hd=.95); who('jopen',0,1.55,0,.0,0,**A); mark('jesus',(0,1.55,1.35)); light('POINT',(0,.6,1.8),e=46,col=(1,.93,.76),size=.35); light('POINT',(0,2.9,1.7),e=170,col=(1,.92,.72),size=.5)
    T=[('#d9cdb2','#35557a'),('#c9b083','#6a7a4a'),('#efe6d2','#8a4a3a'),('#b98f6a','#5a4438'),('#d8ccb0','#7a3b52')]
    who('kneelpray',.95,.35,-150,0,2,tunic='#d8c49a',aba='#5a6a3a',haircol='#3a2416',tone='#a8744c',hd=.95); mark('tomas',(.95,.35,1.1))
    for i,(n,x,y,rz,k) in enumerate((('raise',-1.55,1.05,58,4),('jpray',-2.35,.35,66,1),('kneelpray',-1.25,-.15,130,8),('manC',-3.05,1.35,62,7),('raise',1.85,1.25,-58,6),('publican',2.65,.45,-66,9),('manC',3.25,1.45,-60,1),('bowup',-3.55,.15,72,2),('womA',3.95,.65,-66,3),('jpray',-4.35,1.25,64,5),('womkneel',2.05,-.45,-70,1))): who(n,x,y,rz,0,k,**(dict(tunic=T[i%5][0],aba=T[i%5][1]) if n in('jpray','kneelpray','manC','bowup') else {}))
    [lampobj((x,4.05,1.9),2.2,True,50) for x in (-2.7,2.7)]; [box((x,4.08,1.85),(.5,.3,.07),wd,.01) for x in (-2.7,2.7)]; tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); box((4.9,2.6,.62),(1.5,.9,.07),tw,.02); [box((4.9+a*.6,2.6+b*.35,.3),(.09,.09,.6),tw,.01) for a in(-1,1) for b in(-1,1)]; jar(4.7,2.6,.66,.5); jar(-5.4,2.9,0,1.05)
    light('AREA',(0,-6.5,3.3),(0,.3,.9),230 if night else 320,(1,.84,.62),3)
    cam((0,-7.8,1.5),(0,0,1.28),41,8.4,6.3)
def brasas3(night=False):
    reset(); HAZE[0]=HZ(night,'#d9bda4',a=420,s=.6)
    if night: w=skynight(moon=(28,-124),mst=1.0,low='#4a5f92',high='#0a1330',stars=1.1,glow='#c98a7a',amb=1.2)
    else: w,*_=skyday(elev=9,rot=-32,cloud=.55,sun=4.2,scol=(1,.72,.44),grad=[(0,'#ffcf95'),(.10,'#f3b79a'),(.32,'#9fb0cf'),(1,'#4a6ea8')],ccol='#ffd9b8',cdark='#a98f9c',seed=3.4)
    glow(w,(-.36,1,.05),'#ffc27a',14,.7 if not night else .15); mark('sol',(-360,1000,60)); h=sand(col=('#a88a62','#d0b48a')); sea(-.42,2.4,night,'#2a6c7a'); z=seat(h); rocks(110,(-9,9,-5,2.3),h,rock(),(.03,.24),5); hm=lambda X,Y:-10+fbm(X*.007+4,Y*.007,5,8)**1.5*90*np.clip((Y-380)/140,0,1); grid(-700,700,370,860,320,110,hm,earth('#8d8260','#a89a72','#6d7a4a',.4,.03))
    x0,y0=.05,.25; zz=z(x0,y0); rocks(18,(x0-.42,x0+.42,y0-.34,y0+.34),h,rock('#6a6258','#a09686',1.1,.2),(.07,.12),7); r=np.random.RandomState(3); co=simple('#3a0f06',.9,0,'#ff5210',2.6); cn=simple('#17110e',.95)
    for i in range(60): a,b=r.normal(0,.15),r.normal(0,.12); s=r.uniform(.025,.055); boulder((x0+a,y0+b,zz+.05+r.uniform(0,.05)),(s,s,s*.8),co if i%2 else cn,i%7,0,2,.6)
    pz=simple('#a88a5a',.35,.35); [lathe([(.001,-.15),(.02,-.11),(.042,-.02),(.04,.05),(.024,.10),(.012,.125),(.04,.17),(.001,.15)],(0,0,0),pz,10).data.transform(Matrix.Translation((x0-.12+.12*i,y0,zz+.16))@Matrix.Rotation(.2*i-.2,4,'Z')@Matrix.Rotation(1.5708,4,'X')@Matrix.Diagonal((.6,1,1,1))) for i in range(3)]; [boulder((x0+.62+.2*i,y0-.15,z(x0+.6,y0)+.05),(.12,.10,.045),plaster('#c08a4c'),i,0,4,.4) for i in range(3)]; light('POINT',(x0,y0-.15,zz+.5),e=60 if not night else 110,col=(1,.48,.16),size=.2); mark('humo',(x0,y0,zz+.25)); flame((x0,y0-.05,zz+.10),.22,1,light_=False)
    rk=rock('#7c7468','#b5ab98',1.1,.2); boulder((-1.05,.65,z(-1,.6)+.16),(.52,.42,.32),rk,3,10,5,.4); who('sitspeak',-1.05,.40,46,z(-1,.4)+.06,0,**JES); mark('jesus',(-1.05,.4,1.2)); boulder((1.25,.65,z(1.2,.6)+.16),(.52,.42,.32),rk,6,10,5,.4); who('sitting',1.25,.40,-52,z(1.2,.4)+.06,0,tunic='#c9b78e',aba='#4f6078',belt='#4a2f1c',haircol='#6a6055',tone='#a8744c',hd=.95); mark('pedro',(1.25,.4,1.2))
    for n,x,y,rz,k in (('sitblind',2.45,.75,-60,8),('manC',3.15,1.35,-56,7),('sitblind',3.45,.25,-68,3),('manB',4.25,1.1,-62,5),('kneelpray',2.75,-.35,-74,4)): who(n,x,y,rz,z(x,y),k)
    barca(-5.6,4.4,16,.56,night,-.52,False); barca(6.6,8.8,-12,.58,night,-.5,True); rebano([(-3.3,.45,58,1,0),(-3.95,-.2,70,1,0),(-4.5,.85,52,.95,1),(-2.75,-.45,78,.8,0)],h)
    N,Mx=26,12; V=[];F=[]; rm=simple('#b89a68',.8)
    def tubo(p,q,rr=.010):
        p,q=np.array(p),np.array(q); d=q-p; L=np.linalg.norm(d)+1e-6; d=d/L; a=np.cross(d,[.3,.2,1]); a/=np.linalg.norm(a); b=np.cross(d,a); i=len(V)
        for c_ in (p,q): V.extend([c_+rr*(math.cos(t)*a+math.sin(t)*b) for t in (0,2.09,4.19)])
        F.extend([(i+k,i+(k+1)%3,i+3+(k+1)%3,i+3+k) for k in range(3)])
    G=np.zeros((N,Mx,3))
    for i in range(N):
        for j in range(Mx): x=-3.3+2.0*i/(N-1)+.10*math.sin(j*.9); y=1.75+.9*j/(Mx-1)+.08*math.sin(i*.8); G[i,j]=(x,y,z(x,y)+.05+.10*abs(math.sin(i*.7+j*.9)))
    for i in range(N-1):
        for j in range(Mx-1): tubo(G[i,j],G[i+1,j+1]); tubo(G[i+1,j],G[i,j+1])
    mesh('red',V,F,rm,False)
    light('AREA',(0,-7,3.4),(0,0,.8),120 if night else 270,(1,.86,.72),4)
    cam((0,-8.0,1.55),(0,0,1.20),41,8.4,6.3)
