from sc35 import *
W_=ashlar
def gn(L,z=None):
    for n,x,y,rz,k,kw in L: who(n,x,y,rz,(z(x,y) if z else 0)+(.02 if 'sit' in n else 0),k,**kw)
def lz(p,t,e=140,s=.9): light('AREA',p,t,e,(1,.93,.76),s)
def cierre(night,d=280,n=190,x=0,y=1.38,D=7.8,c=(1,.94,.82)): frente(night,d,n,c); cam((x,-D,1.65),(x,0,y),41,D+.7,6.3)
def barba(**k): d=dict(tunic='#e6dcc4',aba='#5a4a3a',belt='#4a2f1c',haircol='#a39c90',tone='#a8744c',hd=.95); d.update(k); return d
def multitud(n,x0,x1,y0,ps=('manC','womA','manA'),z=None,rz=10,f=4,dy=.6):
    for i in range(n): x,y=x0+(x1-x0)*i/max(1,n-1),y0+dy*(i%f); who(ps[i%len(ps)],x,y,(-1)**i*rz,z(x,y) if z else 0,i,lo=True)
def humos(L):
    for x,y,z0 in L: [mark('columna',(x+.35*q,y,z0+q*2.0)) for q in range(5)]
def jobuno3(night=False):
    reset(); w,h,z=rural(night,8.2,17,-126,.75,'#d6c09c',.2,46,hier=1500,suelo=('#94784e','#c2a470','#7a7a40',.25,.8)); st=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); house(-6.4,5.2,5.4,4.6,3.3,st,1.4,6,[(-.9,2.3,.6,.7)]); [box((x,7.2,z(x,7.2)+.55),(2.3,.4,1.2),st,.05) for x in np.arange(-2.6,9,2.35)]; humos([(4.5,60,2),(9.5,75,2),(-1.5,85,2)]); olivo(7.4,5.2,z(7.4,5.2),1.2,5)
    j=who('kneelpray',-.35,.55,18,z(-.3,.5),0,1.06,**barba(tunic='#e8dcc0',aba='#6a3a4a',haircol='#8a8278')); mark('job',(-.35,.5,1.0)); lz((-1.7,-1.4,4.8),(-.3,.6,1.0),150); boulder((-1.0,.15,z(-1,.1)+.05),(.42,.22,.06),fabric('#6a3a4a'),5,0,5,.5)
    m=who('run',.95,.85,-62,z(.9,.8),3,tunic='#b8a27c',aba='#7a5a3a'); mark('m1',(.95,.8,1.7)); who('jopen',1.95,.55,-60,z(1.9,.5),5,tunic='#a98f68',aba='#5a5a4a'); mark('m2',(1.95,.5,1.7)); who('run',3.15,.95,-64,z(3.1,.9),7,tunic='#c0a880',aba='#6a4a3a'); mark('m3',(3.1,.9,1.7)); who('run',4.45,1.7,-62,z(4.4,1.7),2,tunic='#a89470'); mark('m4',(4.4,1.7,1.6))
    e=who('womA',-1.65,.95,48,z(-1.6,.9),1,tunic='#7a4a5a',veil='#d8c8a4',hd=.95); mark('esposa',(-1.65,.9,1.6)); gn((('womkneel',-2.35,.35,52,3,{}),('manB',-2.75,1.15,52,5,{}),('womA',-3.55,.6,56,4,{}),('sitblind',-3.35,-.1,54,7,{}),('manC',-4.25,1.0,58,6,{}),('jpray',.35,2.2,-10,8,{})),z)
    fiera('camello',6.4,3.0,z(6.4,3),-60,.95); 
    if night: torchpole(-4.4,2.4,z(-4.4,2.4),1.9,130); torchpole(.2,2.6,z(.2,2.6),1.9,130)
    cierre(night,250,185)
def redentor3(night=False):
    reset()
    if night: w=skynight(moon=(8,16),mst=.9,low='#2c4a7c',high='#070e22',stars=1.6,milky=.5)
    else: w,*_=skyday(elev=5,rot=172,cloud=.55,cs=.9,sun=3.2,scol=(1,.74,.44),grad=[(0,'#ffcf82'),(.10,'#f2a066'),(.30,'#a98aa0'),(1,'#36508a')],ccol='#ffdcae',cdark='#8a5a68',seed=6.8,cloudst=.95)
    HAZE[0]=HZ(night,'#f0b884',a=260,s=.8); f=lambda X,Y:(fbm(X*.3+4,Y*.3,3,6)-.5)*.35+.85*np.exp(-((X/2.4)**2+((Y-1.2)/1.5)**2)); grid(-70,70,-9,110,560,520,f,earth('#6a5a4e','#9a8672','#5a5648',.15,.9)); z=seat(f); montes(('#5a4a50','#8a7068','#5a5048'),.15,15,y0=70,z0=-3); st=ashlar('#8a7458',.85,.42,.03,.5,var=.25); r=np.random.RandomState(4); bloques([(r.uniform(-7,7),r.uniform(3,6),z(0,4)+r.uniform(-.5,.0),*(r.uniform(.2,.6,3))) for _ in range(60)],st,5); [box((s*6.2,5.5,.9),(3.0,.6,2.4),st,.06) for s in (-1,1)]
    j=who('raise',0,1.05,4,z(0,1.05),0,1.06,**barba(tunic='#a89a84',aba='#6a5a4c',haircol='#8a8278',tone='#a06c48')); mark('job',(0,1,2.7)); mark('alba',(.5,40,7)); light('AREA',(.6,4.5,5.2),(0,1,1.8),300 if night else 480,(.8,.88,1) if night else (1,.78,.46),1.2); lz((-1.5,-1.5,4.8),(0,1,1.7),110)
    for n,x,y,rz,k,kw in (('sitspeak',-2.05,.55,62,3,dict(tunic='#d8c49a',aba='#5a2f4a',haircol='#8f887c')),('sitblind',-3.0,.95,60,4,dict(tunic='#cdbf9f',aba='#3f5a4a',haircol='#a39c90')),('sitting',2.1,.6,-62,5,dict(tunic='#e0d2b0',aba='#2f4a6a',haircol='#5a5048')),('sitblind',3.05,1.0,-60,6,dict(haircol='#2a1a10')),('womA',-3.95,.7,60,2,{}),('manC',4.0,.75,-60,7,{})):
        if n in('sitspeak','sitting'): boulder((x,y+.22,z(x,y)+.18),(.42,.36,.26),rock('#7a6a58','#a8947c',2,.4),int(x*9)%7,0,5,.3)
        who(n,x,y,rz,z(x,y)+.04,k,**kw)
    [boulder((x,y,z(x,y)+.03),(.30,.24,.07),plaster('#8f887c'),i,0,5,.5) for i,(x,y) in enumerate(((-.7,.5),(.6,.35),(-.1,.1),(1.0,.8),(-1.1,1.0)))]; jar(1.15,.35,z(1.1,.3)-.02,.45)
    frente(night,190,160,(1,.86,.68)); cam((0,-7.7,1.7),(0,0,1.62),41,8.6,6.3)
def minasabio3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(6,22),mst=1.0,low='#2a4877',high='#070e22',stars=1.4)
    else: skyday(elev=42,rot=-20,st=.16,cloud=.3,sun=7,scol=(1,.90,.70),ang=.009)
    rk=rock('#4e4034','#8a725a',1.3,.7); 
    # galería de la mina: arco de roca con boca al fondo
    V=[];F=[]; na,ny=150,120
    def pw(a,y,e=0):
            q=(y-3)/7; R_x=6.6-2.9*max(0,q)-.0*y; R_z=4.5-1.2*max(0,q); n_=float(vnoise(np.array(a*3.1),np.array(y*.55),3))*.55+float(vnoise(np.array(a*9.0),np.array(y*1.7),5))*.22+float(vnoise(np.array(a*25.),np.array(y*5.),7))*.06; k=1-.16*n_*2-e; return (R_x*math.cos(a)*k,y,.05+R_z*math.sin(a)*k)
    V=[pw(-.12*math.pi+1.24*math.pi*i/(na-1),-7+17*j/(ny-1)) for j in range(ny) for i in range(na)]
    F=[(j*na+i,j*na+i+1,(j+1)*na+i+1,(j+1)*na+i) for j in range(ny-1) for i in range(na-1)]; mesh('mina',V,F,rk)
    f=lambda X,Y:(fbm(X*.8,Y*.8,4,5)-.5)*.16; grid(-8,8,-9,60,300,420,f,earth('#5a4a3a','#8a745a','#5a5044',0,.9)); z=seat(f); montes(('#8a7450','#b09a6c','#7a7a4a'),.3,40,y0=70,z0=-6); wd=ashlar('#6a4a2c',.24,9,.016,.45,var=.18)
    for y in (2.9,6.2): [box((s*(3.1-.12*(y-2.9)),y,1.55),(.26,.26,3.3),wd,.03) for s in(-1,1)]; box((0,y,3.2),(6.9-.24*(y-2.9),.3,.3),wd,.03)
    gd=simple('#ffcf55',.22,.98,'#ffb838',.25); r=np.random.RandomState(7)
    for a0,a1,y0,y1 in ((3.0,2.35,2.4,5.4),(.14,.78,2.4,5.4),(2.45,1.95,3.6,6.8),(.66,1.18,3.6,6.8),(3.12,2.75,5.2,3.4),(.02,.36,5.2,3.4)):
        for q in np.linspace(0,1,34): p=pw(a0+(a1-a0)*q+r.normal(0,.012),y0+(y1-y0)*q+r.normal(0,.04),.012); boulder(p,(r.uniform(.03,.09),r.uniform(.04,.08),r.uniform(.02,.06)),gd,int(q*20)%6,0,2,.4)
    p1,p2=pw(2.7,3.9,.02),pw(.46,3.9,.02)
    mark('veta1',p1); mark('veta2',p2)
    sb=who('jopen',.05,1.45,4,z(0,1.4),0,1.05,**barba(tunic='#efe6d0',aba='#5a4a6a',haircol='#b5aea3')); mark('sabio',(0,1.4,1.8)); light('AREA',(.2,5.0,4.4),(0,1.4,1.2),260 if night else 460,(.75,.85,1) if night else (1,.92,.74),1.4); lz((-1.2,-1.6,4.2),(0,1.3,1.4),90)
    ir=simple('#5a5a5e',.4,.9); wk=rock('#5a3d26','#8a6440',6,.2)
    def pico(e):
        a,b=mano(e,'L',(0,-.04,.02)),mano(e,'R',(0,-.04,.02)); d=(b-a).normalized() if (b-a).length>.12 else Vector((0,-.3,.95)).normalized(); c=b+d*.55
        def g(): tubo3([a-d*.12,c],lambda t:.020,wk,10); u=Vector((0,-1,-.15)); u=(u-d*u.dot(d)).normalized(); tubo3([c-u*.34-d*.05,c-u*.16+d*.02,c+d*.035,c+u*.16+d*.02,c+u*.36-d*.06],lambda t:.008+.020*(1-abs(2*t-1)),ir,10)
        pegado(e,g)
    for n,x,y,rz,k in (('siembra',-2.75,1.05,112,3),('jreach',2.7,1.0,-118,4)): e=who(n,x,y,rz,z(x,y),k,tunic='#8a7a60',belt='#3a2e24',haircol='#1f140c'); pico(e)
    who('bowup',-1.55,.45,70,z(-1.5,.4),5,tunic='#94805e'); who('kneelpray',1.55,.35,-66,z(1.5,.3),6,tunic='#8f7a58'); who('manB',-3.75,.55,64,z(-3.7,.5),7,tunic='#9a8a68'); who('sitblind',3.65,.35,-62,z(3.6,.3)+.02,8,tunic='#8a7a60'); who('manC',4.35,1.0,-60,z(4.3,1),1,tunic='#a08c68'); who('womA',-4.45,1.1,60,z(-4.4,1),2)
    ly=ashlar('#8a6a38',.10,.035,.006,.35,var=.3)
    for x,y,c in ((-.95,.25,gd),(.85,.35,simple('#2f5fc0',.12,.2)),(2.15,.05,gd)): lathe([(.001,0),(.22,0),(.30,.20),(.28,.20),(.001,.03)],(x,y,z(x,y)),ly,34); [boulder((x+r.normal(0,.10),y+r.normal(0,.10),z(x,y)+.19+r.uniform(0,.07)),(.06,.05,.045),c,i%5,0,2,.4) for i in range(26)]
    mark('zafiros',(.85,.3,.3)); [lampobj((x,y,zz),2.4,True,46) for x,y,zz in ((-2.95,2.6,1.75),(2.95,2.6,1.75),(-1.05,.95,z(-1,.9)),(2.75,.1,z(2.7,.1)))]; [box((s*2.95,2.66,1.70),(.4,.3,.07),wd,.01) for s in (-1,1)]
    [light('AREA',(s*1.2,1.8,1.0),(s*4.4,4.6,2.0),90,(1,.72,.40),.8) for s in (-1,1)]; light('AREA',(0,-6.6,3.0),(0,.6,1.0),230 if night else 300,(1,.74,.46),3); cam((0,-7.5,1.65),(0,0,1.45),41,8.4,6.3)
def jobrest3(night=False):
    reset(); w,h,z=rural(night,5.6,30,-126,.5,'#cfcfb4',.6,48,hier=2800,suelo=('#8f7a4a','#bfa668','#6d7f3a',.65,.8)); C1=plaster('#dcc8a4'); st=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); house(6.2,5.2,5.6,4.6,3.4,C1,-1.4,-6,[(1.2,2.3,.7,.8)]); house(-7.4,7.5,5.2,4.6,3.2,st,1.2,6,[(-.9,2.3,.6,.7)]); olivo(-5.2,4.4,z(-5.2,4.4),1.3,3); flores(h,520)
    j=who('jbless',0,1.05,0,z(0,1),0,1.05,**barba(tunic='#f0e6d0',aba='#6a2f4a',belt='#c9962e',haircol='#d8d2c6')); mark('job',(0,1,1.8)); lz((-1.7,-1.4,4.9),(0,1,1.3),150)
    for x,rz,k,t,v in ((-1.0,28,1,'#b8523a','#efe2c4'),(1.0,-28,2,'#3f6a8a','#f0e6d0'),(1.75,-36,4,'#8a5a8a','#efe6d0')): who('womA',x,.75,rz,z(x,.7),k,1.0,tunic=t,veil=v,belt='#d2a138',haircol='#1f130c')
    mark('hijas',(1.4,.7,1.6)); gn((('manC',-1.85,.95,40,3,dict(haircol='#2a1a10')),('manA',-2.6,.55,46,5,dict(haircol='#1f140c')),('manB',-3.3,1.0,50,6,dict(haircol='#2a1a10')),('jpray',-4.05,.6,54,7,dict(haircol='#1f140c')),('manC',2.55,.95,-44,8,dict(haircol='#2a1a10')),('manA',3.3,.5,-50,2,dict(haircol='#2a1a10')),('manB',4.05,.95,-54,4,dict(haircol='#1f140c')),('childsit',-.75,.0,24,1,{}),('childA',.55,.15,-16,2,{}),('childB',-1.65,.05,38,3,{}),('womkneel',1.35,.0,-36,3,{}),('womA',-.55,2.0,12,5,dict(haircol='#b5aea3'))),z)
    rebano([(-3.6+.95*i,3.2+.8*(i%3),(-1)**i*60,1,i%4==0) for i in range(9)],h); [fiera('camello',x,y,z(x,y),r,1.0) for x,y,r in ((3.5,7.4,-70),(-2.4,8.2,70))]; [animal('buey',x,y,z(x,y),r,.95,c,.2) for x,y,r,c in ((-3.2,6.2,62,'#8a5a36'),(-.4,6.4,-64,'#5a3a26'))]
    if night: fogata(-1.45,1.95,z(-1.4,1.9),1.1,110); torchpole(2.1,2.1,z(2.1,2.1),1.9,130)
    cierre(night,290,190)
def construye3(night=False):
    reset(); w=cielo(night,32,-126,.5,6.6,'#cfccb8',a=240); fl=ashlar('#bfa67c',1.3,1.0,.014,.55,axis='xy',var=.2); grid(-30,30,-9,80,2,2,lambda X,Y:X*0,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=70,z0=-5); jeru(night,40,110,-60,60,-5,110,5,muro=False,templo=False); mb=ashlar('#dccca8',1.3,.62,.016,.5,var=.10); wd=ashlar('#7a5230',.24,9,.014,.4,var=.16); rs=rock('#6a4a2e','#9a7248',5,.2)
    # el templo a medio levantar, con andamios
    for i in range(4): box((1.4,7.4+.4*i,.1+.2*i),(10.4-.3*i,1.6,.2),mb,.02)
    box((1.4,13.4,3.2),(8.8,6,5.0),mb,.04); [box((1.4+a,10.3,z0+3.0-1.5),(1.9,.7,z0),mb,.04) for a,z0 in ((-3.5,5.0),(3.5,3.4))]; r=np.random.RandomState(5); [box((1.4-3.4+.95*i,10.6,6.0+.31*(i%2)),(.92,1.4,.6+.62*(i%2)),mb,.03) for i in range(5)]; br=simple('#b8702a',.3,.95); [lathe([(.40,0),(.40,.2),(.33,.3),(.33,4.3),(.46,4.5),(.52,4.9),(.44,5.2),(.001,5.3)],(1.4+x,9.2,.9),br,40) for x in (-2.0,)]
    for x in (-3.4,-1.2,4.0,6.2): [tubo3([(x,y,0),(x,y,6.6)],lambda t:.06,rs,8) for y in (8.6,9.7)]
    [tubo3([(a,8.55,zz),(b,8.55,zz)],lambda t:.05,rs,8) for a,b in ((-3.9,-.7),(3.5,6.7)) for zz in (2.0,4.0,5.8)]; [box(((a+b)/2,9.1,zz+.06),(b-a,1.2,.08),wd,.01) for a,b in ((-3.9,-.7),(3.5,6.7)) for zz in (4.0,5.8)]
    for i,(x,zz) in enumerate(((-3.1,4.1),(-1.7,4.1),(-2.4,5.9),(4.2,4.1),(5.8,5.9))): who(('manB','siembra','bowup')[i%3],x,9.1,(-1)**i*30,zz,i,lo=True)
    # cabria que sube un sillar
    t=Vector((-4.7,4.4,5.6)); [tubo3([(a,b,0),tuple(t)],lambda q:.07,rs,10) for a,b in ((-6.3,3.6),(-3.3,3.6),(-4.7,6.2))]; ro=simple('#b8a070',.8); tubo3([tuple(t),(-4.7,4.2,2.9)],lambda q:.018,ro,8); bl=box((-4.7,4.2,2.35),(1.25,.8,.75),mb,.03); [tubo3([(-4.7,4.2,2.95),(-4.7+a,4.2,2.72),(-4.7+a,4.2,1.97)],lambda q:.014,ro,6) for a in (-.45,.45)]; mark('sillar',(-4.7,4.2,2.4)); tubo3([tuple(t),(-3.0,2.1,1.3)],lambda q:.016,ro,6); e=who('pull',-2.9,1.95,-70,0,4,tunic='#a89470')
    s=who('jreach',-.55,1.05,42,0,0,1.04,**barba(tunic='#f0e6cf',aba='#5c2a62',belt='#d2a138',haircol='#3a2416')); crown(s); mark('salomon',(-.55,1,1.8)); hi=who('jspeak',.75,1.0,-44,0,1,1.02,**barba(tunic='#c9b48c',aba='#8a3f2a',haircol='#5a5048')); mark('maestro',(.75,1,1.7)); lz((-1.8,-1.4,5),(0,1,1.3),150)
    tw=ashlar('#6a4426',2.4,.2,.01,.5,axis='xy'); box((.1,.55,.52),(1.1,.6,.06),tw,.01); [box((.1+a*.46,.55+b*.22,.25),(.06,.06,.5),tw,.01) for a in(-1,1) for b in(-1,1)]; pp=plaster('#ead8ac'); o=grid(-.42,.42,-.22,.22,40,6,lambda X,Y:.004+.05*np.clip((np.abs(X)-.34)/.08,0,1)**2,pp); o.data.transform(Matrix.Translation((.1,.55,.555))@Matrix.Rotation(.12,4,'X')); ik=simple('#2a1a10',.9); [box(c,q,ik,0) for c,q in (((.1,.45,.562),(.40,.008,.001)),((.1,.63,.578),(.40,.008,.001)),((-.10,.54,.57),(.008,.18,.001)),((.30,.54,.57),(.008,.18,.001)),((.02,.54,.57),(.008,.18,.001)))]; mark('plano',(.1,.5,.65))
    # canteros y vigas de cedro
    for x,y,q in ((2.15,.95,(1.1,.7,.62)),(3.55,1.5,(1.2,.7,.62)),(3.45,1.5,None),(-2.05,2.8,(1.2,.8,.66))):
        if q: box((x,y,q[2]/2),q,mb,.03,rz=.1*x)
    box((3.5,1.5,.93),(1.0,.66,.60),mb,.03,rz=.3)
    for i,(x,y,rz,k) in enumerate(((2.05,.25,-10,5),(2.95,.75,70,6))): u=who(('siembra','bowup')[i],x,y,rz,0,k,tunic='#9a8a68',belt='#3a2e24'); q=mano(u,'R',(0,-.05,.02)); pegado(u,lambda:tubo3([q-Vector((0,0,.14)),q+Vector((0,0,.12))],lambda t:.018 if t<.7 else .05,rs,10))
    [lathe([(.17,-2.6),(.17,2.6)],(0,0,0),rock('#7a4a2a','#a8703e',4,.3),22).data.transform(Matrix.Translation((5.6+.02*i,2.6+.36*(i%3),.2+.32*(i//3)))@Matrix.Rotation(1.5708,4,'Y')) for i in range(5)]; animal('buey',5.2,1.35,0,-72,1.0,'#7a4e30',.3)
    gn((('manC',-1.55,.75,44,3,{}),('manB',-2.35,.35,50,5,{}),('womA',-3.2,.8,54,2,{}),('sitblind',-1.75,-.1,46,7,{}),('manB',4.2,.55,-56,8,{}),('manC',-4.0,.5,58,6,{}),('childA',1.45,.1,-40,1,{})))
    if night: torchpole(-1.4,2.5,0,2.1,140); torchpole(1.7,2.4,0,2.1,140)
    frente(night,280,190); cam((0,-7.9,1.7),(0,0,1.55),41,8.6,6.3)
def cimientos3(night=False):
    reset(); w=cielo(night,28,-126,.55,7.7,'#d2c8b0',a=220); fl=earth('#a08458','#cbb084','#77783e',.05,.9); f=lambda X,Y:(fbm(X*.6,Y*.6,5,5)-.5)*.10; grid(-40,40,-9,90,460,460,f,fl); z=seat(f); mb=ashlar('#d8c8a4',1.5,.62,.018,.5,var=.12); od=ashlar('#8f7a5c',.9,.5,.03,.55,var=.3); jeru(night,45,120,-60,60,-5,90,5,muro=False,templo=False)
    # plataforma nueva de cimientos entre ruinas quemadas
    box((0,8.4,.45),(13,6.4,.9),mb,.04); box((0,5.0,.2),(13,.6,.4),mb,.03); [box((x,5.9+.0*i,1.2),(1.45,.8,.6),mb,.03) for i,x in enumerate(np.arange(-5.6,-1.0,1.5))]; [box((x,11.3,1.2+.0*x),(1.45,.8,.6),mb,.03) for x in np.arange(-5.6,6,1.5)]; r=np.random.RandomState(5); bloques([(r.uniform(-11,11),r.uniform(12.5,17),r.uniform(.1,.7),*(r.uniform(.35,1.0,3))) for _ in range(80)],od,3); [box((s*9.6,9,1.7),(1.5,7,3.4),od,.08) for s in(-1,1)]
    # altar y sacerdotes con trompetas
    altar(.35,3.6,z(0,3.6),1.05,True,140); mark('altar',(.35,3.6,1.6))
    hn=simple('#cfd4da',.25,.97); L=dict(tunic='#f2ead6',aba='#efe6d0',belt='#3f6a9a')
    for i,(x,y,rz) in enumerate(((1.25,1.45,-30),(2.05,1.15,-36),(-.95,1.45,26))):
        t=who('trompa',x,y,rz,z(x,y),i,1.02,haircol=('#a39c90','#5a5048','#2a1a10')[i],hd=.95,**L); turbante(t); bpy.context.view_layer.update(); c=bpy.data.collections[t['c']]; hp=t.matrix_world@(Vector(c['head'])+Vector((0,-.105,-.035))); a=math.radians(rz); d=Vector((math.sin(a)*.92,-math.cos(a)*.92,.30)).normalized(); pegado(t,lambda:tubo3([hp+d*(.04+.72*q) for q in np.linspace(0,1,20)],lambda q:.010+(.05*max(0,q-.8)/.2 if q>.8 else .004*q),hn,14,'trompeta')); mark('tromp',tuple(hp+d*.7))
    v=who('womkneel' if False else 'kneelpray',-.25,.55,14,z(-.2,.5),4,1.03,**barba(tunic='#cdbf9f',aba='#5a4a58',haircol='#dcd6ca')); mark('anciano',(-.25,.5,1.0)); lz((-1.7,-1.4,4.9),(0,.8,1.2),150)
    gn((('jpray',-1.75,.75,40,5,dict(haircol='#dcd6ca')),('sitblind',-1.35,-.05,34,6,dict(haircol='#d0c8bc')),('publican',-2.55,.4,48,9,dict(haircol='#d8d2c6')),('raise',.75,.45,-20,3,dict(haircol='#1f140c')),('raise',1.65,.25,-34,7,dict(haircol='#2a1a10')),('womA',2.45,.6,-44,1,{}),('raise',3.05,.95,-48,8,dict(haircol='#1f140c')),('childA',2.2,-.15,-44,2,{}),('dance',3.75,.45,-52,2,{}),('raise',4.45,.95,-56,4,{}),('womA',-3.3,.95,52,4,{}),('jpray',-3.95,.45,56,8,dict(haircol='#c8c0b4')),('womkneel',-2.9,-.1,52,3,{}),('manC',-4.6,1.0,58,7,{})),z)
    [who('manC',-3.4+1.0*i,7.2+.5*(i%2),(-1)**i*8,.9,i,lo=True,**(L if i%2 else {})) for i in range(8)]
    if night: torchpole(-2.2,2.4,z(-2.2,2.4),2.1,140); torchpole(3.1,2.3,z(3.1,2.3),2.1,140)
    frente(night,280,190); cam((0,-7.9,1.7),(0,0,1.45),41,8.7,6.3)
def rioezequiel3(night=False):
    reset(); w=cielo(night,32,-126,.5,3.7,'#d2d2bc',a=280); rv=lambda Y:-.5+1.6*np.sin((Y-2)*.11)*np.clip((Y-3)/12,0,1); an=lambda Y:np.clip(3.4-.075*(Y-1),.7,9); f=lambda X,Y:(fbm(X*.25,Y*.25,3,6)-.5)*.5+.25-1.35*np.exp(-(np.abs(X-rv(Y))/an(Y))**6)+np.clip((Y-16)/18,0,1)*2.0; grid(-60,60,-9,90,620,640,f,earth('#8f7a4a','#b8a468','#5f8034',.75,.8)); z=seat(f); grid(-60,60,-9,60,300,400,lambda X,Y:-.32+.012*np.sin(X*3+Y*2)+np.clip((Y-16)/18,0,1)*2.0,water('#3f8890' if not night else '#1f3f62',.04,2.4,.4,.05,(1,1.6,1))); montes(('#7f8a55','#a8a86c','#5f7a3a'),.6,44,y0=62,z0=-4)
    # el templo del que sale el río
    mb=ashlar('#e0d2b0',1.5,.7,.016,.5,var=.08); gd=ashlar('#c8963a',.9,.9,.03,.55,var=.06); X,Y=1.0,40; box((X,Y+4,5.6),(13,8,8),mb,.05); box((X,Y,4.4),(24,3,4.6),mb,.05); [box((X+s*4.6,Y-1.8,6.8),(2.6,1.4,9.6),mb,.05) for s in(-1,1)]; box((X,Y-1.9,5.2),(4.0,.5,6.6),simple('#ffe2a0',.4,.2,'#ffd27a',2.2 if night else 1.2),.02); box((X,Y+4,10.2),(9,6,2.4),gd,.04); mark('templo',(X,Y-2,6))
    # el varón del cordel y Ezequiel dentro del agua
    a=who('jreach',.65,1.15,-58,-.32-.32,0,1.08,**barba(tunic='#fbf4e2',aba='#f2e8cc',belt='#d2a138',haircol='#c9a45c',tone='#c08a62')); mark('varon',(.65,1.1,1.5)); q=mano(a,'R',(0,-.05,0)); ln=simple('#e8d8a8',.7); pegado(a,lambda:tubo3([(q.x,q.y,q.z-1.0),(q.x,q.y,q.z+1.1)],lambda t:.018,simple('#d8b45a',.4,.6),10)); e=who('jpray',-.65,.95,54,-.32-.40,1,1.02,**barba(tunic='#d8ccb0',aba='#4f5a78',haircol='#5a5048')); mark('ezequiel',(-.65,.9,1.2)); mark('agua',(0,.4,-.3)); light('AREA',(-1.6,-1.4,4.9),(0,1,1.0),150,(1,.93,.76),.9)
    r=np.random.RandomState(4)
    for i,(x,y,H) in enumerate(((-4.4,3.2,3.8),(4.6,3.0,4.0),(-6.8,6.5,4.8),(6.9,6.4,4.8),(-3.6,8.5,4.4),(4.6,9.5,4.6),(-5.6,14,5),(6.0,15,5),(-3.0,19,5),(4.4,21,5))):
        tree((x,y,z(x,y)-.1),H,H*.8,i+3,leaf='#4f7a30',leaf2='#8ab050',leaves=15000 if y<8 else 6000,ls=.09 if y<8 else .16,tw=.3); [boulder((x+r.normal(0,H*.22),y-H*.24+r.normal(0,H*.05),z(x,y)+H*.46+r.normal(0,H*.07)),(.075,.075,.075),simple(('#d8622a','#c8372e','#e0a03a')[i%3],.4),i%4,0,3,.1) for _ in range(26 if y<8 else 0)]
    flores(lambda X,Y:np.where(np.abs(X-rv(Y))<an(Y)+.1,-2,f(X,Y)),900); [juncos([(x,y,-.3,.3)],26,.9,int(x*3)%9,'#6f8a40') for x,y in ((-3.6,1.5),(3.3,1.6),(-3.4,.4))]
    gn((('womA',-4.2,1.4,56,1,{}),('womA',4.15,1.3,-56,2,{}),('childA',3.65,.75,-54,1,{})),z); [who('pull' if i else 'manB',-2.35 if i==0 else 2.6,4.6,40,-.75,i,lo=True) for i in (0,)]
    if night: light('AREA',(1,30,9),(0,10,0),900,(1,.82,.5),6)
    frente(night,270,190); cam((0,-7.7,1.7),(0,0,1.28),41,8.6,6.3)
def angular3(night=False):
    reset(); ciudad(night,seed=5.2,rot=-124,day='#d0c8b2'); fl=earth('#a88a60','#cfb488','#77783e',.03,.9); f=lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.08; grid(-20,20,-9,60,360,360,f,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); jeru(night,24,80,-50,50,-3,110,5,muro=False,templo=False); mb=ashlar('#dccca8',1.35,.62,.018,.5,var=.12); wp=plaster('#f0e4c4'); ro=simple('#b8a070',.8); rs=rock('#6a4a2e','#9a7248',5,.2)
    # dos muros que se encuentran en la esquina
    for i in range(2): box((3.4,3.5,.31+.62*i),(5.6-.5*i,.9,.62),mb,.03); box((-3.6,3.9,.31+.62*i),(4.4-.6*i,.9,.62),mb,.03)
    [box((x,5.8+.9*j,.31),(1.3,.86,.62),mb,.03) for x in (-1.2,) for j in range(4)]; box((-.10,1.75,.10),(1.9,1.3,.2),mb,.02); box((3.9,3.5,1.55),(3.4,.9,.62),mb,.03)
    s=box((-.10,1.72,.66),(1.5,1.0,.86),wp,.035); mark('piedra',(-.1,1.3,.8)); [box((-.10,1.215,.30+.16*0+.86*0+.72*k),(1.3,.012,.02),simple('#c9962e',.35,.8),0) for k in (0,1)]; light('AREA',(-1.4,-1.5,5),(-.1,1.5,.9),190,(1,.93,.74),.8)
    t=Vector((-.1,2.2,5.2)); [tubo3([(a,b,0),tuple(t)],lambda q:.07,rs,10) for a,b in ((-2.2,2.6),(2.0,2.6),(-.1,4.6))]; tubo3([tuple(t),(-.1,1.8,1.75)],lambda q:.018,ro,8); [tubo3([(-.1,1.8,1.75),(-.1+a,1.72,1.12)],lambda q:.014,ro,6) for a in(-.55,.55)]
    m=who('jbless',-1.45,1.15,58,0,0,1.04,**barba(tunic='#efe6d0',aba='#5a4a6a',haircol='#8a8278')); mark('maestro',(-1.45,1.1,1.8)); 
    a=who('pull',1.25,1.3,-66,0,3,tunic='#a89470',belt='#3a2e24'); b=who('bowup',.75,.75,-30,0,5,tunic='#9a8a68'); c=who('kneelpray',-.75,.55,20,0,6,tunic='#b8a27c'); mark('obrero',(1.25,1.2,1.6))
    gn((('manC',-2.25,.75,48,4,{}),('womA',-2.95,1.1,52,1,{}),('manB',-3.65,.55,56,7,{}),('womA',-4.35,1.0,58,2,{}),('manC',2.05,.75,-48,8,{}),('publican',2.75,1.1,-50,9,{}),('womA',3.45,.6,-54,3,{}),('manB',4.2,1.05,-56,5,{}),('childA',1.65,.1,-42,1,{}),('sitblind',-1.75,-.05,44,7,{}),('womkneel',2.55,.0,-48,4,{})))
    r=np.random.RandomState(3); bloques([(r.uniform(-5,5),r.uniform(2.2,3.0),.1,*(r.uniform(.12,.3,3))) for _ in range(26)],mb,4)
    if night: torchpole(-2.4,2.2,0,2.1,140); torchpole(2.6,2.1,0,2.1,140)
    cierre(night,280,190,0,1.40)
