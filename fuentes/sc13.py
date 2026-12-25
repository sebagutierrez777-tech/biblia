from sc12 import *
def leones3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(20,10),mst=.9,low='#2a4877',high='#070e22',stars=1)
    else: skyday(elev=62,rot=-70,st=.14,cloud=.3,sun=8,scol=(1,.88,.66),ang=.01)
    rk=rock('#6a5a48','#a8926e',.7,.35); fl=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.28+(fbm(X*2,Y*2,7,4)-.5)*.05; grid(-9,9,-9,6,320,300,fl,earth('#7d6a4c','#a8916a','#6d6440',.0,.9)); z=seat(fl); rocks(120,(-8,8,-4,3.6),fl,rk,(.03,.24),5)
    wall(-9.5,9.5,-.4,7,lambda X,Z:(fbm(X*.5,Z*.5,11,7)-.5)*2.0+(fbm(X*2.4,Z*2.4,12,5,True)-.5)*.3-.06*X*X*.35-.25*np.clip(Z-3,0,9),rk,560,340,4.2)
    for s in (-1,1): o=wall(-9,6,-.4,7,lambda X,Z:(fbm(X*.5+s*9,Z*.5,13,7)-.5)*1.6,rk,300,240,0); o.data.transform(Matrix.Translation((s*7.0,0,0))@Matrix.Rotation(math.radians(-90*s),4,'Z'))
    # losa del techo con boca redonda
    V=[];F=[];n=64; bx,by=-1.3,1.6
    for i in range(n): a=6.283*i/n; V+=[(bx+1.35*math.cos(a),by+1.35*math.sin(a),5.2),(bx+14*math.cos(a),by+14*math.sin(a),5.6)]
    F=[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)]; o=mesh('techo',V,F,rk); o.modifiers.new('s','SOLIDIFY').thickness=.8
    light('AREA',(bx-.6,by-.8,7.6),(-.35,.3,.6),1500 if not night else 760,(1,.92,.74) if not night else (.76,.87,1),1.0); mark('boca',(bx,by,5.0)); mark('daniel',(-.3,.2,1.4))
    who('raise',-.30,.25,-8,z(-.3,.2),0,tunic='#d6c8a4',belt='#4a3020',haircol='#8f887c',tone='#a8744c',hd=.95) if False else who('jpray',-.30,.25,-10,z(-.3,.2),0,tunic='#e2d4b0',aba='#5a4a78',belt='#c9962e',haircol='#a39c90',tone='#a8744c',hd=.95)
    A=dict(tunic='#fffaf0',aba='#fff6e0',belt='#ffe2a0',haircol='#8a5a30',tone='#e8bc94',hd=.8); who('jbless',1.35,1.75,-16,z(1.3,1.7),1,**A); mark('angel',(1.35,1.75,1.4)); light('POINT',(1.35,1.0,2.1),e=55,col=(1,.94,.78),size=.3); light('POINT',(1.35,2.7,1.6),e=90,col=(1,.94,.78),size=.3)
    for x,y,rz,s,p_,m_ in ((-2.15,-.35,72,1.08,.15,True),(1.95,-.55,-66,1.08,.2,True),(-3.35,.95,50,1.0,.3,False),(3.35,.75,-58,1.05,-.3,True),(-1.75,1.75,18,1,.2,True),(3.9,-.65,-78,.95,.2,False),(-4.3,-.55,66,1.05,-.2,True)): fiera('leon',x,y,z(x,y)-.02,rz,s,p_,melena=m_)
    bn=simple('#cdbf9f',.6); r=np.random.RandomState(3)
    for i in range(9): x,y=r.uniform(-4.5,4.5),r.uniform(-1.6,-.9); o=lathe([(.03,-.18),(.014,-.13),(.013,.13),(.03,.18)],(0,0,0),bn,10); o.data.transform(Matrix.Translation((x,y,z(x,y)+.03))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    light('AREA',(0,-7,3.4),(0,0,.9),85 if night else 120,(.80,.86,1) if night else (1,.86,.68),4)
    cam((0,-8.2,1.6),(0,0,1.40),40,8.6,6.3)
def horno3(night=False):
    reset(); HAZE[0]=HZ(night,'#cdb79c','#22335a',240,.66)
    if night: w=skynight(moon=(24,-130),mst=.6,low='#2c4470',high='#070c1e',stars=1.2)
    else: w,*_=skyday(elev=30,rot=-128,cloud=.5,sun=4.4,scol=(1,.86,.62),seed=4.9)
    fl=ashlar('#b0946a',1.2,1.0,.014,.5,axis='xy',var=.12); grid(-26,26,-9,40,320,280,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.02,fl); br=ashlar('#9a6440',.62,.26,.024,.4,var=.2); bl=ashlar('#2f5a8a',.62,.26,.016,.5,var=.16)
    # horno de ladrillo con boca en arco
    cx,cy=.55,3.6; R=2.6
    for k in range(44):
        a=math.pi*2*k/44
        if abs((a-1.5*math.pi+math.pi)%(2*math.pi)-math.pi)<.55: continue
        o=box((0,0,2.0),(.42,.75,4.0),br,.01); o.data.transform(Matrix.Translation((cx+R*math.cos(a),cy+R*math.sin(a),0))@Matrix.Rotation(a+math.pi/2,4,'Z'))
    V=[];F=[];n=40
    for i in range(n): a=math.pi*i/(n-1); V+=[(cx+1.28*math.cos(a),cy-R-.05,1.55+1.28*math.sin(a)),(cx+1.72*math.cos(a),cy-R-.05,1.55+1.72*math.sin(a)),(cx+1.28*math.cos(a),cy-R+.75,1.55+1.28*math.sin(a)),(cx+1.72*math.cos(a),cy-R+.75,1.55+1.72*math.sin(a))]
    for i in range(n-1): j=4*i; F+=[(j,j+4,j+5,j+1),(j,j+2,j+6,j+4),(j+1,j+5,j+7,j+3)]
    mesh('arco',V,F,ashlar('#b8805a',.3,.3,.03,.5,var=.2),False); [box((cx+s*1.5,cy-R+.33,.78),(.46,.8,1.56),br,.02) for s in (-1,1)]; [box((cx+s*1.98,cy-R+.3,1.7),(.6,.7,3.4),br,.02) for s in (-1,1)]; box((cx,cy-R+.3,3.62),(4.5,.7,.72),br,.02)
    lathe([(2.95,4.0),(2.9,4.3),(1.9,5.6),(1.0,6.4),(.95,7.6)],(cx,cy,0),br,48); light('POINT',(cx,cy-.6,1.4),e=1500,col=(1,.46,.13),size=.8); light('POINT',(cx,cy+1.4,2.4),e=1400,col=(1,.44,.12),size=.8); light('AREA',(cx,cy-R-.6,1.4),(cx,-3,.6),340,(1,.5,.18),1.8); box((cx,cy+2.2,1.8),(4.4,.2,3.8),simple('#e8641c',.8,0,'#ff6a18',1.6),0); mark('horno',(cx,cy-R,1.4)); mark('humo',(cx,cy,7.4))
    for n_,x,y,rz,k,t in (('raise',-.42,1.95,6,1,'#c9a46a'),('jpray',.18,2.45,-4,2,'#8a6a9a'),('orator',1.42,1.95,-14,3,'#6a8a9a')): who(n_,cx-.55+x,cy-R+.65+y*.5,rz,0,k,tunic=t,belt='#4a2f1c')
    A=dict(tunic='#fffaf0',aba='#fff6e0',belt='#ffe2a0',haircol='#a06a34',tone='#f0c49c',hd=.8); who('jbless',cx+.42,cy-R+1.55,-4,0,4,**A); light('POINT',(cx+.42,cy-R+1.0,2.2),e=60,col=(1,.93,.74),size=.25); mark('cuarto',(cx+.42,cy-R+1.5,1.5))
    r=np.random.RandomState(6); [flame((cx+r.uniform(-1.05,1.05),cy-R+r.uniform(.3,1.0),r.uniform(.02,.25)),r.uniform(.45,.95),1,light_=False) for i in range(12)]
    e=who('orator',-2.35,-.10,96,0,0,tunic='#e8dcc0',aba='#5a2a6a',belt='#d2a138',haircol='#15100c',tone='#a06c48',hd=.95); crown(e,'#d2a138',1.1); mark('rey',(-2.3,-.1,1.8))
    for n_,x,y,rz,k in (('manC',-3.45,.35,86,7),('publican',-4.1,-.45,84,9),('manB',-3.2,1.35,76,5),('manC',-4.8,.75,82,2)): who(n_,x,y,rz,0,k,aba=['#2f6a5a','#8a4a2a','#3a4a7a'][k%3]) if n_=='manC' else who(n_,x,y,rz,0,k)
    guerrero(3.55,-.35,0,-70,1,0,'#a8803a',tun='#7a2f28',escudo=True); guerrero(4.6,.5,0,-66,1,1,'#a8803a',tun='#7a2f28'); guerrero(5.5,-.4,0,-74,1,2,'#a8803a',tun='#7a2f28',escudo=True)
    # estatua de oro y Babilonia al fondo
    wl=ashlar('#b58a5c',2,.9,.03,.5); box((-16,34,4),(26,3,9),wl,0); box((20,36,4),(30,3,9),wl,0); [box((x,32.4,5),(3.4,3.2,11.5),bl if abs(x+1)<7 else wl,0) for x in (-27,-19,-11,-4.6,4.6,12,20,28)]; box((0,33,7.5),(7,2.6,4),bl,0); box((0,31.6,2.6),(3.6,.2,5.2),simple('#120c08',.9),0)
    goldactor('coloso',Matrix.Translation((-9.6,20,1.2))@Matrix.Rotation(math.radians(14),4,'Z'),5.2); box((-9.6,20,.6),(3.2,3,1.2),plaster('#c9b08a'),.03); palm3(8.5,13,6,0); palm3(-15.5,14,6.4,0)
    if night: brazier(-1.55,1.05,0,1.25,110)
    light('AREA',(-2,-7,3.6),(-.5,0,1),75 if night else 170,(.86,.88,1) if night else (1,.92,.78),4)
    cam((0,-9.0,1.8),(0,0,1.72),40,10.4,6.3)
def isaias3(night=False):
    reset(); HAZE[0]=('#5a4a5a' if night else '#d9c6a4',60,.8,.45)
    if night: skynight(mst=.1,low='#2a3a66',high='#0a1030')
    else: skyday(elev=44,rot=-104,st=.15,cloud=.3,sun=6,scol=(1,.88,.68))
    mb=ashlar('#d8c49c',9,9,0,.8,plain=True,var=.03); gd=simple('#d2a138',.28,.95); wd=ashlar('#8a5a2c',.7,9,.012,.45,var=.12); fl=ashlar('#c9a25c',1.2,1.2,.008,.6,axis='xy',var=.08); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.16; P(fl.node_tree.nodes).inputs['Metallic'].default_value=.35; grid(-11,11,-9,16,2,2,lambda X,Y:X*0,fl)
    for s in (-1,1):
        box((s*6.4,3,4.2),(.6,26,8.4),wd,0); [column(s*4.7,y,6.6,.40,mb,0,'ion') for y in (-1.0,2.6,6.2,9.8)]; box((s*4.7,4.4,6.9),(.9,14,.6),gd,.03); [box((s*6.05,y,3.4),(.06,2.0,4.4),gd,.03) for y in (.8,4.4,8.0)]
    box((0,15.4,4.5),(14,.4,9),wd,0); [linen(a,14.6,b,14.6,8.6,fabric(c)) for a,b,c in ((-4.4,-2.2,'#4a2a6a'),(2.2,4.4,'#4a2a6a'))]
    for i in range(6): box((0,8.6+.42*i,.14+.28*i),(6.4-.55*i,5.6-.62*i,.28),mb if i%2 else gd,.02)
    zt=1.68; box((0,11.4,zt+.62),(1.9,1.3,.22),gd,.03); box((0,12.05,zt+2.3),(2.1,.22,3.6),gd,.06); [box((s*.98,11.3,zt+1.15),(.18,1.3,.18),gd,.03) for s in (-1,1)]; mark('trono',(0,11.2,zt+1.9)); light('POINT',(0,9.6,zt+2.6),e=900,col=(1,.93,.74),size=.8); light('AREA',(0,13.2,7.4),(0,4,1),1400,(1,.92,.72),4)
    # el borde de sus faldas llena el templo
    V=[];F=[];nu,nv=90,70
    for i in range(nu):
        for j in range(nv): u=-1+2*i/(nu-1); v=j/(nv-1); wd_=.8+2.6*v**1.1; y=11.0-7.4*v; zz=max(.03,(zt+.95)*(1-v/.62)**1.0 if v<.62 else 0)+.06*math.sin(u*16+v*4)*(.3+v)+.05*math.sin(v*15+u*5); V.append((u*wd_,y,max(.02,zz+.04)))
    F=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; m=fabric('#fff8e6'); p=P(m.node_tree.nodes); p.inputs['Emission Color'].default_value=lin('#ffe9b8'); p.inputs['Emission Strength'].default_value=.18; mesh('manto',V,F,m)
    # serafines de seis alas
    wm=simple('#fff4dc',.6,0,'#ffcf7a',.45)
    for sx,x,y,zz,rz in ((1,-2.75,5.6,1.9,34),(-1,2.75,5.6,1.9,-34)):
        e=who('raise',x,y,rz,zz,3 if sx>0 else 5,1.05,tunic='#fff6e2',belt='#ffce70',haircol='#a86a2a',tone='#f0c090',hd=.8); bpy.context.view_layer.update(); M=e.matrix_world.copy(); mark('serafin',(x,y,zz+1.5)); light('POINT',(x*.86,y-1.1,zz+1.6),e=70,col=(1,.78,.42),size=.3)
        for a in (-1,1):
            for (ang,L,ch) in ((1.22,2.05,.40),(.42,2.15,.42),(-.88,1.45,.36)):
                V=[];F=[]
                for q in range(15):
                    t=q/14; b=ang+(t-.5)*.40; l=L*(.62+.38*math.sin(math.pi*(.25+.6*t))); d=np.array([a*math.cos(b),.10,math.sin(b)]); u=np.array([-a*math.sin(b),0,math.cos(b)])*.055; p0=np.array([a*.10,.16+.01*q,1.30]); i=len(V); V+=[p0-u*.4,p0+u*.4,p0+d*l*.75+u,p0+d*l,p0+d*l*.75-u]; F.append((i,i+1,i+2,i+3,i+4))
                o=mesh('ala',V,F,wm,False); o.data.transform(M)
    # altar y profeta
    box((2.05,1.45,.5),(.95,.8,1.0),gd,.03); [boulder((2.05+a*.42,1.45+b*.35,1.08),(.06,.06,.12),gd,3,0,3,.1) for a in(-1,1) for b in(-1,1)]; [boulder((1.8+.13*i,1.4+.08*(i%2),1.04),(.07,.06,.05),simple('#7a1a08',.8,0,'#ff5a14',2.4),i,0,3,.4) for i in range(5)]; flame((2.05,1.42,1.06),.42,30); mark('humo',(2.05,1.4,1.5))
    who('kneelpray',-.75,.10,160,0,0,tunic='#c9b48c',aba='#4a5a78',belt='#4a3020',haircol='#3a2c22',tone='#a06c48',hd=.95) if False else who('moses',-.85,.35,150,0,0,tunic='#c9b48c',aba='#4a5a78',belt='#4a3020',haircol='#6a6055',tone='#a06c48',hd=.95)
    if night: brazier(-3.3,1.2,0,1.3,150); brazier(3.6,2.6,0,1.3,120)
    light('AREA',(0,-7,4),(0,1,1),110 if night else 260,(1,.84,.6),4)
    cam((0,-7.6,1.75),(0,0,1.95),37,11,5.6)
def jonas3(night=False):
    reset(); HAZE[0]=('#4f6470' if not night else '#152540',110,.8,.62 if not night else .5)
    if night: w,*_=skyday(elev=14,rot=-130,cloud=.98,cs=.6,sun=1.5,scol=(.6,.74,1),grad=[(0,'#34466a'),(.16,'#1a2747'),(1,'#050a18')],ccol='#2c3a58',cdark='#070c1a',seed=9.4,cloudst=.9)
    else: w,*_=skyday(elev=24,rot=-130,cloud=.98,cs=.6,sun=2.8,scol=(1,.88,.7),grad=[(0,'#a8b2b4'),(.12,'#6f7c86'),(.4,'#3d4854'),(1,'#1c232c')],ccol='#74808a',cdark='#20272f',seed=9.4,cloudst=.9)
    glow(w,(-.35,1,.10),'#fff0cf' if not night else '#a9c0ea',22,.5 if not night else .22)
    f=oleaje(night,1.0,'#1f4a55',11); barca(-5.4,6.8,16,.74,night,.15,False); zc=.15+.74*1.09
    for n,x,y,rz,k in (('raise',-3.9,6.5,40,4),('pull',-5.0,6.3,30,3),('manC',-6.2,6.4,24,7),('raise',-7.2,6.1,20,6)): who(n,x,y,rz,zc,k)
    # gran pez saliendo del agua
    bm=[]; L=[]; c=lambda a,b,r1,r2:L.append((A3(*a),A3(*b),r1,r2)); c((0,-1.0,0),(0,2.2,-.3),1.35,1.25); c((0,2.2,-.3),(0,5.2,-1.6),1.2,.45); c((0,-1.0,.10),(0,-2.7,.42),1.28,.62)
    m,t,n,l=nt('pez'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; sp=n.new('ShaderNodeSeparateXYZ'); l.new(g,sp.inputs[0]); q=ramp(n,l,sp.outputs[2],[(.0,'#c9d0cf'),(.30,'#8fa3a8'),(.62,'#33505e'),(1,'#1f3644')]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1.4; mr.inputs[2].default_value=1.5; l.new(sp.outputs[2],mr.inputs[0]); l.new(mr.outputs[0],q.inputs[0]); l.new(q.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.18; p.inputs['Coat Weight'].default_value=.4; l.new(bump(n,l,noise(n,l,3,8,.6,g).outputs[0],.35,.06).outputs[0],p.inputs['Normal'])
    boca=[(A3(q,-3.7,.16),A3(q*.8,-1.5,.02),.27,.36) for q in (-.42,-.14,.14,.42)]
    def fd(G):
        d=None
        for a,b,r1,r2 in L: qq=ac.cone(G,a,b,r1,r2); d=qq if d is None else ac.smin(d,qq,.35)
        for a,b,r1,r2 in boca: d=np.maximum(d,-ac.cone(G,a,b,r1,r2))
        return d
    V,F=ac.mc(fd,(-1.8,-3.8,-2.4),(1.8,6.0,1.8),.04); M=Matrix.Translation((2.15,2.0,.20))@Matrix.Rotation(math.radians(-60),4,'Z')@Matrix.Rotation(-.30,4,'X')@Matrix.Scale(.92,4); o=mesh('pez',V,F,m); o.data.transform(M)
    for s in (-1,1):
        e=lathe([(.001,-1),(.7,-.7),(1,0),(.7,.7),(.001,1)],(0,0,0),simple('#0a0a0c',.05),14); e.data.transform(M@Matrix.Translation((s*.98,-1.9,.62))@Matrix.Scale(.075,4)); e=lathe([(.075,-.02),(.115,0),(.075,.02)],(0,0,0),simple('#4a5c62',.3),18); e.data.transform(M@Matrix.Translation((s*.97,-1.9,.62))@Matrix.Rotation(1.5708,4,'Y'))
        W=[(s*1.1,-.2,-.5),(s*2.3,.9,-.9),(s*2.5,1.5,-.85),(s*1.25,.9,-.5)]; o=mesh('aleta',W,[(0,1,2,3)],m,False); o.modifiers.new('u','SUBSURF').render_levels=3; o.modifiers.new('s','SOLIDIFY').thickness=.10; o.data.transform(M)
    W=[(0,.4,1.1),(0,1.7,2.5),(0,2.5,2.3),(0,2.2,.9)]; o=mesh('aleta',W,[(0,1,2,3)],m,False); o.modifiers.new('u','SUBSURF').render_levels=3; o.modifiers.new('s','SOLIDIFY').thickness=.10; o.data.transform(M)
    e=who('raise',-1.75,.05,38,-.62,0,tunic='#c9b083',belt='#4a3020',haircol='#2a1a10',tone='#a8744c',hd=.95); mark('jonas',(-1.75,.05,.9)); mark('boca',tuple(M@Vector((0,-2.9,.4)))); fo=simple('#eef6f5' if not night else '#a9bfd2',.7); r=np.random.RandomState(4)
    for i in range(900): a=r.uniform(0,6.283); q=r.uniform(1.0,1.9); x,y=2.6+q*1.5*math.cos(a),2.4+q*1.1*math.sin(a); s=r.uniform(.008,.030); o=boulder((x,y,.35+abs(r.normal(0,.40))),(s,s,s),fo,i%5,0,1,.3); o.name='esp'
    light('AREA',(-4,-6,5),(-.4,1,1),300 if not night else 200,(1,.94,.84) if not night else (.74,.85,1),2.6)
    cam((0,-8.6,2.15),(0,0,1.36),39,9.4,6.3)
def samuel3(night=False):
    reset(); HAZE[0]=None
    skynight(moon=(28,-20),mst=.9 if night else 1.6,low='#2a4877' if night else '#4a5f94',high='#070e22' if night else '#141f48',stars=1.3)
    fl=earth('#8f7450','#b8996c','#6d6440',.0,1.2); grid(-9,9,-9,7,200,160,lambda X,Y:(fbm(X*.9,Y*.9,5,5)-.5)*.05,fl); a_=fabric('#28406e'); b_=fabric('#7a2a44'); c_=fabric('#e6dcc4'); gd=simple('#d2a138',.28,.95); wd=ashlar('#7a5232',.5,9,.014,.45,var=.15)
    # paredes de cortinas y tablas
    for i in range(9): x=-7.2+1.8*i; linen(x-.88,4.6,x+.88,4.6,4.3,(a_,c_,b_)[i%3]); lathe([(.08,0),(.08,4.5)],(x-.9,4.45,0),gd,14)
    for s in (-1,1): [linen(s*6.6,-3+1.8*i,s*6.6,-1.3+1.8*i,4.3,(c_,a_,b_)[i%3]) for i in range(5)]
    grid(-7,7,-3,5,120,80,lambda X,Y:4.45-.22*np.sin(np.pi*(X+7)/2.33)**2+.02*np.sin(Y*9),fabric('#8a5a3a'),'tent')
    arkmodel((2.65,3.35,.42),-6,.95); box((2.65,3.35,.20),(2.4,1.5,.4),wd,.03); mark('arca',(2.65,3.3,1.5)); light('POINT',(2.65,2.4,2.3),e=60,col=(1,.84,.52),size=.3)
    # lámpara de Dios
    lathe([(.24,0),(.26,.05),(.06,.12),(.04,.6),(.07,.66),(.035,.72),(.035,1.25),(.10,1.32),(.13,1.38)],(.85,2.5,0),gd,30)
    for k,(q,hh) in enumerate(((.16,1.34),(.32,1.34),(.48,1.34))):
        for s in (-1,1):
            V=[];F=[]
            for i in range(20):
                t=i/19*math.pi/2; p_=(s*q*math.sin(t),0,1.34-q*1.25*math.cos(t))
                for j in range(8): b=j/8*6.283; V.append((.85+p_[0]+.018*math.cos(b)*math.cos(t),2.5+.018*math.sin(b),p_[2]+.018*math.cos(b)*math.sin(t)))
            F=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(19) for j in range(8)]; mesh('br',V,F,gd); lathe([(.001,0),(.035,0),(.05,.05),(.001,.05)],(.85+s*q,2.5,1.34),gd,14); flame((.85+s*q,2.5,1.39),.15,4)
    flame((.85,2.5,1.42),.17,8); light('POINT',(.85,2.0,1.95),e=90 if night else 70,col=(1,.68,.34),size=.2); mark('lampara',(.85,2.5,1.5))
    # Samuel se incorpora en su lecho
    box((-1.45,.65,.10),(2.0,.95,.14),fabric('#c9b48c'),.05); o=grid(-1.0,.6,-.52,.52,50,40,lambda X,Y:.03+.10*np.exp(-(Y/.36)**4)+.012*np.sin(X*14+Y*6),fabric('#5a4a6a'),'manta'); o.data.transform(Matrix.Translation((-1.0,.65,.17))); boulder((-2.3,.65,.24),(.20,.32,.10),fabric('#e6dcc4'),4,0,5,.3)
    who('childsit',-1.75,.60,16,.17,0,1.12,tunic='#efe6d0',haircol='#3a2416',tone='#b07c54',hd=.95); mark('samuel',(-1.75,.6,1.0)); light('AREA',(-3.6,-.8,4.2),(-1.7,.6,.6),70 if night else 110,(.86,.92,1),.8); mark('luz',(-3.0,.5,4.2))
    # Elí al fondo
    box((-4.55,2.5,.25),(1.9,.95,.5),wd,.04); acostado('sleep' if False else 'manA',-4.55,2.5,.52,90,7,1,.14,haircol='#cfc8bc',aba='#4a5a48'); 
    jar(4.75,2.2,0,1.0); jar(-3.1,3.4,0,.9,'#8a6a4a'); lampobj((-5.9,3.6,1.5),2,True,14); box((-5.9,3.75,1.45),(.4,.3,.06),wd,.01)
    light('AREA',(0,-6.5,3.4),(0,.6,.8),60 if night else 100,(.80,.84,1),3)
    cam((0,-7.4,1.5),(-.05,0,1.28),41,8.4,6.3)
def lazaro3(night=False):
    reset(); HAZE[0]=HZ(night,'#c6cbc9',a=220,s=.66)
    if night: w=dusk(-60); HAZE[0]=('#8a7080',220,.62,.6)
    else: w,*_=skyday(elev=34,rot=-128,cloud=.5,sun=5,scol=(1,.88,.66),seed=6.9)
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.28+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-34,34,-9,60,420,380,h,earth('#8d7650','#b8a070','#66743a',.35,.7)); z=seat(h); rocks(130,(-9,9,-5,3),h,rock('#8d7f6c','#c0b096',1.1,.15),(.03,.24),5); grass(2300,(-11,11,-6,12),h,'#74803a',.15,5,col2='#b5a65c'); cx,cz=2.05,1.02
    def f(X,Z): d=np.sqrt(((X-cx)/.74)**2+((Z-cz)/1.10)**2); o=1/(1+np.exp((d-1)*26)); return (fbm(X*.7,Z*.7,21,7)-.5)*1.4+(fbm(X*3,Z*3,22,5,True)-.5)*.22-.5*(Z/5)+.9*np.clip((-1.0-X)/1.6,0,2)**1.6+o*3.4
    wall(-2.8,9.5,-.3,6.5,f,rock('#857258','#bfa782',.8,.3),600,380,2.9); box((cx,9.0,1.2),(7,.3,6),simple('#0e0a08',.95),0); o=lathe([(.001,-.17),(1.0,-.17),(1.08,-.12),(1.08,.12),(1.0,.17),(.001,.17)],(0,0,0),rock('#93836c','#c4b494',1.6,.12),60); o.data.transform(Matrix.Translation((3.85,1.75,1.04))@Matrix.Rotation(.10,4,'Z')@Matrix.Rotation(1.5708-.10,4,'X'))
    # Lázaro envuelto en vendas
    e=who('jfold',cx,2.15,-14,z(cx,2.1),0,tunic='#eae0c8',belt='#d8ccb0',haircol='#2a1a10',tone='#b88a68',hd=.7); bpy.context.view_layer.update(); vm_=fabric('#efe6d2',weave=.8); ATT[0]=e['ii']; r=np.random.RandomState(3)
    for i in range(15): q=.34+.075*i; rr=(.245 if q<.9 else .225 if q<1.2 else .25); o=lathe([(rr,-.03),(rr+.012,0),(rr,.03)],(0,0,0),vm_,40); o.data.transform(e.matrix_world@Matrix.Translation((0,.02,q))@Matrix.Rotation(r.uniform(-.16,.16),4,'Y')@Matrix.Rotation(r.uniform(-.12,.12),4,'X')@Matrix.Diagonal((1,.86,1,1)))
    ATT[0]=None; light('AREA',(cx-1.4,-.6,3.4),(cx,2.1,1.2),70,(1,.95,.84),.7); mark('lazaro',(cx,2.1,1.6))
    who('raise' if False else 'orator',-1.05,.10,74,z(-1,.1),0,**JES); mark('jesus',(-1.05,.1,1.6))
    who('womkneel',-.05,-.45,120,z(0,-.4),0,tunic='#8f6a78',veil='#8a6270'); who('womA',.55,1.25,140,z(.5,1.2),1,tunic='#c9b48c',veil='#4f6a94') 
    for i,(n,x,y,rz,k) in enumerate((('manB',-2.35,.55,104,3),('manC',-3.1,-.2,100,7),('raise',-3.65,.9,98,5),('womA',-2.75,1.55,110,4),('publican',-4.4,.2,96,9),('manA',-4.9,1.3,96,2),('raise',4.35,-.15,150,6),('manC',5.1,.6,140,1),('womkneelb',3.45,-.55,160,2))): who(n,x,y,rz,z(x,y),k)
    olivo(-6.7,4.2,z(-6.7,4.2),1.15,4); hm=lambda X,Y:-4+fbm(X*.012+4,Y*.012,5,8)**1.5*40*np.clip((Y-60)/60,0,1); grid(-260,200,56,300,240,140,hm,earth('#8a7650','#a8925f','#66703c',.4,.05)); cs=[plaster('#cdb48a'),plaster('#b99e72')]; [box((x,y,s*.4),(s,s,s*.85),cs[i%2],0,r.uniform(-9,9)) for i in range(26) for x,y,s in [(r.uniform(-40,-10),r.uniform(48,70),r.uniform(3.4,5.4))]]
    if night: torchpole(-1.95,1.25,z(-1.9,1.2),1.8,110); torchpole(1.05,1.75,z(1,1.7),1.8,90); light('AREA',(-2,-7,3.6),(0,0,1),130,(1,.8,.6),3)
    else: light('AREA',(-3,-7,3.6),(0,0,1),240,(1,.93,.82),4)
    cam((0,-8.6,1.55),(.05,0,1.40),41,9.0,6.3)
def emaus3(night=False):
    reset(); HAZE[0]=('#c98a78' if not night else '#6a5570',240,.62,.6)
    if night: w=dusk(-10); 
    else: w,*_=skyday(elev=7,rot=-10,cloud=.6,cs=.8,sun=3.4,scol=(1,.66,.36),grad=[(0,'#ffb872'),(.09,'#f09a72'),(.30,'#a88aa8'),(.6,'#5a6aa0'),(1,'#34487e')],ccol='#ffc49a',cdark='#8a6a86',seed=7.9); glow(w,(-.17,1,.09),'#ffd08a',20,.7)
    mark('sol',(-170,1000,90)); h=lambda X,Y:(fbm(X*.2+5,Y*.2,3,6)-.5)*.9*np.clip(abs(X-.2-1.2*np.sin(Y*.10))/2.2-.5,0,1)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.06+np.clip((Y-12)/40,0,1)*2.2*np.sin(X*.06+1)**2; mt=earth('#a08458','#c9ad7a','#6f7a3a',.36,.7); grid(-46,46,-9,110,460,520,h,mt); z=seat(h); pt_=earth('#b89a6c','#d8be90','#8a7a4a',.0,1.4)
    V=[];F=[]; n=120
    for i in range(n): y=-8+i*.95; cx=.2+1.2*math.sin(y*.10); ww=1.35; V+=[(cx-ww,y,z(cx-ww,y)+.045),(cx,y,z(cx,y)+.06),(cx+ww,y,z(cx+ww,y)+.045)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(n-1) for a in (0,1)]; mesh('senda',V,F,pt_); rocks(150,(-10,10,-5,12),h,rock('#84786a','#b9ab96',1.1,.15),(.04,.3),5); grass(3000,(-12,12,-6,14),h,'#7f7f3c',.17,5,col2='#c9ae5c',mask=None)
    J_=who('walk',.10,.05,8,z(.1,0)+.05,0,tunic='#e9e2d0',aba='#e2d6bc',belt='#6b4a30',haircol='#2e1c10',tone='#ad7a54',hd=.95); mark('jesus',(.1,0,1.6)); e=who('walk',-.85,.15,26,z(-.8,.1)+.05,2,tunic='#b99a68',aba='#4f6078',belt='#4a2f1c',haircol='#3a2416',hd=.95); staff(e,'R',1.75); who('orator',1.05,.10,-24,z(1,.1)+.05,1,tunic='#c9b48c',aba='#7a4a34',belt='#3a2a1c',haircol='#6a5a4a',tone='#a06c48',hd=.95)
    olivo(-5.9,2.6,z(-5.9,2.6)-.1,1.2,5); olivo(4.7,2.4,z(4.7,2.4)-.1,1.2,9); olivo(-7.5,8,z(-7.5,8),1.3,3,.6); olivo(8,9.5,z(8,9.5),1.3,7,.6); [olivo(x,y,z(x,y),1.3,int(abs(x)),.35) for x,y in ((-12,17),(12,19),(-5.5,24))]
    cs=[plaster('#cdb48a'),plaster('#b99e72')]; r=np.random.RandomState(4)
    for i in range(34): x,y=r.uniform(-4,34),r.uniform(82,104); s=r.uniform(3.6,6); zz=z(x,y); box((x,y,zz+s*.35),(s,s,s*.85),cs[i%2],0,r.uniform(-9,9)); (box((x,y-s*.52,zz+s*.35),(.6,.12,.8),simple('#000000',1,0,'#ffb45a',5),0) if i%2 else None)
    hm=lambda X,Y:-3+fbm(X*.012+4,Y*.012,5,8)**1.4*36*np.clip((Y-120)/70,0,1); grid(-340,340,110,460,360,200,hm,earth('#8a7650','#a8925f','#66703c',.4,.04))
    light('AREA',(-1.5,-7,3.4),(0,0,1),560 if not night else 330,(1,.88,.74),3); 
    cam((0,-8.0,1.5),(0,0,1.36),42,8.4,6.3)
