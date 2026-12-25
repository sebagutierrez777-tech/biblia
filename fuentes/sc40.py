from sc39 import *
LEV=dict(tunic='#f2ead6',aba='#efe6d0',belt='#3f6a9a')
def campamento(night,seed=6.6,tab=True,monte=True):
    """desierto con las tiendas de Israel en orden y el tabernáculo con la nube al fondo"""
    w,h,z=rural(night,seed,27,-126,.4,'#d8c8a4',.05,46,hier=500,suelo=('#9a7a50','#ceac78','#8a7a4a',.12,.9),mc=('#8a6a4a','#bc9468','#7a5f44'),noche='dusk'); r=np.random.RandomState(4); cs=('#8a6a48','#6a4a34','#a88a60','#5a4030','#b89a70')
    for i in range(26):
        s=(-1)**i; x,y=s*(6.2+3.0*(i//2%4)+r.uniform(-.4,.4)),11+4.2*(i//8)+r.uniform(-.4,.4); tent(x,y,r.uniform(-12,12),fabric(cs[i%5]),z(x,y),1.0)
    if tab:
        X,Y=0,19; ln=fabric('#efe8d8','#e2d8c4',9); [box((X+q,Y-5,z(0,14)+.95),(1.15,.05,1.7),ln,.01) for q in np.arange(-6.6,-1.4,1.2)]; [box((X+q,Y-5,z(0,14)+.95),(1.15,.05,1.7),ln,.01) for q in np.arange(1.9,7,1.2)]; box((X,Y-4.9,z(0,14)+.95),(2.6,.05,1.7),fabric('#4a4a9a','#a83a4a',42),.01); br=simple('#b8702a',.35,.9); [lathe([(.05,0),(.05,2.0),(.09,2.05),(.001,2.12)],(X+q,Y-5.05,z(0,14)),br,10) for q in np.arange(-7.2,7.3,1.2)]
        box((X,Y+3,z(0,20)+1.9),(3.6,7,3.8),fabric('#6a3a30'),.10); box((X,Y-.55,z(0,20)+1.7),(3.3,.06,3.3),fabric('#39446e','#6e3340',30),.01); gt_=fabric('#4e3a2c','#6a5040',5); box((X,Y+2.6,z(0,20)+3.72),(4.5,8.2,.26),gt_,.10); [box((X+s_*2.2,Y+2.9,z(0,20)+2.1),(.2,7.6,3.3),gt_,.08) for s_ in (-1,1)]; [lathe([(.11,0),(.11,.14),(.065,.16),(.06,3.35),(.10,3.45),(.10,3.55)],(X+q,Y-.75,z(0,18)),simple('#c8963a',.35,.9),16) for q in (-1.6,-.8,0,.8,1.6)]
        (pillar(X,Y+1.5,13,1.5,3.4,'#ffb060',layers=5,alpha=.85,em=('#ff8a30',1.0),tw=1.1,z0=z(0,20)+3.6) if night else pillar(X,Y+1.5,13,1.5,3.4,'#ffffff',layers=5,alpha=.9,tw=1.1,z0=z(0,20)+3.6)); mark('nube',(X,Y,9)); mark('columnafuego',(X,Y,7))
    return w,h,z
def bendicion3(night=False):
    reset(); w,h,z=campamento(night)
    a=who('raise',0,1.25,0,z(0,1.2),0,1.07,**barba(haircol='#d8d2c6',tunic='#f2ead6',aba='#2b4a8a',belt='#d2a138')); turbante(a); pectoral(a); mark('aaron',(0,1.2,2.7)); lz((-1.6,-1.4,5),(0,1.1,1.5),170)
    for x,y,rz,k,hc in ((-1.05,1.45,18,1,'#2a1a10'),(1.05,1.45,-18,3,'#3a2a1c')): u=who('jbless',x,y,rz,z(x,y),k,1.02,haircol=hc,hd=.95,**LEV); turbante(u)
    mark('hijos',(1.05,1.4,1.8)); m=who('jbless',-2.05,1.15,34,z(-2,1.1),0,1.03,**barba(haircol='#d8d2c6',tunic='#efe2c8',aba='#8a3a2a')) ; mark('moises',(-2.05,1.1,1.8))
    n=who('kneelpray',1.95,.75,-46,z(1.9,.7),5,1.03,tunic='#d8c49a',aba='#7a4a2a',haircol='#1f130c',hd=.95); mark('nazareo',(1.95,.7,1.1))
    gn((('womkneel',-.75,.15,18,1,{}),('kneelpray',.75,.15,-18,4,{}),('kneelpray',-1.55,.35,30,6,{}),('womkneel',-2.75,.45,46,2,{}),('jpray',-3.05,1.15,48,7,{}),('womA',-3.8,.7,54,3,{}),('manC',-4.5,1.1,58,5,{}),('womkneel',2.75,.35,-50,3,{}),('jpray',2.9,1.2,-48,8,{}),('womA',3.65,.75,-54,4,{}),('manB',4.4,1.1,-58,1,{}),('childB',-3.3,.0,52,2,{}),('sitblind',3.4,-.05,-54,2,{})),z); multitud(16,-6.4,6.4,3.4,('jpray','womA','kneelpray'),z)
    if night: torchpole(-1.7,2.6,z(-1.7,2.6),2.1,140); torchpole(1.75,2.6,z(1.7,2.6),2.1,140)
    cierre(night,290,195,0,1.62)
def vara3(night=False):
    reset(); w,h,z=campamento(night,7.1)
    m=who('jopen',-.75,1.15,40,z(-.7,1.1),0,1.05,**barba(haircol='#d8d2c6',tunic='#efe2c8',aba='#8a3a2a')); mark('moises',(-.75,1.1,1.8)); a=who('jread' if False else 'jspeak',.75,1.15,-34,z(.7,1.1),0,1.03,**barba(haircol='#d8d2c6',tunic='#f2ead6',aba='#2b4a8a',belt='#d2a138')); turbante(a); pectoral(a); mark('aaron',(.75,1.1,1.8)); lz((-1.6,-1.4,5),(0,1.1,1.3),170)
    # la vara de Aarón, en pie sobre un pedestal, con flores y almendras; las otras, secas
    X,Y=0,.55; wd=ashlar('#6a4426',1,.2,.01,.5); zz=z(X,Y); box((X,Y,zz+.28),(.42,.36,.56),wd,.03); box((X,Y,zz+.585),(.50,.42,.05),simple('#d2a138',.3,.95),.01); bk=rock('#6a4a2e','#9a7248',5,.2); tubo3([(X,Y,zz+.6),(X+.02,Y,zz+1.1),(X-.02,Y,zz+1.6),(X+.01,Y,zz+2.15)],lambda t:.030-.008*t,bk,12,'vara'); r=np.random.RandomState(3); lf=simple('#7fae44',.6); wh=simple('#fff0f4',.5); pk=simple('#f0b8c8',.5); al=simple('#a88a4a',.7)
    for i in range(18):
        q=.25+.75*i/17; p=Vector((X,Y,zz+.6+1.5*q)); a_=i*2.4; d=Vector((math.cos(a_),math.sin(a_)*.8,.6)).normalized(); e_=p+d*(.12+.07*r.rand()); tubo3([tuple(p),tuple(e_)],lambda t:.009-.004*t,lf,6)
        if i%3==2: boulder(tuple(e_),(.030,.026,.048),al,i,0,3,.1)
        else:
            for j in range(5): b_=j*1.2566+i; boulder(tuple(e_+Vector((.030*math.cos(b_),-.012,.030*math.sin(b_)))),(.024,.010,.024),wh,j,0,3,.05)
            boulder(tuple(e_+Vector((0,-.02,0))),(.011,.010,.011),pk,1,0,2,.05)
        V=[];F=[]
        for j in range(3): dd=Vector((r.normal(),r.normal()*.6,r.normal(.4,.6))).normalized(); u=dd.cross(Vector((.1,1,.2))).normalized()*.018; k=len(V); V+=[tuple(e_),tuple(e_+dd*.06+u),tuple(e_+dd*.14),tuple(e_+dd*.06-u)]; F.append((k,k+1,k+2,k+3))
        mesh('hojas',V,F,lf,False)
    mark('vara',(X,Y-.1,zz+1.75)); 
    for i,(x,y,rz,k) in enumerate(((-1.65,.85,48,3),(1.75,.9,-48,4),(-2.45,1.2,50,5),(2.6,1.15,-50,6),(-3.3,.8,54,7),(3.45,.8,-54,8))): u=who('manC' if i%2 else 'jopen',x,y,rz,z(x,y),k,**({} if i else dict(haircol='#a39c90'))); staff(u,'R' if x<0 else 'L',1.55)
    gn((('womA',-4.1,1.1,56,1,{}),('womA',4.2,1.1,-56,2,{}),('kneelpray',-1.15,.0,34,4,{}),('sitblind',1.15,-.05,-34,7,{}),('womkneel',-2.7,.1,48,3,{}),('womkneel',2.65,.1,-48,2,{}),('childA',-1.95,.05,40,1,{})),z); multitud(12,-6.4,6.4,3.4,('manC','womA','manB'),z)
    if night: torchpole(-1.6,2.6,z(-1.6,2.6),2.1,140); torchpole(1.65,2.6,z(1.6,2.6),2.1,140)
    cierre(night,290,195,0,1.56)
def hijas3(night=False):
    reset(); w,h,z=campamento(night,5.3)
    m=who('jreach',.95,1.2,-52,z(.9,1.2),0,1.06,**barba(haircol='#d8d2c6',tunic='#efe2c8',aba='#8a3a2a')); mark('moises',(.95,1.1,1.8)); e=who('jspeak',1.85,1.3,-44,z(1.8,1.3),2,1.02,**barba(haircol='#8f887c',tunic='#f2ead6',aba='#2b4a8a',belt='#d2a138')); turbante(e); pectoral(e); mark('eleazar',(1.85,1.3,1.8)); lz((-1.7,-1.4,5),(-.2,1.0,1.3),175)
    for x,y,rz,k,t,v,s in ((-.35,.95,54,1,'#a8482a','#efe2c4',1.0),(-1.05,1.15,52,2,'#3f6a8a','#f0e6d0',.99),(-1.75,.95,52,3,'#7a4a7a','#e8d8b0',.97),(-2.4,1.2,54,4,'#4f7a4a','#efe6d0',.95),(-3.0,.95,56,5,'#c08a3a','#efe6d0',.90)): who('womA',x,y,rz,z(x,y),k,s,tunic=t,veil=v,belt='#c9962e',haircol='#1f130c',tone=('#a8744c','#b07c52')[k%2])
    mark('hijas',(-.35,.9,1.65)); mark('hijas2',(-1.75,.9,1.6))
    gn((('manC',2.7,.95,-50,4,dict(haircol='#a39c90')),('manB',3.4,1.3,-54,5,{}),('publican',4.1,.9,-56,9,{}),('manC',4.75,1.2,-58,6,{}),('sitblind',2.45,.05,-48,7,{}),('sitblind',3.3,.1,-52,3,{}),('womkneel',-3.65,.45,56,2,{}),('womA',-3.95,1.15,58,3,{}),('childB',-3.2,.15,54,2,{}),('manB',-4.7,.85,60,8,{}),('childA',.35,.25,-20,1,{})),z); multitud(14,-6.4,6.4,3.4,('manC','womA','jpray'),z)
    if night: torchpole(-1.7,2.6,z(-1.7,2.6),2.1,140); torchpole(2.7,2.5,z(2.7,2.5),2.1,140)
    cierre(night,290,195,0,1.50)
def oficial3(night=False):
    reset(); w,h,z=rural(night,3.3,26,-126,.5,'#d2ceb4',.45,44,hier=2100,suelo=('#94784e','#c2a470','#74803a',.45,.8)); wt=sea(-1.0,30,night,'#3a8494'); C1=plaster('#dcc8a4'); wl=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); [house(x,y,4.2,3.8,q,m,a,0,[(.8,1.9,.5,.6)]) for x,y,q,m,a in ((6.6,9.0,2.9,wl,-.8),(9.8,11,3.1,C1,-.8),(3.8,14,2.8,C1,.6))]; olivo(-5.6,4.8,z(-5.6,4.8),1.25,4)
    animal('caballo',-2.05,2.15,z(-2,2.1),58,1.0,'#6a4028',.35); mark('caballo',(-2,2,1.6))
    o=who('raise',-.35,1.1,50,z(-.3,1.1),0,1.05,**barba(tunic='#efe2c4',aba='#6a2450',belt='#d2a138',haircol='#3a2a1c',hd=.8)); collar(o); mark('oficial',(-.35,1.1,1.9)); lz((-1.7,-1.4,5),(0,1,1.3),170)
    s1=who('run',.85,.95,-60,z(.8,.9),3,1.02,tunic='#c9b48c',haircol='#2a1a10'); mark('siervo',(.85,.9,1.7)); who('jopen',1.75,1.25,-56,z(1.7,1.2),5,tunic='#b8a27c',aba='#5a6a4a'); who('raise',2.6,.9,-56,z(2.6,.9),7,tunic='#d8c49a'); mark('siervo2',(1.75,1.2,1.7))
    # el hijo sano viene corriendo
    who('childB',3.45,.75,-58,z(3.4,.7),2,1.12); mark('hijo',(3.45,.7,1.2)); gn((('womA',4.1,1.15,-58,1,dict(tunic='#a8482a',veil='#efe2c4')),('womA',4.75,.8,-60,3,{}),('manC',-2.75,.75,56,4,{}),('womA',-3.5,1.1,58,2,{}),('sitblind',-1.85,-.05,46,7,{}),('manC',-4.25,.8,60,8,{}),('childA',-3.05,.05,54,1,{})),z)
    if night: torchpole(.25,2.4,z(.2,2.4),2.1,140); torchpole(3.1,2.4,z(3.1,2.4),2.1,130)
    cierre(night,290,195,0,1.42)
def patio_templo(night,seed,x0=0):
    ciudad(night,seed=seed,rot=-126,day='#d0cab4'); fl=ashlar('#bfa67c',1.0,1.0,.012,.55,axis='xy',var=.17); grid(-22,22,-9,60,2,2,lambda X,Y:X*0,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); mb=ashlar('#d8c8a0',1.35,.62,.018,.5,var=.12); gd=ashlar('#c8963a',.9,.9,.03,.55,var=.06)
    [box((x0,11+.4*i,.1+.2*i),(9.6-.3*i,1.6,.2),mb,.02) for i in range(6)]; box((x0,16.6,6),(9,4,10),mb,.05); box((x0,14.4,5.0),(3.2,.4,7),gd,.02); [column(x0+x,13.6,8.0,.42,mb,1.2,'doric') for x in (-3.4,-2.1,2.1,3.4)]; box((x0,13.7,9.6),(9,1.4,.9),mb,.04)
    for s in (-1,1): [column(x0+s*x,9.8,5.0,.32,mb,0,'doric') for x in (6.4,8.4,10.4,12.4)]; box((x0+s*9.6,9.8,5.3),(7.4,.9,.5),mb,.03); box((x0+s*9.6,12.4,2.8),(7.4,.5,5.6),mb,.03)
    return mb,gd
def aguaviva3(night=False):
    reset(); mb,gd=patio_templo(night,6.3)
    j=who('jopen',-.55,1.15,12,.0,0,1.07,**JES); mark('jesus',(-.55,1.1,1.85)); lz((-1.7,-1.4,5),(-.4,1,1.3),170)
    # el sacerdote derrama el agua de Siloé junto al altar
    altar(2.9,4.6,0,1.25,True,150); mark('altar',(2.9,4.6,1.8)); p=who('jreach',1.75,2.25,62,.36,1,1.03,haircol='#a39c90',hd=.95,**LEV); turbante(p); box((1.75,2.35,.18),(1.3,1.0,.36),mb,.03); q=mano(p,'R',(0,-.07,.06)); o_=simple('#d2a138',.25,.97)
    pegado(p,lambda:lathe([(.001,0),(.05,0),(.10,.09),(.085,.20),(.045,.26),(.065,.31),(.055,.31),(.03,.26),(.001,.10)],(0,0,0),o_,26).data.transform(Matrix.Translation(q)@Matrix.Rotation(math.radians(62),4,'Z')@Matrix.Rotation(1.05,4,'X'))); a=math.radians(62); dr=Vector((math.sin(a),-math.cos(a),0)); wf=simple('#d8f0f6',.08,0,'#bfe0ee',.15); W0=Vector(p.matrix_world@Vector((0,0,0))) if False else None; b0=q+dr*.26+Vector((0,0,.03)); tubo3([tuple(b0+dr*(.16*t)+Vector((0,0,-1.18*t*t))) for t in np.linspace(0,1,16)],lambda t:.020+.010*t,wf,10); mark('agua',tuple(b0+dr*.1-Vector((0,0,.5)))); lathe([(.001,0),(.26,0),(.40,.18),(.37,.18),(.001,.05)],tuple(b0+dr*.18-Vector((0,0,b0.z))),gd,36)
    gn((('womA',-1.55,.85,46,1,{}),('manB',-2.2,1.2,48,5,{}),('womkneel',-1.15,.2,34,2,{}),('raise',-2.95,.85,52,6,{}),('womA',-3.65,1.2,56,3,{}),('manC',-4.4,.85,58,7,{}),('sitblind',-2.35,-.05,46,8,{}),('kneelpray',.35,.4,-30,4,{}),('publican',3.1,1.1,-54,9,{}),('womA',3.8,.7,-56,5,{}),('manC',4.55,1.05,-60,1,dict(aba='#28406e'))))
    multitud(16,-6.6,.8,3.6,('manC','womA','raise')); multitud(5,4.2,7,4.4,('manC','womA'))
    if night: torchpole(-1.7,2.5,0,2.2,140); torchpole(3.5,2.6,0,2.2,120)
    cierre(night,290,200,0,1.50)
def luzmundo3(night=False):
    reset(); mb,gd=patio_templo(night,7.7)
    # los grandes candelabros del atrio de las mujeres
    go=simple('#d8a83a',.24,.97)
    for x,y in ((-2.7,4.0),(2.9,4.0),(-5.8,6.6),(6.0,6.6)):
        lathe([(.55,0),(.55,.10),(.30,.18),(.12,.40),(.10,1.2),(.17,1.3),(.09,1.42),(.08,2.6),(.16,2.7),(.08,2.82),(.07,3.25)],(x,y,0),go,30)
        for i in range(4):
            a=i*1.5708+.5; P_=[(x+.62*math.sin(t*1.57)*math.cos(a),y+.62*math.sin(t*1.57)*math.sin(a),2.85+.42*(1-math.cos(t*1.57))) for t in np.linspace(0,1,10)]; tubo3(P_,lambda t:.035,go,10); c=P_[-1]; lathe([(.001,0),(.07,0),(.17,.10),(.15,.10),(.001,.04)],c,go,24); mark('llama',(c[0],c[1],c[2]+.10))
            if y<5: flame((c[0],c[1],c[2]+.10),.34,130 if night else 10,light_=(i%2==0))
            else: flame((c[0],c[1],c[2]+.10),.34,10,light_=False)
    j=who('jspeak',0,1.2,6,0,0,1.07,**JES); mark('jesus',(0,1.1,1.85)); lz((-1.6,-1.4,5),(0,1.1,1.3),175)
    for x,y,rz,k,a in ((1.25,1.1,-46,4,'#28406e'),(2.05,.75,-50,2,'#5a2f4a'),(2.85,1.15,-52,7,'#6a4a2a')): who(('manC','jopen','pharisee')[k%3] if False else 'jopen' if k==2 else 'manC',x,y,rz,0,k,1.02,**barba(tunic='#efe6d0',aba=a,haircol=('#a39c90','#5a5048','#8f887c')[k%3]))
    mark('fariseos',(1.25,1.1,1.75)); gn((('womA',-1.05,.95,40,1,dict(tunic='#8a4a5a',veil='#efe2c4')),('womkneel',-.75,.2,26,2,{}),('womA',-1.8,1.25,46,3,{}),('manB',-2.5,.85,50,5,{}),('womA',-3.2,1.2,54,4,{}),('raise',-3.9,.8,56,6,{}),('womA',-4.6,1.15,60,2,{}),('childA',-1.55,.15,38,1,{}),('sitblind',-2.45,-.05,46,7,{}),('sitblind',.95,.1,-30,8,{}),('manC',3.6,.75,-56,1,{}),('womA',4.35,1.1,-58,5,{}),('womkneel',2.75,-.05,-50,3,{}))); multitud(14,-6.4,6.4,2.9,('womA','manC','jpray'),f=2,dy=.7)
    cierre(night,290,185,0,1.66)
def venidami3(night=False):
    reset(); w,h,z=rural(night,6.9,28,-126,.5,'#d2ceb4',.5,44,hier=2300,suelo=('#94784e','#c2a470','#74803a',.5,.8)); flores(h,700); olivo(5.8,4.4,z(5.8,4.4),1.3,4); C1=plaster('#dcc8a4'); [house(x,y,4,3.8,2.9,C1,a) for x,y,a in ((-8,11,.8),(-4.4,14,.6))]
    j=who('jopen',.15,1.2,-4,z(.1,1.2),0,1.07,**JES); mark('jesus',(.15,1.1,1.85)); lz((-1.6,-1.4,5),(0,1.1,1.3),170); sk=fabric('#b08a58'); rp=simple('#8a6a40',.9)
    # trabajados y cargados
    def carga(e,s=1,c=sk):
        h_=Vector(bpy.data.collections[e['c']]['head']); bpy.context.view_layer.update()
        def g(): boulder((h_.x,h_.y+.34*s,h_.z-.16),(.30*s,.24*s,.30*s),c,3,0,5,.35); [tubo3([(h_.x+a*.13,h_.y+.22,h_.z-.02),(h_.x+a*.13,h_.y-.05,h_.z-.13),(h_.x+a*.12,h_.y-.10,h_.z-.36)],lambda t:.013,rp,6) for a in(-1,1)]
        n0=set(bpy.context.scene.objects); g(); [o.data.transform(e.matrix_world) for o in set(bpy.context.scene.objects)-n0]
    c1=who('bowup',-1.15,.95,54,z(-1.1,.9),3,1.0,tunic='#9a8a68',belt='#3a2e24',haircol='#5a5048'); carga(c1); mark('cargado',(-1.15,.9,1.5)); k1=who('kneelpray',-.65,.35,34,z(-.6,.3),5,1.0,tunic='#a89878',aba='#6a5a48'); boulder((-1.15,.05,z(-1.1,0)+.20),(.32,.26,.24),sk,5,0,5,.35); c2=who('manB',-2.35,1.1,56,z(-2.3,1.1),6,1.0,tunic='#b8a27c'); carga(c2,.9,fabric('#8a7a50')); c3=who('publican',1.55,.95,-52,z(1.5,.9),9,tunic='#a89470'); carga(c3,.9); who('womkneel',.95,.35,-40,z(.9,.3),2,tunic='#6a5a62',veil='#a89a84'); mark('cansada',(.95,.3,1.0)); w1=who('womA',-3.1,.75,58,z(-3.1,.7),1); 
    # los bueyes con su yugo
    [animal('buey',x,y,z(x,y),-64,1.0,c,.25) for x,y,c in ((3.2,1.95,'#8a5a36'),(3.6,2.9,'#6a4028'))]; wd=rock('#6a4426','#9a7248',5,.2); a=math.radians(-64); f_=Vector((math.sin(a),-math.cos(a),0)); c=Vector((3.4,2.42,z(3.4,2.4)))+f_*.62+Vector((0,0,1.33)); s_=Vector((f_.y,-f_.x,0)); tubo3([tuple(c-s_*.85),tuple(c-s_*.45+Vector((0,0,.05))),tuple(c),tuple(c+s_*.45+Vector((0,0,.05))),tuple(c+s_*.85)],lambda t:.055,wd,12,'yugo'); mark('yugo',tuple(c))
    gn((('childA',1.95,.2,-48,1,{}),('sitblind',2.95,.15,-52,7,dict(tunic='#8f7a58')),('sitblind',-2.05,.05,48,8,{}),('childB',-2.75,.1,54,2,{}),('manC',-3.85,1.1,58,7,{}),('womA',-4.55,.75,60,4,{}),('jpray',-1.05,2.1,20,8,{})),z)
    if night: torchpole(-1.7,2.5,z(-1.7,2.5),2.1,140); torchpole(1.6,2.4,z(1.6,2.4),2.1,140)
    cierre(night,290,195,0,1.44)
def espigas3(night=False):
    reset(); w=cielo(night,30,-126,.5,5.1,'#d4d0b6',a=280); f=lambda X,Y:(fbm(X*.2+3,Y*.2,3,6)-.5)*.5+.05; grid(-60,60,-9,100,560,520,f,earth('#94784a','#c8a868','#7f8438',.4,.8)); z=seat(f); montes(('#7f8a50','#aeb068','#66783a'),.55,46,y0=62,z0=-4); st=simple('#e0b852',.8); r=np.random.RandomState(5); X=r.uniform(-14,14,26000); Y=1.9+16*r.uniform(0,1,26000)**1.6; ok=np.abs(X-.2+.10*(Y-2))>.55; X,Y=X[ok],Y[ok]; Zb=f(X,Y); V=[];F=[]
    for x,y,b in zip(X,Y,Zb): q=r.uniform(.85,1.2); dx,dy=r.normal(0,.07),r.normal(0,.05); k=len(V); V+=[(x-.007,y,b),(x+.007,y,b),(x+dx+.005,y+dy,b+q*.8),(x+dx-.005,y+dy,b+q*.8),(x+dx-.022,y+dy,b+q*.82),(x+dx+.022,y+dy,b+q*.82),(x+dx*1.2,y+dy*1.2,b+q)]; F+=[(k,k+1,k+2,k+3),(k+4,k+5,k+6)]
    mesh('trigo',V,F,st,False)
    j=who('jreach',.15,1.0,-52,z(.1,1),0,1.05,**JES); mark('jesus',(.15,.95,1.8)); lz((-1.7,-1.4,5),(0,1,1.3),170)
    for i,(x,y,rz,k,t,hc) in enumerate(((1.25,1.05,-54,4,'#28406e','#a39c90'),(2.05,.75,-54,2,'#5a2f4a','#5a5048'),(2.85,1.1,-56,7,'#6a4a2a','#8f887c'))): who(('jreach','manC','jopen')[i],x,y,rz,z(x,y),k,1.02,**barba(tunic='#efe6d0',aba=t,haircol=hc))
    mark('fariseos',(1.25,1,1.75)); gd=simple('#e8c25a',.7)
    def esp(e,sd='R'):
        q=mano(e,sd,(0,-.05,.03)); pegado(e,lambda:[tubo3([q+Vector((a*.012,0,-.12)),q+Vector((a*.02,-.03,.04)),q+Vector((a*.045,-.07,.13))],lambda t:.004 if t<.6 else .010,gd,6) for a in (-1.5,-.5,.5,1.5)])
    for n,x,y,rz,k,kw in (('manC',-.95,1.15,46,3,dict(aba='#3f5a7a',haircol='#8a8278')),('manB',-1.7,.85,50,5,{}),('bowup',-2.45,1.2,150,6,dict(tunic='#b8a27c')),('manC',-3.15,.85,54,7,{}),('manB',-3.9,1.15,56,8,{}),('manA',-4.6,.8,58,2,{})): u=who(n,x,y,rz,z(x,y),k,**kw); esp(u) if n!='bowup' else None
    mark('discipulos',(-.95,1.1,1.7)); gn((('womA',3.6,.75,-56,1,{}),('manC',4.35,1.1,-58,6,{}),('childA',.95,.1,-36,1,{}),('womkneel',-1.35,.1,40,2,{}),('sitblind',2.25,-.05,-48,8,{}),('sitblind',-2.75,.05,52,4,{})),z)
    if night: torchpole(-1.35,1.95,z(-1.3,1.9),2.1,130); torchpole(2.45,1.9,z(2.4,1.9),2.1,130)
    cierre(night,290,195,0,1.42)
