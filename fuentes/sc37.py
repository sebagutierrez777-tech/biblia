from sc36 import *
def roboam3(night=False):
    reset(); mb,ce,gd,fl=salon(night,-64,5.0,'#7a2f3a','#dccba6','#a88c68'); 
    [box((0,3.1+.0*i,.14+.28*i),(3.6-.8*i,2.2-.5*i,.28),mb,.02) for i in range(2)]; Y=3.2; box((0,Y,1.0),(1.2,.9,.16),gd,.03); box((0,Y+.42,1.75),(1.25,.12,1.7),gd,.04); [box((s*.58,Y,1.25),(.12,.8,.10),gd,.02) for s in(-1,1)]; box((0,Y,1.11),(1.0,.76,.08),fabric('#5c2a62'),.03)
    e=who('sitspeak',0,Y-.12,4,.64,0,1.04,**barba(tunic='#f0e6cf',aba='#5c2a62',belt='#d2a138',haircol='#1f130c')); crown(e); mark('roboam',(0,3,2.2)); lz((-1.0,-.4,4.6),(0,2.9,1.7),150)
    # ancianos a la izquierda, jóvenes a la derecha
    a=who('jreach',-1.45,1.55,38,0,0,1.03,**barba(tunic='#e6dcc4',aba='#4f5a4a',haircol='#e0dacf')); mark('ancianos',(-1.45,1.5,1.8)); j=who('jspeak',1.45,1.55,-34,0,2,1.03,**barba(tunic='#e6d8b4',aba='#a83a2a',belt='#d2a138',haircol='#1f130c')); collar(j); mark('jovenes',(1.45,1.5,1.8))
    gn((('manC',-2.25,1.15,42,4,dict(haircol='#d8d2c6')),('jpray',-3.0,1.5,46,5,dict(haircol='#cfc8bc')),('publican',-3.75,1.0,50,9,dict(haircol='#d8d2c6')),('sitblind',-2.35,.25,44,6,dict(haircol='#cfc8bc')),('manC',2.25,1.1,-42,8,dict(tunic='#e6d8b4',aba='#2f5a7a',haircol='#1f130c')),('jopen',3.05,1.45,-46,3,dict(tunic='#e6d8b4',aba='#8a5a1a',haircol='#2a1a10')),('manA',3.8,.95,-50,7,dict(tunic='#d8c49a',haircol='#1f130c')),('sitblind',2.6,.2,-44,2,dict(haircol='#1f130c')),('womA',-4.5,1.3,54,3,{}),('womA',4.5,1.3,-54,1,{})))
    h=who('kneelpray',.1,.75,172,0,5,1.0,**barba(tunic='#d8c49a',aba='#6a4a2a',haircol='#4a3a2c')); mark('pueblo',(.1,.7,1.0)); [guerrero(s*1.9,3.2,0,-s*8,1,i,'#a8803a',tun='#6d2a30',lanza=True,escudo=False,grebas=False) for i,s in enumerate((-1,1))]
    luces_salon(night,300); cam((0,-7.5,1.85),(0,0,1.62),41,8.8,6.3)
def idolo_(x,y,z,rz,s=1.2,n='sitking',c='#a8702e',cu=True):
    e=who(n,x,y,rz,z,0,s,tunic=c,aba=c,veil=c,belt=c,haircol=c,tone=c,hd=.05); bpy.context.view_layer.update(); bz=simple(c,.34,.92)
    for o in list(bpy.data.collections[e['c']].objects)+[q for q in bpy.context.scene.objects if q.parent==e or q==e]:
        if o.type=='MESH':
            for i in range(len(o.material_slots)): o.material_slots[i].material=bz
    if cu:
        h=Vector(bpy.data.collections[e['c']]['head']); M=e.matrix_world.copy()
        for a in (-1,1): o=tubo3([(h.x+a*(.06+.16*math.sin(t*1.9)),h.y,h.z+.07+.30*t) for t in np.linspace(0,1,12)],lambda t:.032*(1-t)+.004,bz,10); o.data.transform(M)
    return e
def salomoncae3(night=False):
    reset(); w,h,z=rural(night,7.7,16,-126,.7,'#d6c2a0',.3,44,hier=1600,suelo=('#8a7048','#b89c68','#6d7a3a',.35,.8)); st=ashlar('#a08a68',.85,.42,.03,.5,var=.25); mb=ashlar('#d8c8a4',1.3,.62,.018,.5,var=.1); [box((1.1,4.3+.35*i,z(1,4.3)+.12+.24*i),(5.4-.5*i,2.2-.4*i,.26),st,.04) for i in range(3)]
    gd=simple('#c8963a',.3,.95); br=simple('#8a5a30',.35,.9); Z=z(1,4.3)+.78; box((1.1,5.0,Z+.25),(1.0,.8,.5),mb,.03); idolo_(1.1,4.95,Z+.5,-6,1.25); mark('idolo',(1.1,4.9,Z+1.9)); [lathe([(.12,0),(.10,.2),(.12,1.7),(.16,1.8),(.001,1.9)],(x,5.1,Z-.02),br,24) for x in (-.5,2.7)]; [brazier(x,3.75,z(x,3.7)+.12,1.1,150 if night else 60,1.1) for x in (-.9,3.1)]; mark('humo',(-.9,3.7,2.0)); mark('humo',(3.1,3.7,2.0)); tree((5.4,5.0,z(5.4,5)-.1),4.4,3.8,4,leaf='#4f6a34',leaf2='#7a9a4a',leaves=26000,ls=.08); tree((-3.6,6.4,z(-3.6,6.4)-.1),4.2,3.6,7,leaf='#4f6a34',leaf2='#7a9a4a',leaves=20000,ls=.08); jeru(night,42,100,-60,-4,-6,60,5)
    e=who('jbless' if False else 'manC',-.85,1.15,34,z(-.8,1.1),0,1.04,**barba(tunic='#f0e6cf',aba='#5c2a62',belt='#d2a138',haircol='#d8d2c6')); crown(e); mark('salomon',(-.85,1.1,1.8)); lz((-2.0,-1.4,4.8),(-.6,1,1.3),150)
    for n,x,y,rz,k,t,v in (('womA',.10,1.15,-42,1,'#8a2f5a','#d8a03a'),('jreach',.95,1.25,-70,2,'#2f6a7a','#efe2c4'),('raise',1.8,1.6,160,4,'#a8482a','#d8c8a4'),('womkneelb' if False else 'womkneel',2.45,.85,-150,3,'#6a3a7a','#efe6d0'),('womkneel',1.45,.45,-160,1,'#b8623c','#c8b48c'),('womA',3.25,1.15,-56,5,'#4f7a4a','#efe2c4')):
        if n in('jreach','raise'): n='womA'
        u=who(n,x,y,rz,z(x,y),k,tunic=t,veil=v,belt='#d2a138',haircol='#1a0f08'); collar(u) if n=='womA' and abs(rz)<90 else None
    mark('mujeres',(.95,1.2,1.6)); p=who('jopen',-1.95,.75,52,z(-1.9,.7),3,1.03,**barba(tunic='#a89878',aba='#5a4a48',haircol='#8f887c')); mark('profeta',(-1.95,.7,1.8))
    gn((('manC',-2.75,1.05,54,4,{}),('womA',-3.5,.6,56,2,{}),('publican',-4.2,1.0,58,9,{}),('jpray',4.05,.8,-58,6,{}),('sitblind',-2.75,-.05,52,7,{})),z)
    cierre(night,230,180,0,1.45)
def asa3(night=False):
    reset(); ciudad(night,seed=8.4,rot=-126,day='#d0c8b0'); fl=earth('#a88a60','#cfb488','#77783e',.04,.9); f=lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.08; grid(-20,20,-9,60,360,360,f,fl); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); jeru(night,18,70,-50,50,-2,110,5,muro=False,templo=False); wd=rock('#5a3d26','#8a6440',6,.2); st=ashlar('#a8906c',.8,.4,.03,.5,var=.25)
    # altar pagano roto y la imagen de Asera cayendo a la hoguera
    r=np.random.RandomState(4); bloques([(2.4+r.normal(0,.9),3.1+r.normal(0,.5),r.uniform(.05,.5),*(r.uniform(.2,.6,3))) for _ in range(46)],st,4); box((3.0,3.6,.35),(1.6,1.2,.7),st,.05); fogata(.95,1.55,0,1.7,240); mark('fuego',(.95,1.5,.6)); humos([(.95,1.6,1.2)])
    H0=set(bpy.context.scene.objects); idolo_(0,0,0,0,1.25,'sitking','#7a5230'); lathe([(.30,-.5),(.30,0),(.22,.02),(.001,.02)],(0,0,0),wd,20); bpy.context.view_layer.update(); M=Matrix.Translation((1.45,1.75,.45))@Matrix.Rotation(-.82,4,'Y')
    for o in set(bpy.context.scene.objects)-H0:
        if o.parent is None: o.matrix_world=M@o.matrix_world
    mark('imagen',(.5,1.7,1.7)); ro=simple('#b8a070',.8); e1=who('pull',-1.45,1.45,66,0,3,1.03,tunic='#a89470',belt='#3a2e24'); q=mano(e1,'L',(0,-.05,.02)); tubo3([tuple(q),(.15,1.7,1.75)],lambda t:.018,ro,8); e2=who('pull',-2.35,1.75,66,0,5,1.0,tunic='#94805e',belt='#3a2e24')
    a=who('jreach',-.55,.85,60,0,0,1.05,**barba(tunic='#f0e6cf',aba='#28508a',belt='#d2a138',haircol='#2a1a10')); crown(a); mark('asa',(-.55,.8,1.8)); lz((-2.0,-1.4,4.9),(-.4,.9,1.2),150); z_=who('jopen',2.35,.95,-56,0,1,1.03,**barba(tunic='#cdbf9f',aba='#6a4a3a',haircol='#c8c0b4')); mark('azarias',(2.35,.9,1.8))
    gn((('manC',-1.45,.55,50,4,dict(tunic='#f2ead6',aba='#efe6d0')),('womA',-2.2,.85,54,2,{}),('raise',-2.95,.55,56,6,{}),('womA',-3.65,.95,58,3,{}),('manB',-4.35,.6,60,7,{}),('raise',3.15,.7,-56,8,{}),('womA',3.8,1.05,-58,1,{}),('manC',4.5,.65,-60,5,{}),('childA',1.7,.05,-44,1,{}),('sitblind',-2.7,-.1,50,8,{})))
    [guerrero(x,3.0,0,rz,1,i,'#a8803a',tun='#6d2a30',escudo=i==1,grebas=False) for i,(x,rz) in enumerate(((-3.6,20),(4.6,-24)))]; w_=who('siembra',2.9,2.2,-120,0,6,tunic='#9a8a68'); q=mano(w_,'R',(0,-.05,.02)); pegado(w_,lambda:tubo3([q-Vector((0,0,.2)),q+Vector((0,0,.35))],lambda t:.018 if t<.75 else .06,wd,10))
    if night: torchpole(-1.9,2.7,0,2.1,140); torchpole(3.6,2.3,0,2.1,130)
    cierre(night,270,180,0,1.42)
def josafat3(night=False):
    reset(); w,h,z=rural(night,2.9,20,-128,.55,'#d8c8a4',.25,48,hier=1700,suelo=('#94784e','#c2a470','#7a7a40',.3,.8)); hn=simple('#d8b04a',.25,.97); L=dict(tunic='#f4ecd8',aba='#efe6d0',belt='#3f6a9a')
    # delante los cantores, detrás el ejército
    a=who('raise',-.35,.85,34,z(-.3,.8),0,1.05,**barba(haircol='#8a8278',**L)); turbante(a); mark('cantor',(-.35,.8,1.9)); lz((-1.8,-1.4,5),(0,.9,1.3),160)
    def tro(x,y,rz,k,hc):
        t=who('trompa',x,y,rz,z(x,y),k,1.02,haircol=hc,hd=.95,**L); turbante(t); bpy.context.view_layer.update(); c=bpy.data.collections[t['c']]; hp=t.matrix_world@(Vector(c['head'])+Vector((0,-.105,-.035))); an=math.radians(rz); d=Vector((math.sin(an)*.92,-math.cos(an)*.92,.30)).normalized(); pegado(t,lambda:tubo3([hp+d*(.04+.72*q) for q in np.linspace(0,1,20)],lambda q:.010+(.05*max(0,q-.8)/.2 if q>.8 else .004*q),hn,14,'trompeta'))
    tro(.65,.95,30,1,'#2a1a10'); tro(-1.35,1.15,34,2,'#5a5048')
    for x,y,k in ((1.45,.65,3),(-2.25,.8,5)): u=who('jharp' if False else 'jbless',x,y,34,z(x,y),k,haircol=('#2a1a10','#a39c90')[k%2],hd=.95,**L); turbante(u)
    for x,y,k in ((2.35,1.0,4),(-3.15,1.15,6),(3.25,.7,7),(-3.95,.75,8),(4.1,1.05,1)): u=who(('raise','manC')[k%2],x,y,32,z(x,y),k,haircol=('#2a1a10','#5a5048','#a39c90')[k%3],**L); turbante(u) if k%2 else None
    k=who('jreach',.55,2.35,20,z(.5,2.3),0,1.06,**barba(tunic='#f0e6cf',aba='#28508a',belt='#d2a138',haircol='#5a5048')); crown(k); mark('josafat',(.55,2.3,1.9))
    for i in range(22): x,y=-6.6+.62*i,3.5+.75*(i%4); (guerrero(x,y,z(x,y),26,1,i%5,'#a8803a',tun='#6d2a30',lanza=True,escudo=i%3==0,grebas=False,**({})) if i%2==0 else who('manC',x,y,26,z(x,y),i,lo=True))
    hx=simple('#d8b060',.6,.2); [ (lathe([(.025,0),(.022,3.4)],(x,3.2,z(x,3.2)),rock('#5a3d26','#8a6440',6,.2),8),grid(-.55,.55,-.35,.35,24,16,lambda X,Y:.05*np.sin(X*7),fabric(c),'tent').data.transform(Matrix.Translation((x+.56,3.2,z(x,3.2)+3.0))@Matrix.Rotation(1.5708,4,'X'))) for x,c in ((-2.4,'#28508a'),(2.9,'#7a2f3a'))]
    gn((('childA',-.95,.05,30,1,{}),('womkneel',2.0,-.1,20,3,{}),('kneelpray',-2.6,.0,36,6,{})),z)
    if night: torchpole(-1.9,2.3,z(-1.9,2.3),2.1,140); torchpole(1.75,2.2,z(1.7,2.2),2.1,140)
    cierre(night,290,195,0,1.48)
def amosleon3(night=False):
    reset(); w=cielo(night,18,-128,.7,6.3,'#d8bf98',a=230,scol=(1,.84,.62)); rx=lambda X,Y:.85*np.exp(-(((X-3.5)/1.9)**4+((Y-3.6)/1.6)**4)); f=lambda X,Y:(fbm(X*.3+3,Y*.3,3,6)-.5)*.4+rx(X,Y); grid(-60,60,-9,100,620,560,f,earth('#8a6c46','#bb9a66','#7a7a40',.25,.9)); z=seat(f); montes(('#8a6a4a','#b8956c','#7a6a4a'),.12,46,y0=48,z0=-5); rk=rock('#7a6048','#b0906a',1.6,.6)
    [boulder((x,y,z(x,y)+dz),s_,rk,i,.3*i,5,.35) for i,(x,y,dz,s_) in enumerate(((3.1,3.3,-.30,(1.7,1.2,.62)),(4.7,3.0,-.3,(1.2,1.0,.7)),(1.7,3.0,-.1,(.7,.6,.40)),(5.4,2.0,.0,(.8,.7,.6)),(-5.8,3.2,.1,(1.1,.8,.8))))]
    fiera('leon',3.0,3.0,1.10,-52,1.12); mark('leon',(2.2,2.4,2.35)); light('AREA',(.6,-.8,5.4),(2.9,2.8,1.8),190,(1,.92,.74),1.2)
    a=who('jreach',-.55,.95,52,z(-.5,.9),0,1.06,**barba(tunic='#a8906c',aba='#6a5238',belt='#4a2f1c',haircol='#5a4a3c')); staff(a,'L',1.75); mark('amos',(-.55,.9,1.8)); lz((-2.0,-1.4,4.9),(-.4,.9,1.2),150)
    rebano([(-1.55,.75,70,1,0),(-2.15,1.35,60,1,0),(-2.75,.7,80,1,0),(-3.35,1.55,64,1,1),(-1.15,1.75,74,1,0),(-3.85,.75,70,1,0),(-2.6,2.2,58,1,0),(-4.4,1.7,66,1,0),(-.95,.15,62,.8,1)],f)
    gn((('manC',.65,.65,-52,3,dict(tunic='#e6d8b4',aba='#6a2450')),('womA',1.4,.95,-54,1,dict(tunic='#8a3f5a',veil='#efe6d0')),('publican',2.15,.45,-56,9,{}),('manB',4.05,.75,-60,5,{}),('womA',3.05,.65,-58,3,{}),('sitblind',1.35,.0,-48,7,{}),('childB',-3.25,.05,60,2,{})),z); tree((-5.2,4.6,z(-5.2,4.6)-.1),4.0,4.0,12,leaf='#5f7a34',leaf2='#94a85a',leaves=26000,ls=.09,gnarl=.5)
    if night: fogata(-.2,2.4,z(-.2,2.4),1.0,110)
    cierre(night,250,185,.1,1.55)
def jereminino3(night=False):
    reset(); w,h,z=rural(night,4.9,26,-126,.5,'#d2ccb2',.45,44,hier=2200,suelo=('#94784e','#c2a470','#74803a',.45,.8)); st=ashlar('#b89a6c',.85,.42,.02,.5,var=.18); C1=plaster('#dcc8a4'); house(-6.0,5.0,5.2,4.4,3.2,C1,1.3,6,[(-.9,2.2,.6,.7)]); [box((x,6.4,z(x,6.4)+.45),(1.9,.4,1.0),st,.05) for x in np.arange(-2.2,9,1.95)]
    # el joven y la mano que toca su boca
    j=who('jose',.05,.85,24,z(0,.8),1,.98,tunic='#efe6d0',aba='#4f6a7a',belt='#4a2f1c',haircol='#2a1810',tone='#b07c52',hd=.02); mark('jeremias',(.05,.8,1.65)); light('AREA',(-1.0,1.0,5.6),(0,.8,1.4),340 if night else 260,(1,.90,.66),.7); lz((1.6,-1.6,4.4),(.05,.8,1.2),90); mark('luz',(-.55,.7,2.5))
    # almendro en flor
    X,Y=2.35,2.7; tree((X,Y,z(X,Y)-.1),4.6,3.4,9,leaf='#f3d3da',leaf2='#ffffff',bark='#5a4838',leaves=34000,ls=.030,tw=.30,gnarl=.5); mark('almendro',(X-.4,Y-.4,2.4)); r=np.random.RandomState(3); pt_=simple('#fbe8ec',.6); [boulder((X+r.normal(0,1.1),Y+r.normal(0,.7),z(X,Y)+.02),(.022,.022,.006),pt_,i%4,0,2,.1) for i in range(150)]
    # la olla que hierve, vuelta desde el norte
    fogata(-1.95,1.45,z(-1.9,1.4),1.05,130); br=simple('#5a4030',.45,.85); lathe([(.001,.0),(.20,.02),(.34,.16),(.36,.34),(.29,.50),(.32,.55),(.29,.55),(.25,.48),(.001,.42)],(0,0,0),br,40).data.transform(Matrix.Translation((-1.95,1.45,z(-1.9,1.4)+.36))@Matrix.Rotation(.16,4,'X')); [lathe([(.022,0),(.022,.42)],(-1.95+.30*math.cos(a),1.45+.30*math.sin(a),z(-1.9,1.4)),br,8) for a in (0.5,2.6,4.7)]; mark('humo',(-1.95,1.4,1.05)); mark('olla',(-1.95,1.4,.9))
    gn((('manC',-3.1,.9,54,3,dict(tunic='#f2ead6',aba='#e6dcc4',haircol='#a39c90')),('womA',-3.85,.55,58,2,{}),('sitblind',3.55,.55,-54,7,{}),('womA',4.25,.95,-58,1,{}),('childA',3.0,.35,-52,1,{})),z); rebano([(5.0,3.0,-60,1,0),(4.0,3.8,-50,1,0),(-3.4,3.4,60,1,0),(-2.4,3.9,50,.7,1)],h)
    cierre(night,230,170,.1,1.45)
def miqueas3(night=False):
    reset(); ciudad(night,seed=9.6,rot=-126,day='#cfc8b0'); fl=ashlar('#b89c70',.9,.75,.016,.5,axis='xy',var=.15); grid(-20,20,-9,60,2,2,lambda X,Y:X*0,fl); mb=ashlar('#d8c8a0',1.35,.62,.018,.5,var=.12); [box((0,8+.4*i,.1+.2*i),(9-.3*i,1.6,.2),mb,.02) for i in range(4)]; box((0,13,5.4),(8.4,5,8.6),mb,.05); [box((s*3.5,10.6,4.8),(1.7,.6,7.6),mb,.04) for s in(-1,1)]; box((0,10.4,5.0),(3.4,.7,7.2),ashlar('#c8963a',.9,.9,.03,.55,var=.06),.02); montes(('#8a7a50','#b0a068','#6f7f44'),.4,34,y0=60,z0=-5); [box((s*13,12,2.4),(14,.8,4.8),mb,.04) for s in(-1,1)]
    altar(1.35,4.0,0,1.15,True,150); mark('altar',(1.35,4,1.7))
    m=who('jbless',-.15,1.15,8,0,0,1.06,**barba(tunic='#b8a27c',aba='#5a5a44',belt='#4a2f1c',haircol='#8a8278')); mark('miqueas',(-.15,1.1,1.85)); lz((-1.8,-1.3,5),(-.1,1,1.3),150)
    # vienen con holocaustos, becerros y aceite
    r1=who('jopen',1.25,1.15,-50,0,3,1.02,**barba(tunic='#e6d8b4',aba='#6a2450',belt='#d2a138',haircol='#2a1a10')); collar(r1); mark('pueblo',(1.25,1.1,1.8)); carnero(1.95,.45,0,-70,s=1.05); carnero(2.85,.75,0,-64,s=1.0); animal('buey',3.9,1.6,0,-66,.86,'#7a4e30',.2); ps=who('manB',4.35,.7,-58,0,6); [jar(x,y,0,s) for x,y,s in ((1.55,-.05,.5),(1.9,-.15,.55),(.75,.25,.45))]; mark('ofrendas',(2.2,.5,1.0))
    # hacer justicia, amar misericordia, humillarse
    who('kneelpray',-.85,.35,28,0,4,1.0,**barba(tunic='#c9b48c',aba='#6a5a48',haircol='#5a5048')); mark('humilde',(-.85,.3,1.0)); a=who('jreach',-1.95,.85,60,0,1,1.0,**barba(tunic='#e0d2b0',aba='#3f6a7a',haircol='#5a3a24')); q=mano(a,'R',(0,-.07,.05)); br=plaster('#c89a58'); pegado(a,lambda:boulder(tuple(q),(.14,.10,.055),br,3,0,4,.35)); who('womkneel',-1.35,-.05,-60 if False else 40,0,2,tunic='#6a5a62',veil='#a89a84'); who('childA',-2.65,.35,54,0,2,tunic='#8a7a60')
    gn((('womA',-2.85,1.05,54,3,{}),('manC',-3.6,.65,56,7,{}),('womA',-4.35,1.0,60,1,{}),('jpray',.55,2.4,-14,8,dict(tunic='#f2ead6',aba='#efe6d0')),('womA',3.2,1.75,-54,4,{}),('manC',-1.1,2.5,20,5,{})))
    if night: torchpole(-1.75,2.4,0,2.1,140); torchpole(2.75,2.5,0,2.1,140)
    frente(night,280,190); cam((.1,-7.9,1.7),(.1,0,1.46),41,8.6,6.3)
def desiertoflor3(night=False):
    reset(); w=cielo(night,30,-126,.45,5.5,'#d8ceb0',a=260); sr=lambda Y:1.9+.9*np.sin(Y*.45); f=lambda X,Y:(fbm(X*.16+5,Y*.16,3,6)-.5)*1.1+.5*np.exp(-(((X+5)/3)**2))-.62*np.exp(-(((X-sr(Y))/.62)**2))-.12; grid(-60,60,-9,110,640,600,f,earth('#a88256','#d8b880','#8a9a4a',.35,.8)); z=seat(f); wt=water('#3f8e98' if not night else '#1f3f62',.03,3,.3,.04,(1,1.6,1)); V=[];F=[]; ys=np.linspace(-7,26,150)
    for i,y in enumerate(ys): c_=sr(y); g_=float(f(np.array(c_),np.array(y)))+.24; V+=[(c_-1.1,y,g_),(c_+1.1,y,g_)]
    mesh('arroyo',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(149)],wt); montes(('#a07a50','#c8a070','#8a7a4a'),.12,40,y0=60,z0=-5)
    r=np.random.RandomState(6); fl=[('#e8547a','#ffd0dc'),('#d83a4a','#f8a0a8'),('#f0c040','#fff0b0'),('#c050a0','#f0c0e8')]; [planta(x,y,z(x,y),q,i%7,900,'#5f8a3c',fl[i%4]) for i,(x,y,q) in enumerate([(r.uniform(-6.5,6.5),r.uniform(2.2,8.5),r.uniform(.35,.62)) for _ in range(34)])]; flores(f,2600,('#e8547a','#fff0f4','#f0c040','#d83a4a')); [planta(x,y,z(x,y),.34,i,900,'#5f8a3c',fl[i%4]) for i,(x,y) in enumerate(((-4.4,.2),(-1.6,-.1),(3.3,.1),(4.6,.6),(-3.0,1.9),(.6,1.9)))]; palm3(5.6,5.2,5.2,z(5.6,5.2)); palm3(-6.0,6.4,5.0,z(-6,6.4)); palm3(3.8,8.8,5.0,z(3.8,8.8)); mark('agua',(1.9,1.0,z(1.9,1)+.3)); mark('agua2',(2.6,4.0,z(2.6,4)+.3))
    # el cojo salta, los ciegos ven
    c=who('run',-.35,.95,40,z(-.3,.9)+.20,3,1.04,tunic='#e6d8b4',belt='#a83a2a',haircol='#2a1a10',tone='#a8744c'); mark('cojo',(-.35,.9,1.8)); wk=rock('#5a3d26','#8a6440',6,.2); [lathe([(.022,-.55),(.026,.5),(.05,.56)],(0,0,0),wk,10).data.transform(Matrix.Translation((.45+.16*k,.25+.1*k,z(.5,.3)+.04))@Matrix.Rotation(.5+.4*k,4,'Z')@Matrix.Rotation(1.5708,4,'Y')) for k in range(2)]; lz((-1.8,-1.4,5),(-.2,.9,1.2),150)
    g=who('raise',-1.35,.75,36,z(-1.3,.7),0,1.03,**barba(tunic='#d8c49a',aba='#3f6a7a',haircol='#a39c90')); mark('ciego',(-1.35,.7,1.9)); p=who('jbless',-2.35,1.05,46,z(-2.3,1),1,1.03,**barba(tunic='#efe6d0',aba='#6a3a5a',haircol='#8a8278')); mark('isaias',(-2.35,1,1.8))
    gn((('womA',.65,1.05,-30,1,dict(tunic='#b8523a',veil='#efe2c4')),('childA',.45,.55,-24,1,{}),('womkneel',1.05,.15,-60,2,{}),('womA',3.1,.95,-50,3,{}),('raise',3.85,.6,-54,6,{}),('manC',4.5,1.0,-58,5,{}),('childB',-1.95,.1,42,2,{}),('womA',-3.15,.6,50,4,{}),('manB',-3.95,.9,56,7,{})),z); fiera('ciervo',4.6,3.4,z(4.6,3.4),-60,.95)
    if night: fogata(-.7,2.6,z(-.7,2.6),1.0,120)
    cierre(night,290,190,.1,1.38)
