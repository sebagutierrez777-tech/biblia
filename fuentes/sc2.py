from sc1 import *
def seat(h): return lambda x,y:float(h(np.array(float(x)),np.array(float(y))))-.02
def creacion(night=False):
    reset(); HAZE[0]=None
    if not night:
        w,*_=skyday(elev=9,rot=4,cloud=.72,sun=2.2,scol=(1,.72,.42),grad=[(0,'#7a6a62'),(.25,'#2c3a52'),(1,'#0b1020')],ccol='#a98a78',cdark='#171c2a',cs=1.0,seed=2.9,cloudst=.55); glow(w,(.06,1,.13),'#ffd28a',160,1.5); glow(w,(.06,1,.10),'#ff9a4a',9,.22); glow(w,(.06,1,.13),'#fff4d8',2600,14)
        light('AREA',(6,120,18),(0,-2,0),60000,(1,.75,.45),30)
    else:
        w=skynight(moon=(20,-14),mst=.55,low='#1d3560',high='#050a1a',milky=.5,mdir=(.75,-.15,.62),stars=1.1); moon(w,(-.22,1,.235),.99945,4.5); glow(w,(-.22,1,.235),'#8fb0e8',260,.55)
        light('AREA',(-26,120,28),(0,-2,0),22000,(.75,.86,1),14)
    m=water('#0b2230' if not night else '#081626',.05,1.6,.35,.10)
    me=bpy.data.meshes.new('oc'); me.from_pydata([(0,0,0),(1,0,0),(1,1,0)],[],[(0,1,2)]); o=link(bpy.data.objects.new('oc',me)); oc=o.modifiers.new('o','OCEAN'); oc.geometry_mode='GENERATE'; oc.repeat_x=9; oc.repeat_y=12; oc.resolution=13; oc.viewport_resolution=13; oc.spatial_size=36; oc.wave_scale=1.05; oc.choppiness=1.25; oc.wind_velocity=9; oc.wave_alignment=.3; oc.wave_direction=1.4; oc.time=3; oc.random_seed=4
    dg=bpy.context.evaluated_depsgraph_get(); ev=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); ev.materials.clear(); ev.materials.append(m); ev.shade_smooth(); q=link(bpy.data.objects.new('sea',ev)); V=np.zeros(len(ev.vertices)*3,np.float32); ev.vertices.foreach_get('co',V); V=V.reshape(-1,3); q.location=(-(V[:,0].min()+V[:,0].max())/2,-V[:,1].min()-12,0)
    mesh('far',[(-6000,380,-.4),(6000,380,-.4),(6000,9000,-.4),(-6000,9000,-.4)],[(0,1,2,3)],m,False)
    mark('sol',(.06*1000,1000,130)); mark('luna',(-220,1000,235))
    cam((0,-10,2.3),(0,0,3.1),32)
def tent(x,y,rz,mat,z=0,s=1):
    P=[(-2.2,0,2.0),(0,0,2.45),(2.2,0,2.0),(-2.4,-1.7,1.5),(0,-1.8,1.7),(2.4,-1.7,1.5),(-2.4,1.7,1.35),(0,1.8,1.5),(2.4,1.7,1.35)]
    def f(X,Y):
        w=0;v=0
        for a,b,c in P: d=np.sqrt((X-a)**2+(Y-b)**2)+.12; k=1/d**2.6; w=w+k; v=v+k*c
        z0=v/w; e=np.maximum(np.maximum(abs(X)-2.6,0)/.75,np.maximum(Y-1.85,0)/1.1); return z0*(1-np.clip(e,0,1)**1.2)-.12*np.sin(X*3.1)**2*(1-np.clip(e,0,1))+.02*np.sin(Y*23)*np.clip(1-e,0,1)
    o=grid(-3.35,3.35,-1.95,2.95,150,110,f,mat,'tent'); M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); o.data.transform(M); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.02
    wd=simple('#5a4128',.8)
    for a,b,c in P: q=lathe([(.035,0),(.03,c+.05)],(0,0,0),wd,10); q.data.transform(M@Matrix.Translation((a,b,0)))
    return M
def abram15(night=False):
    reset(); HAZE[0]=('#26385f' if night else '#8a6a78',260,.75,.55)
    if night: w=skynight(moon=(30,-120),mst=.42,mcol=(.6,.75,1),low='#24406e',high='#050a1c',milky=1.25,mdir=(.62,-.30,.72),stars=1.4,amb=1)
    else: w=skynight(moon=(7,-58),mst=1.7,mcol=(1,.56,.30),low='#a0688c',high='#101c48',glow='#f59a5c',stars=.5,milky=0,mdir=(.62,-.30,.72),amb=1.1); glow(w,(-1,.65,.03),'#ff9550',7,.7)
    e=earth('#8a6a48','#b8956a','#6d6440',.05,.8)
    h=lambda X,Y:(fbm(X*.16+2,Y*.16,3,6)-.5)*1.3+(fbm(X*1.2,Y*1.2,7,5)-.5)*.16-np.clip((Y-8)/50,0,1)*7
    grid(-34,34,-9,60,520,420,h,e); rocks(260,(-9,9,-5,12),h,rock(),(.03,.28),5); grass(700,(-10,10,-5,14),h,'#7c7446',.15,6)
    hm=lambda X,Y:-8+fbm(X*.009,Y*.009,12,8,True)**2*62*np.clip((Y-120)/160,0,1); grid(-420,420,60,620,420,280,hm,rock('#5d4c42','#8a7460',.05,.1))
    z=seat(h); who('abram',-2.0,-.3,148,z(-2,-.3),0,tunic='#cbbd9d',aba='#6a4230',haircol='#b9b2a6',tone='#9a6b48',hd=.9)
    gm=fabric('#3a2c22',rough=.95); haze(gm); tent(3.6,5.2,-14,gm,z(3.6,5)-.05,1.0)
    zz=z(3.4,4.8); light('POINT',(3.5,5.0,zz+1.0),e=130 if night else 60,col=(1,.55,.22),size=.12); mark('carpa',(3.5,4.4,zz+.9))
    who('womA',2.5,3.6,-35,z(2.5,3.6),1)
    gx_,gy=1.05,1.3; zf=z(gx_,gy)
    for k in range(7): a=k*.9; q=lathe([(.035,-.25),(.03,.25)],(0,0,0),simple('#2a1c12',.9),8); q.data.transform(Matrix.Translation((gx_,gy,zf+.06))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(1.35,4,'X'))
    rocks(12,(gx_-.38,gx_+.38,gy-.38,gy+.38),h,rock(),(.08,.13),9); flame((gx_,gy,zf+.08),.42,75 if night else 40)
    cam((-.2,-9.0,1.35),(0,0,1.92),35,8.8,8)
def egcol(x,y,H,r,mats):
    pr=[(r*1.35,0),(r*1.38,.12),(r*1.1,.2),(r*.92,.25),(r*1.02,H*.10),(r*.98,H*.72),(r*.86,H*.76)]; lathe(pr,(x,y,0),mats[0],56)
    lathe([(r*.86,H*.76),(r*.95,H*.79),(r*1.2,H*.86),(r*1.75,H*.93),(r*1.82,H*.95),(r*1.0,H*.955)],(x,y,0),mats[1],56,12,.05); box((x,y,H*.975),(r*1.8,r*1.8,H*.06),mats[2],.02)
def egmat(bands,base,H):
    m,t,n,l=nt('eg'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; s=n.new('ShaderNodeSeparateXYZ'); l.new(tc,s.inputs[0]); d=n.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[1].default_value=H; l.new(s.outputs[2],d.inputs[0]); r=ramp(n,l,d.outputs[0],bands); r.color_ramp.interpolation='CONSTANT'
    f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; q=ramp(n,l,noise(n,l,3,12,.72,tc).outputs[0],[(.28,.5),(.62,1.1)]); l.new(r.outputs[0],f.inputs[6]); l.new(q.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; b=bump(n,l,noise(n,l,9,12,.7,tc).outputs[0],.4,.02); l.new(b.outputs[0],p.inputs['Normal']); return m
def palm3(x,y,h,z=0):
    r=np.random.RandomState(int(abs(x*10)+y)); lathe([(.24,0)]+[(.17+.02*(i%2)-.03*i/20,h*i/20) for i in range(1,21)],(x,y,z),rock('#6a5238','#8f7250',3,.3),14)
    V=[];F=[]
    for k in range(20):
        a=k*2.399; up=r.uniform(.1,1.0); L=r.uniform(2.0,2.6); p=np.array([x,y,z+h]); d=np.array([math.cos(a),math.sin(a),up])
        for i in range(26):
            t=i/25; q=p+np.array([d[0]*L*t,d[1]*L*t,up*L*t*.9-1.7*t*t*L*.62]); s=np.array([-d[1],d[0],0]); w=.62*math.sin(math.pi*min(1,t*.9+.1))**.6
            for sg in (-1,1): j=len(V); tip=q+s*sg*w+np.array([d[0]*.25,d[1]*.25,-.22]); V+=[q,q+np.array([d[0],d[1],0])*.07,tip]; F.append((j,j+1,j+2))
    m=simple('#5d7038',.6); haze(m); mesh('fr',V,F,m,False)
def josehermanos(night=False):
    reset(); HAZE[0]=None; H=5.2
    if night: skynight(mst=.0,low='#2a4a7c',high='#0a1230')
    else: skyday(elev=38,rot=-62,st=.16,cloud=.3,sun=9,scol=(1,.86,.64),ang=.008)
    sd='#d6b983'; B=[(0,'#b4925e'),(.10,'#2f6f73'),(.13,sd),(.30,'#a8472f'),(.315,'#e0c48c'),(.33,'#2b5f86'),(.345,sd),(.55,'#a8472f'),(.565,'#e0c48c'),(.58,'#2f6f73'),(.60,sd),(.70,'#c9962e'),(.72,'#2b5f86'),(.74,'#a8472f')]
    ms=(egmat(B,sd,H),egmat([(0,'#2f6f73'),(.80,'#d9b04a'),(.83,'#2b5f86'),(.90,'#a8472f'),(.93,'#d9b04a')],sd,H),plaster(sd))
    fl=ashlar('#b99f78',1.2,1.2,.008,.6,axis='xy',var=.07); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.28; grid(-14,14,-9,14,2,2,lambda X,Y:X*0,fl)
    for x in (-6.0,-3.1,3.1,6.0):
        for y in (2.6,5.6): egcol(x,y,H,.44,ms)
    wb=[(0,'#8a4a34'),(.18,'#d9b04a'),(.195,'#2b5f86'),(.21,'#dcc496'),(.74,'#2b5f86'),(.755,'#d9b04a'),(.77,'#a8472f'),(.79,'#d9b04a'),(.80,'#2f6f73')]; wm=egmat(wb,sd,H)
    for x in (-5.1,5.1): box((x,8.6,H/2),(7.4,.6,H),wm,.02)
    box((0,8.6,H-.55),(2.9,.6,1.1),wm,.02); box((0,8.25,4.15),(3.4,.35,.28),ms[2],.04)
    # disco alado sencillo: disco dorado sobre la puerta
    lathe([(.001,0),(.20,0),(.20,.05),(.001,.06)],(0,0,0),simple('#d9a93a',.3,.9),40).data.transform(Matrix.Translation((0,8.05,4.62))@Matrix.Rotation(1.5708,4,'X'))
    box((8.6,2,H/2),(.6,14,H),wm,0); 
    for y in (-7,-3.8,-.6,2.6,5.8,9): box((-8.6,y,H/2),(.7,1.5,H),wm,.02)
    box((-8.6,2,H-.4),(.7,16,.8),wm,0)
    ce=plaster('#8a6a44'); box((0,2,H+.2),(18,18,.4),ce,0)
    for y in (2.6,5.6): box((0,y,H-.08),(17,.7,.34),egmat([(0,'#d9b04a'),(.965,'#2b5f86'),(1,'#a8472f')],sd,H),.02)
    # exterior: patio con palmeras
    grid(-30,30,9,60,40,40,lambda X,Y:X*0-.02,earth('#c2a878','#d8c496')); HAZE[0]=('#c4d0dc' if not night else '#1a2a4c',160,.8,.8 if not night else .4); grid(-900,900,58,2500,20,20,lambda X,Y:X*0-.05,earth('#8f9a5a','#b3a878')); HAZE[0]=None
    for px,py,ph in ((-1.5,17,5.2),(1.9,22,6.4),(-3.6,30,7),(4.4,34,7.5),(.3,46,8)): palm3(px,py,ph)
    # tarima y trono
    box((-2.1,1.35,.12),(2.6,2.2,.24),ms[2],.02); th=simple('#a87420',.38,.8); box((-2.5,1.985,1.12),(.60,.02,.80),simple('#7a2f2a',.8),.01); box((-2.5,1.68,.70),(.66,.6,.07),simple('#7a2f2a',.9),.03); [box((-2.5+q,1.75,.92),(.07,.62,.07),th,.02) for q in (-.36,.36)]; box((-2.5,1.7,.62),(.75,.7,.10),th,.02); box((-2.5,2.03,1.1),(.75,.08,1.0),th,.02)
    for dx in (-.33,.33):
        for dy in (-.28,.28): box((-2.5+dx,1.7+dy,.42),(.07,.07,.38),th,.01)
    J=who('jose',-1.35,-.05,62,0,0,tunic='#f0e9d8',belt='#b8862e',haircol='#0c0908',tone='#a87650',hd=1)
    c=bpy.data.collections[J['c']]; hp=Vector(c['head']); cz=hp.z-.135
    ATT[0]=J['ii']; q=lathe([(.075,.05),(.10,.035),(.13,.012),(.165,-.022),(.20,-.065),(.205,-.072),(.16,-.03)],(0,0,0),egmat([(0,'#2b5f86')],sd,1),48); q.data.materials.clear(); q.data.materials.append(simple('#d2a138',.3,.9)); q.data.transform(Matrix.Translation((hp.x,hp.y+.035,cz))); q.parent=J
    q.data.transform(Matrix.Identity(4)); ATT[0]=None
    for n,x,y,r,k in [('publican',.25,-.15,-68,9),('bow',1.55,-1.15,-75,1),('bowup',1.35,.35,-72,2),('bow',2.35,.0,-80,3),('kneelpray',2.75,-.95,-78,4),('bowup',3.5,-.2,-80,5),('manB',3.0,1.0,-70,6),('kneelpray',2.05,1.35,-70,7),('womsleep',4.3,-1.0,-82,0),('manC',3.95,.95,-75,8),('bow',4.9,.1,-85,9)]:
        if n not in('womsleep',): who(n,x,y,r,0,k,haircol='#8a8478' if (n,k)==('manC',8) else ['#1d130c','#2a1a10'][k%2])
    brazier(-3.95,.0,0,1.15,190 if night else 25,1.1); brazier(4.75,1.75,0,1.15,190 if night else 25,1.1)
    if night: light('AREA',(-.5,-6,3.6),(.5,1,1),190,(1,.66,.36),4); light('AREA',(0,14,4),(0,4,1),160,(.45,.6,1),3)
    else: light('AREA',(-7.5,-3,4.2),(1,1,1),260,(1,.88,.7),4); light('AREA',(0,-7,3.6),(0,1,1),170,(1,.92,.82),5)
    cam((.25,-9.8,1.75),(.3,0,1.45),44,9.7,5.6)
def gloria(night=False):
    reset(); HAZE[0]=None
    if night: w=skynight(moon=(40,-150),mst=.35,low='#24406c',high='#060b1c',stars=1.2)
    else: w,*_=skyday(elev=40,rot=-150,st=.07,cloud=.65,sun=1.1,scol=(.85,.9,1),seed=3)
    rk=rock('#6b4a38','#a87c5c',.9,.25)
    def f(X,Z):
        y=(fbm(X*.45+4,Z*.30,3,7,True)-.5)*1.5+(fbm(X*1.7,Z*1.3,5,6)-.5)*.5
        c=-1.55+.22*np.sin(Z*1.1)+(Z-1)*.07; w=.95-.13*np.clip(Z-1.2,0,5); k=np.exp(-(abs(X-c)/w)**5); return y*(1-.6*k)+k*2.7+np.clip(X-1.35+.25*np.sin(Z*1.7)+.12*Z,0,9)**1.7*2.2
    wall(-8,3.4,-.6,8,f,rk,600,420,1.1)
    boulder((5.6,3.4,.2),(1.5,1.1,.9),rk,3,20,5,.9); boulder((3.9,4.6,-.3),(1.1,.9,.8),rk,7,50,5,.9); boulder((7.4,4.8,.6),(1.6,1.2,1.5),rk,9,10,5,.9)
    h=lambda X,Y:(fbm(X*.5,Y*.5,4,6)-.5)*.45-np.clip((Y-5)/6,0,1)*5; grid(-9,16,-7,16,420,380,h,rk); rocks(170,(-6,8,-3.5,3),h,rk,(.04,.34),8)
    hm=lambda X,Y:-14+fbm(X*.006,Y*.006,9,8,True)**2*75*np.clip((Y-140)/260,0,1); HAZE[0]=('#e8c890' if not night else '#7a6a5c',420,.8,.8 if not night else .35); grid(-500,700,60,900,360,260,hm,rock('#5a4438','#8a6a54',.04,.1)); HAZE[0]=None
    z=seat(h); who('moses',-1.42,1.25,52,z(-1.4,1.2)+.02,0,tunic='#d5c8ab',aba='#6d3a2a',haircol='#a9a196',tone='#9a6846',hd=.9)
    k=1.0 if night else 1.25
    light('AREA',(5.2,.2,3.4),(-1.4,1.2,1.0),1500*k,(1,.80,.48),1.6); light('AREA',(3.6,3.6,2.6),(1,0,0),500*k,(1,.86,.6),2); light('POINT',(3.9,2.2,2.6),e=500*k,col=(1,.85,.6),size=.6)
    glow(w,(3.9/14,1,.115),'#ffe2a0',60,5.5 if not night else 4.2); glow(w,(3.9/14,1,.115),'#ffb45a',9,.55)
    mark('gloria',(3.7,2.6,2.5))
    cam((.45,-8.6,1.45),(.45,0,1.55),42,9.4,6)
def josue24(night=False):
    reset(); HAZE[0]=('#a8bcd2' if not night else '#1c2d52',420,.7,.72 if not night else .5)
    if night: skynight(moon=(35,-60),mst=.75,low='#28426e',high='#070d20')
    else: skyday(elev=26,rot=-75,st=.11,cloud=.5,sun=4.6,scol=(1,.84,.62),seed=4.1)
    e=earth('#7a6440','#a68d60','#66702f',.55,.7)
    h=lambda X,Y:(fbm(X*.2+5,Y*.2,3,6)-.5)*.9+(fbm(X*1.5,Y*1.5,7,4)-.5)*.10-np.clip((Y-9)/40,0,1)*9
    grid(-40,40,-9,70,460,420,h,e); rk=rock('#84786a','#b9ab96',1.1,.15); rocks(110,(-9,9,-5,9),h,rk,(.03,.25),5); grass(5200,(-11,11,-6,15),h,'#6f7a35',.17,6,col2='#b5a65a')
    hm=lambda X,Y:-14+80*np.exp(-((X+150)/110)**2-((Y-420)/120)**2)+88*np.exp(-((X-170)/120)**2-((Y-430)/130)**2)+(fbm(X*.02,Y*.02,12,7,True)-.5)*20; grid(-450,450,60,640,380,260,hm,earth('#8d7d5a','#b3a27a','#5f6a3a',.4,.05))
    z=seat(h); tree((2.9,3.4,z(2.9,3.4)),7.2,4.6,11,'#4a5a2a','#7f8c48',leaves=120000,ls=.052,tw=.40,gnarl=.26,lw=.42)
    tree((-9.5,16,z(-9.5,16)),5,4,5,leaves=14000); tree((13,20,z(13,20)),5.5,4,8,leaves=14000)
    for i in range(26): r=np.random.RandomState(i); x,y=r.uniform(-120,120),r.uniform(95,230); boulder((x,y,float(hm(np.array(x),np.array(y)))+1.5),(3,3,2.6),plaster('#4f5c2f') if i==0 else bpy.data.materials['pl'],i,0,3)
    boulder((-.55,.75,z(-.55,.75)+.78),(.52,.40,1.05),rk,3,20,6,.55)
    who('orator',-1.75,-.15,58,z(-1.75,-.15),0,tunic='#d9ccb0',aba='#4d5b34',haircol='#9b9488',hd=.9)
    for n,x,y,r,k in [('kneelpray',.75,-.75,-68,8),('womA',1.45,.25,-62,4),('manB',2.15,-.55,-72,6),('manC',2.95,.2,-70,7),('bow',1.7,-1.7,-80,3),('publican',3.6,-.75,-75,9),('womA',4.15,.4,-72,1),('jspeak',-3.2,.7,55,5),('womA',-3.95,-.2,60,2),('bowup',-2.75,1.9,40,2),('manB',4.9,-.3,-80,2),('manC',.4,3.0,-20,3),('publican',1.35,2.6,-40,1)]: who(n,x,y,r,z(x,y),k)
    if night: torchpole(-2.55,-.75,z(-2.55,-.75),1.8,110); torchpole(3.3,-1.35,z(3.3,-1.35),1.8,110)
    cam((-.1,-10.8,1.75),(0,0,1.72),44,10.4,6.3)
def torbellino(night=False):
    reset(); HAZE[0]=('#5c5a60' if not night else '#141c30',150,.85,.42 if not night else .3)
    w,*_=skyday(elev=16,rot=-96,cloud=1.0,cs=.55,sun=4.4 if not night else 1.7,scol=(1,.72,.46) if not night else (.55,.7,1),grad=[(0,'#c98a52'),(.10,'#7b6a66'),(.4,'#3a414e'),(1,'#1b202b')] if not night else [(0,'#32476e'),(.12,'#1c2946'),(1,'#070b16')],ccol='#5f6470' if not night else '#26324e',cdark='#1b1f29' if not night else '#080c18',seed=5.3,cloudst=1.0)
    e=earth('#6a5a4a','#8a7660','#4a4636',.0,.8); h=lambda X,Y:(fbm(X*.14+2,Y*.14,3,6)-.5)*1.1+(fbm(X*1.4,Y*1.4,7,5)-.5)*.16-np.clip((Y-9)/60,0,1)*5
    grid(-60,60,-9,150,460,460,h,e); rocks(260,(-9,10,-5,14),h,rock('#4d443c','#7d7062'),(.03,.36),5); grass(500,(-10,10,-5,12),h,'#6b6040',.16,6)
    hm=lambda X,Y:-9+fbm(X*.008,Y*.008,12,8,True)**2*58*np.clip((Y-125)/190,0,1); grid(-420,420,120,640,320,220,hm,rock('#4c4038','#75665a',.05,.1))
    # embudo por capas
    H=70; cx,cy=11,74
    for L,(k,op,sd) in enumerate([(.55,.95,1),(.8,.75,2),(1.05,.5,3),(1.4,.3,4),(1.9,.18,5)]):
        V=[];F=[];nz,na=150,120
        for i in range(nz):
            t=i/(nz-1); zz=-6+H*t; r=(2.4+7*t+44*t**3.0)*k+(5*k*math.exp(-t*22)); ox=5*math.sin(t*3.0)-3*t; oy=0
            for j in range(na):
                a=2*math.pi*j/na; q=1+.22*mn.fractal(Vector((math.cos(a+t*9)*1.6,math.sin(a+t*9)*1.6,t*5+sd*7)),1,2,4); V.append((cx+ox+r*q*math.cos(a),cy+oy+r*q*math.sin(a),zz))
        for i in range(nz-1):
            for j in range(na): F.append((i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j))
        m,t_,n,l=nt('tor'); p=P(n); p.inputs['Base Color'].default_value=lin('#a89a8c' if not night else '#8fa0c4'); p.inputs['Roughness'].default_value=1; p.inputs['Specular IOR Level'].default_value=0
        g=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); mp=n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(-cx,-cy,0); l.new(g,mp.inputs[0]); l.new(mp.outputs[0],sp.inputs[0]); at=n.new('ShaderNodeMath'); at.operation='ARCTAN2'; l.new(sp.outputs[1],at.inputs[0]); l.new(sp.outputs[0],at.inputs[1])
        a1=n.new('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; a1.inputs[1].default_value=-2.2; l.new(at.outputs[0],a1.inputs[0]); l.new(sp.outputs[2],a1.inputs[2]); cb=n.new('ShaderNodeCombineXYZ'); l.new(a1.outputs[0],cb.inputs[0]); cs=n.new('ShaderNodeMath'); cs.operation='COSINE'; l.new(at.outputs[0],cs.inputs[0]); l.new(cs.outputs[0],cb.inputs[1]); cb.inputs[2].default_value=sd
        r=ramp(n,l,noise(n,l,.42,10,.66,cb.outputs[0],.8).outputs[0],[(.30,0.),(.58,1.)]); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; iv=n.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; l.new(lw.outputs[1],iv.inputs[1]); m1=n.new('ShaderNodeMath'); m1.operation='MULTIPLY'; l.new(r.outputs[0],m1.inputs[0]); l.new(iv.outputs[0],m1.inputs[1]); m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=op*2.4; l.new(m1.outputs[0],m2.inputs[0]); m2.use_clamp=True; l.new(m2.outputs[0],p.inputs['Alpha']); haze_=HAZE[0]; mesh('tor',V,F,m)
    mark('base',(cx,cy,-3)); mark('alto',(cx,cy,34))
    z=seat(h); who('job',-1.75,-.4,92,z(-1.75,-.4),0,tunic='#9b8a70',belt='#4a3b2c',haircol='#a39c90',tone='#9a6a48',hd=.9)
    rocks(22,(-3.0,-1.0,.5,1.4),h,rock('#3a332d','#5d5348'),(.08,.3),17)
    if night: light('AREA',(8,10,9),(-2,0,1),420,(.7,.82,1),4)
    light('AREA',(3,-5,3.5),(-1.6,-.4,.8),130 if not night else 90,(1,.82,.62) if not night else (.7,.82,1),3); S().view_settings.exposure=.75; cam((-.35,-6.6,1.0),(-.25,0,1.42),36,6.4,8)
