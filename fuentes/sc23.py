from sc22 import *
def pectoral(e,col='#2b4a8a'):
    """efod, pectoral con doce piedras y lámina de oro del sumo sacerdote"""
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); gd=simple('#d2a138',.28,.95); ATT[0]=e['ii']; M=e.matrix_world; x,y,z=hp.x,hp.y-.155,hp.z-.40
    def b(p,q,m,bv=.006): o=box(p,q,m,bv); o.data.transform(M); return o
    b((x,y,z),(.25,.03,.27),fabric('#6a2a5a')); b((x,y-.012,z),(.27,.02,.015),gd); [b((x+s*.13,y-.012,z),(.014,.02,.28),gd) for s in(-1,1)]; [b((x,y-.012,z+s*.135),(.27,.02,.014),gd) for s in(-1,1)]
    cs=('#b81c28','#d8a038','#1f8a4a','#2a7a9a','#1f3f9a','#e6e8ee','#c8602a','#6a4a9a','#8a2a6a','#3fae9a','#3a2a2a','#7ab03a')
    for i in range(12): o=boulder((0,0,0),(.026,.012,.021),simple(cs[i],.12,.1,cs[i],.25),1,0,3,.02); o.data.transform(M@Matrix.Translation((x-.078+.052*(i%3)*1.5,y-.022,z+.092-.061*(i//3))))
    [o.data.transform(M) for o in [tubo3([(x+s*.12,y-.005,z+.13),(x+s*.13,hp.y-.05,z+.24),(x+s*.12,hp.y+.05,z+.27)],lambda t:.008,gd,6) for s in(-1,1)]]; ATT[0]=None
    turbante(e,'#f2ece0','#f2ece0'); pegado(e,lambda:[o.data.transform(M) for o in [tubo3([(hp.x+.108*math.cos(a),hp.y+.02+.118*math.sin(a),hp.z+.085) for a in np.linspace(math.pi*1.1,math.pi*1.9,14)],lambda t:.016,gd,6)]])
def sumosac3(night=False):
    reset(); HAZE[0]=None; skynight(mst=.05,low='#1a2038',high='#05070e')
    gd=ashlar('#c8963a',.72,9,.014,.5,var=.05); P(gd.node_tree.nodes).inputs['Metallic'].default_value=.88; P(gd.node_tree.nodes).inputs['Roughness'].default_value=.30; g2=simple('#d8a83a',.22,.97); H=4.4; fl=earth('#8a6e4c','#a88a62','#7a6240',0,1.4); grid(-8,8,-9,9,120,120,lambda X,Y:(fbm(X*1.4,Y*1.4,5,4)-.5)*.03,fl); [box((s*4.6,1,H/2),(.2,16,H),gd,.01) for s in (-1,1)]; box((0,7.2,H/2),(9.4,.2,H),gd,.01); [box((s*4.45,1,q),(.12,15,.12),g2,.02) for s in(-1,1) for q in(.9,2.4)]
    vm,t_,n_,l_=nt('velo'); p=P(n_); tc=n_.new('ShaderNodeTexCoord').outputs['Object']; sx=n_.new('ShaderNodeSeparateXYZ'); l_.new(tc,sx.inputs[0]); mu=n_.new('ShaderNodeMath'); mu.operation='FRACT'; md=n_.new('ShaderNodeMath'); md.operation='MULTIPLY'; md.inputs[1].default_value=1.5; l_.new(sx.outputs[0],md.inputs[0]); l_.new(md.outputs[0],mu.inputs[0]); r=ramp(n_,l_,mu.outputs[0],[(0,'#24407e'),(.32,'#5c2462'),(.64,'#96242e'),(.93,'#d9b04a')]); r.color_ramp.interpolation='CONSTANT'; l_.new(r.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.8
    linen(-4.5,4.2,-1.05,4.2,H,vm); linen(1.05,4.2,4.5,4.2,H,vm); [lathe([(.17,0),(.17,.2),(.10,.22),(.095,H-.2),(.16,H-.1),(.16,H)],(x,4.0,0),g2,22) for x in (-3.2,-1.1,1.1,3.2)]
    arkmodel((0,5.6,.02),0,1.35); mark('arca',(0,5.5,1.5)); light('POINT',(0,5.0,3.0),e=420,col=(1,.86,.55),size=.6); light('POINT',(0,6.7,2.2),e=260,col=(1,.86,.55),size=.5)
    # altar del incienso, candelabro y mesa de los panes
    box((.55,1.55,.55),(.62,.62,1.1),g2,.03); [boulder((.55+a*.27,1.55+b*.27,1.16),(.05,.05,.10),g2,2,0,3,.05) for a in(-1,1) for b in(-1,1)]; [boulder((.42+.08*i,1.5+.05*(i%2),1.13),(.05,.045,.03),simple('#7a1a08',.8,0,'#ff5a14',2.6),i,0,3,.4) for i in range(4)]; mark('humo',(.55,1.5,1.25)); light('POINT',(.55,1.2,1.7),e=16,col=(1,.6,.28),size=.12)
    lx,ly=-3.05,1.9; lathe([(.26,0),(.20,.06),(.05,.14),(.036,1.7),(.06,1.76)],(lx,ly,0),g2,28); [tubo3([(lx+.21*k*math.cos(a),ly,1.72-.21*k*math.sin(a)*1.15) for a in np.linspace(0,3.1416,20)],lambda t:.022,g2,8) for k in(1,2,3)]; [(lathe([(.02,1.70),(.05,1.76),(.055,1.80),(.001,1.79)],(lx+.21*k,ly,0),g2,14),flame((lx+.21*k,ly-.02,1.81),.17,20 if k==0 else 0,light_=k==0)) for k in range(-3,4)]; light('POINT',(lx,ly-.7,2.1),e=90,col=(1,.72,.38),size=.4)
    box((3.05,1.95,.72),(1.5,.72,.08),g2,.02); [box((3.05+a*.66,1.95+b*.28,.35),(.08,.08,.7),g2,.01) for a in(-1,1) for b in(-1,1)]; [boulder((2.72+.62*(i//6),1.95,.80+.055*(i%6)),(.22,.19,.034),plaster('#c89a58'),i,0,4,.25) for i in range(12)]; light('POINT',(2.4,.5,2.4),e=60,col=(1,.76,.46),size=.4)
    e=who('raise',-.55,.35,16,0,0,tunic='#2b4a8a',belt='#d2a138',haircol='#c8c0b4',tone='#a8744c',hd=.95); pectoral(e); mark('sumo',(-.55,.35,1.7)); bpy.context.view_layer.update()
    [boulder((-.55+.40*math.cos(a),.35+.36*math.sin(a),.12),(.026,.026,.034),g2 if i%2 else simple(('#96242e','#5c2462')[i//2%2],.7),1,0,3,.05) for i,a in enumerate(np.linspace(math.pi*.95,math.pi*2.05,13))] if False else None
    L=dict(tunic='#f4efe4',belt='#96242e'); who('jpray',-1.75,.85,40,0,1,**{**L,'aba':'#efe8d8'}); f=who('jread',1.75,.55,-46,0,2,**{**L,'aba':'#efe8d8'},haircol='#8f887c'); scroll(f); k=who('kneelpray',2.75,.15,-58,0,3,**{**L,'aba':'#efe8d8'}); who('kneelpray',-2.45,-.05,58,0,5,**{**L,'aba':'#e8dfcc'}); [turbante(q,'#f2ece0','#e6dcc8') for q in (f,k)]
    light('AREA',(-.5,-6.5,3.6),(-.2,.4,1.1),300 if not night else 200,(1,.84,.60),3); light('AREA',(-2.2,-2.6,3.8),(-.5,.3,1.2),90,(1,.90,.70),1); cam((0,-7.4,1.65),(0,0,1.50),41,8.0,6.3)
def holocausto3(night=False):
    reset(); w=cielo(night,36,-124,.35,5.7,'#d2c4a8',a=320); e=earth('#a58258','#cfae7e','#8d7a50',.0,.7); h=lambda X,Y:(fbm(X*.25+2,Y*.25,3,6)-.5)*.16+(fbm(X*1.8,Y*1.8,7,4)-.5)*.05; grid(-60,60,-9,90,420,420,h,e); z=seat(h); montes(('#7a5642','#b08a68','#7a6a4a'),.02,70,z0=-4,s=9)
    li=fabric('#ece5d4',weave=.4); br=simple('#a8682a',.32,.92); sv=simple('#c9ccd2',.3,.95); gd=simple('#d2a138',.3,.9)
    for (a,b,c,d) in ((-9,3.4,-9,24),(9,3.4,9,24),(-9,24,9,24)):
        linen(a,b,c,d,2.3,li); L=math.hypot(c-a,d-b); n=int(L/2.2)+1
        for i in range(n+1): t=i/n; x,y=a+(c-a)*t,b+(d-b)*t; lathe([(.13,0),(.13,.12),(.055,.14),(.05,2.35),(.08,2.38),(.08,2.46),(.02,2.5)],(x,y,0),br,12)
    X,Y0,Y1,H=2.9,10.5,20,4.0
    def top(m,dx,dz): V=[(-X-dx-1.3,Y0,1.0),(-X-dx,Y0,H+dz),(X+dx,Y0,H+dz),(X+dx+1.3,Y0,1.0)]; V=V+[(a,Y1,c) for a,b,c in V]; o=mesh('tp',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6)],m,False); o.modifiers.new('s','SOLIDIFY').thickness=.06
    top(fabric('#5a4030'),.12,.12); top(fabric('#7d2f28'),0,0); [linen(-X+.1+i*1.14,Y0+.15,-X+.1+(i+1)*1.14+.03,Y0+.15,H-.1,fabric(c)) for i,c in enumerate(('#2b4a8a','#6a2a6e','#a02c34','#2b4a8a','#6a2a6e'))]; [lathe([(.16,0),(.16,.2),(.09,.22),(.085,H-.2),(.14,H-.1),(.14,H)],(x,Y0-.05,0),gd,18) for x in np.linspace(-X+.1,X-.1,5)]
    # altar de bronce con fuego
    ax,ay=.55,2.3; za=z(ax,ay); box((ax,ay,za+.72),(2.3,2.0,1.4),br,.04); [box((ax+a*1.06,ay+b*.92,za+1.55),(.2,.2,.34),br,.05) for a in(-1,1) for b in(-1,1)]; [box((ax,ay-1.02,za+q),(2.2,.04,.05),simple('#7a4418',.4,.9),.01) for q in (.35,.7,1.05)]; [box((ax-1.0+.25*i,ay-1.02,za+.7),(.04,.04,.75),simple('#7a4418',.4,.9),.01) for i in range(9)]
    [lathe([(.075,-.85),(.07,.85)],(0,0,0),rock('#4a3020','#6f5038',6,.2),10).data.transform(Matrix.Translation((ax-.7+.28*i,ay,za+1.50+.08*(i%2)))@Matrix.Rotation(1.5708 if i%2 else 1.45,4,'X')) for i in range(6)]; r=np.random.RandomState(3); [flame((ax+r.uniform(-.8,.8),ay-.55+.2*(i%3),za+1.48),r.uniform(.45,1.0),1,light_=False) for i in range(8)]; light('POINT',(ax,ay-1.0,za+2.5),e=420 if night else 200,col=(1,.54,.2),size=.5); light('POINT',(ax,ay+1.6,za+2.6),e=300 if night else 120,col=(1,.54,.2),size=.5); mark('humo',(ax,ay-.3,za+2.3))
    W=dict(tunic='#f4efe4',belt='#96242e'); s=who('raise',-1.25,1.0,40,z(-1.2,1),0,haircol='#a39c90',tone='#a8744c',hd=.95,**W); turbante(s,'#f2ece0','#e6dcc8'); mark('sacerdote',(-1.25,1,1.7)); s=who('jreach',2.45,1.45,-58,z(2.4,1.4),1,haircol='#2a1a10',**{**W,'aba':'#efe8d8'}); turbante(s,'#f2ece0','#e6dcc8')
    # familia que trae su cordero
    who('kneelpray',-.55,-.25,40,z(-.5,-.2),2,tunic='#c9b48c',aba='#5a4a3a',haircol='#2a1a10',hd=.95); mark('oferente',(-.55,-.25,1.1)); rebano([(.35,-.35,-62,.72,0)],h); mark('cordero',(.35,-.35,.6)); who('womkneel',-1.35,-.35,52,z(-1.3,-.3),3,tunic='#b8805a',veil='#d9cba8'); who('childA',-2.05,-.45,58,z(-2,-.4),2); s=who('manC',1.45,.15,-52,z(1.4,.1),4,**{**W,'aba':'#efe8d8'}); turbante(s,'#f2ece0','#e6dcc8')
    for n,x,y,rz,k in (('manC',-2.75,.55,50,5),('womA',-3.45,.1,56,1),('publican',-3.95,.9,52,9),('manB',3.25,.5,-54,3),('womA',3.95,.1,-60,4),('raise',4.45,1.0,-52,8),('childB',3.35,-.4,-60,1)): who(n,x,y,rz,z(x,y),k)
    rebano([(-4.6,-.35,60,.8,0),(-5.1,.7,48,.85,1),(2.55,-.55,-74,.75,1)],h); animal('buey',5.6,1.9,z(5.6,1.9),-66,.82,'#8a5a3a',.1); lathe([(.4,0),(.35,.1),(.14,.3),(.14,.75),(.62,1.05),(.70,1.12),(.55,1.05),(.001,1.0)],(4.6,3.6,z(4.6,3.6)),br,36); lathe([(.001,1.06),(.58,1.06)],(4.6,3.6,z(4.6,3.6)),water('#4a7a86',.05,6,.3,.02),30)
    if night: torchpole(-2.4,2.6,z(-2.4,2.6),2,120)
    frente(night,270,180,(1,.93,.80)); cam((.1,-8.2,1.7),(.1,0,1.58),41,8.9,6.3)
def templosal3(night=False):
    reset(); w=ciudad(night,seed=9.8,rot=-128,day='#d2cbb8'); glow(w,(0,1,.30),'#fff0c8',10,.7 if not night else .5); mb=ashlar('#e4d8bc',1.6,.7,.014,.5,var=.08); fl=ashlar('#cdb890',1.0,1.0,.010,.55,axis='xy',var=.14); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.28; grid(-26,26,-9,50,2,2,lambda X,Y:X*0,fl); gd=simple('#d2a138',.26,.96); bz=simple('#b8702a',.30,.93); Y=11.5
    n0=set(bpy.context.scene.objects)
    for i in range(7): box((0,Y-3.4+.42*i,.11+.2*i),(11-.3*i,1.6,.2),mb,.02)
    zt=1.5; box((0,Y+4.5,zt+5.0),(9.4,7,10),mb,.05); box((-3.6,Y+.6,zt+5.6),(2.2,1.6,11.2),mb,.05); box((3.6,Y+.6,zt+5.6),(2.2,1.6,11.2),mb,.05); box((0,Y+.6,zt+9.6),(5.2,1.6,3.2),mb,.05); [box((s*3.6,Y+.6,zt+11.35),(2.5,1.9,.35),gd,.03) for s in(-1,1)]; box((0,Y+.6,zt+8.1),(5.0,1.7,.25),gd,.03); [box((0,Y-.25,zt+q),(5.0,.1,.12),gd,.02) for q in (8.6,10.6)]
    dr=ashlar('#c8963a',.8,.8,.03,.55,var=.06); P(dr.node_tree.nodes).inputs['Metallic'].default_value=.9; P(dr.node_tree.nodes).inputs['Roughness'].default_value=.30; [box((s*2.05,Y+.3,zt+3.6),(.16,1.7,7.2),dr,.02) for s in(-1,1)]; box((0,Y+.93,zt+3.8),(4.6,.2,7.6),simple('#ffdf9a',.9,0,'#ffd27a',1.6 if not night else 2.6),0)
    for s in (-1,1): lathe([(.85,0),(.88,.2),(.66,.32),(.62,.5),(.58,6.6),(.66,6.7),(.62,6.85),(.95,7.3),(1.02,7.8),(.86,8.2),(.55,8.4),(.001,8.45)],(s*3.55,Y-1.5,zt-.35),bz,48); [boulder((s*3.55+.95*math.cos(a),Y-1.5+.95*math.sin(a),zt+6.7),(.10,.10,.12),bz,1,0,3,.05) for a in np.arange(0,6.2,.45)]
    SM=Matrix.Translation((0,20,0))@Matrix.Scale(.70,4)@Matrix.Translation((0,-Y,0))
    for o in bpy.context.scene.objects:
        if o not in n0 and o.type=='MESH': o.data.transform(SM@o.matrix_world); o.matrix_world=Matrix.Identity(4)
    mark('puerta',(0,20,3.9)); light('AREA',(0,18.6,5.2),(0,2,1),1800 if not night else 1300,(1,.86,.55),3)
    # nube de gloria sale de la casa
    mark('nube',(0,19.6,4.6)); mark('nube2',(0,20,7.4))
    # mar de bronce sobre bueyes
    mx,my=6.4,9.0; [animal('buey',mx+1.05*math.cos(a),my+1.0*math.sin(a),0,math.degrees(a)+90,.62,'#a8642a',0) for a in np.arange(math.pi*.75,math.pi*2.4,math.pi/4)] if False else None; lathe([(1.15,.0),(1.2,.15),(1.05,.3),(1.25,.9),(1.62,1.55),(1.78,1.75),(1.70,1.78),(1.5,1.55),(.001,1.3)],(mx,my,.0),bz,60); lathe([(.001,1.66),(1.58,1.66)],(mx,my,0),water('#3f7a8a',.05,4,.3,.03),40)
    montes(H=44,y0=80,z0=-3,g=.3); jeru(night,46,120,-110,110,-1,150,6,muro=False,templo=False)
    # estrado de Salomón
    box((-.05,1.75,.30),(1.9,1.5,.60),bz,.03); e=who('raise',-.05,1.60,4,.60,0,tunic='#efe2c4',belt='#d2a138',haircol='#2a1a10',tone='#a8744c',hd=.95); crown(e); mark('salomon',(-.05,1.6,2.4))
    W=dict(tunic='#f4efe4',belt='#2f4f86')
    for i,(x,y,rz) in enumerate(((-1.75,1.6,30),(-2.35,2.4,24),(1.75,1.6,-30),(2.35,2.4,-24))): t=who('trompa',x,y,rz,0,i,**W); cuerno(t,1.15,'#d2a138')
    for i,(n,x,y,rz,k) in enumerate((('kneelpray',-.95,.05,148,1),('womkneelb',-1.75,-.25,142,2),('raise',-2.65,.35,136,4),('kneelpray',.95,.0,-150,5),('womkneelb',1.75,-.3,-144,3),('raise',2.65,.35,-138,8),('bow',-3.4,-.35,120,6),('bow',3.4,-.35,-120,7),('raise',-3.75,.85,132,9),('womA',3.8,.9,-60,1),('kneelpray',-4.5,.25,128,3),('kneelpray',4.5,.2,-128,2))): who(n,x,y,rz,0,k)
    for i in range(16): x,y=(-1)**i*(1.6+.55*(i//2)),4.2+.6*(i%3); who(('raise','manC','womA')[i%3],x,y,(-1)**(i+1)*20,0,i,lo=True)
    [brazier(x,3.4,0,1.35,200 if night else 60,1.15) for x in (-3.4,3.5)]; frente(night,280,190); cam((0,-8.4,1.9),(0,0,2.42),37,10,6.3)
def subida3(night=False):
    reset(); w=cielo(night,22,-122,.5,8.4,'#dcc8a4',a=300,scol=(1,.82,.54)); glow(w,(.20,1,.14),'#ffdc9a',14,.8 if not night else .2); cx=.0
    h=lambda X,Y:np.clip((Y-3.0)/30,0,1)*4.2+np.clip((X+2)/16,-.6,1)*1.3+(fbm(X*.3+5,Y*.3,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-60,60,-9,64,480,440,h,earth('#94794e','#c4a872','#6f7c3a',.35,.8)); z=seat(h); rocks(170,(-10,10,-5,8),h,rock('#7c7468','#b5ab98',1.1,.25),(.04,.3),5); grass(1500,(-11,11,-5,10),h,'#74803a',.15,5)
    V=[];F=[]
    for i in range(130): t=i/129; y=-1.2+44*t**1.3; x=-9+17*t**.55+3.4*math.sin(t*6.0)*(1-t)*.8; w_=1.15-.35*t; V+=[(x,y-w_*.7,z(x,y-w_*.7)+.06),(x,y,z(x,y)+.08),(x,y+w_*.7,z(x,y+w_*.7)+.06)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(129) for a in (0,1)]; mesh('senda',V,F,earth('#cdb084','#e6d0a2','#8a7a4a',.0,1.4))
    # la ciudad en lo alto
    hc=lambda X,Y:2.5+np.clip(1.2-np.sqrt(((X-16)/52)**2+((Y-112)/40)**2),0,.75)/.75*8+(fbm(X*.04,Y*.04,3,7)-.5)*5; grid(-160,200,60,240,320,220,hc,earth('#a08a5c','#c8ae7a','#74803a',.35,.05)); wl=ashlar('#d8bc88',5,2,.03,.45,var=.15); r=np.random.RandomState(7); zc=lambda x,y:float(hc(np.array(x),np.array(y)))
    P0=[(-14,96),(-2,86),(12,82),(26,84),(40,92),(46,104)]
    for (a,b),(c,d) in zip(P0[:-1],P0[1:]):
        L=math.hypot(c-a,d-b); zm=min(zc(a,b),zc(c,d)); o=box((0,0,3),(L+.6,1.6,8),wl,.05); o.data.transform(Matrix.Translation(((a+c)/2,(b+d)/2,zm-1))@Matrix.Rotation(math.atan2(d-b,c-a),4,'Z')); box((a,b,zm+3.2),(3.4,3.4,9.6),wl,.05)
    cs=[plaster('#e6d3a8'),plaster('#d2b98a'),plaster('#c9ad7c')]
    for i in range(130): x,y=r.uniform(-12,46),r.uniform(94,134); s=r.uniform(3,5.4); q=zc(x,y); box((x,y,q+s*.5),(s,s,s*1.1),cs[i%3],0,r.uniform(-10,10))
    q=zc(20,120)-1; mb=plaster('#f2e6c8'); gd=simple('#e0ae42',.25,.95); box((20,118,q+2),(26,16,4),mb,.1); box((20,120,q+9),(10,9,14),mb,.1); box((20,115,q+8),(14,2.4,15),mb,.1); box((20,115,q+15.8),(14.6,3,.8),gd,.05); box((20,113.7,q+6.5),(4,.2,8),gd,.05); mark('templo',(20,113,q+9))
    for n,x,y,rz,k,kw in (('walk',.15,-.15,72,1,dict(tunic='#c9b48c',aba='#7a3a2a')),('womA',-.95,.15,66,2,{}),('childA',-.45,-.75,74,2,{}),('raise',1.35,.25,52,4,{}),('womA',2.25,.65,58,4,{}),('walk',3.15,.95,66,5,{}),('childB',2.75,-.05,66,1,{}),('jspeak',-2.05,-.15,60,7,dict(haircol='#c8c0b4')),('walk',-3.05,.25,72,3,{}),('womA',-3.75,-.25,68,5,{}),('raise',4.15,1.6,46,8,{}),('walk',-4.6,.2,74,6,{})):
        e=who(n,x,y,rz,z(x,y)+.04,k,**kw)
        if n=='walk' and k in(1,3): staff(e,'L',1.75)
    for x,y,r_,k,t,v in ((-1.75,1.05,40,1,'#c8553a','#e6d3a2'),(.75,1.15,34,3,'#3f7a78','#e0b45c')):
        e=who('dance',x,y,r_,z(x,y)+.04,k,tunic=t,veil=v); p=mano(e,'R',(0,-.06,.10)); pegado(e,lambda:lathe([(.001,-.01),(.15,-.01),(.16,.0),(.16,.03),(.15,.03),(.001,.02)],(0,0,0),fabric('#e0cfa8'),30).data.transform(Matrix.Translation(p)@Matrix.Rotation(1.2,4,'X')))
    animal('asno',-5.7,.8,z(-5.7,.8),76,.74,'#8d8478',.3,'#4a4038'); [who(('walk','womA','raise')[i%3],1.5+1.05*i*.8,5+2.1*i*.8,40,z(1.5+.84*i,5+1.7*i)+.05,i,lo=True) for i in range(12)]; olivo(-7.6,4.6,z(-7.6,4.6),1.2,5); olivo(6.6,2.8,z(6.6,2.8),1.1,8)
    if night: torchpole(1.9,1.9,z(1.9,1.9),2,120); torchpole(-2.9,1.6,z(-2.9,1.6),2,120)
    frente(night,270,190,(1,.90,.72)); cam((0,-8.4,1.8),(0,0,2.02),39,9.4,6.3)
def alabanza3(night=False):
    reset(); ciudad(night,seed=1.9,rot=-124,day='#d4ccb8'); mb=ashlar('#e2d6ba',9,9,0,.8,plain=True,var=.03); st=ashlar('#d2bf98',1.5,.7,.014,.5,var=.1); gd=simple('#d2a138',.26,.96); fl=ashlar('#c8b088',1.0,1.0,.010,.55,axis='xy',var=.15); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.24; grid(-18,18,-9,30,2,2,lambda X,Y:X*0,fl)
    for i in range(6): box((0,2.7+.62*i,.10+.2*i),(12.5-.2*i,1.3,.2),mb,.02)
    Y=9.0; box((0,Y,5),(22,.7,10),st,.03); [column(x,Y-1.4,6.4,.42,mb,1.2,'ion',gd) for x in (-7.5,-4.6,-1.9,1.9,4.6,7.5)]; box((0,Y-1.4,7.9),(18,1.1,.7),mb,.03); box((0,Y-1.98,7.9),(17.6,.05,.34),gd,.01); dr=ashlar('#c8963a',.7,.7,.03,.55,var=.06); P(dr.node_tree.nodes).inputs['Metallic'].default_value=.9; P(dr.node_tree.nodes).inputs['Roughness'].default_value=.3; box((0,Y-.4,3.9),(3.0,.14,5.4),dr,.02); [box((s*3.25,Y-.45,4.2),(1.1,.06,5.6),fabric('#2f4f86'),.01) for s in(-1,1)]
    W=dict(tunic='#f4efe4',belt='#2f4f86'); zg=lambda y:.0 if y<2.05 else .2*(1+int((y-2.05)/.62))
    # arpistas al frente
    for i,(x,y,rz,hc,a) in enumerate(((-1.65,.45,34,'#2a1a10','#2f4f86'),(-.35,.75,10,'#a39c90','#6a2450'),(1.05,.65,-18,'#3a2416','#2f6f73'))):
        box((x,y+.26,.22),(.62,.46,.44),gd if i==1 else st,.03); e=who('sitharp',x,y,rz,.05,i,tunic='#f0e6cf',aba=a,belt='#d2a138',haircol=hc,hd=.95); lira(e,1.12,('#8a5a2c','#a8742c','#7a4a26')[i]); mark('arpa',(x,y-.3,1.1))
    # trompetas de plata y címbalos
    for i,(x,y,rz) in enumerate(((-3.35,1.45,30),(-2.65,2.15,24),(2.65,2.15,-24),(3.35,1.45,-30))): t=who('trompa',x,y,rz,zg(y),i,**W); cuerno(t,1.2,'#d6dae0' if i%2 else '#d2a138')
    for x,y,rz,k in ((2.35,.35,-34,4),(-2.85,.25,36,6)):
        e=who('raise',x,y,rz,0,k,**W); a,b=mano(e,'L',(0,-.05,.09)),mano(e,'R',(0,-.05,.09)); pegado(e,lambda:[lathe([(.001,.02),(.05,.03),(.06,0),(.17,-.012),(.17,-.018),(.001,-.004)],(0,0,0),gd,30).data.transform(Matrix.Translation(p)@Matrix.Rotation(s*1.35,4,'Y')) for p,s in ((a,-1),(b,1))])
    for i in range(9): x=-2.4+.6*i; e=who(('raise','jread','manC')[i%3],x,3.15+.05*(i%2),-x*7,zg(3.2),i,tunic='#f4efe4',belt='#2f4f86',**({'aba':'#f0eadb'} if i%3 else {})); (scroll(e) if i%3==1 else None)
    for i in range(10): x=-3.3+.73*i; who(('manC','raise')[i%2],x,4.45,-x*6,zg(4.45),i,lo=True,tunic='#f4efe4',aba='#efe8d8',belt='#2f4f86')
    for x,y,r_,k,t,v in ((3.55,-.15,-40,5,'#c9862e','#d9cfb8'),(-3.95,-.2,42,3,'#c8553a','#e6d3a2')):
        e=who('dance',x,y,r_,0,k,tunic=t,veil=v); p=mano(e,'R',(0,-.06,.10)); pegado(e,lambda:lathe([(.001,-.01),(.15,-.01),(.16,.0),(.16,.03),(.15,.03),(.001,.02)],(0,0,0),fabric('#e0cfa8'),30).data.transform(Matrix.Translation(p)@Matrix.Rotation(1.2,4,'X')))
    for n,x,y,rz,k in (('raise',4.45,.75,-50,8),('womA',-4.75,.65,50,2)): who(n,x,y,rz,0,k)
    [brazier(x,2.0,0,1.4,200 if night else 60,1.15) for x in (-4.6,4.6)]; frente(night,300,210,(1,.94,.82)); cam((0,-7.9,1.75),(0,0,1.70),41,8.7,6.3)
def planta(x,y,z,s=.45,seed=1,n=1500,col='#5f7a3c',fl=('#c8372e','#e8c0d0')):
    r=np.random.RandomState(seed); V=[];F=[]
    for i in range(n):
        d=r.normal(0,1,3); d/=np.linalg.norm(d); d[2]=abs(d[2])*1.15-.12; q=r.uniform(.45,1)*s; p=np.array([x,y,z])+d*q; t=d+r.normal(0,.5,3); t/=np.linalg.norm(t); u=np.cross(t,[.2,.3,1]); u=u/(np.linalg.norm(u)+1e-6)*.022; k=len(V); V+=[p-t*.02,p+t*.03-u,p+t*.10,p+t*.03+u]; F.append((k,k+1,k+2,k+3))
    mesh('hojas',V,F,simple(col,.6),False); ms=[simple(c,.55) for c in fl]
    for i in range(16): d=r.normal(0,1,3); d/=np.linalg.norm(d); d[2]=abs(d[2]); d[1]=-abs(d[1]); boulder(tuple(np.array([x,y,z])+d*s*.98),(.034,.03,.034),ms[i%2],i%5,0,2,.4)
def davidarpa3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22365e',a=240,s=.55) if night else HZ(False,'#d9b8a4',a=300,s=.6)
    if night: w=skynight(moon=(34,-126),mst=1.3,low='#2f4d86',high='#050a18',stars=2.2,milky=1.0); moon(w,(-.34,1,.30),.99985,5); glow(w,(-.34,1,.30),'#a9c4f2',220,.6)
    else: w,*_=skyday(elev=8,rot=-38,cloud=.5,sun=4.2,scol=(1,.72,.44),grad=[(0,'#ffcf95'),(.10,'#f3b79a'),(.32,'#9fb0cf'),(1,'#4a6ea8')],ccol='#ffd9b8',cdark='#a98f9c',seed=4.2); glow(w,(-.42,1,.05),'#ffc27a',12,.8)
    mark('luna',(-340,1000,300)); fl=ashlar('#a58c68',.9,.9,.014,.55,axis='xy',var=.14); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.34; st=ashlar('#bca27a',1.2,.55,.018,.5,var=.14); mb=ashlar('#d8c8a4',9,9,0,.8,plain=True,var=.03); grid(-9,9,-9,3.6,2,2,lambda X,Y:X*0,fl); box((0,3.75,.30),(18,.34,.60),st,.03); [lathe([(.10,.6),(.13,.66),(.07,.74),(.12,.92),(.07,1.08),(.11,1.14)],(x,3.75,0),mb,18) for x in np.arange(-8,8.2,.52)]; box((0,3.75,1.19),(18,.36,.12),mb,.03)
    jeru(night,22,130,-85,85,-9,190,3,muro=True,templo=False); montes(H=52,y0=150,z0=-10)
    box((5.6,2.6,2.6),(2.6,2.4,5.2),st,.04); box((4.26,2.4,1.5),(.1,1.1,2.4),simple('#e8a050',.9,0,'#ffb45a',1.8 if night else .5),0); [column(4.5,y,3.6,.16,mb,0,'ion') for y in (1.2,)]
    box((-.25,.95,.12),(1.9,1.3,.24),mb,.03); box((-.25,1.05,.40),(.95,.62,.34),fabric('#6d2a30'),.08); e=who('sitharp',-.25,.70,16,.24,0,tunic='#e6d8b8',aba='#5a2a5e',belt='#c9a24c',haircol='#5a2f18',tone='#b07c52',hd=.9); crown(e); lira(e,1.25); mark('david',(-.25,.7,1.6)); light('AREA',(-2.6,-2.2,3.8),(-.25,.5,1.2),150 if night else 120,(.80,.88,1) if night else (1,.86,.66),.9)
    lampobj((-1.75,.55,.86),2.0,True,60); lathe([(.20,0),(.16,.05),(.03,.12),(.026,.80),(.10,.86)],(-1.75,.55,0),simple('#c9962e',.3,.95),24); light('POINT',(-1.3,-.3,1.5),e=28 if night else 8,col=(1,.72,.38),size=.2)
    pp=plaster('#e6d3a6'); box((1.05,.65,.46),(.7,.5,.05),ashlar('#6a4426',2,.2,.01,.5),.01); [box((1.05+a*.28,.65+b*.18,.22),(.05,.05,.44),ashlar('#6a4426',2,.2,.01,.5),.01) for a in(-1,1) for b in(-1,1)]; o=grid(-.26,.26,-.14,.14,30,6,lambda X,Y:.005+.05*np.clip((np.abs(X)-.2)/.06,0,1)**2,pp); o.data.transform(Matrix.Translation((1.05,.6,.49))@Matrix.Rotation(-.2,4,'Z'))
    jar(2.0,1.5,0,.85); [planta(x,3.1,.40,.46,i) for i,x in enumerate((-5.2,-3.4,3.1))]; [lathe([(.24,0),(.30,.05),(.34,.42),(.30,.42),(.001,.3)],(x,3.1,0),plaster('#a5633a'),30) for x in (-5.2,-3.4,3.1)]; who('womA',-3.3,1.6,46,0,2,tunic='#8a5a6a',veil='#d8c8a4',hd=.95); who('childsit',-2.45,.35,58,.02,1); guerrero(3.6,2.0,0,-34,1,1,'#a8803a',tun='#6d2a30',grebas=False)
    light('AREA',(.5,-7,3.4),(0,.4,1.1),150 if night else 230,(1,.80,.58) if night else (1,.84,.70),3); cam((.1,-7.2,1.55),(.1,0,1.52),41,7.9,6.3)
def pastoraguas3(night=False):
    reset(); w=cielo(night,30,-126,.5,4.9,'#cfdcd2',a=260); f=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.45-.95*np.exp(-((Y-3.1-.7*np.sin(X*.28+.6))/1.35)**2)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.06+np.clip((Y-9)/30,0,1)*3; grid(-60,60,-9,80,520,460,f,earth('#6f7440','#93984e','#5a7a30',.85,.8)); z=seat(f); grid(-60,60,.6,6.2,520,90,lambda X,Y:-.30+(fbm(X*.6,Y*1.5,4,5)-.5)*.03,water('#3f8088' if not night else '#1f3c58',.04,2.2,.3,.05,(1,2,1))); rocks(130,(-10,10,.8,5.8),f,rock('#84786a','#b9ab96',1.1,.15),(.04,.3),5); grass(5200,(-14,14,-5,13),f,'#6f8a38',.13,5,col2='#a8b05c',mask=lambda x,y:0 if abs(y-3.1-.7*math.sin(x*.28+.6))<1.75 else 1); flores(f,900); montes(('#6f7c48','#9aa066','#5f7a3e'),.8,58,z0=-4)
    # árbol plantado junto a corrientes de aguas
    tree((3.05,5.0,z(3,5)-.1),6.4,5.2,13,leaf='#4f7030',leaf2='#86a04e',leaves=56000,ls=.085,tw=.40,gnarl=.5,lw=.44); r=np.random.RandomState(4); fr=[simple(c,.3) for c in ('#c8482a','#d8702a','#b83420')]; [boulder((3.0+1.75*math.cos(a)*q,4.9+1.5*math.sin(a)*q-.3,z(3,5)+r.uniform(2.6,4.2)),(.075,.075,.075),fr[i%3],i%5,0,3,.05) for i in range(70) for a,q in [(r.uniform(0,6.28),r.uniform(.6,1.05))]]; juncos([(-5.4,2.2,-.2,.5),(-2.8,4.7,-.1,.5),(6.4,2.5,-.2,.5),(.2,4.9,-.1,.4)],80,1.3)
    boulder((-.35,.75,z(-.3,.7)+.16),(.55,.42,.32),rock('#7c7468','#b5ab98',1.1,.2),4,9,5,.35); e=who('sitharp',-.35,.42,22,z(-.3,.4)+.06,0,tunic='#c9a86a',aba='#7a4a2a',belt='#4a2f1c',haircol='#7a4222',tone='#b07c52',hd=.35); lira(e,1.12); mark('david',(-.35,.4,1.4)); o=lathe([(.017,-.85),(.02,.85)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),8); o.data.transform(Matrix.Translation((-1.0,.35,z(-1,.3)+.05))@Matrix.Rotation(.9,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    rebano([(.75,-.15,-40,.92,1),(1.55,.35,-70,.95,0),(-1.75,-.05,46,.92,1),(-2.55,.55,70,.95,0),(2.55,-.25,-96,.92,0),(-3.45,-.15,60,.92,1),(3.45,.45,-60,.9,1),(.35,1.55,-170,.9,0),(-1.35,1.65,160,.9,0),(1.75,1.5,150,.9,0),(4.35,-.2,-80,.9,0),(-4.3,.75,84,.95,0)],f)
    fiera('ciervo',-3.05,4.75,z(-3,4.75),-28,1,.3); fiera('ciervo',-4.3,5.4,z(-4.3,5.4),-50,.94,-.2); fiera('ciervo',5.6,5.0,z(5.6,5),40,.95,.2); mark('agua',(-1,3,-.3))
    if night: torchpole(1.05,1.0,z(1,1),1.7,110)
    frente(night,270,190,(1,.94,.82)); cam((.1,-8.0,2.35),(.1,0,1.30),41,8.7,6.3)
