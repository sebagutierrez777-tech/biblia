from sc23 import *
def job3(night=False):
    reset(); w=cielo(night,20,-124,.8,6.9,'#c8b49a',a=220,scol=(1,.82,.58)); h,z=campo(earth('#7d6850','#ab9170','#6d6440',.04,.8),amp=.3,piedras=240,hier=350,hc='#8a7a48'); montes(('#6f5a48','#9a8468','#6a6448'),.03,66,z0=-4,s=9)
    as_=rock('#6a655e','#a09a90',2.4,.10); o=boulder((-.15,.55,z(-.1,.5)+.05),(1.75,1.1,.34),as_,4,6,6,.35); r=np.random.RandomState(4); [boulder((-.15+r.normal(0,1.2),.1+r.normal(0,.6),z(0,0)+r.uniform(.05,.2)),(r.uniform(.04,.13),)*3,as_ if i%3 else simple('#1c1815',1),i%9,0,3,.5) for i in range(44)]; [boulder((-.9+.35*i,-.35-.1*(i%2),z(0,-.3)+.14),(.10,.07,.012),plaster('#a5623a'),i,0,3,.3) for i in range(5)]
    e=who('job',-.15,.35,4,z(-.1,.3)+.30,0,tunic='#8a7a62',aba='#5a5046',belt='#4a3e32',haircol='#8f887c',tone='#a8744c',hd=1); mark('job',(-.15,.35,1.3)); light('AREA',(-1.4,-1.4,5.5),(-.15,.3,.9),140,(1,.92,.76),.9)
    for n,x,y,rz,k,t,a in (('sitspeak',-1.95,.55,54,3,'#d8c49a','#7a3a2a'),('sitblind',1.45,.35,-52,5,'#c9b48c','#2f5a6a'),('sitting',2.25,.95,-50,4,'#e0d2b0','#5a4a6a')):
        if n!='sitblind': boulder((x,y+.26,z(x,y)+.16),(.46,.36,.30),rock('#7c7468','#b5ab98',1.1,.2),k,8,5,.35)
        who(n,x,y,rz,z(x,y)+.05,k,tunic=t,aba=a,haircol=('#8f887c','#5a5048','#c8c0b4')[k%3],hd=.95)
    mark('amigos',(1.9,.6,1.4)); who('jreach',3.45,.65,-62,z(3.4,.6),1,tunic='#d8ccb0',aba='#4e5a3a',haircol='#2a1a10'); mark('eliu',(3.45,.6,1.7)); who('womA',-3.35,1.0,54,z(-3.3,1),2,tunic='#6a5a66',veil='#a89a84',haircol='#5a5048')
    # casa derrumbada por el viento y el árbol seco
    wl=plaster('#b8996c'); wd=rock('#4a3a2c','#7a6450',5,.25); box((-6.2,5.0,1.0),(3.6,.5,2.2),wl,.05); box((-7.8,6.6,.8),(.5,3.4,1.8),wl,.05); box((-4.6,6.4,.5),(.5,2.6,1.1),wl,.05); bloques([(-6+r.normal(0,1.6),4.4+r.normal(0,.7),r.uniform(.1,.5),*(r.uniform(.2,.6,3))) for _ in range(38)],wl,5); [lathe([(.08,-1.4),(.07,1.4)],(0,0,0),wd,9).data.transform(Matrix.Translation((x,4.6,.9))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(b,4,'Y')) for x,a,b in ((-6.6,.3,1.0),(-5.5,-.4,1.25),(-7.2,.1,.7))]
    tree((5.4,4.6,z(5.4,4.6)-.1),5.2,3.8,7,bark='#5a4a3a',leaves=60,ls=.05,tw=.3,gnarl=.8,lw=.4)
    if night: torchpole(2.95,1.9,z(2.9,1.9),1.8,120)
    frente(night,230,180,(1,.90,.76)); cam((.05,-7.6,1.55),(.05,0,1.30),41,8.3,6.3)
def juiciosal3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.4,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=42,rot=-70,st=.14,cloud=.3,sun=7,scol=(1,.88,.66),ang=.01)
    H=5.2; mb=ashlar('#e0d2b2',1.3,.6,.012,.45,var=.06); ce=ashlar('#8a5430',.5,9,.012,.45,var=.12); gd=simple('#d2a138',.26,.96); iv=simple('#efe6d0',.35); fl=ashlar('#a88c68',1.0,1.0,.010,.55,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.18; grid(-10,10,-9,9,2,2,lambda X,Y:X*0,fl)
    box((0,7,H/2),(16,.5,H),mb,.02); [box((s*7,1,H/2),(.5,14,H),mb,.02) for s in(-1,1)]; box((0,0,H),(15,15,.12),ce,0); [box((x,0,H-.2),(.26,14,.3),ce,.02) for x in np.arange(-6,6.5,1.3)]; [column(x,y,H-.3,.26,ce,0,'ion',gd) for x in (-5.2,-2.9,2.9,5.2) for y in (3.6,5.9)]; [box((x,6.7,2.6),(1.5,.06,4.2),fabric('#5c2a62'),.01) for x in (-4.05,4.05)]
    # trono de marfil y oro con seis gradas y leones
    for i in range(6): box((0,3.3+.26*i,.08+.15*i),(4.6-.42*i,3.2-.5*i,.16),iv if i%2 else mb,.02)
    zt=.92; box((0,4.6,zt+.42),(1.0,.85,.12),gd,.03); box((0,5.0,zt+1.3),(1.05,.12,2.0),iv,.04); lathe([(.001,0),(.54,0),(.54,.12),(.001,.12)],(0,0,0),gd,40).data.transform(Matrix.Translation((0,5.06,zt+2.25))@Matrix.Rotation(1.5708,4,'X')); box((0,4.92,zt+1.25),(.80,.05,1.5),fabric('#6d2a30'),.02); [box((a*.52,4.55,zt+.62),(.12,.8,.6),iv,.03) for a in(-1,1)]
    dorado_=lambda e:[dorado(o) for o in e]
    for s in (-1,1):
        for i in (1,3,5):
            n0=set(bpy.context.scene.objects); fiera('leon',s*(2.12-.42*i*.5),2.0+.30*i,.16+.15*i,-s*8,.42,.0,col='#d2a138'); [dorado(o) for o in bpy.context.scene.objects if o not in n0 and o.type=='MESH' and len(o.data.materials)]
    e=who('jspeak' if False else 'sitspeak',0,4.35,-4,zt+.06,0,tunic='#f0e6cf',aba='#5c2a62',belt='#d2a138',haircol='#2a1a10',tone='#a8744c',hd=.6); crown(e); mark('salomon',(0,4.3,2.3)); light('AREA',(0,1.4,4.8),(0,4.3,1.8),160,(1,.90,.70),1.0)
    # guardia con el niño, y las dos madres
    g=guerrero(.85,1.25,0,-18,1.03,1,'#a8803a',tun='#6d2a30',lanza=False,grebas=False) or INST[-1][1]; q=mano(g,'R',(0,-.05,.08)); sw=simple('#e8eef4',.12,.98)
    def esp(): M=Matrix.Translation(q)@Matrix.Rotation(-.5,4,'Y'); [o.data.transform(M) for o in (box((0,0,.46),(.05,.012,.78),sw,.004),box((0,0,.06),(.20,.04,.035),gd,.008),lathe([(.015,-.1),(.015,.06)],(0,0,0),simple('#5a2a1a',.6),10))]
    pegado(g,esp); mark('guardia',(.85,1.2,1.7))
    bx,by=.15,.75; box((bx,by,.24),(.85,.5,.48),mb,.03); boulder((bx,by-.02,.56),(.22,.12,.09),fabric('#f2ead8'),4,0,5,.12); boulder((bx-.24,by-.03,.60),(.075,.073,.075),skin('#c08a64'),1,0,5,.05); boulder((bx-.25,by+.005,.625),(.077,.07,.063),simple('#3a2416',.8),2,0,4,.05); mark('nino',(bx,by,.6)); light('POINT',(bx-.1,by-.7,1.2),e=16,col=(1,.90,.70),size=.2)
    m=who('womkneel',-.85,.15,58,0,0,tunic='#8a5a4a',veil='#c9b48c',belt='#5a3a24',haircol='#20130b',tone='#b07c52',hd=.95); mark('madre',(-.85,.15,1.1)); who('debora',2.05,.55,-38,0,2,tunic='#4f6a78',veil='#8a4a3a',belt='#2a2024',haircol='#1a100a',tone='#a8704a',hd=.95); mark('otra',(2.05,.55,1.6))
    for n,x,y,rz,k,t,a in (('publican',-2.05,1.55,40,3,'#e6d8b4','#2f5a6a'),('manC',-2.85,.75,52,7,'#e6d8b4','#6a2450'),('manC',3.05,1.25,-46,1,'#e6d8b4','#8a5a2a'),('publican',3.85,.55,-56,9,'#e0d2b0','#3f6a4a'),('womA',-3.75,1.15,50,1,'#d8c0a0','')): who(n,x,y,rz,0,k,**(dict(tunic=t,aba=a) if a else dict(tunic=t)))
    [guerrero(x,2.7,0,rz,1,i,'#a8803a',tun='#6d2a30',escudo=True,grebas=False) for i,(x,rz) in enumerate(((-3.6,26),(3.6,-26)))]; [brazier(x,4.6,0,1.45,200 if night else 90,1.15) for x in (-4.1,4.1)]
    light('AREA',(-1,-6.8,3.7),(0,.8,1.2),310 if night else 420,(1,.80,.56) if night else (1,.92,.80),3.4); 
    if not night: light('AREA',(-6,-2,4.4),(0,2,1),220,(1,.92,.78),2)
    cam((0,-7.9,1.75),(0,0,1.72),40,8.9,6.3)
def virtuosa3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(28,14),mst=.5,low='#2a4877',high='#070e22',stars=1.3)
    else: skyday(elev=36,rot=-62,st=.14,cloud=.35,sun=8,scol=(1,.86,.62),ang=.009)
    pl,st=cuarto(night,'#c4a478','#957a5a',[(-5.0,-2.9,.05,2.9),(3.7,4.8,1.5,2.8)],H=4.1); tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); wd=rock('#5a3d26','#7a5a3a',6,.15)
    # telar vertical con el tejido a medio hacer
    lx,ly=.35,2.0; [lathe([(.05,0),(.045,2.55)],(lx+a*.95,ly,0),wd,12) for a in(-1,1)]; [lathe([(.05,-1.1),(.05,1.1)],(0,0,0),wd,12).data.transform(Matrix.Translation((lx,ly,q))@Matrix.Rotation(1.5708,4,'Y')) for q in (2.45,.35)]; box((lx,ly,1.85),(1.66,.03,1.12),fabric('#8a2f3a','#d8b86a',9),.004); box((lx,ly-.01,1.33),(1.66,.035,.10),fabric('#2f4f86'),.004); cd=simple('#e6d8b8',.8); [lathe([(.004,.38),(.004,1.32)],(lx-.80+.05*i,ly,0),cd,5) for i in range(33)]; mark('telar',(lx,ly,1.6))
    box((lx-.1,1.35,.22),(.74,.5,.44),tw,.03); m=who('womsit',lx-.42,.75,-24,.05,0,tunic='#8a4a5a',veil='#e6dcc4',belt='#c9962e',haircol='#2a1810',tone='#b98660',hd=.95) if False else who('womA',lx-.62,1.05,-20,0,0,tunic='#8a3f5a',veil='#efe6d0',belt='#c9962e',haircol='#2a1810',tone='#b98660',hd=.95); mark('mujer',(lx-.6,1.0,1.6))
    # huso, lana y cestos
    for x,y,c,s in ((1.55,.55,'#b83a2e',1),(1.85,.75,'#2f5f8a',.9),(1.70,.45,'#e6dcc4',.8),(1.45,.75,'#d8a038',.8)): boulder((x,y,.42),(.15*s,.15*s,.14*s),fabric(c),2,0,5,.12)
    lathe([(.001,0),(.28,0),(.40,.26),(.37,.26),(.001,.04)],(1.65,.62,.02),ashlar('#8a6a38',.10,.035,.006,.35,var=.3),38)
    # hijos, esposo y criadas
    who('childA',-1.05,.15,44,0,1); who('childB',-1.75,.55,48,0,2); mark('hijos',(-1.4,.3,1.1)); h=who('jspeak',2.75,.65,-50,0,1,tunic='#e6dcc4',aba='#3f5a4a',belt='#c9962e',haircol='#3a2416',tone='#a8744c',hd=.95); mark('esposo',(2.75,.6,1.7)); who('womkneel',.55,-.15,-40,.0,3,tunic='#b8805a',veil='#c9d0c0'); w_=who('womA',-2.55,1.2,42,0,4,tunic='#c9b48c',veil='#8a4a3a'); who('womA',3.65,1.15,-48,0,2,tunic='#d8c0a0',veil='#4f7a78')
    boulder((.05,-.45,.08),(.30,.20,.08),plaster('#e2cda0'),3,0,5,.2); box((.05,-.45,.02),(.9,.5,.04),tw,.01); [boulder((-.32+.02*i,-.45+.06*i,.075),(.11,.09,.04),plaster('#c89a58'),i,0,4,.3) for i in range(2)]
    # pobre a la puerta, mesa servida, despensa
    who('bowup',-3.15,.05,56,0,6,tunic='#8f7a58',aba='#6a5a48',haircol='#8f887c'); mark('pobre',(-3.1,0,1)); box((3.6,2.75,.72),(2.3,.8,.07),tw,.015); [box((3.6+a*1.0,2.75+b*.3,.34),(.09,.09,.68),tw,.01) for a in(-1,1) for b in(-1,1)]; [boulder((2.95+.34*i,2.7,.80),(.16,.13,.055),plaster('#c89a58'),i,0,4,.35) for i in range(3)]; fruta((4.2,2.7,.80),30,('#7a2f5a','#d89a2a','#6f8a34'),.04,3,(.22,.16,.08)); jar(2.75,2.95,.755,.42)
    for zz in (1.9,2.55): box((-1.55,4.05,zz),(1.9,.36,.06),tw,.01); [jar(-2.25+.36*i,4.02,zz+.03,.42,('#a5633a','#b8784a','#8a6a4a')[i%3]) for i in range(5)]
    [jar(x,y,0,s_,c) for x,y,s_,c in ((4.95,1.4,1.15,'#a5633a'),(5.4,.8,1.0,'#8a6a4a'),(-5.7,2.8,1.1,'#b8784a'))]; lampobj((1.95,4.05,2.15),2.2,True,64); box((1.95,4.08,2.10),(.5,.3,.07),tw,.01)
    if night: lampobj((lx+.95,1.98,2.55),1.9,True,60); light('AREA',(-.5,-6.5,3.4),(0,.5,1),280,(1,.76,.48),3)
    else: light('AREA',(-4.2,3.0,3.0),(-.3,.6,.8),360,(1,.92,.76),1.6); light('AREA',(0,-6.8,3.5),(0,.5,1),300,(1,.90,.76),3)
    cam((0,-7.5,1.6),(0,0,1.40),41,8.1,6.3)
def puertaciudad3(night=False):
    reset(); w=ciudad(night,seed=6.1,rot=-124,day='#d2c8ae'); h,z=campo(earth('#a88a60','#d0b688','#77783e',.04,.8),amp=.08,piedras=90,hier=200); wl=ashlar('#b8986a',1.25,.58,.024,.5,var=.2); Y=5.4
    for s in (-1,1): box((s*3.9,Y,3.4),(4.2,2.6,6.8),wl,.05); [box((s*3.9+a,Y-1.1,7.05),(.65,.5,.7),wl,.04) for a in (-1.6,-.5,.6,1.7)]; box((s*10,Y+.6,2.7),(8.2,1.5,5.4),wl,.05)
    box((0,Y,5.55),(3.8,2.6,2.5),wl,.05); R0=1.8; V=[];n=30
    for i in range(n): a=math.pi*i/(n-1); V+=[(R0*math.cos(a),Y-1.36,3.0+R0*.82*math.sin(a)),((R0+.42)*math.cos(a),Y-1.36,3.0+(R0+.42)*.86*math.sin(a))]
    o=mesh('arco',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],ashlar('#cdb084',9,9,0,.8,plain=True,var=.06)); o.modifiers.new('s','SOLIDIFY').thickness=.22; wd=ashlar('#54371f',.26,9,.014,.4,var=.18); [box((s*1.72,Y+.4,1.9),(.14,1.7,3.8),wd,.02) for s in(-1,1)]; mark('puerta',(0,Y-1,2.2))
    pl=plaster('#d0b688'); [house(x,y,4.6,4.4,q,(pl,wl)[i%2],.5,6-9*i,[(-1,2.4,.6,.8)]) for i,(x,y,q) in enumerate(((-3.0,15,3.6),(3.2,17,4.0),(0,27,4.4)))]
    # bancos de los ancianos
    bn=ashlar('#c9ae80',1.4,.45,.012,.5,var=.1); box((-2.55,1.55,.22),(2.6,.55,.44),bn,.03).data.transform(Matrix.Translation((-2.55,1.55,0))@Matrix.Rotation(.30,4,'Z')@Matrix.Translation((2.55,-1.55,0))); box((2.75,1.55,.22),(2.6,.55,.44),bn,.03).data.transform(Matrix.Translation((2.75,1.55,0))@Matrix.Rotation(-.30,4,'Z')@Matrix.Translation((-2.75,-1.55,0)))
    for n,x,y,rz,k,t,a,hc in (('sitspeak',-1.75,1.45,38,3,'#e0d2b0','#5a4a6a','#c8c0b4'),('sitting',-2.65,1.2,42,4,'#d8ccb0','#7a3a2a','#a39c90'),('sitting',-3.5,.95,46,5,'#c9b48c','#3f5a4a','#8f887c'),('sitting',1.95,1.45,-38,1,'#d8c49a','#2f5a6a','#b5aea3'),('sitspeak',2.85,1.2,-42,2,'#e6dcc4','#6a4a2a','#d0c8bc'),('sitting',3.7,.95,-46,6,'#cdbf9f','#6a2450','#8f887c')): who(n,x,y,rz,.06,k,tunic=t,aba=a,haircol=hc,hd=.95)
    mark('sabio',(-1.75,1.4,1.4)); r=who('jspeak',-.35,.75,14,0,0,tunic='#efe6d2',aba='#2f4f78',belt='#c9962e',haircol='#a39c90',tone='#a8744c',hd=.95); mark('maestro',(-.35,.7,1.7))
    for n,x,y,rz,k in (('sitblind',.55,-.15,-40,1),('childsit',-.95,-.35,34,2),('sitblind',-1.65,-.15,44,3),('childsit',1.25,-.35,-48,1),('womA',.95,2.3,-10,2),('walk',-.75,3.6,24,5),('womA',4.55,.25,-56,4),('manB',-4.45,.3,54,6),('jpray',1.0,1.0,-34,8)): who(n,x,y,rz,.02 if 'sit' in n else 0,k)
    animal('asno',.55,4.1,0,-160,.74,'#8d8478',.3,'#4a4038'); jar(4.4,1.9,0,1.0); jar(4.8,1.5,0,.8,'#8a6a4a'); palm3(-7.2,2.6,5.0,0); 
    if night: [torchpole(x,3.4,0,2.3,150) for x in (-1.95,1.95)]
    frente(night,280,200,(1,.93,.80)); cam((0,-9.4,1.95),(0,0,1.98),38,10.2,6.3)
def jerusalenarde3(night=False):
    reset(); HAZE[0]=HZ(night,'#8f7464','#3a262a',200,.75); w,*_=skyday(elev=16,rot=-140,cloud=.95,cs=.7,sun=1.2 if night else 2.6,scol=(1,.66,.42),grad=[(0,'#e08a4a' if not night else '#a8481c'),(.10,'#a4705a' if not night else '#5a2a22'),(.35,'#6a5a5a' if not night else '#241a22'),(1,'#2c2a30' if not night else '#14121a')],ccol='#8a7468' if not night else '#4a3230',cdark='#2a2226',seed=9.6,cloudst=.92); glow(w,(-.08,1,.06),'#ff8a30',7,.9)
    h,z=campo(earth('#6f5a42','#a08460','#5a5230',.06,.8),amp=.25,piedras=260,hier=250,hc='#7a6a3a'); wl=ashlar('#a88862',1.3,.6,.03,.45,var=.24); Y=27; r=np.random.RandomState(7)
    for x0,x1,hh,inc in ((-20,-9.5,5.6,0),(-9.5,-5.6,3.6,.05),(-2.4,1.6,2.6,.10),(4.6,9.5,5.4,0),(9.5,20,5.8,0)): o=box((0,0,hh/2),(x1-x0,1.6,hh),wl,.05); o.data.transform(Matrix.Translation(((x0+x1)/2,Y,0))@Matrix.Rotation(inc,4,'X')); [box((a,Y-.6,hh+.35),(.75,.45,.7),wl,.04) for a in np.arange(x0+.6,x1,1.35) if hh>5]
    for x,hh in ((-9.6,8.4),(4.4,7.6),(11.5,8.2)): box((x,Y,hh/2),(3.2,3.2,hh),wl,.06); [box((x+a,Y-1.4,hh+.4),(.7,.5,.8),wl,.04) for a in (-1.2,0,1.2)]
    B=[]; [B.append((r.normal(-3.8,3.0) if i%2 else r.normal(2.8,1.2),Y-2-abs(r.normal(0,1.6)),r.uniform(.1,.9),*(r.uniform(.3,1.0,3)))) for i in range(150)]; bloques(B,wl,3)
    cs=[plaster('#8a6a4a'),plaster('#6a4e38'),plaster('#a08058')]; ft=simple('#5a1404',1,0,'#ff4a08',1.5); hc=lambda y:.5+(y-26)*.07
    for i in range(90): x,y=r.uniform(-36,36),r.uniform(32,66); s=r.uniform(3,5.2); q=hc(y); box((x,y,q+s*.4),(s,s,s*1.1+2),cs[i%3],0,r.uniform(-10,10)); (box((x,y-s*.51,q+s*.4),(s*.3,.05,s*.35),ft,0) if i%2 else None)
    mb=ashlar('#d8c49c',2,.9,.03,.5,var=.12); box((-1.5,64,6),(8,7,9),mb,.1); box((-1.5,60,6.6),(11,2.2,11),mb,.1); box((-1.5,58.8,5.2),(3.2,.2,6.4),ft,.02); mark('templo',(-1.5,58.5,8))
    for x,y,zz,q in ((-1.5,58,11.2,4.6),(-4.8,58,10,3.6),(2.2,58,9.6,4.0),(-15,34,4.6,2.8),(12,36,5,3.0),(-9,42,5.5,3.2),(18,40,5,3.0),(-23,38,5,3.0),(7,33,4,2.4),(-4.2,28.5,1.2,2.4),(2.8,28.6,1.0,2.2),(24,36,5,2.8)): flame((x,y,zz),q,1,light_=False); mark('columna',(x,y,zz+q*.6))
    [light('POINT',(x,y,zz),e=7000,col=(1,.45,.14),size=3) for x,y,zz in ((-2,55,11),(12,33,7),(-14,31,7))]; light('AREA',(0,13,5),(0,0,1),900,(1,.52,.22),5)
    # Jeremías llora; los cautivos salen encadenados
    boulder((-1.85,.75,z(-1.8,.7)+.18),(.62,.46,.36),rock('#7c6a58','#b09a80',1.1,.2),4,9,5,.35); who('sitblind' if False else 'sitting',-1.85,.42,34,z(-1.8,.4)+.10,0,tunic='#a89878',aba='#5a4a4a',belt='#3a2e28',haircol='#8f887c',tone='#a8744c',hd=.95); mark('jeremias',(-1.85,.4,1.4)); who('womkneel',-2.95,.15,48,z(-2.9,.1),2,tunic='#6a5a62',veil='#4f454a',haircol='#2a1a10'); who('childsit',-1.05,-.05,30,z(-1,0)+.02,1); mark('lloran',(-2.9,.1,1))
    ir=simple('#4a4c52',.4,.9); C=[(('walk','#a98f68',None)),('womA','#8a5a4a','#a89a84'),('publican','#b8a27c','#5a4a3a'),('womA','#6a6a62','#c9b48c'),('childA','','')]; Pt=[]
    for i,(n,x,y,rz,k,kw) in enumerate((('publican',.45,.55,62,3,dict(tunic='#b8a27c',aba='#5a4a3a')),('womA',1.25,.45,64,1,dict(tunic='#8a5a4a',veil='#a89a84')),('manB',2.05,.55,64,5,dict(tunic='#a98f68')),('womA',2.85,.4,66,4,dict(tunic='#6a6a62',veil='#c9b48c')),('publican',3.7,.55,66,8,dict(tunic='#c9b48c',aba='#6a3a2a')))): e=who(n,x,y,rz,z(x,y),k,**kw); q=mano(e,'R',(0,-.03,0)); Pt.append(q)
    for a,b in zip(Pt[:-1],Pt[1:]):
        for j in range(16): t=j/15; p=a.lerp(b,t); p.z-=.22*math.sin(math.pi*t); o=lathe([(.011,-.004),(.016,0),(.011,.004)],(0,0,0),ir,10); o.data.transform(Matrix.Translation(p)@Matrix.Rotation(1.5708*(j%2),4,'X')@Matrix.Diagonal((1.6,.9,1,1)))
    who('childB',1.65,-.25,64,z(1.6,-.2),2)
    for x,y,rz,k in ((4.55,.35,54,1),(.05,1.65,40,2),(2.4,1.75,40,3)): guerrero(x,y,z(x,y),rz,1.03,k,'#9a8a5a',tun='#3a3f5a',escudo=k==2,grebas=False)
    for i in range(9): x,y=5.2+.75*i*.8,3.6+.7*i; who(('publican','womA','walk')[i%3],x,y,60,z(x,y),i,lo=True)
    frente(night,240,170,(1,.86,.74)); cam((.45,-8.0,1.65),(.45,0,1.72),40,8.9,6.3)
def profeta3(night=False):
    reset(); ciudad(night,seed=2.9,rot=-126,day='#cfc8b4'); fl=ashlar('#b89c70',.85,.62,.02,.45,axis='xy',var=.14); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); A_=ashlar('#cbb288',.95,.42,.016,.5,var=.16); C_1=plaster('#dac8a4'); mb=ashlar('#d8c8a4',1.4,.5,.012,.45,var=.06); gd=simple('#d2a138',.3,.95)
    house(-7.4,5.4,5.6,5,4.0,C_1,1.4,8,[(-.7,2.8,.6,.8)]); house(-2.8,13,5,5,4.6,A_,.8,5,[(-1,3.2,.6,.8)]); house(1.6,17,5,5,5.0,C_1,-.6,-4,[(1,3.4,.6,.8)]); house(-6.5,22,6,5,5.2,A_,.6,4,[(-1,3.4,.6,.8)])
    # palacio con gradas, rey y príncipes
    for i in range(4): box((5.0,2.6+.42*i,.10+.2*i),(6.4,2.2-.3*i,.2),mb,.02)
    box((6.2,6.4,3.4),(7.4,3.2,6.8),A_,.05); [column(x,4.1,4.2,.26,mb,.8,'ion',gd) for x in (2.9,4.8,6.7)]; box((5.0,4.1,5.25),(5.4,.9,.5),mb,.03); box((4.8,4.78,2.2),(1.5,.1,3.0),ashlar('#5a3a22',.24,9,.012,.4,var=.15),.02); [box((x,4.72,2.4),(.8,.05,2.6),fabric('#5c2a62'),.01) for x in (3.6,6.0)]
    k=who('sitking' if False else 'manC',3.35,2.85,-40,.6,1,tunic='#e6d8b4',aba='#5c2a62',belt='#d2a138',haircol='#2a1a10',hd=.95); crown(k); mark('rey',(3.35,2.8,2.3)); who('publican',4.35,2.75,-46,.6,3,tunic='#e6d8b4',aba='#8a5a2a'); who('womA',2.45,3.05,-30,.6,2,tunic='#7a2f5a',veil='#d9b25a'); guerrero(5.3,2.6,.6,-48,1,1,'#a8803a',tun='#6d2a30',escudo=True,grebas=False)
    box((-.55,1.0,.16),(1.5,1.2,.32),mb,.03); e=who('orator' if False else 'jopen',-.55,.90,18,.32,0,tunic='#b9a27a',aba='#6a4a34',belt='#4a2f1c',haircol='#8f887c',tone='#a06c48',hd=.95); mark('profeta',(-.55,.9,2.0)); light('AREA',(-2.4,-1.4,5),(-.55,.8,1.4),130,(1,.92,.74),.9)
    for n,x,y,rz,k_,kw in (('manC',1.15,.55,-54,1,dict(tunic='#efe6d0',aba='#28406e',belt='#d2a138')),('publican',1.95,.95,-48,3,{}),('womA',2.75,.35,-58,2,{}),('kneelpray',.65,-.15,-50,5,{}),('womkneel',-1.55,-.2,46,3,{}),('manB',-2.15,.6,50,4,{}),('womA',-2.95,.2,56,1,{}),('manC',-3.65,.8,54,7,{}),('sitblind',-.65,-.55,20,8,dict(tunic='#8f7a58')),('childA',1.55,-.4,-58,2,{}),('jpray',-1.75,1.75,30,8,{}),('manC',3.65,.35,-60,4,dict(tunic='#efe6d0',aba='#6a2450')),('womA',.55,2.1,-10,4,{}),('manA',-.6,2.5,4,6,{}),('childB',-3.35,-.45,58,1,{})): who(n,x,y,rz,.02 if n=='sitblind' else 0,k_,**kw)
    for i in range(9): x,y=-3.2+.55*i,5.6+.5*(i%3); who(('manA','womA','manC')[i%3],x,y,(-1)**i*12,0,i,lo=True)
    if night: torchpole(-2.75,1.7,0,2.2,140); torchpole(1.55,2.0,0,2.2,140)
    frente(night,290,200); cam((.1,-8.0,1.7),(.1,0,1.58),41,8.8,6.3)
def abramcamino3(night=False):
    reset(); w=cielo(night,24,-122,.5,3.2,'#dcc6a0',a=320,scol=(1,.84,.56),noche='luna'); h=desierto(night,4,('#9a7850','#cfae7c')); z=seat(h); montes(('#94724e','#c4a278','#7a744a'),.05,58,z0=-4); V=[];F=[]
    for i in range(110): y=-8+i*.62; cx=1.6*math.sin(y*.11)+.012*max(0,y)**1.45; V+=[(cx-1.5,y,z(cx-1.5,y)+.04),(cx,y,z(cx,y)+.05),(cx+1.5,y,z(cx+1.5,y)+.04)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(109) for a in (0,1)]; mesh('senda',V,F,earth('#c9a878','#e2c898','#9a8050',.0,1.2)); grass(500,(-10,10,-4,8),h,'#9a8a4a',.15,5)
    a=who('walk',-.35,.05,52,z(-.3,0),0,tunic='#d8c8a0',aba='#5a4a6a',belt='#4a2f1c',haircol='#a39c90',tone='#a06c48',hd=.95); staff(a,'L',1.85); mark('abram',(-.35,0,1.7)); who('womA',-1.25,.45,54,z(-1.2,.4),1,tunic='#b8623c',veil='#d9cba8',belt='#4a3020',haircol='#5a5048',tone='#b07c52',hd=.95); mark('sarai',(-1.25,.4,1.6)); who('manB',.75,.75,44,z(.7,.7),3,tunic='#c9b48c',haircol='#2a1a10'); mark('lot',(.75,.7,1.7))
    for x,y,rz,s,p in ((-2.65,1.55,58,1,.4),(-4.5,2.2,60,1,-.3),(2.1,3.4,40,1,.3)): fiera('camello',x,y,z(x,y),rz,s,p); [box((x,y,z(x,y)+1.80),(.7,.55,.44),fabric(('#8a3a30','#2f5a6a','#8a5a2a')[int(abs(x))%3]),.12)]
    rebano([(1.35,-.25,54,.92,0),(2.05,.25,50,.95,0),(2.75,-.35,58,.92,0),(3.15,.75,46,.95,0),(3.75,.05,52,.9,0),(1.85,1.35,44,.95,0),(4.45,.65,50,.92,0),(4.0,1.55,42,.95,0)],h); who('walk',3.35,2.0,48,z(3.3,2),4,tunic='#a98f68',aba='#4e5a3a'); who('childA',-1.95,-.25,58,z(-1.9,-.2),2); who('womA',-3.35,.35,60,z(-3.3,.3),4); who('manC',-4.15,.75,62,z(-4.1,.7),7); animal('asno',-5.1,.2,z(-5.1,.2),64,.74,'#8d8478',.3,'#4a4038'); box((-5.1,.2,z(-5.1,.2)+1.02),(.6,.62,.3),fabric('#7a5a3a'),.1)
    for i in range(9): x,y=-1.5+.9*i*.8,6.5+1.5*i; who(('walk','womA','manB')[i%3],x,y,30,z(x,y),i,lo=True)
    [palm3(x,y,q,z(x,y)-.1) for x,y,q in ((-8.4,7,5.4),(8.6,8,5.8),(-10.5,12,6.2))]
    if night: torchpole(-.9,1.5,z(-.9,1.5),1.9,130)
    frente(night,270,190,(1,.91,.74)); cam((.15,-7.8,1.6),(.15,0,1.42),41,8.5,6.3)
