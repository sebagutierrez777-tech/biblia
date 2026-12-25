from sc37 import *
def arbolsalmo3(night=False):
    reset(); w=cielo(night,30,-126,.45,4.6,'#d4cfb4',a=280); sr=lambda Y:-2.4+.8*np.sin(Y*.42+1); f=lambda X,Y:(fbm(X*.2+5,Y*.2,3,6)-.5)*.6-.75*np.exp(-(((X-sr(Y))/.95)**4))+.1; grid(-60,60,-9,110,640,600,f,earth('#8a7446','#bfa664','#6f8438',.6,.85)); z=seat(f); wt=water('#3f8e98' if not night else '#1f3f62',.03,3,.3,.04,(1,1.6,1)); ys=np.linspace(-7,30,160); V=[]
    for y in ys: c_=sr(y); V+=[(c_-1.5,y,-.30),(c_+1.5,y,-.30)]
    mesh('arroyo',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(159)],wt); montes(('#8a8450','#b0a468','#6a7f44'),.45,46,y0=60,z0=-4); mark('agua',(-2.4,.8,-.28)); mark('agua2',(-2.6,3.4,-.28)); flores(lambda X,Y:np.where(np.abs(X-sr(Y))<1.3,-2,np.where(X>1.6,-2,f(X,Y))),900); [juncos([(x,y,z(x,y),.22)],22,.8,i+3,'#6f8a40') for i,(x,y) in enumerate(((-3.8,1.6),(-1.0,2.6),(-4.0,.4)))]
    # árbol plantado junto a las aguas
    X,Y=-.7,4.6; zz=z(X,Y); tree((X,Y,zz-.1),8.6,4.0,11,leaf='#4f7f30',leaf2='#8fb552',leaves=60000,ls=.078,tw=.34,gnarl=.45,lw=.5); r=np.random.RandomState(4); [boulder((X+r.normal(0,1.0),Y-1.7+r.normal(0,.2),zz+3.5+r.normal(0,.3)),(.085,.085,.09),simple(('#c8372e','#d8622a')[i%2],.4),i%4,0,3,.1) for i in range(30)]; mark('arbol',(X,2.0,3.0))
    tw=rock('#7a6650','#a89070',2,.4); boulder((-.35,1.25,z(-.3,1.2)+.18),(.50,.38,.28),tw,3,0,5,.3); e=who('sitspeak',-.35,1.02,16,z(-.3,1.0)+.04,0,1.04,**barba(tunic='#efe6d0',aba='#3f5a78',belt='#c9962e',haircol='#5a3a24',hd=.7)); mark('justo',(-.35,1,1.4)); lz((-1.5,-1.4,4.4),(-.3,1,1.1),170)
    pp=plaster('#ead8ac'); a,b=mano(e,'L',(0,-.05,.04)),mano(e,'R',(0,-.05,.04)); m=(a+b)/2; ik=simple('#2a1a10',.9)
    def ro():
        M=Matrix.Translation((m.x,m.y-.05,m.z+.02))@Matrix.Rotation(math.radians(14),4,'Z')@Matrix.Rotation(.5,4,'X'); o=grid(-.26,.26,-.17,.17,30,8,lambda X,Y:.003+0*X,pp); o.data.transform(M)
        for s in (-1,1): o=lathe([(.001,-.19),(.026,-.19),(.026,.19),(.001,.19)],(0,0,0),pp,16); o.data.transform(M@Matrix.Translation((s*.27,0,.018))@Matrix.Rotation(1.5708,4,'X'))
        for i in range(18): box((-.12+.12*(i%3),.10-.03*(i//3),.006),(.08,.008,.001),ik,0).data.transform(M)
    pegado(e,ro); mark('rollo',tuple(m)); who('childsit',.55,.55,-36,z(.5,.5)+.02,1,1.05); who('womsit' if False else 'womkneel',1.05,1.0,-46,z(1,1),2)
    # la era: el viento se lleva la paja
    ey=earth('#c8a868','#e0c88a','#c8b070',0,.95); o=mesh('era',[(3.5+1.9*math.cos(t),1.75+.95*math.sin(t),z(3.5,1.7)+.09) for t in np.linspace(0,6.283,49)[:-1]],[tuple(range(48))],ey); g_=boulder((3.5,1.9,z(3.5,1.9)+.12),(.75,.5,.30),plaster('#d8b45a'),3,0,5,.25); paja((3.5,1.8,z(3.5,1.8)+.22),(1.0,.55,.16),1600,3); u=who('siembra',2.6,1.75,70,z(2.6,1.7)+.05,3,tunic='#c0a880'); q=mano(u,'R',(0,-.05,.02)); wk=rock('#5a3d26','#8a6440',6,.2); pegado(u,lambda:(tubo3([q-Vector((0,0,.4)),q+Vector((0,-.1,.75))],lambda t:.018,wk,8),[tubo3([q+Vector((a*.05,-.1,.72)),q+Vector((a*.12,-.13,1.0))],lambda t:.012,wk,6) for a in(-1,0,1)])); mark('paja',(3.4,1.6,1.5)); who('manB',4.5,1.1,-58,z(4.5,1.1),5); animal('buey',4.6,3.4,z(4.6,3.4),-70,.9,'#8a5a36',.4); who('womA',-4.2,1.0,54,z(-4.2,1),1); who('manC',-4.9,1.7,56,z(-4.9,1.7),7)
    if night: fogata(1.6,2.0,z(1.6,2.0),1.0,130)
    cierre(night,270,185,0,1.56)
def cielos3(night=False):
    reset()
    if night: w=skynight(moon=(20,24),mst=.9,low='#2c4a80',high='#060b1f',stars=2.4,milky=1.1,amb=1.1)
    else: w,*_=skyday(elev=7,rot=-168,cloud=.6,cs=.9,sun=3.4,scol=(1,.76,.46),grad=[(0,'#ffd890'),(.10,'#f8aa6a'),(.28,'#b896a8'),(.6,'#5a78b0'),(1,'#2a4a88')],ccol='#ffe4b8',cdark='#a06a70',seed=9.2,cloudst=1.0)
    HAZE[0]=HZ(night,'#f0c090',a=300,s=.7); f=lambda X,Y:(fbm(X*.25+4,Y*.25,3,6)-.5)*.5+.75*np.exp(-(((X+.9)/3.2)**2+((Y-1.4)/1.8)**2)); grid(-70,70,-9,120,560,520,f,earth('#7a6644','#a8905c','#6a7a3a',.5,.8)); z=seat(f); grass(2600,(-9,9,-3,9),f) if False else None; montes(('#6a5a4a','#98805f','#5f6a40'),.3,16,y0=70,z0=-4); jeru(night,46,90,8,46,-4,50,5,muro=False,templo=False)
    d=who('raise',-.95,1.15,14,z(-.9,1.1),0,1.05,**barba(tunic='#e6dcc4',aba='#7a2f3a',belt='#c9962e',haircol='#6a3a1e',hd=.6)); mark('david',(-.95,1.1,2.8)); light('AREA',(1.4,4.5,5.0),(-.9,1.1,1.6),260 if night else 420,(.78,.86,1) if night else (1,.80,.50),1.1); lz((-2.0,-1.5,4.8),(-.8,1,1.6),150 if night else 110); mark('sol',(1.6,60,9))
    a=set(bpy.context.scene.objects); boulder((-1.75,.95,z(-1.7,.9)+.10),(.46,.34,.24),rock('#7a6650','#a89070',2,.4),3,0,5,.3); h_=who('childsit',.35,.65,-20,z(.3,.6)+.03,1,1.08); who('sitharp',-1.75,.78,30,z(-1.7,.7)+.02,3,1.0,tunic='#d8c49a',aba='#6a4a2a',haircol='#2a1a10'); lira(bpy.context.scene.objects[h_.name] if False else INST[-1][1],1.0); mark('arpa',(-1.7,.7,1.0))
    rebano([(-3.9,1.7,60,1,0),(-3.1,2.5,40,1,0),(-4.7,2.6,80,1,1),(1.5,1.9,-50,1,0),(2.4,1.3,-70,1,1),(3.2,2.4,-60,1,0),(4.1,1.4,-50,1,0),(2.2,3.4,30,1,1),(4.9,2.9,-40,1,0),(1.2,.6,-60,.7,1)],f); gn((('manC',3.35,.75,-52,5,{}),('womA',-3.45,.7,52,2,{}),('sitblind',-4.3,.45,56,7,{}),('childA',4.1,.55,-56,2,{})),z)
    olivo(-6.4,4.6,z(-6.4,4.6),1.35,4)
    if night: fogata(.9,1.75,z(.9,1.7),.95,110)
    frente(night,170,150,(1,.86,.68)); cam((0,-7.9,1.6),(0,0,1.86),41,8.8,6.3)
def ciervo3(night=False):
    reset(); w=cielo(night,28,-126,.5,8.3,'#cfd0b8',a=230); sr=lambda Y:.4+1.0*np.sin(Y*.35+.4)+.10*np.maximum(Y-4,0); aw=lambda Y:1.5-.02*np.clip(Y,0,30); f=lambda X,Y:(fbm(X*.22+7,Y*.22,3,6)-.5)*.7-1.0*np.exp(-(((X-sr(Y))/aw(Y))**4))+.16*np.clip((Y-9)/8,0,1)*6*np.clip(np.abs(X-sr(Y))/6,0,1)+.12; grid(-60,60,-9,110,660,620,f,earth('#7f7446','#a89a5c','#5f7f34',.7,.8)); z=seat(f); wt=water('#3a8a92' if not night else '#1f3f62',.03,3.4,.34,.05,(1,1.5,1)); ys=np.linspace(-7,40,200); V=[]
    for y in ys: c_=sr(y); V+=[(c_-2.6,y,-.36),(c_+2.6,y,-.36)]
    mesh('arroyo',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(199)],wt); montes(('#6f7f4a','#98a064','#55703a'),.6,50,y0=55,z0=-4); mark('agua',(.2,.7,-.34)); mark('agua2',(1.6,4.2,-.34)); rk=rock('#6d6456','#a0988a',1.4,.5); r=np.random.RandomState(5); [boulder((sr(y)+s*(aw(y)+r.uniform(-.1,.35)),y,z(sr(y)+s*1.7,y)+.04),(r.uniform(.14,.42),r.uniform(.14,.36),r.uniform(.10,.26)),rk,i,r.rand()*3,5,.35) for i,(y,s) in enumerate([(q*.62-.9,(-1)**q) for q in range(26)])]
    # la cierva bebe y el ciervo brama
    fiera('ciervo',-1.35,1.25,z(-1.3,1.2),62,1.10); mark('ciervo',(-.7,.9,1.7)); fiera('ciervo',-2.75,2.6,z(-2.7,2.6),56,1.0); fiera('ciervo',2.9,3.3,z(2.9,3.3),-64,1.0); fiera('ciervo',-3.8,1.6,z(-3.8,1.6),68,.78); lz((-2.4,-1.4,5),(-1.1,1.2,1.0),150)
    p=who('jbless',2.45,1.2,-40,z(2.45,1.2),0,1.05,**barba(tunic='#efe6d0',aba='#4f6078',belt='#4a2f1c',haircol='#5a5048')); mark('salmista',(2.45,1.15,1.8)); light('AREA',(3.4,-1.4,4.8),(2.1,.8,1.3),130,(1,.93,.76),.9); who('womkneel',3.25,.7,-52,z(3.2,.7),1); who('childA',3.65,1.15,-54,z(3.6,1.1),2); who('sitblind',4.0,.4,-58,z(4,.4)+.02,7); who('manC',4.55,1.2,-58,z(4.5,1.2),4)
    for i,(x,y,H) in enumerate(((-5.4,3.6,4.8),(5.6,4.4,5.0),(-3.9,6.6,5),(4.6,8.6,5),(-6.5,9,5.4),(7.4,9.5,5.4))): tree((x,y,z(x,y)-.1),H,H*.72,i+4,leaf='#4f6f34',leaf2='#84a050',leaves=24000 if y<6 else 9000,ls=.08 if y<6 else .13,tw=.3)
    flores(lambda X,Y:np.where(np.abs(X-sr(Y))<aw(Y)+.35,-2,f(X,Y)),900); [juncos([(x,y,z(x,y),.2)],26,.8,i+2,'#6f8a40') for i,(x,y) in enumerate(((-1.6,.1),(-1.9,3.4),(3.4,2.3)))]
    if night: fogata(3.2,2.0,z(3.2,2.0),1.0,130)
    cierre(night,270,185,.1,1.24)
def cosecha3(night=False):
    reset(); w=cielo(night,30,-126,.5,9.7,'#d4d2b8',a=300); f=lambda X,Y:(fbm(X*.12+3,Y*.12,3,6)-.5)*.9+np.clip((Y-9)/30,0,1)*3.4*(.6+.4*np.sin(X*.18+1))+.05; grid(-70,70,-9,120,640,600,f,earth('#8f7c46','#c4aa62','#6f8a3a',.7,.8)); z=seat(f); montes(('#6f8a48','#a8ac64','#55753a'),.7,46,y0=75,z0=-2)
    st=simple('#e0b852',.8); r=np.random.RandomState(5); V=[];F=[]; X=r.uniform(-14,14,24000); Y=2.7+18*r.uniform(0,1,24000)**1.7; ok=(np.abs(X-1.2+.12*Y)>.65); X,Y=X[ok],Y[ok]; Zb=f(X,Y); 
    for x,y,b in zip(X,Y,Zb): q=r.uniform(.75,1.1); dx,dy=r.normal(0,.07),r.normal(0,.05); k=len(V); V+=[(x-.007,y,b),(x+.007,y,b),(x+dx+.005,y+dy,b+q*.8),(x+dx-.005,y+dy,b+q*.8),(x+dx-.022,y+dy,b+q*.82),(x+dx+.022,y+dy,b+q*.82),(x+dx*1.2,y+dy*1.2,b+q)]; F+=[(k,k+1,k+2,k+3),(k+4,k+5,k+6)]
    mesh('trigo',V,F,st,False); rebano([(r.uniform(-16,16),r.uniform(23,36),r.uniform(0,360),1.1,i%3==0) for i in range(26)],f)
    # la familia da gracias con la cosecha y las primeras lluvias
    a=who('raise',-.15,1.05,6,z(-.1,1),0,1.05,**barba(tunic='#efe6d0',aba='#6a4a2a',belt='#c9962e',haircol='#a39c90')); mark('padre',(-.15,1,2.7)); lz((-1.8,-1.4,5),(-.1,1,1.4),160)
    for n,x,y,rz,k,kw in (('womA',-1.05,.95,28,1,dict(tunic='#b8523a',veil='#efe2c4')),('raise',.85,.9,-24,3,dict(tunic='#d8c49a',haircol='#2a1a10')),('womA',1.75,1.05,-36,2,dict(tunic='#4f7a6a',veil='#efe6d0')),('childA',-.65,.25,16,1,{}),('childB',.45,.15,-14,2,{}),('manB',-1.95,.75,42,5,{}),('womkneel',-2.75,.55,48,3,{}),('jpray',-3.55,.95,52,8,{}),('womA',-4.35,.6,56,4,{}),('manC',2.6,.7,-44,6,{}),('womkneel',3.3,.45,-50,1,{}),('raise',4.0,.95,-54,7,{}),('sitblind',4.6,.4,-58,5,{})): who(n,x,y,rz,z(x,y)+(.02 if n=='sitblind' else 0),k,**kw)
    [gavilla(x,y,z(x,y),1.05,i) for i,(x,y) in enumerate(((-1.55,1.5),(-2.35,1.75),(1.35,1.7),(2.25,1.6),(3.1,1.4),(-3.2,1.6),(-4.9,1.4),(4.9,1.5)))]; ly=ashlar('#8a6a38',.10,.035,.006,.35,var=.3)
    for i,(x,y,cs) in enumerate(((-1.55,.15,('#7a2f5a','#5a2048')),(1.25,.05,('#d89a2a','#c8372e')),(2.35,-.1,('#6f8a34','#d8622a')))): lathe([(.001,0),(.22,0),(.31,.20),(.29,.20),(.001,.03)],(x,y,z(x,y)),ly,34); fruta((x,y,z(x,y)+.20),34,cs,.045,i+1,(.13,.13,.05))
    jar(-.15,.0,z(-.1,0),.5); olivo(6.4,3.4,z(6.4,3.4),1.2,4); mark('lluvia',(0,30,12))
    if night: fogata(.25,1.9,z(.2,1.9),1.0,130)
    cierre(night,290,190,0,1.46)
def sedientos3(night=False):
    reset(); ciudad(night,seed=6.1,rot=-126,day='#d2cab2'); fl=ashlar('#b89c70',.85,.62,.02,.45,axis='xy',var=.14); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); C_1=plaster('#dcc8a4'); A_=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); house(-6.4,5.2,5.2,4.6,3.3,A_,1.2,6,[(-.9,2.3,.6,.7)]); house(6.9,5.4,5.4,4.6,3.4,C_1,-1.4,-6,[(1.0,2.3,.6,.7)]); house(9,12,5,4.6,3.6,A_,-.6,-8); house(-9,13,5,4.6,3.6,C_1,.6,8)
    # fuente de la plaza: brota y corre
    st=ashlar('#d0bc90',.7,.4,.016,.5,var=.12); wt=water('#4a98a4' if not night else '#22466a',.02,4,.3,.03); X,Y=0,2.9; lathe([(1.95,0),(1.95,.55),(1.72,.55),(1.68,.12),(.001,.12)],(X,Y,0),st,64); mesh('pila',[(X+1.71*math.cos(a),Y+1.71*math.sin(a),.44) for a in np.linspace(0,6.283,65)[:-1]],[tuple(range(64))],wt); lathe([(.30,.1),(.22,.3),(.22,1.15),(.34,1.25),(.86,1.42),(.90,1.52),(.80,1.52),(.001,1.40)],(X,Y,0),st,48); mesh('taza',[(X+.81*math.cos(a),Y+.81*math.sin(a),1.50) for a in np.linspace(0,6.283,49)[:-1]],[tuple(range(48))],wt); lathe([(.10,1.4),(.08,1.95),(.16,2.05),(.001,2.1)],(X,Y,0),st,24); wf=simple('#dff4fa',.08,0,'#cfeaf4',.12)
    for i in range(16):
        a=i/16*6.283; tubo3([(X+math.cos(a)*(.10+.62*t),Y+math.sin(a)*(.10+.62*t),2.05+.32*t-1.25*t*t+.35*t) for t in np.linspace(0,1,14)],lambda t:.010+.004*t,wf,6)
    for i in range(22): a=i/22*6.283; tubo3([(X+math.cos(a)*(.88+.20*t),Y+math.sin(a)*(.88+.20*t),1.50-1.05*t*t) for t in np.linspace(0,1,10)],lambda t:.012,wf,6)
    mark('chorro',(X,Y,2.1)); mark('agua',(X,Y-1.2,.5)); mark('agua2',(X,Y,1.5))
    i_=who('jopen',0,.95,2,0,0,1.05,**barba(tunic='#efe6d0',aba='#6a3a5a',belt='#4a2f1c',haircol='#8a8278')); mark('isaias',(0,.9,1.8)); lz((-1.7,-1.4,5),(0,.9,1.3),150)
    w_=who('womA',-1.25,1.15,120,0,1,tunic='#7a5a4a',veil='#c8b48c'); jar(-1.75,1.05,0,.75); u=who('kneelpray',-2.05,.75,50,0,3,1.0,tunic='#8f7a58',aba='#6a5a48',haircol='#5a5048'); c_=copa(1.15,.35,0,plaster('#a5633a'),1.2) if False else None; b=who('jreach',1.35,1.05,-54,0,2,1.0,tunic='#a89470',aba='#4e6a5a',haircol='#2a1a10'); q=mano(b,'R',(0,-.06,.03)); pegado(b,lambda:lathe([(.001,0),(.05,.01),(.085,.07),(.08,.07),(.001,.02)],tuple(q),plaster('#a5633a'),24))
    gn((('childB',-1.45,.05,40,1,{}),('womkneel',2.05,.35,-46,2,dict(tunic='#6a5a62',veil='#a89a84')),('childA',1.65,-.05,-40,2,{}),('manB',-2.85,1.15,54,6,{}),('womA',-3.55,.6,56,4,{}),('sitblind',-2.85,.0,50,8,dict(tunic='#8f7a58')),('manC',-4.35,1.05,58,7,{}),('womA',2.85,.95,-52,3,{}),('manB',3.55,.55,-56,5,{}),('womA',4.25,1.05,-58,1,{}),('sitblind',3.05,-.05,-52,7,{})))
    [jar(x,y,0,s) for x,y,s in ((.85,.25,.55),(-.75,.15,.5),(2.45,1.65,.8))]
    if night: torchpole(-2.5,2.3,0,2.1,140); torchpole(2.55,2.4,0,2.1,140)
    cierre(night,290,195,0,1.46)
def fruto3(night=False):
    reset(); w,h,z=rural(night,8.8,30,-126,.45,'#d0d2ba',.6,40,hier=2600,suelo=('#8f7a4a','#bfa668','#6d7f3a',.7,.8)); flores(h,900); wl=ashlar('#a89068',.6,.32,.03,.5,var=.25); [box((x,9.0,z(x,9)+.4),(2.3,.4,.9),wl,.05) for x in np.arange(-10,11,2.35)]
    r=np.random.RandomState(8); 
    for i,(x,y,H,c) in enumerate(((-3.7,3.4,4.0,'#d8622a'),(0.1,3.9,4.4,'#c8372e'),(3.8,3.4,4.0,'#e0a03a'),(-6.6,6.0,4.4,'#c8372e'),(6.7,6.0,4.4,'#d8622a'),(-2.2,7.4,4.2,'#e0a03a'),(2.6,7.6,4.2,'#c8372e'))):
        tree((x,y,z(x,y)-.1),H,H*.8,i+3,leaf='#4f7a30',leaf2='#8ab050',leaves=26000 if y<5 else 10000,ls=.085 if y<5 else .13,tw=.32,gnarl=.4); m=simple(c,.38); [boulder((x+r.normal(0,.75),y-1.0+r.normal(0,.25),z(x,y)+H*.44+r.normal(0,.28)),(.085,.085,.085),m,j%4,0,3,.08) for j in range(34 if y<5 else 14)]
    mark('arbol',(.1,3.2,2.9)); ly=ashlar('#8a6a38',.10,.035,.006,.35,var=.3); fr=('#c8372e','#d8622a','#e0a03a')
    def canasta(x,y,s=1,zz=None): zz=z(x,y) if zz is None else zz; lathe([(.001,0),(.22*s,0),(.31*s,.20*s),(.29*s,.20*s),(.001,.03)],(x,y,zz),ly,34); fruta((x,y,zz+.19*s),30,fr,.052*s,int(x*7)%9,(.13*s,.13*s,.05))
    a=who('jreach',-.55,1.05,54,z(-.5,1),0,1.03,**barba(tunic='#efe6d0',aba='#3f6a7a',haircol='#5a3a24',hd=.7)); q=mano(a,'R',(0,-.08,.02)); pegado(a,lambda:[boulder((q.x+dx,q.y,q.z+dz),(.05,.05,.05),simple('#c8372e',.35),1,0,3,.06) for dx,dz in ((0,.03),(.07,.02),(.03,.09))]); mark('dador',(-.55,1,1.7)); b=who('womA',.45,.95,-48,z(.4,.9),1,1.0,tunic='#8a5a6a',veil='#d8c8a4',haircol='#b5aea3'); mark('anciana',(.45,.9,1.6)); lz((-1.8,-1.4,5),(0,1,1.2),160); canasta(.0,.55,1.0)
    who('abrazo',1.75,1.0,-20,z(1.7,1),2,1.0); who('manC',2.12,1.12,-150,z(2.1,1.1),5) if False else None
    gn((('raise',-1.65,1.35,150,3,dict(tunic='#d8c49a')),('childA',-1.25,.35,40,1,{}),('childB',-1.75,.15,46,2,{}),('womA',-2.55,1.0,50,3,dict(tunic='#b8623c',veil='#efe2c4')),('kneelpray',-3.05,.35,52,6,{}),('manB',-3.75,.9,56,7,{}),('womA',-4.45,.6,58,4,{}),('womkneel',2.55,.45,-50,2,{}),('manC',2.95,1.15,-52,8,{}),('sitharp',3.55,.55,-54,3,dict(haircol='#2a1a10')),('womA',4.2,1.0,-58,1,{}),('childsit',.95,.15,-30,1,{})),z); [lira(o,1.0) for n,o in INST if n=='sitharp']; canasta(-2.2,.45,.9); canasta(1.45,.0,.9)
    if night: fogata(1.1,2.2,z(1.1,2.2),1.0,140)
    cierre(night,300,195,0,1.42)
def olivo3(night=False):
    reset(); w,h,z=rural(night,3.6,28,-126,.5,'#d2ceb2',.4,44,hier=2000,suelo=('#94784e','#c2a470','#74803a',.5,.8)); [olivo(x,y,z(x,y),s,i+2,.5 if y>7 else .8) for i,(x,y,s) in enumerate(((-6.2,5.0,1.3),(6.3,5.2,1.3),(-3.6,9.0,1.3),(3.4,9.5,1.3),(0,13,1.4),(-8,12,1.4),(8,13,1.4)))]
    # el olivo viejo y las ramas injertadas
    X,Y=.35,2.4; zz=z(X,Y); bk=rock('#5b4c3c','#8f7c64',3,.8); [tubo3([(X+R_*math.cos(p+q*3.4),Y+.8*R_*math.sin(p+q*3.4),zz-.15+q*1.95) for q in np.linspace(0,1,16) for R_ in [.20-.07*q+.16*max(0,.22-q)*3]],lambda t:.17-.07*t+.10*max(0,.2-t)*3+.02*math.sin(t*13+p),bk,16,'tronco') for p in (0,1.6,3.2,4.7)]; tree((X,Y+.1,zz+1.35),2.9,3.4,8,leaf='#66734e',leaf2='#a0aa84',bark='#5b4c3c',leaves=30000,ls=.060,tw=.40,gnarl=.7,lw=.2); mark('olivo',(X,Y-.4,2.6))
    lf=simple('#8fc04a',.6); rb=fabric('#d8c8a0'); r=np.random.RandomState(3)
    for sx,y0,zz0 in ((-1,Y-.36,zz+1.05),(1,Y-.36,zz+1.22)):
        P0=Vector((X+sx*.16,y0+.12,zz0+.12)); P1=P0+Vector((sx*.62,-.12,.42)); tubo3([tuple(P0),tuple(P0+Vector((sx*.3,-.08,.16))),tuple(P1)],lambda t:.045-.026*t,rock('#7a8a4a','#a0b060',4,.2),12); tubo3([tuple(P0+Vector((sx*q,-.02*q*5,.28*q))) for q in (.0,.05,.10,.14)],lambda t:.066,rb,12)
        V=[];F=[]
        for i in range(90): t=r.uniform(.3,1.05); c=P0.lerp(P1,t)+Vector((r.normal(0,.05),r.normal(0,.05),r.normal(0,.05))); d=Vector((r.normal(0,1),r.normal(0,1),r.normal(.3,1))).normalized(); u=d.cross(Vector((0,0,1))).normalized()*.022; k=len(V); V+=[tuple(c),tuple(c+d*.07+u),tuple(c+d*.17),tuple(c+d*.07-u)]; F.append((k,k+1,k+2,k+3))
        mesh('injerto',V,F,lf,False); mark('injerto',tuple(P1))
    p=who('jreach',-.95,1.35,62,z(-.9,1.3),0,1.03,**barba(tunic='#e6dcc4',aba='#5a5a3a',haircol='#8a8278')); mark('labrador',(-.95,1.3,1.7)); lz((-1.8,-1.4,5),(-.2,1.3,1.4),170)
    ko=simple('#c8ccd0',.3,.9); wk=rock('#5a3d26','#8a6440',6,.2); q=mano(p,'R',(0,-.05,.0)); pegado(p,lambda:(tubo3([q-Vector((0,0,.05)),q+Vector((.0,-.02,.07))],lambda t:.018,wk,10),tubo3([q+Vector((0,-.02,.07)),q+Vector((.01,-.06,.24))],lambda t:.016*(1-t)+.003,ko,8)))
    ram=who('manB',1.65,1.15,-62,z(1.6,1.1),3,1.02,tunic='#c9b48c',belt='#3a2e24'); g=mano(ram,'R',(0,-.08,.06)); pegado(ram,lambda:(tubo3([g-Vector((0,0,.25)),g+Vector((-.05,-.05,.55))],lambda t:.022-.012*t,rock('#7a8a4a','#a0b060',4,.2),10),[boulder(tuple(g+Vector((r.normal(0,.08),r.normal(0,.05),.25+r.uniform(0,.35)))),(.045,.015,.02),lf,i%4,r.rand()*3,2,.1) for i in range(40)])); mark('silvestre',(1.65,1.1,1.6))
    rr=np.random.RandomState(6); 
    for i in range(7): x,y=1.2+rr.uniform(-.7,.9),.25+rr.uniform(-.2,.3); a=rr.rand()*3; tubo3([(x,y,z(x,y)+.04),(x+.5*math.cos(a),y+.3*math.sin(a),z(x,y)+.07)],lambda t:.022-.012*t,bk,8)
    gn((('womA',-1.95,.95,50,1,{}),('childA',-1.55,.25,42,1,{}),('manC',-2.75,.65,54,4,{}),('womA',-3.5,1.0,56,2,{}),('sitblind',-3.35,-.05,54,7,{}),('jpray',-4.3,.65,58,8,{}),('publican',2.55,.7,-54,9,{}),('womA',3.25,1.05,-56,3,{}),('manC',4.0,.6,-58,6,{}),('womkneel',2.95,.0,-52,2,{}),('womA',4.65,1.0,-60,5,{})),z); jar(-.35,.4,z(-.3,.4),.55); ly=ashlar('#8a6a38',.10,.035,.006,.35,var=.3); lathe([(.001,0),(.22,0),(.31,.20),(.29,.20),(.001,.03)],(.45,.35,z(.4,.3)),ly,34); fruta((.45,.35,z(.4,.3)+.18),60,('#5a6a2a','#3a3a2a','#7a8a3a'),.03,2,(.14,.14,.05))
    if night: torchpole(-1.75,2.3,z(-1.7,2.3),2.0,130); torchpole(2.6,2.2,z(2.6,2.2),2.0,130)
    cierre(night,290,190,.1,1.46)
def paredcae3(night=False):
    reset(); ciudad(night,seed=7.9,rot=-126,day='#d0cab4'); fl=ashlar('#bfa67c',1.0,1.0,.012,.55,axis='xy',var=.17); grid(-20,20,-9,60,2,2,lambda X,Y:X*0,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); mb=ashlar('#d8c8a0',1.35,.62,.018,.5,var=.12); [box((0,15+.4*i,.1+.2*i),(9,1.6,.2),mb,.02) for i in range(5)]; box((0,20.5,6),(8,4,10),mb,.05); box((0,18.3,5),(3,.2,7),ashlar('#c8963a',.9,.9,.03,.55,var=.06),.02); [column(x,17.4,8.4,.42,mb,1.0,'doric') for x in (-3.2,3.2)]; [box((s*13,19,3),(16,1,6),mb,.05) for s in(-1,1)]
    # la pared de separación, partida en medio
    st=ashlar('#b89a70',.62,.34,.02,.5,var=.2); r=np.random.RandomState(9)
    for s in (-1,1):
        for j in range(6):
            x0=1.35+.42*j*(.55+.2*r.rand()); L_=6.6-x0; box((s*(x0+L_/2),3.4,.17+.34*j),(L_,.62,.34),st,.025)
        box((s*4.9,3.4,2.12),(3.8,.8,.14),st,.03)
    bloques([(r.normal(0,1.5),2.5+r.normal(0,.5),r.uniform(.05,.25),*(r.uniform(.18,.5,3))) for _ in range(46)],st,6); mark('muro',(0,3.2,1.0)); light('AREA',(0,7.5,5.5),(0,1.2,1.0),420 if not night else 300,(1,.88,.62) if not night else (.80,.88,1),1.4)
    # judío y gentil se abrazan en la brecha
    e=who('abrazo',-.24,1.15,86,0,0,1.03,tunic='#efe6d0',aba='#3f5a8a',haircol='#5a5048',tone='#a8744c',hd=.9); g=who('abrazo',.24,1.15,-86,0,3,1.03,tunic='#e8d8b8',aba='#a8482a',haircol='#8a5a2c',tone='#c08a66',hd=.3); mark('abrazo',(0,1.1,1.6)); lz((-1.6,-1.4,5),(0,1.1,1.3),170)
    J_=dict(haircol='#3a2a1c'); 
    gn((('manC',-1.25,1.0,46,4,dict(tunic='#efe6d0',aba='#4f6078')),('womA',-1.95,.6,50,1,dict(tunic='#6a7a9a',veil='#efe6d0')),('raise',-2.65,1.05,52,6,{}),('womA',-3.4,.65,56,2,{}),('jpray',-4.1,1.0,58,8,{}),('childA',-1.05,.1,36,1,{}),('sitblind',-2.45,-.05,48,7,{}),('manA',1.25,1.0,-46,5,dict(tunic='#e0c89a',aba='#8a3f2a',haircol='#a8743c',tone='#c08a66')),('womA',1.95,.6,-50,3,dict(tunic='#a8583a',veil='#e8d0a0')),('raise',2.65,1.05,-52,7,dict(tunic='#d8b888',haircol='#6a3a1e')),('womA',3.4,.65,-56,4,dict(tunic='#5a7a5a',veil='#efe2c4')),('manC',4.1,1.0,-58,1,dict(aba='#6a2450',haircol='#6a3a1e',tone='#8a5a3a')),('childB',.95,.1,-36,2,{}),('womkneel',2.45,-.05,-48,1,dict(tunic='#c89a5a')))) 
    if night: torchpole(-1.9,2.5,0,2.1,140); torchpole(1.9,2.5,0,2.1,140)
    cierre(night,280,190,0,1.48)
