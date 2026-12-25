from sc11 import *
def cuerno(e,s=1,col='#cdb890'):
    """shofar desde la boca hacia adelante"""
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); V=[];F=[]; n,k=26,12; w=(Vector(c['wrist.L'])+Vector(c['wrist.R']))/2; b=hp+Vector((0,-.115,-.01))
    d0=(w-b); d0.normalize()
    for i in range(n):
        t=i/(n-1); p=b+Vector((0,-1,0))*(.50*t*s)+Vector((0,0,1))*(-.05*math.sin(t*2.6)+.24*max(0,t-.45)**1.5*s*1.6)+Vector((.02*math.sin(t*3),0,0)); r=.010+.036*t**1.6; a=-.9*t
        for j in range(k): q=j/k*6.283; V.append(p+Vector((r*math.cos(q),r*math.sin(q)*math.sin(a)*-1,r*math.sin(q)*math.cos(a))))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]; ATT[0]=e['ii']; o=mesh('shofar',V,F,simple(col,.35)); o.modifiers.new('s','SOLIDIFY').thickness=.005; o.data.transform(e.matrix_world); ATT[0]=None
def tea(e,lado='L',h=.7,ang=(0,0),ll=.20,luz=0):
    bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; w=e.matrix_world@(Vector(c['wrist.'+lado])+Vector((0,-.085,.0))); ATT[0]=e['ii']; o=lathe([(.018,-.28),(.022,h*.5),(.042,h*.55),(.05,h*.72),(.03,h*.74)],(0,0,0),rock('#4a3020','#6a4a30',8,.2),12); o.data.transform(Matrix.Translation(w)@Matrix.Rotation(ang[0],4,'X')@Matrix.Rotation(ang[1],4,'Y')); ATT[0]=None; q=w+Vector((math.sin(ang[1])*h*.72,-math.sin(ang[0])*h*.72,h*.72)); flame(tuple(q),ll*1.4,1,light_=False)
    if luz: light('POINT',(q.x,q.y-.15,q.z+.2),e=luz,col=(1,.58,.24),size=.12)
    return q
def ignea(desde,fza=2.2,c=('#ffc021','#f25a00')):
    m,t,n,l=nt('igneo'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; r=ramp(n,l,noise(n,l,1.6,8,.65,g,.8).outputs[0],[(.30,c[1]),(.62,c[0])]); l.new(r.outputs[0],p.inputs['Emission Color']); p.inputs['Base Color'].default_value=lin('#200800'); p.inputs['Specular IOR Level'].default_value=.1; p.inputs['Emission Strength'].default_value=fza; p.inputs['Roughness'].default_value=.6
    for o in list(bpy.context.scene.objects):
        if o in desde: continue
        if o.type in('MESH','CURVES'): o.data.materials.clear(); o.data.materials.append(m)
def bloques(P_,mat,seed=1,name='esc'):
    r=np.random.RandomState(seed)
    for (x,y,z,sx,sy,sz) in P_: o=box((0,0,0),(sx,sy,sz),mat,.03); o.data.transform(Matrix.Translation((x,y,z))@Matrix.Rotation(r.uniform(0,6.28),4,'Z')@Matrix.Rotation(r.uniform(-1,1),4,'X')@Matrix.Rotation(r.uniform(-1,1),4,'Y')); o.name=name
def jerico3(night=False):
    reset(); HAZE[0]=HZ(night,'#d0bb9c','#22335a',170,.72)
    if night: w=dusk(-34); HAZE[0]=('#9a7480',170,.65,.62)
    else: w,*_=skyday(elev=30,rot=-126,cloud=.6,sun=5,scol=(1,.86,.6),seed=6.4)
    h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.07; grid(-46,46,-9,60,420,340,h,earth('#a08058','#c8a878','#7c7a42',.08,.8)); z=seat(h); wl=ashlar('#b8986a',1.3,.6,.03,.5,var=.2); r=np.random.RandomState(7)
    Y=17
    def torre(x,s=1,inc=0,ry=0,hh=8.6):
        n0=set(bpy.context.scene.objects); box((0,0,hh/2),(3.4*s,3.4,hh),wl,.06); [box((a,-1.5,hh+.4),(.75,.5,.8),wl,.04) for a in np.arange(-1.3*s,1.4*s,1.3)]; box((0,-1.75,hh*.62),(.7,.1,1.1),simple('#1a100a',.9),0)
        for o in bpy.context.scene.objects:
            if o not in n0: o.data.transform(Matrix.Translation((x,Y,0))@Matrix.Rotation(inc,4,'X')@Matrix.Rotation(ry,4,'Y'))
    def lienzo(x0,x1,inc,ry=0,hh=6.4,dz=0):
        n0=set(bpy.context.scene.objects); L=x1-x0; box((0,0,hh/2),(L,1.6,hh),wl,.05); [box((a,-.6,hh+.35),(.75,.45,.7),wl,.04) for a in np.arange(-L/2+.6,L/2,1.35)]
        for o in bpy.context.scene.objects:
            if o not in n0: o.data.transform(Matrix.Translation(((x0+x1)/2,Y,dz))@Matrix.Rotation(inc,4,'X')@Matrix.Rotation(ry,4,'Y'))
    torre(-12,1,0); lienzo(-10.3,-6.6,.10,.03); torre(-4.9,1,.20,-.09); lienzo(-3.2,-.8,.62,.05,5.4,-.4); lienzo(-.6,2.6,.95,-.05,5.2,-.6); torre(4.6,1,.30,.14,7.4); lienzo(6.4,9.6,.24,-.05); torre(11.6,1,.06,.03)
    B=[]
    for i in range(260): x=r.normal(1.2,4.2); y=Y-2.4-abs(r.normal(0,2.2)); s=r.uniform(.3,.95); B.append((x,y,max(.1,s*.3+r.uniform(0,1.6)*math.exp(-((x-1)/4)**2)*np.clip(1-(Y-2.4-y)/3,0,1)),s*1.2,s*.8,s*.7))
    for i in range(46): x=r.normal(1.2,3.4); s=r.uniform(.25,.7); B.append((x,Y-2-r.uniform(0,3.5),r.uniform(1.2,6.5),s*1.2,s*.8,s*.7))
    bloques(B,wl,3); mark('polvo',(1.0,Y-4,1.5)); mark('polvo2',(-5,Y-3,1.5)); mark('polvo3',(7,Y-3,1.5))
    cs=[plaster('#c9a878'),plaster('#b08a60')]; [box((x,yy,s*.5),(s,s,s*1.1),cs[i%2],0,r.uniform(-8,8)) for i in range(46) for x,yy,s in [(r.uniform(-22,24),r.uniform(21,36),r.uniform(3,5.5))]]; palm3(-14,9,5.4,z(-14,9)-.1); palm3(14.5,8,5.0,z(14.5,8)-.1)
    # arca y sacerdotes
    ax,ay=-.2,1.35; zz=z(ax,ay); arkmodel((ax,ay,zz+1.02),0,.95); mark('arca',(ax,ay,zz+1.5)); T=dict(tunic='#f0eadb',aba='#2f4f86',belt='#c9962e')
    for x,y in ((-1.35,.95),(1.0,.95),(-1.35,1.78),(1.0,1.78)): who('manA',ax+x+.15,ay+y-1.35,176,z(ax+x,ay+y-1.3),int(abs(x*10)),**{**T,'aba':'#e6dcc4'})
    for i,(x,y,rz) in enumerate(((-3.0,.2,-150),(-2.35,1.15,-160),(1.95,.2,152),(2.75,1.0,146),(-3.85,1.05,-146),(3.7,.15,138),(-4.6,.2,-140))): e=who('trompa',x,y,rz,z(x,y),i,tunic='#f0eadb',belt='#2f4f86'); cuerno(e,1.15)
    who('orator',.35,-.55,-158,z(.3,-.5),0,tunic='#c9b48c',aba='#7a3a2a',belt='#4a2f1c',haircol='#3a2c22',tone='#a06c48',hd=.95)
    for i in range(12): x,y=-7.6+1.4*i+r.uniform(-.2,.2),3.6+r.uniform(0,3.2); (guerrero(x,y,z(x,y),180+r.uniform(-14,14),1,i,'#8d9096',lo=True,escudo=i%2==0,grebas=False) if i%2 else who('raise',x,y,180+r.uniform(-14,14),z(x,y),i,lo=True))
    if night: torchpole(-1.95,-.1,z(-1.9,-.1),1.9,120); torchpole(2.95,-.35,z(2.9,-.3),1.9,120); light('AREA',(0,-7,3.8),(0,0,1),150,(1,.8,.58),3)
    else: light('AREA',(-2,-7,3.8),(0,0,1),260,(1,.93,.8),4)
    cam((0,-8.8,1.9),(0,0,1.86),38,9.8,6.3)
def rahab3(night=False):
    reset(); HAZE[0]=HZ(True,n='#22365e',a=220,s=.55)
    w=skynight(moon=(34,-128),mst=1.25 if night else 2.1,low='#2a4877' if night else '#4a5f94',high='#070e22' if night else '#121d44',stars=1.4,cloud=.2); moon(w,(-.36,1,.20),.99986,5); glow(w,(-.36,1,.20),'#a9c4f2',300,.6); mark('luna',(-360,1000,200))
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.30+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-46,46,-9,90,420,400,h,earth('#6f6248','#a3916a','#5f6a38',.2,.8)); z=seat(h); rocks(140,(-10,10,-5,2.4),h,rock('#7c7468','#b5ab98',1.1,.25),(.04,.3),5); grass(1100,(-10,10,-5,2),h,'#6f7a40',.15,5)
    wl=ashlar('#a88a62',1.15,.52,.028,.5,var=.2); wx=1.15; Y=2.6
    box((4.9,Y+.6,4.2),(6.4,1.4,9),wl,.05); box((-1.55,Y+.6,4.2),(4.3,1.4,9),wl,.05); box((wx,Y+.6,1.05),(1.3,1.4,2.8),wl,.05); box((wx,Y+.6,6.4),(1.3,1.4,4.8),wl,.05); box((-4.9,Y+.4,4.4),(2.6,2.6,9.6),wl,.06)
    box((wx,Y+1.35,3.2),(1.5,.1,1.7),plaster('#c08a50'),0); wd=ashlar('#4a3220',.2,9,.012,.4,var=.15); [box((wx+s*.70,Y-.14,3.2),(.14,.20,1.7),wd,.02) for s in (-1,1)]; box((wx,Y-.14,4.08),(1.6,.22,.16),wd,.02); box((wx,Y-.16,2.42),(1.7,.36,.12),wd,.02); light('POINT',(wx,Y+.7,3.75),e=46,col=(1,.64,.3),size=.15); light('POINT',(wx,Y-.6,3.5),e=9,col=(1,.64,.3),size=.2)
    who('womA',wx+.10,Y+.36,-10,1.55,0,tunic='#b8623c',veil='#d9b25a',belt='#7a1f1a',haircol='#1d120a',tone='#a8704a',hd=.95)
    rc=simple('#c01818',.55); V=[];F=[]; pts=[]; n=60
    for i in range(n): t=i/(n-1); pts.append(Vector((wx-.32+.10*math.sin(t*7)*t,Y-.36-.25*t,2.52-2.42*t)))
    for i in range(n):
        for j in range(8): a=j/8*6.283; q=.021+.004*math.sin(i*2.2+j); V.append(pts[i]+Vector((q*math.cos(a),q*math.sin(a),0)))
    F=[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(n-1) for j in range(8)]; o=mesh('cordon',V,F,rc); lathe([(.001,-.05),(.055,-.03),(.055,.03),(.001,.05)],(wx-.32,Y-.36,2.54),rc,14); mark('cordon',(wx-.3,Y-.4,1.5))
    who('raise',wx-.36,Y-1.02,176,z(1,1.5),0,tunic='#8a7a58',belt='#3a2a1c',haircol='#1d130c',hd=.95); who('jspeak',-.75,1.0,128,z(-.7,1),1,tunic='#7a6a4e',aba='#4a4a3a',belt='#3a2a1c',haircol='#2a1a10',tone='#9a6440',hd=.95)
    palm3(-6.6,.2,4.0,z(-6.6,.2)-.1); arbusto(3.6,1.35,z(3.6,1.3),.9,4,'#55683a','#8a9a5a'); arbusto(-2.75,1.5,z(-2.7,1.5),.7,7,'#55683a','#8a9a5a'); hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8,True)**1.4*46*np.clip((Y-70)/90,0,1); grid(-320,100,60,440,300,200,hm,rock('#5f5a50','#8f8a78',.04,.14))
    torchpole(4.6,1.35,z(4.6,1.3),2.6,90); light('AREA',(-3,-7,4.2),(.3,1,1.6),190 if night else 330,(.72,.84,1),3); light('AREA',(2.5,-5,2.4),(wx,Y,2),70,(1,.76,.5),2)
    cam((.1,-8.4,1.9),(.1,0,1.98),40,9.6,6.3)
def trescientos3(night=False):
    reset(); HAZE[0]=HZ(True,n='#1f3058',a=220,s=.55)
    w=skynight(moon=(24,-130),mst=.75 if night else 1.5,low='#2a4877' if night else '#4a5a8c',high='#060b1c' if night else '#121b40',stars=1.6,milky=.7)
    h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.45+(fbm(X*1.5,Y*1.5,7,4)-.5)*.10-np.clip((Y-2.6)/12,0,1)**.85*3.6+np.clip((Y-52)/26,0,1)**1.2*4.5; grid(-60,60,-9,130,460,520,h,earth('#6a5f42','#9a8a60','#5a6a34',.4,.8)); z=seat(h); rocks(140,(-10,10,-5,2.6),h,rock('#6f685c','#a39a88',1.1,.25),(.04,.3),5); grass(1700,(-11,11,-5,4),h,'#6a7438',.16,5); r=np.random.RandomState(3)
    ms=[fabric(c,weave=.8) for c in ('#7a5f42','#4f3f30','#93785a')]
    for i in range(22): x,y=-26+5.2*(i%11)+r.uniform(-1,1),19+9*(i//11)+r.uniform(-2,2); tent(x,y,r.uniform(-16,16),ms[i%3],z(x,y),1.05)
    for i in range(7): x,y=-16+5.4*i,22+r.uniform(-3,3); light('POINT',(x,y,z(x,y)+1),e=700,col=(1,.5,.2),size=.3); flame((x,y-1.5,z(x,y-1.5)+.05),1.0,1,light_=False)
    for i in range(18): x,y=r.uniform(-15,15),r.uniform(14,20); who(('walk','raise','walk')[i%3],x,y,r.uniform(-180,180),z(x,y),i,lo=True); 
    fiera('camello',-7.5,16,z(-7.5,16),80,1,.9); fiera('camello',7.0,17,z(7,17),-70,1,-.9)
    # anillo de teas en las lomas
    for i in range(34): a=-1.0+2.0*i/33; x,y=34*math.sin(a*1.3),46+16*math.cos(a*1.3)-8; flame((x,y,z(x,y)+1.6),.95,1,light_=False)
    e=who('trompa',-.35,.15,172,z(-.3,.1),0,tunic='#c9b48c',belt='#7a2f28',haircol='#2a1a10',tone='#a06c48',hd=.95); cuerno(e,1.25)
    for i,(n,x,y,rz) in enumerate((('raise',-1.55,.45,164),('raise',.85,.35,-168),('trompa',1.95,.55,-158),('raise',-2.75,.25,156),('trompa',-3.85,.75,150),('raise',3.05,.25,-154),('raise',4.2,.75,-150),('raise',-4.9,.35,146),('trompa',5.2,.3,-146),('raise',-.95,1.75,172),('raise',1.6,1.75,-170))):
        e=who(n,x,y,rz,z(x,y),i+2,tunic=['#b89a68','#8a6a42','#7a5a44','#c9b083'][i%4]); (cuerno(e,1.15) if n=='trompa' else tea(e,'L',.62,(0,0),.24,16 if i<7 else 0))
    cl=plaster('#a5633a'); [boulder((x+r.normal(0,.12),y+r.normal(0,.1),z(x,y)+.03),(.08,.06,.02),cl,i,0,3,.5) for i in range(26) for x,y in [((-2.2,-.5),(.3,-.65),(2.6,-.4),(-.9,-.4))[i%4]]]; jar(-1.15,-.55,z(-1.1,-.5),.5)
    light('AREA',(-2,-7,4),(0,0,1.2),230 if night else 480,(.80,.88,1),3); light('AREA',(2,-6,2.2),(0,.4,1.2),170,(1,.68,.36),2.4); light('AREA',(0,8,16),(0,22,-2),2600 if night else 5200,(.7,.82,1),9)
    cam((0,-8.8,3.7),(0,0,1.75),40,9.2,6.3)
def carmelo3(night=False):
    reset(); HAZE[0]=HZ(night,'#b3b9bd','#1d2b4c',260,.66)
    if night: w,*_=skyday(elev=14,rot=-136,cloud=.96,cs=.7,sun=1.5,scol=(.6,.72,1),grad=[(0,'#3f4a70'),(.14,'#1c2648'),(1,'#060a18')],ccol='#343f60',cdark='#0a1020',seed=3.1,cloudst=.85)
    else: w,*_=skyday(elev=24,rot=-128,cloud=.95,cs=.7,sun=3.6,scol=(1,.84,.6),grad=[(0,'#c9b8a4'),(.12,'#8f96a0'),(.4,'#4f5c6e'),(1,'#27303f')],ccol='#8f959c',cdark='#30363f',seed=3.1,cloudst=.85)
    e=earth('#7d6a48','#aa9668','#6f7a3a',.30,.8); h=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.09-np.clip((Y-6)/14,0,1)**1.1*14; grid(-46,46,-9,60,440,420,h,e); z=seat(h); rocks(130,(-10,10,-5,6),h,rock('#7c7468','#b5ab98',1.1,.25),(.04,.3),5); grass(1200,(-11,11,-5,6),h,'#7a8040',.14,5)
    grid(-500,500,56,900,2,2,lambda X,Y:X*0-15,water('#3f6a7c' if not night else '#16283f',.08,.3,.4,.2)); hm=lambda X,Y:-24+fbm(X*.012+4,Y*.012,5,8)**1.4*50*np.clip((abs(X)-60)/90,0,1)*np.clip((Y-60)/60,0,1); grid(-340,340,56,420,360,180,hm,earth('#7a7050','#a09468','#66703c',.4,.05))
    ax,ay=.15,1.15; st=rock('#8a8074','#c0b6a4',1.6,.22); zz=z(ax,ay)
    for i in range(12): q=i%4; c=i//4; boulder((ax-.75+.5*q+.1*(c%2),ay+.1*(-1)**i,zz+.18+.34*c),(.31,.52,.22),st,i+3,0,4,.35)
    [lathe([(.05,-.8),(.045,.8)],(0,0,0),rock('#3a2618','#5a3a24',6,.2),10).data.transform(Matrix.Translation((ax+(-.55+.22*q),ay,zz+1.14+.06*(q%2)))@Matrix.Rotation(1.5708,4,'X' if q%2 else 'Y')) for q in range(6)]
    # zanja con agua
    V=[];F=[];n=60
    for i in range(n): a=6.283*i/n; V+=[(ax+1.30*math.cos(a),ay+1.02*math.sin(a),zz+.055),(ax+1.62*math.cos(a),ay+1.28*math.sin(a),zz+.055)]
    F=[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)]; mesh('zanja',V,F,water('#5a7a84',.04,4,.4,.03)); rocks(60,(ax-1.75,ax+1.75,ay-1.45,ay-1.25),h,st,(.05,.13),8); [jar(ax+x,ay+y,z(ax+x,ay+y),.85,'#a5633a') for x,y in ((2.25,-.35),(2.65,.05),(-2.1,.45))]
    # fuego de Jehová
    n0=set(bpy.context.scene.objects); pillar(ax,ay,13,.26,1.2,'#301000',4,.55,('#ff8a08',.8),1.5,zz+.9,1.6); light('POINT',(ax,ay-1.0,zz+2.4),e=900 if night else 620,col=(1,.56,.2),size=.6); light('POINT',(ax,ay+1.6,zz+3),e=500,col=(1,.55,.2),size=.6); mark('fuegoc',(ax,ay,zz+1.2)); mark('cielo',(ax,ay,zz+8))
    r=np.random.RandomState(2); [flame((ax+r.uniform(-.85,.85),ay-.4,zz+1.0+r.uniform(0,.35)),r.uniform(.6,1.1),1,light_=False) for i in range(13)]
    who('raise',-1.95,-.20,150,z(-1.9,-.2),0,tunic='#a08a62',belt='#4a2f1c',haircol='#8f887c',tone='#9a6440',hd=.95) if False else who('abram',-2.05,-.15,58,z(-2,-.1),0,tunic='#b09a70',aba='#5a4636',belt='#4a2f1c',haircol='#8f887c',tone='#9a6440',hd=.95)
    for i,(n,x,y,rz,k) in enumerate([('bow',2.05,-1.05,-122,1),('bow',3.1,-.5,-112,3),('bow',3.4,.75,-104,5),('kneelpray',4.3,.0,-104,4),('bow',4.6,1.35,-100,2),('womkneelb',2.95,1.6,-108,1),('bow',-3.55,.35,96,4),('kneelpray',-3.95,-.65,82,8),('bow',-4.8,.6,86,1),('womkneelb',-3.1,1.6,100,2),('manC',5.4,.4,-98,7),('raise',5.5,1.9,-98,6),('bow',.95,-1.25,170,5)]): who(n,x,y,rz,z(x,y),k)
    for i in range(12): x,y=(-7.5+.7*i if i<5 else 3.8+.7*(i-5)),4.2+r.uniform(0,1.6); who(('raise','manA','publican')[i%3],x,y,(-1 if x>0 else 1)*60,z(x,y),i,lo=True,tunic='#7a2f36' if i>=5 else None or '#c9b48c')
    light('AREA',(0,-7,3.6),(0,0,.9),90 if night else 200,(.86,.9,1),4)
    cam((.15,-9.0,1.75),(.15,0,1.75),40,9.8,6.3)
def carros3(night=False):
    reset(); HAZE[0]=HZ(night,'#c9b6a8','#232f52',330,.62)
    if night: w=skynight(moon=(24,-130),mst=.8,low='#33456e',high='#070c1e',stars=1.3)
    else: w,*_=skyday(elev=13,rot=-60,cloud=.6,sun=3.6,scol=(1,.74,.5),grad=[(0,'#ffca98'),(.10,'#e8b09a'),(.34,'#93a2c2'),(1,'#435c92')],ccol='#ffd8bc',cdark='#9a8796',seed=5.7)
    glow(w,(0,1,.12),'#ffb066',8,.35 if night else .30)
    hv=lambda X,Y:-9+fbm(X*.02,Y*.02,3,6)*3+34*np.exp(-(((X-24)/46)**2+((Y-118)/40)**2))+30*np.exp(-(((X+44)/40)**2+((Y-124)/38)**2))+18*np.exp(-(((X-86)/40)**2+((Y-130)/50)**2)); grid(-260,260,5.5,400,560,520,hv,earth('#7a6a48','#a3905f','#5f7038',.45,.12)); z2=lambda x,y:float(hv(np.array(float(x)),np.array(float(y))))
    # azotea / muralla de Dotán
    wl=ashlar('#b89a6c',.9,.42,.02,.5,var=.16); fl=ashlar('#a08258',.7,.5,.016,.5,axis='xy',var=.12); box((0,-1.6,-.5),(18,8.4,1.0),fl,.02); box((0,2.55,.38),(18,.55,.78),wl,.04); [box((x,2.55,1.0),(.85,.55,.52),wl,.04) for x in np.arange(-8.4,8.6,1.75)]; box((-7.2,1,2.2),(3.2,4.4,4.6),wl,.05); box((7.6,.8,1.9),(3.2,4.4,3.9),wl,.05)
    # ejército sirio en el valle
    r=np.random.RandomState(5)
    for i in range(26): x,y=r.uniform(-30,30),r.uniform(30,54); guerrero(x,y,z2(x,y),180+r.uniform(-20,20),1.15,i,'#6f747c',tun='#4a3a30',lo=True,escudo=i%2==0,grebas=False)
    # carros y caballos de fuego en los montes
    P_=[(9,76,-34),(23,82,-60),(37,78,40),(30,98,-50),(12,96,60),(-14,84,40),(-27,80,-46),(-40,88,38),(-26,100,55),(-50,98,-40),(50,92,46),(-3,100,-40)]
    n0=set(bpy.context.scene.objects)
    for i,(x,y,rz) in enumerate(P_): carro(x,y,z2(x,y),rz,3.3,paso=.8 if i%2 else -.7,k=i,gente=False); mark('carro',(x,y,z2(x,y)+2.4))
    ignea(n0,.95)
    for i,(x,y,rz) in enumerate(P_[:12:2]): light('POINT',(x,y-3,z2(x,y)+5),e=5200,col=(1,.5,.18),size=1.6)
    who('jpray',-.55,.75,166,0,0,tunic='#d8cbae',aba='#5a4a3a',belt='#4a2f1c',haircol='#8f887c',tone='#9a6440',hd=.95) if False else who('abram',-.75,.75,150,0,0,tunic='#d8cbae',aba='#5a4a3a',belt='#4a2f1c',haircol='#a39a8c',tone='#a8744c',hd=.95); who('raise',.95,.95,-172,0,0,tunic='#a8855a',belt='#3a2a1c',haircol='#1d130c',tone='#9a6440',hd=.95)
    jar(-3.4,1.6,0,1.0); jar(-3.95,1.35,0,.8,'#8a6a4a'); lampobj((-5.4,.55,1.2),2.2,True,50) if False else None
    if night: brazier(3.6,1.2,0,1.2,130)
    light('AREA',(0,-7,3.4),(0,.6,1.2),120 if night else 190,(1,.84,.68),4); light('AREA',(0,9,6),(0,.8,1.4),420,(1,.62,.32),5)
    cam((0,-6.9,2.05),(0,0,1.95),38,8.0,6.3)
def elias3(night=False):
    reset(); HAZE[0]=HZ(night,'#c4b6a4','#232f52',260,.66)
    if night: w,*_=skyday(elev=10,rot=-136,cloud=.95,cs=.7,sun=1.5,scol=(.6,.72,1),grad=[(0,'#5a4a68'),(.14,'#232c54'),(1,'#060a18')],ccol='#3c4468',cdark='#0a1020',seed=8.3,cloudst=.85)
    else: w,*_=skyday(elev=22,rot=-128,cloud=.95,cs=.7,sun=4,scol=(1,.84,.6),grad=[(0,'#e2c4a0'),(.12,'#a8a0a4'),(.4,'#5f6f8a'),(1,'#33425f')],ccol='#a8a4a6',cdark='#454c5c',seed=8.3,cloudst=.85)
    sd=(.26,1,.30); glow(w,sd,'#ffcf8a',18,.8); f=lambda X,Y:(fbm(X*.3+5,Y*.3,3,6)-.5)*.35-1.0*np.exp(-((Y-9.5-1.2*np.sin(X*.18))/2.6)**2)+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-50,50,-9,70,440,420,f,earth('#8a7450','#b89f70','#66763a',.35,.7)); z=seat(f); grid(-60,60,5,15,400,120,lambda X,Y:-.40+(fbm(X*.6,Y*1.5,4,5)-.5)*.05,water('#3f6f68' if not night else '#1a3048',.05,2.2,.4,.06,(1,2,1))); rocks(130,(-10,10,-5,5),f,rock('#84786a','#b9ab96',1.1,.15),(.04,.3),5); grass(1700,(-11,11,-5,6.5),f,'#74803a',.16,5); juncos([(-6.5,6.3,-.1,.6),(-3.2,6.6,-.1,.6),(6.8,6.4,-.1,.7),(2.2,6.8,-.1,.5)],70,1.5); hm=lambda X,Y:-6+fbm(X*.012+4,Y*.012,5,8,True)**1.5*58*np.clip((Y-80)/90,0,1); grid(-320,320,60,420,360,200,hm,earth('#8a7450','#b09a6c','#7a7a4a',.15,.05))
    # carro de fuego que sube
    n0=set(bpy.context.scene.objects); M=Matrix.Translation((1.0,5.6,2.15))@Matrix.Rotation(-.27,4,'Y'); 
    carro(0,0,0,78,1.15,paso=.95,gente=False); 
    for o in bpy.context.scene.objects:
        if o not in n0 and o.type in('MESH','CURVES'): 
            if o.type=='MESH': o.data.transform(M)
            else: o.matrix_world=M
    ignea(n0,.95); q=M@(Matrix.Rotation(math.radians(78),4,'Z')@Vector((0,.72*1.15,.52*1.15))); e=who('raise',0,0,0,0,0,tunic='#c9b080',belt='#4a2f1c',haircol='#8f887c',tone='#a8744c',hd=.95); e.matrix_world=Matrix.Translation(q)@Matrix.Rotation(-.12,4,'Y')@Matrix.Rotation(math.radians(40),4,'Z'); bpy.context.view_layer.update(); mark('carro',tuple(M@Vector((-.6,0,1.2)))); mark('elias',(q.x,q.y,q.z+1.8)); mark('caballos',tuple(M@(Matrix.Rotation(math.radians(78),4,'Z')@Vector((0,-1.9,1.2)))))
    light('POINT',(1.4,4.0,3.0),e=300,col=(1,.56,.2),size=.8); light('POINT',(3.0,3.6,3.2),e=240,col=(1,.56,.2),size=.8)
    # torbellino
    for i in range(5):
        V=[];F=[];n=120
        for k in range(n): t=k/(n-1); a=t*7.5+i*1.26; r=.5+2.6*t**1.2; V+=[(2.0+r*math.cos(a),7.5+r*math.sin(a)*.6,.6+7*t),(2.0+r*1.05*math.cos(a+.10),7.5+r*1.05*math.sin(a+.10)*.6,.95+7.3*t)]
        F=[(2*k,2*k+2,2*k+3,2*k+1) for k in range(n-1)]; m,t_,nn,l=nt('pil'); p=P(nn); p.inputs['Base Color'].default_value=lin('#e8d6b8'); p.inputs['Alpha'].default_value=.13; p.inputs['Roughness'].default_value=1; p.inputs['Emission Color'].default_value=lin('#ffc890'); p.inputs['Emission Strength'].default_value=.25; mesh('pil',V,F,m)
    who('raise',-1.75,.35,158,z(-1.7,.3),0,tunic='#b89a68',belt='#5a3a24',haircol='#3a2416',tone='#a8744c',hd=.95)
    mt=fabric('#6a4a34'); o=grid(-.42,.42,-.62,.62,60,70,lambda X,Y:.05*np.sin(X*17+Y*2)+.10*np.sin(Y*3.2+.6)+.05*np.sin(X*6-Y*3),mt,'manto'); o.data.transform(Matrix.Translation((-.75,1.6,2.75))@Matrix.Rotation(.45,4,'Y')@Matrix.Rotation(1.25,4,'X'))
    for i in range(6): who(('manA','raise','publican')[i%3],-9.5+.9*i,15.5+.4*(i%2),20,z(-9+.9*i,15.5),i,lo=True)
    light('AREA',(-3,-7,3.6),(-.8,0,.9),120 if night else 220,(.92,.92,1),3)
    cam((0,-8.4,1.6),(0,0,1.86),37,10,6.3)
def nehemias3(night=False):
    reset(); HAZE[0]=HZ(night,'#cbbfa8',a=230,s=.66)
    if night: w=dusk(-34); HAZE[0]=('#9a7480',230,.62,.6)
    else: w,*_=skyday(elev=32,rot=-126,cloud=.5,sun=5,scol=(1,.87,.64),seed=7.4)
    h=lambda X,Y:(fbm(X*.25+5,Y*.25,3,6)-.5)*.35+(fbm(X*1.5,Y*1.5,7,4)-.5)*.08; grid(-46,46,-9,70,420,380,h,earth('#94794f','#bfa273','#6f7a40',.14,.8)); z=seat(h); wl=ashlar('#c2a77a',1.05,.48,.024,.5,var=.2); bl=ashlar('#cdb488',9,9,0,.8,plain=True,var=.05); r=np.random.RandomState(4); wd=simple('#5a4128',.8)
    # muro a medio levantar: hiladas de alturas distintas
    Y=4.4; hs=[3.1,3.1,2.6,2.1,1.55,1.05,1.05,1.55,2.1,2.6,3.1,3.6,3.6]
    for i,q in enumerate(hs): x=-9.6+1.6*i; box((x,Y,q/2),(1.62,1.5,q),wl,.02); [box((x-.5+.52*k,Y-.3+r.uniform(-.1,.1),q+.2),(.46,.6,.40),bl,.03,r.uniform(-8,8)) for k in range(3) if r.rand()<.42]
    box((-10.4,Y+.4,2.6),(3,3,5.4),wl,.05); box((10.9,Y+.4,2.9),(3,3,6),wl,.05)
    for x in (-3.9,-1.1,2.2,5.0): lathe([(.05,0),(.045,3.7)],(x,Y-1.35,z(x,3)),wd,8)
    for a,b,q in ((-4.2,-.8,1.45),(1.9,5.3,1.85)): box(((a+b)/2,Y-1.15,q),(b-a,.75,.07),ashlar('#7a5a38',.25,9,.012,.4,axis='xy'),.01)
    B=[]; [B.append((r.uniform(-8,8),r.uniform(1.6,3.2),.18,r.uniform(.3,.6),r.uniform(.3,.5),r.uniform(.25,.4))) for _ in range(46)]; bloques(B,bl,5); jeru(night,34,110,-60,60,-4,90,6,muro=False)
    [box((-2.35+.52*i+.1*(j%2),.95,z(-2,.9)+.16+.31*j),(.48,.36,.29),bl,.02,r.uniform(-4,4)) for j in range(2) for i in range(4-j)]
    who('orator',.15,-.15,-10,z(.1,-.1),0,tunic='#d8cbae',aba='#3f4f7a',belt='#c9962e',haircol='#3a2c22',tone='#a8744c',hd=.95); e=who('trompa',1.35,.15,-24,z(1.3,.1),1,tunic='#b9a27a',belt='#6b2f2a'); cuerno(e,1.15)
    # obreros: una mano en la obra y otra en la espada
    sw=simple('#b8bdc2',.25,.95); 
    for i,(n,x,y,rz,k,zz) in enumerate((('pull',-2.9,.55,-60,3,0),('pull',-1.45,.35,70,6,0),('pull',3.1,.75,-70,2,0),('pull',-2.6,Y-1.15,170,4,1.49),('pull',3.4,Y-1.15,-172,5,1.89),('raise',-1.3,Y-1.1,168,1,1.49),('jreach',4.6,Y-1.1,176,7,1.89),('womA',-4.4,.9,50,3,0),('manC',4.55,.15,-54,7,0),('pull',5.6,1.2,-80,9,0))):
        e=who(n,x,y,rz,zz or z(x,y),k)
        if n in('pull','jreach'):
            bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; ATT[0]=e['ii']; bz=1.02; o=box((.20,.02,bz-.30),(.018,.05,.62),sw,.006); o.data.transform(e.matrix_world); o=box((.20,.02,bz+.03),(.03,.15,.03),simple('#8a6a34',.4,.8),.004); o.data.transform(e.matrix_world); o=box((.20,.02,bz+.10),(.028,.03,.12),simple('#4a2f1c',.7),.004); o.data.transform(e.matrix_world); ATT[0]=None
            if n=='pull' and i in(0,1,2,9): w_=e.matrix_world@((Vector(c['wrist.L'])+Vector(c['wrist.R']))/2+Vector((0,-.16,0))); o=box((w_.x,w_.y,w_.z),(.42,.32,.28),bl,.03,rz); ATT[0]=None
    for x,y,rz,k in ((-5.4,-.1,34,0),(5.35,-.55,-30,1),(2.35,-.65,-14,2),(-3.95,-.75,20,3)): guerrero(x,y,z(x,y),rz,1,k,'#8d9096',escudo=k%2==0,grebas=False)
    animal('asno',-6.9,1.8,z(-6.9,1.8),70,.8,'#8a8078',.3,'#2a2420')
    if night: torchpole(-.95,.65,z(-.9,.6),1.9,120); torchpole(3.9,-.2,z(3.9,-.2),1.9,120); light('AREA',(0,-7,3.8),(0,0,1),150,(1,.8,.58),3)
    else: light('AREA',(-2,-7,3.8),(0,0,1),250,(1,.93,.8),4)
    cam((0,-8.9,1.85),(0,0,1.72),40,9.6,6.3)
