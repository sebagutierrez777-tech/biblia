from sc16 import *
def tubo3(P_,rf,mt,ns=10,name='tb'):
    P_=[Vector(p) for p in P_]; V=[];F=[]; n=len(P_)
    for i,p in enumerate(P_):
        t=(P_[min(i+1,n-1)]-P_[max(i-1,0)]).normalized(); u=t.cross(Vector((.3,.2,.93))).normalized(); v=t.cross(u); r=rf(i/(n-1))
        for j in range(ns): a=6.283*j/ns; V.append(p+(u*math.cos(a)+v*math.sin(a))*r)
    F=[(i*ns+j,i*ns+(j+1)%ns,(i+1)*ns+(j+1)%ns,(i+1)*ns+j) for i in range(n-1) for j in range(ns)]; return mesh(name,V,F,mt)
def cielo(night,elev=34,rot=-126,cloud=.45,seed=4.2,day='#cfccb8',a=260,scol=(1,.9,.7),noche='dusk'):
    HAZE[0]=HZ(night,day,a=a,s=.66)
    if night and noche=='dusk': w=dusk(-36); HAZE[0]=('#a07a84',a,.6,.6)
    elif night: w=skynight(moon=(30,-128),mst=1.1,low='#2a4877',high='#070e22',stars=1.3)
    else: w,*_=skyday(elev=elev,rot=rot,cloud=cloud,sun=5,scol=scol,seed=seed)
    return w
def campo(e=None,amp=.35,seed=3,piedras=130,hier=900,hc='#74803a'):
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,seed,6)-.5)*amp+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-46,46,-9,60,420,360,h,e or earth('#8f7650','#bfa676','#66763a',.3,.8)); z=seat(h)
    if piedras: rocks(piedras,(-10,10,-5,6),h,rock('#7c7468','#b5ab98',1.1,.25),(.04,.28),5)
    if hier: grass(hier,(-11,11,-5,7),h,hc,.14,5)
    return h,z
def montes(col=('#8a7450','#b09a6c','#7a7a4a'),g=.15,H=50,y0=60,z0=-6,s=8): 
    hm=lambda X,Y:z0+fbm(X*.012+4,Y*.012,5,s)**1.4*H*np.clip((Y-y0)/80,0,1); grid(-320,320,y0-4,440,340,200,hm,earth(*col,g,.05)); return hm
def frente(night,e=250,en=170,c=(1,.94,.82)): light('AREA',(-1,-7,3.7),(0,.2,1),en if night else e,(1,.80,.58) if night else c,4)
def josevendido3(night=False):
    reset(); w=cielo(night,32,-124,.4,4.4); h,z=campo(earth('#9a7c52','#c9ab76','#77783e',.12,.8),hier=700); montes(H=56)
    st=rock('#8a7c6a','#c0b298',1.4,.2); cx,cy=-.55,1.55
    for k in range(3): [boulder((cx+.92*math.cos(a+.2*k),cy+.72*math.sin(a+.2*k),z(cx,cy)+.12+.22*k),(.25,.21,.15),st,i+9*k,0,4,.35) for i,a in enumerate(np.arange(0,6.28,.45))]
    box((cx,cy,z(cx,cy)+.30),(1.35,.95,.02),simple('#080504',1),0); mark('cisterna',(cx,cy,1))
    rp=simple('#b89a60',.9); tubo3([(cx+.35+.25*math.sin(i*.7)*i/14,cy-.75-.05*i,max(z(cx,0)+.05,.78-.07*i)) for i in range(15)],lambda t:.022,rp,8)
    J=who('jfold',.42,.15,42,z(.4,.1),0,tunic='#e6dcc2',belt='#8a6a44',haircol='#20130b',tone='#a8744c',hd=.9); mark('jose',(.42,.15,1.6))
    who('jreach',-.72,.02,74,z(-.7,0),0,tunic='#a98f68',aba='#5a3a2a',belt='#3a2416',haircol='#1d130c',hd=.95); mark('juda',(-.7,0,1.7))
    m=who('jreach',1.75,.12,-70,z(1.7,.1),0,tunic='#e8dcc0',aba='#28587a',belt='#c9962e',haircol='#1d130c',tone='#8a5a3a',hd=.95); turbante(m,'#d8b25a'); bpy.context.view_layer.update(); c=bpy.data.collections[m['c']]; q=m.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.11,-.02))); boulder(tuple(q),(.075,.075,.085),fabric('#7a4a2a'),3,0,4,.3); r=np.random.RandomState(2); [lathe([(.001,0),(.02,0),(.02,.004),(.001,.004)],(q.x+r.normal(0,.05),q.y-.02+r.normal(0,.04),q.z+.08+.012*i),simple('#c8ccd2',.25,.9),12) for i in range(6)]; mark('plata',tuple(q))
    for n,x,y,rz,k in (('manB',-1.75,.45,62,3),('manC',-2.45,.0,66,1),('manA',-1.95,1.65,48,5),('sitblind',-3.35,.25,70,8),('manC',-2.95,1.45,58,7),('publican',-4.15,1.0,64,2),('raise',.55,2.75,-12,9),('manB',-.95,3.0,8,6)): who(n,x,y,rz,z(x,y),k)
    for x,y,rz,k,t in ((2.65,.75,-62,2,'#c8443a'),(3.05,-.35,-72,4,'#e8dcc0')): e=who('manC',x,y,rz,z(x,y),k,tone='#8a5a3a'); turbante(e,t)
    fiera('camello',3.85,1.65,z(3.8,1.6),-74,1,.4); fiera('camello',5.6,2.7,z(5.6,2.7),-80,1.02,-.3); fiera('camello',2.2,4.3,z(2.2,4.3),-84,1,.3); [box((x,y,zz),(.7,.5,.42),fabric(c),.12) for x,y,zz,c in ((3.9,1.65,1.80,'#8a3a30'),(5.65,2.7,1.84,'#2f5a6a'),(2.2,4.3,1.79,'#8a5a2a'))]
    rebano([(-5.4,2.6,60,1,0),(-6.2,1.6,80,1,1),(-4.9,3.6,40,.95,0),(-5.9,4.3,110,1,0),(-3.9,4.4,70,.95,1)],h); palm3(-8.6,6,5.2,z(-8.6,6)-.1); palm3(9.4,7,5.6,z(9.4,7)-.1); frente(night)
    cam((.25,-8.6,1.65),(.25,0,1.38),40,9.2,6.3)
def nemes(e):
    crown(e,'#d2a138'); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; V=[]; n=26
    for i in range(n):
        a=math.pi*(-.10+1.20*i/(n-1))
        for k in range(12): t=k/11; rr=.118+.075*math.sin(min(t*1.4,1)*1.57); zz=.205-.36*t; V.append((hp.x+rr*math.cos(a)*(1.0 if t>.2 else .6+2*t),hp.y+.02+(.115+.02*t)*math.sin(a),hp.z+zz))
    F=[(i*12+k,(i+1)*12+k,(i+1)*12+k+1,i*12+k+1) for i in range(n-1) for k in range(11)]; o=mesh('neme',V,F,ashlar('#d9b04a',9,.028,.010,.12,var=.0)); o.modifiers.new('s','SOLIDIFY').thickness=.008; o.data.transform(e.matrix_world); ATT[0]=None
def collar(e,col='#d2a138'):
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; g=simple(col,.28,.95); o=tubo3([(hp.x+.115*math.cos(a)*(1+.25*max(0,-math.sin(a))),hp.y+.035+.15*math.sin(a),hp.z-.17-.11*max(0,-math.sin(a))) for a in np.linspace(0,6.283,34)],lambda t:.013,g,8); o.data.transform(e.matrix_world); ATT[0]=None
def josepalacio3(night=False):
    reset(); HAZE[0]=None; H=5.4
    if night: skynight(mst=.0,low='#2a4a7c',high='#0a1230')
    else: skyday(elev=38,rot=-62,st=.16,cloud=.3,sun=9,scol=(1,.86,.64),ang=.008)
    sd='#dcc08a'; B=[(0,'#b4925e'),(.10,'#2b5f86'),(.13,sd),(.32,'#a8472f'),(.335,'#e0c48c'),(.35,'#2f6f73'),(.365,sd),(.56,'#a8472f'),(.575,'#e0c48c'),(.59,'#2b5f86'),(.61,sd),(.70,'#c9962e'),(.72,'#2f6f73'),(.74,'#a8472f')]
    ms=(egmat(B,sd,H),egmat([(0,'#2f6f73'),(.80,'#d9b04a'),(.83,'#2b5f86'),(.90,'#a8472f'),(.93,'#d9b04a')],sd,H),plaster(sd)); fl=ashlar('#a58c68',1.2,1.2,.008,.6,axis='xy',var=.07); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.18; grid(-14,14,-9,14,2,2,lambda X,Y:X*0,fl)
    [egcol(x,y,H,.46,ms) for x in (-6.2,-3.2,3.4,6.4) for y in (3.6,6.8)]; wm=egmat([(0,'#7a3f2e'),(.18,'#d9b04a'),(.195,'#2b5f86'),(.21,'#dcc496'),(.74,'#2b5f86'),(.755,'#d9b04a'),(.77,'#a8472f'),(.79,'#d9b04a'),(.80,'#2f6f73')],sd,H); [box((x,9,H/2),(7.4,.6,H),wm,.02) for x in (-5.4,5.4)]; box((0,9,H-.5),(3.5,.6,1.0),wm,.02)
    [box((-9,y,H/2),(.7,1.5,H),wm,.02) for y in (-7,-3.8,-.6,2.6,5.8,9)]; box((-9,2,H-.4),(.7,16,.8),wm,0); box((9.4,2,H/2),(.6,14,H),wm,0); box((0,2,H+.2),(19,18,.4),plaster('#7a5c3c'),0)
    grid(-30,30,9.4,60,30,30,lambda X,Y:X*0-.02,earth('#c2a878','#d8c496')); [palm3(x,y,q) for x,y,q in ((-1.3,17,5),(1.7,22,6),(-3.4,32,7),(3.9,36,7))]; box((.2,46,3),(6,2,6),plaster('#d2b684'),.1)
    th=simple('#b8862e',.3,.9); [box((0,3.0+.2*i,.1+.2*i),(4.0-.5*i,2.6-.45*i,.2),ms[2],.02) for i in range(2)]; zt=.4; box((.0,3.35,zt+.42),(.92,.78,.10),th,.02); box((0,3.7,zt+1.05),(.92,.09,1.35),th,.03); box((0,3.64,zt+1.0),(.74,.03,1.1),simple('#2b5f86',.4),.02); [box((a*.42,3.35+b*.32,zt+.2),(.10,.10,.42),th,.02) for a in(-1,1) for b in(-1,1)]; [box((a*.45,3.28,zt+.78),(.08,.70,.08),th,.02) for a in (-1,1)]
    f=who('jreach',.72,.40,-72,0,0,tunic='#f4eee0',aba='#c9a040',belt='#c9962e',haircol='#0c0908',tone='#9a6440',hd=.4); nemes(f); collar(f); mark('faraon',(.7,.4,1.7)); bpy.context.view_layer.update(); c=bpy.data.collections[f['c']]; q=f.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.14,.02))); tubo3([(q.x+.022*math.cos(a),q.y,q.z+.022*math.sin(a)) for a in np.linspace(0,6.283,20)],lambda t:.006,simple('#ffd25a',.2,.95),8); mark('anillo',tuple(q)); light('POINT',(q.x,q.y-.4,q.z+.2),e=6,col=(1,.85,.5),size=.1)
    J=who('jreach' if False else 'jfold',-.55,.35,58,0,0,tunic='#f7f2e6',belt='#c9962e',haircol='#1a100a',tone='#b07c52',hd=.35); collar(J); mark('jose',(-.55,.35,1.7))
    for x,y,rz,k in ((-1.75,2.3,20,0),(1.85,2.3,-20,1),(-4.7,1.5,58,2),(5.0,1.7,-54,3)): guerrero(x,y,0,rz,1.02,k,'#a8803a',tun='#f0e6d0',escudo=k%2==1,tone='#8a5a3a',grebas=False)
    for n,x,y,rz,k,t in (('jfold',-2.35,.75,58,1,'#f2ece0'),('publican',-3.15,.35,62,3,'#efe6d2'),('manA',2.35,.75,-60,2,'#f0e8d8'),('jfold',3.15,.3,-64,5,'#efe2c4'),('bow',-3.9,-.2,78,4,'#f2ece0'),('publican',4.05,.8,-60,6,'#f2ece0'),('bow',4.2,-.45,-80,6,'#efe6d2')): who(n,x,y,rz,0,k,tunic=t,haircol='#0c0908',tone='#9a6440')
    who('womA',-1.55,1.75,34,0,2,tunic='#f2ece0',veil='#2f6f73',haircol='#0c0908',tone='#a8704a')
    # espigas y vasijas de grano
    [(jar(x,y,0,s_,'#b5743a')) for x,y,s_ in ((-5.3,.9,1.1),(-5.85,1.5,1.2),(5.75,.6,1.1))]; paja((5.75,.6,.98),(.35,.35,.5),260,3); paja((-5.3,.9,.98),(.35,.35,.5),260,4)
    [brazier(x,2.0,0,1.2,190 if night else 40,1.1) for x in (-2.75,2.75)]
    if night: light('AREA',(-.5,-6,3.8),(0,1,1.2),290,(1,.74,.45),4)
    else: light('AREA',(-7.5,-3,4.2),(0,1,1),320,(1,.88,.7),4); light('AREA',(0,-7,3.6),(0,1,1.2),280,(1,.92,.82),5)
    cam((0,-8.4,1.7),(0,.4,1.50),41,9.2,6.3)
def mamre3(night=False):
    reset(); w=cielo(night,52,-130,.35,2.7,'#d6cfb4'); h,z=campo(earth('#94794e','#c4a872','#6f7c3a',.4,.8),hier=2400); montes(H=44,col=('#8f8050','#b4a064','#6b7a3e'),g=.4)
    lathe([(.78,-.2),(.62,.35),(.56,1.0),(.55,2.0)],(2.3,3.7,z(2.3,3.7)),rock('#4f4032','#7a6650',3,.3),24); tree((2.3,3.7,z(2.3,3.7)+1.75),6.2,5.4,11,leaf='#4f6a30',leaf2='#86984e',leaves=62000,ls=.085,tw=.36,gnarl=.55,lw=.42)
    tent(-5.0,2.9,0,fabric('#4a3424','#6a4a34'),z(-4.3,2.6)-.05,1.12); box((-4.35,2.6,z(-4.3,2.6)+.02),(5,3,.02),fabric('#7a3a30'),0)
    sa=who('womA',-3.35,1.05,46,z(-3.3,1),1,tunic='#b8805a',veil='#d9cba8',belt='#4a3020',haircol='#8a8278',tone='#a8744c',hd=.9); mark('sara',(-3.35,1.05,1.6))
    who('bowup' if False else 'moses',-1.0,.10,64,z(-1,.1),0,tunic='#d8c8a0',aba='#5a4a6a',belt='#4a2f1c',haircol='#b5aea3',tone='#a06c48',hd=.95); mark('abraham',(-1,.1,1.5))
    V=dict(belt='#d8b870',tone='#c08a60',hd=.8); rk=rock('#8a8074','#c0b6a4',1.6,.22)
    for i,(n,x,y,rz,t,hc) in enumerate((('sitspeak',.55,.85,-40,'#fbf6ea','#3a2214'),('sitting',1.75,1.15,-22,'#f4ead2','#5a3a20'),('sitting',2.9,.85,-46,'#f0ebe0','#2a180e'))): boulder((x,y+.26,z(x,y)+.16),(.44,.36,.30),rk,i+4,8,5,.35); who(n,x,y,rz,z(x,y)+.05,i,tunic=t,aba=('#efe4c8','#e8dcc0','#ece2cc')[i],haircol=hc,**V)
    mark('varones',(1.6,.9,1.3)); light('POINT',(1.6,.1,2.3),e=34,col=(1,.94,.78),size=.5)
    # manto con pan, leche y becerro
    x0,y0=1.35,-.35; box((x0,y0,z(x0,y0)+.09),(1.9,.75,.03),fabric('#a8443a','#e0c48c',9),.02); [boulder((x0-.55+.26*i,y0+.08*(-1)**i,z(x0,y0)+.14),(.14,.12,.04),plaster('#c89a58'),i,0,4,.3) for i in range(4)]; jar(x0+.72,y0+.05,z(x0,y0)+.1,.42); lathe([(.001,0),(.11,0),(.17,.07),(.16,.075),(.001,.05)],(x0+.42,y0-.1,z(x0,y0)+.1),plaster('#a5633a'),30); boulder((x0+.42,y0-.1,z(x0,y0)+.17),(.12,.09,.05),plaster('#7a4426'),4,0,4,.5)
    who('jreach',-2.25,.35,68,z(-2.2,.3),4,tunic='#a98f68',aba='#7a4a2a',haircol='#2a1a10') ; animal('buey',4.95,2.6,z(4.9,2.6),-70,.8,'#9a6a40',.3); animal('buey',6.1,3.6,z(6.1,3.6),-110,.82,'#c09a6a',-.3); rebano([(5.2,.8,-60,.9,1),(6.0,.2,-85,.9,0),(-6.4,.2,70,.9,0)],h)
    if night: lampobj((-3.95,1.4,z(-4,1.4)+1.35),2.2,True,70); torchpole(3.95,1.3,z(3.9,1.3),1.8,130)
    frente(night,270,200); cam((-.1,-8.6,1.65),(-.1,0,1.52),40,9.4,6.3)
def jaboc3(night=False):
    reset(); HAZE[0]=HZ(True,n='#3a4870' if not night else '#22365e',a=240,s=.6)
    if night: w=skynight(moon=(26,-128),mst=1.3,low='#2f4d80',high='#070e22',stars=1.5,milky=.5)
    else: w=skynight(moon=(12,-136),mst=2.2,mcol=(1,.76,.56),low='#d89a86',high='#25386e',glow='#ffb878',stars=.5,amb=1.5)
    glow(w,(.42,1,.06),'#ffb070',9,.75 if not night else .14); mark('alba',(420,1000,50))
    f=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.3-1.0*np.exp(-((Y-6.5-1.0*np.sin(X*.22))/2.1)**2)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-50,50,-9,70,440,420,f,earth('#7d6a4a','#b09a70','#5f6e38',.35,.7)); z=seat(f); grid(-60,60,3,11,400,140,lambda X,Y:-.36+(fbm(X*.6,Y*1.5,4,5)-.5)*.05,water('#3a5a70' if not night else '#16283f',.05,2.2,.4,.06,(1,2,1))); rocks(170,(-10,10,-5,5),f,rock('#7a7064','#b0a490',1.1,.2),(.04,.34),5); grass(1700,(-11,11,-5,5),f,'#66753a',.16,5); juncos([(-6.5,4.2,-.1,.6),(-3.6,4.4,-.1,.5),(6.4,4.3,-.1,.6),(3.4,4.5,-.1,.5)],80,1.5); montes(H=60,z0=-4)
    a=who('pull',.44,.10,-84,z(.3,.1),0,tunic='#f6f0e2',belt='#e0c27a',haircol='#7a4a26',tone='#d09a70',hd=.8); b=who('pull',-.42,-.02,86,z(-.3,0),1,tunic='#8f7448',belt='#3a2416',haircol='#20130b',tone='#9a6440',hd=.95); mark('lucha',(0,.05,1.35)); light('POINT',(.65,-.75,1.9),e=44,col=(1,.92,.72),size=.3); light('POINT',(.7,1.1,1.8),e=80,col=(1,.92,.72),size=.3)
    # manto, cayado y rastro de la lucha
    boulder((-1.75,-.35,z(-1.7,-.3)+.06),(.42,.26,.09),fabric('#5a4438'),5,0,5,.6); o=lathe([(.018,-.8),(.02,.8)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),8); o.data.transform(Matrix.Translation((-1.55,-.75,z(-1.5,-.7)+.04))@Matrix.Rotation(.5,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    # campamento al otro lado del vado
    [tent(x,y,rz,fabric('#3f3026','#5a4434'),z(x,y)-.05,.9) for x,y,rz in ((-7.2,15,12),(-2.4,17,-6),(9.4,16,-10))]; [(torchpole(x,y,z(x,y),1.6,120)) for x,y in ((-4.8,13.2),(6.5,13.6))]; [who(n,x,y,rz,z(x,y),i,lo=True) for i,(n,x,y,rz) in enumerate((('womA',-4.2,13,10),('manC',-3.5,13.4,0),('childA',-4.6,12.7,20),('womA',5.8,13.2,-10),('manB',7.0,13.8,-20)))]; fiera('camello',3.6,14.6,z(3.6,14.6),-60,1,.2)
    olivo(-6.2,2.2,z(-6.2,2.2),1.2,5); olivo(6.6,2.0,z(6.6,2),1.15,8)
    light('AREA',(-3,-7,4),(0,0,1.1),330 if night else 380,(.78,.87,1) if night else (1,.88,.80),3); cam((0,-7.0,1.4),(0,0,1.24),42,7.6,6.3)
def racimo(c,s=1,seed=1,L=1.05,W=.34):
    r=np.random.RandomState(seed); ms=[simple(q,.22) for q in('#4a1f52','#5c2a66','#39183f')]
    for i in range(int(190*s)): t=r.uniform(0,1)**.8; a=r.uniform(0,6.283); q=W*(1-t)**.7*r.uniform(.55,1)*s; boulder((c[0]+q*math.cos(a),c[1]+q*.8*math.sin(a),c[2]-.05-L*t*s),(.055*s,)*3,ms[i%3],i%5,0,3,.03)
    lf=fabric('#5f7a34'); [boulder((c[0]+.16*math.cos(a)*s,c[1]+.12*math.sin(a),c[2]+.02),(.15*s,.10*s,.03),lf,i,0,4,.5) for i,a in enumerate(np.arange(0,6.2,1.1))]
def espias3(night=False):
    reset(); w=cielo(night,36,-124,.45,3.8,'#cfd3bc'); h,z=campo(earth('#94794e','#c4a872','#6f7c3a',.35,.8),hier=1500); montes(H=62,col=('#7f8050','#a8a064','#5f7a3e'),g=.75)
    a=who('walk',-1.25,.05,82,z(-1.2,0),0,tunic='#b8a27c',aba='#3f5a4a',belt='#3a2416',haircol='#2a1a10',hd=.95); b=who('walk',1.15,.05,82,z(1.1,0),1,tunic='#c9b48c',aba='#7a3a2a',belt='#3a2416',haircol='#1d130c',tone='#9a6440',hd=.95); zz=1.50
    o=lathe([(.034,-1.75),(.038,0),(.034,1.75)],(0,0,0),rock('#6a4a30','#8f6b48',6,.2),12); o.data.transform(Matrix.Translation((-.05,-.14,zz))@Matrix.Rotation(1.5708,4,'Y')); racimo((-.05,-.14,zz-.02),1.0,3); mark('racimo',(-.05,-.14,zz-.5))
    who('jspeak',3.35,.10,-66,z(3.3,.1),0,tunic='#d8cbae',aba='#6d3a2a',haircol='#a39c90',belt='#6d3a2a',tone='#9a6846',hd=.95); mark('moises',(3.25,.2,1.7)); who('jspeak',4.05,.85,-60,z(4,.8),1,tunic='#efe2c4',aba='#4a5a6a',belt='#2f3b46',haircol='#b5aea3',hd=.95)
    c=who('jreach',2.1,.95,30,z(2.1,.9),2,tunic='#a98f68',aba='#4e5a3a',haircol='#2a1a10',hd=.95); mark('caleb',(2.1,.95,1.7))
    for i,(n,x,y,rz,k) in enumerate((('manA',-2.75,.35,72,3),('manC',-3.45,.9,68,5),('manB',-2.2,1.5,60,2),('publican',-4.2,.25,74,8),('manC',-.4,1.9,20,7),('womA',.65,2.15,-6,1),('raise',1.5,2.4,-14,4),('womA',3.2,1.95,-30,2),('manB',4.9,.25,-66,6),('womA',5.0,1.6,-52,3),('childA',-3.0,-.55,84,2),('childB',4.55,-.65,-80,1),('publican',-1.35,2.6,24,9))): e=who(n,x,y,rz,z(x,y),k)
    fruta((-2.35,-.75,z(-2.3,-.7)+.2),46,('#b8341f','#8a2a1a','#c9743a'),.05,3,(.26,.2,.09)); lathe([(.001,0),(.20,0),(.30,.18),(.27,.18),(.001,.03)],(-2.35,-.75,z(-2.3,-.7)),ashlar('#8a6a38',.10,.035,.006,.35,var=.3),34); 
    r=np.random.RandomState(4); [tent(x,y,rz,fabric(('#4a3424','#8a7250','#c9b48c')[i%3]),z(x,y)-.05,.85) for i,(x,y,rz) in enumerate(((-9,9,10),(-3.6,11,-8),(2.6,12.5,6),(8.8,9.5,-12),(-13,16,0),(-6.5,18,8),(0,19,-6),(6.5,19,4),(13,17,-4)))]
    if night: torchpole(-1.95,1.0,z(-1.9,1),1.9,130); torchpole(3.9,1.7,z(3.9,1.7),1.9,130)
    frente(night,260,180); cam((.3,-8.4,1.6),(.3,0,1.36),40,9.0,6.3)
def serpiente(P_,mt,r0=.05,cab=True):
    o=tubo3(P_,lambda t:r0*(.25+.75*min(1,t*2.2))*(1 if t<.93 else 1.0),mt,10,'serp'); a=Vector(P_[-1]); d=(a-Vector(P_[-2])).normalized()
    if cab: q=boulder((0,0,0),(r0*1.25,r0*1.9,r0*.9),mt,2,0,4,.05); q.data.transform(Matrix.Translation(a+d*r0*1.2)@d.to_track_quat('Y','Z').to_matrix().to_4x4())
def serpiente3(night=False):
    reset(); w=cielo(night,28,-126,.5,6.6,'#d8c2a0',scol=(1,.84,.6)); h=desierto(night); z=seat(h); montes(('#8a6248','#b48a66','#7a6a4a'),.02,70,z0=-4,s=9)
    x0,y0=.35,1.0; wd=rock('#5a3d26','#7a5a3a',6,.2); lathe([(.075,-.2),(.06,3.1)],(x0,y0,z(x0,y0)),wd,14); o=lathe([(.05,-.62),(.05,.62)],(0,0,0),wd,12); o.data.transform(Matrix.Translation((x0,y0,2.72))@Matrix.Rotation(1.5708,4,'Y')); rocks(22,(x0-.5,x0+.5,y0-.4,y0+.4),h,rock('#7c6a58','#b09a80',1.1,.2),(.1,.2),7)
    br=simple('#c8782a',.24,.95); N=90; Pt=[]
    for i in range(N): t=i/(N-1); a=t*6.283*3.1; Pt.append((x0+.135*math.cos(a),y0+.135*math.sin(a),1.62+1.28*t))
    Pt+= [(x0-.02+.03*k,y0-.16-.05*k,2.92+.07*k-.012*k*k) for k in range(1,6)]; serpiente(Pt,br,.058); mark('serpiente',(x0,y0,2.45)); light('POINT',(x0-.3,y0-.9,2.9),e=40,col=(1,.8,.45),size=.25)
    e=who('jreach',-1.05,.40,62,z(-1,.4),0,tunic='#d8cbae',aba='#6d3a2a',haircol='#a39c90',belt='#6d3a2a',tone='#9a6846',hd=.95); mark('moises',(-1.05,.4,1.7))
    for n,x,y,rz,k in (('raise',1.85,.35,-150,4),('kneelpray',1.25,-.55,176,1),('womkneelb',-.35,-.85,170,2),('kneelpray',2.75,-.35,-140,5),('raise',-2.35,.65,130,6),('womkneelb',-3.1,-.15,132,3),('jpray',3.55,.65,-126,8),('womA',-3.6,1.15,70,1),('manC',4.35,.25,-70,7),('raise',.9,2.7,-10,9),('womA',2.45,2.0,-34,4),('manB',-1.75,2.2,28,2)): who(n,x,y,rz,z(x,y),k)
    acostado('caido',-1.55,-1.05,z(-1.5,-1),70,3,1,.15,tunic='#b8a27c') if False else acostado('jfold',-1.85,-1.05,z(-1.8,-1),78,3,1,.15,tunic='#b8a27c',haircol='#20130b',hd=.95); acostado('jfold',4.3,-.95,z(4.3,-1),-82,5,1,.15,tunic='#a37c56',haircol='#2a1a10',hd=.95)
    r=np.random.RandomState(5); sm=[simple(c,.4) for c in ('#5a2a14','#7a4a1a','#3f3a1c')]
    for i,(x,y) in enumerate(((-.7,-1.5),(.55,-1.35),(1.9,-1.25),(-2.9,-1.2),(3.2,-1.3),(-3.9,.1),(1.45,.4),(-.2,.1),(3.0,.9),(-4.6,-.7))): a0=r.uniform(0,6.28); serpiente([(x+.045*j*math.cos(a0)-.09*math.sin(j*.9)*math.sin(a0),y+.045*j*math.sin(a0)*.6+.09*math.sin(j*.9)*math.cos(a0),z(x,y)+.045+(.02*max(0,j-14)**1.4 if j>14 else 0)) for j in range(20)],sm[i%3],.034)
    [tent(x,y,rz,fabric(('#4a3424','#8a7250','#c9b48c')[i%3]),z(x,y)-.05,.85) for i,(x,y,rz) in enumerate(((-9,10,10),(-3.6,13,-8),(4.6,12.5,6),(10,10.5,-12),(-13,17,0),(0,20,-6),(14,18,4)))]; [who(('manA','womA','raise')[i%3],-6+1.2*i,6.2+.7*(i%3),(-1)**i*14,z(-6+1.2*i,6.2),i,lo=True) for i in range(11)]
    if night: torchpole(-2.6,1.8,z(-2.6,1.8),1.9,130); torchpole(3.4,1.9,z(3.4,1.9),1.9,130)
    frente(night,250,170,(1,.9,.74)); cam((.2,-8.8,1.75),(.2,0,1.50),39,9.6,6.3)
def balaam3(night=False):
    reset(); w=cielo(night,30,-128,.45,5.2,'#cfd0ba'); h,z=campo(earth('#94794e','#c9ad78','#6f7c3a',.3,.8),amp=.2,hier=900); montes(H=54,g=.4,col=('#8f8050','#b4a064','#6b7a3e'))
    st=rock('#857a6a','#beb29c',1.5,.2); r=np.random.RandomState(6)
    for (ya,yb) in ((2.55,0),):
        for i in range(150): x=-9+18*r.random(); k=r.randint(4); boulder((x,ya+r.uniform(-.12,.12),z(x,ya)+.14+.22*k),(r.uniform(.2,.34),.24,.15),st,i%17,0,4,.35)
    lf=dict(leaf='#5f7a34',leaf2='#93a452'); [arbusto(x,y,z(x,y),.8,i,'#5f7a34','#93a452',5200) for i,(x,y) in enumerate(((-8,4.2),(-5.6,4.4),(-3.2,4.1),(-.8,4.4),(1.6,4.2),(4.0,4.4),(6.4,4.2),(8.6,4.5),(-6.8,6.6),(-2,6.8),(3,6.7),(7.6,6.9)))]
    A=dict(tunic='#fffaf0',belt='#ffe2a0',haircol='#8a5a30',tone='#e8bc94',hd=.8); a=who('jspeak' if False else 'raise',2.05,.35,-66,z(2,.3)+.02,1,1.12,**A); mark('angel',(2.05,.35,1.6)); light('POINT',(1.7,-.6,2.2),e=70,col=(1,.94,.78),size=.3); light('POINT',(2.4,1.5,1.9),e=150,col=(1,.94,.78),size=.3)
    bpy.context.view_layer.update(); c=bpy.data.collections[a['c']]; q=a.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.05,.09))); ATT[0]=a['ii']; sw=simple('#eef4ff',.12,.9,'#cfe2ff',1.4); o=box((0,0,.60),(.055,.014,1.0),sw,.004); o2=box((0,0,.08),(.26,.05,.04),simple('#d2a138',.3,.9),.01); o3=lathe([(.018,-.12),(.018,.08)],(0,0,0),simple('#6a3a1a',.6),10); [k.data.transform(Matrix.Translation(q)@Matrix.Rotation(-.30,4,'Y')) for k in (o,o2,o3)]; ATT[0]=None; mark('espada',(q.x-.2,q.y,q.z+.6))
    # Balaam en el asna
    animal('asno',-.95,.05,z(-.9,0),78,.76,'#8d8478',.12,'#4a4038'); who('jride',-.97,.03,78,z(-.9,0)+.21,0,tunic='#d8c08a',aba='#5a2a5e',belt='#c9962e',haircol='#8f887c',tone='#9a6440',hd=.95); mark('balaam',(-.95,0,1.9)); mark('asna',(-.1,0,1.3)); [box((-.98,.05,z(-.9,0)+1.13),(.62,.52,.05),fabric('#8a3a30'),.02)] if False else None
    o=lathe([(.013,-.6),(.016,.6)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),8); o.data.transform(Matrix.Translation((-.78,-.75,z(-.7,-.7)+.05))@Matrix.Rotation(.3,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    for n,x,y,rz,k in (('manB',-3.35,.45,74,3),('manC',-4.25,.95,70,5)): who(n,x,y,rz,z(x,y),k)
    animal('asno',-5.4,1.2,z(-5.4,1.2),84,.74,'#8f8474',-.3); [box((-5.4,1.2,z(-5.4,1.2)+1.02),(.6,.62,.32),fabric('#7a5a3a'),.1)]; olivo(6.6,1.6,z(6.6,1.6),1.2,6); arbusto(-7.4,1.6,z(-7.4,1.6),1,3)
    if night: torchpole(-2.6,1.6,z(-2.6,1.6),1.8,110)
    frente(night,250,180); cam((.1,-8.0,1.6),(.1,0,1.42),40,8.7,6.3)
