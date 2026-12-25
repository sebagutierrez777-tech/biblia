from sc5 import *
def sermon(night=False):
    reset(); HAZE[0]=('#b8c6d6' if not night else '#1a2a4e',230,.6,.7 if not night else .5)
    if night: skynight(moon=(44,-130),mst=1.3,low='#2a4877',high='#070e22')
    else: skyday(elev=30,rot=-124,st=.12,cloud=.4,sun=5.2,scol=(1,.86,.62),seed=9.3)
    fl=ashlar('#bba47c',1.2,.9,.014,.5,axis='xy',var=.12); grid(-24,24,-9,40,420,420,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); A=ashlar('#cbb288',1.1,.46,.014,.52,var=.12); B=ashlar('#d6c098',1.3,.55,.012,.55); C=plaster('#d9c7a2'); wd=ashlar('#4f3320',.22,9,.012,.4,var=.12)
    for i in range(5): box((0,3.2+i*.36,.11+.2*i),(9.4-.5*i,3.2,.22),A,.02)
    box((0,7.6,3.7),(15,2.4,7.4),B,.05); box((0,6.38,2.6),(1.9,.12,3.2),wd,.02); box((0,6.3,4.35),(2.6,.35,.35),A,.03); [box((s*1.12,6.32,2.6),(.32,.3,3.3),A,.03) for s in (-1,1)]; [box((x,6.38,5.6),(.7,.08,1.1),simple('#140e0a',.9),0) for x in (-4,-2,2,4)]; [box((x,6.33,4.98),(.95,.2,.12),A,.02) for x in (-4,-2,2,4)]
    house(-8.6,4.6,5,6,4.8,C,1.2,14,[(-.8,3.2,.5,.7)]); house(8.8,4.6,5,6,5.4,A,-1.2,-14,[(.8,3.6,.5,.7)])
    who('orator',-.15,2.15,-4,.62,0,tunic='#d9cdb2',aba='#35557a',belt='#6b4a30',haircol='#5a4a3a',tone='#a8754f',hd=.95)
    for i,(n,x,y,r) in enumerate([('manB',-1.35,2.75,12),('publican',1.05,2.7,-14),('manA',-2.4,2.55,18),('manC',2.1,2.6,-20),('manB',3.0,2.75,-24),('manA',-3.35,2.9,24)]): who(n,x,y,r,.62 if y<2.7 else .82,i+2)
    L=[('womA',-1.55,-.55,150),('raise',-2.6,-.95,140),('manB',-3.55,-.2,125),('kneelpray',.65,-.55,-170),('manC',1.75,-1.0,-150),('womA',2.7,-.35,-140),('raise',3.6,-.9,-130),('manB',4.45,-.1,-118),('kneelpray',-.55,-.95,170),('publican',-4.5,-.65,118),('manA',-4.3,1.1,105),('womA',4.6,1.05,-108),('childA',-1.95,.35,150),('childB',1.35,.35,-155),('kneelpray',-2.75,.75,130),('womkneel',2.75,.85,-130),('orator',-5.4,.4,100),('manC',5.5,.5,-105)]
    for i,(n,x,y,r) in enumerate(L): who('manA' if n=='orator' else n,x,y,r,0,i)
    if night: brazier(-2.75,1.35,0,1.25,150); brazier(2.55,1.35,0,1.25,150); light('AREA',(0,-6,4),(0,1,1.4),120,(1,.74,.46),3)
    cam((0,-9.8,2.0),(0,1,1.72),44,11.2,6.3)
def sanedrin(night=False):
    reset(); HAZE[0]=None
    if night: skynight(mst=0,low='#24406e',high='#070e22')
    else: skyday(elev=44,rot=-104,st=.15,cloud=.3,sun=8.5,scol=(1,.88,.68),ang=.008)
    wl=ashlar('#cbb58c',1.5,.65,.012,.55,var=.1); lm=ashlar('#dccba6',9,9,0,.8,plain=True,var=.02); fl=ashlar('#b9a480',1.1,1.1,.010,.55,axis='xy',var=.12); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.24; grid(-11,11,-10,9,2,2,lambda X,Y:X*0,fl)
    box((0,7.4,3.2),(18,.5,6.4),wl,.02); box((8.4,0,3.2),(.5,18,6.4),wl,.02); [box((-8.4,y,3.2),(.5,d,6.4),wl,.02) for y,d in ((-6,4),(-1.9,1.9),(1.7,1.9),(5.6,2.6))]; box((-8.4,0,5.8),(.5,18,1.2),wl,.02); box((0,0,6.5),(18,18,.2),ashlar('#6a4a2e',.4,9,.012,.4,axis='xy'),0)
    for x in (-6.2,-3.7,3.7,6.2): column(x,5.9,5.6,.36,lm,0,'ion')
    box((0,5.9,5.95),(17,.8,.7),lm,.04); [linen(a,7.05,b,7.05,4.6,fabric(c)) for a,b,c in ((-2.9,-1.0,'#7a2a34'),(1.0,2.9,'#7a2a34'),(-1.0,1.0,'#28406e'))]
    # hemiciclo de bancas
    for rr,zz in ((4.2,.42),(5.25,.84)):
        for i in range(24):
            a=math.radians(12+156*i/23); a2=math.radians(12+156*(i+.5)/23); box((rr*math.cos(a2)*1.02,1.0+rr*math.sin(a2)*.72,zz/2),(.78,.95,zz),lm,.02,math.degrees(math.atan2(math.sin(a2)*1.02,math.cos(a2)*.72))+90 if False else math.degrees(a2)+90)
    k=0
    for rr,zz,N in ((4.05,.42,9),(5.1,.84,10)):
        for i in range(N):
            a=math.radians(20+140*i/(N-1)); x,y=rr*math.cos(a)*1.02,1.0+rr*math.sin(a)*.72+.05; k+=1; who('sitting' if k%3 else 'sitspeak',x,y,math.degrees(a)-90,zz,k,haircol=['#8f887c','#4a433c','#b8b1a5','#2a2420'][k%4],hd=.3,aba=['#28406e','#5a2a34','#3f4a3a','#6a5a48','#4a3a5a'][k%5],tunic=['#e6ddc8','#d8ccb0'][k%2])
    who('orator',-.75,-.55,150,0,0,tunic='#d9cdb2',aba='#35557a',belt='#6b4a30',haircol='#5a4a3a',hd=.95); who('jspeak',.45,-.35,-165,0,0,tunic='#d6c49c',aba='#4f6a3a',belt='#5a3a26',haircol='#1d130c',hd=.9); who('manB',1.55,-.8,-150,0,6)
    for x,y,r in ((-3.4,-1.0,120),(3.5,-1.0,-120)): e=who('manA',x,y,r,0,3,tunic='#7a5a44',aba='#4a2a26'); staff(e,'R',2.1)
    if night: brazier(-2.35,.85,0,1.3,170,1.1); brazier(2.45,.85,0,1.3,170,1.1); light('AREA',(0,-7,4.6),(0,2,1),260,(1,.74,.46),4)
    else: light('AREA',(0,-7,4.6),(0,2,1),900,(1,.95,.86),5)
    cam((0,-9.8,2.3),(0,1,1.55),42,11,6.3)
def barco(x,y,rz,s=1,night=False,z=-.45):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(s,4); wd=ashlar('#6f4a2c',2.6,.17,.012,.35,axis='xz',var=.2); L=6.2; nu,nv=60,16; V=[];F=[]
    for i in range(nu):
        t=-1+2*i/(nu-1); w=1.75*(1-abs(t)**2.6)**.75+.02; sh=1.45+.95*abs(t)**2.4+(.35*max(0,-t)**2)
        for j in range(nv): a=math.pi*j/(nv-1); c=math.cos(a); V.append((t*L*(1-.05*math.sin(a)*abs(t)),w*np.sign(c)*abs(c)**.62,sh-(sh+.75)*math.sin(a)**.75))
    for i in range(nu-1):
        for j in range(nv-1): F.append((i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1))
    o=mesh('hull',V,F,wd); o.data.transform(M); o.modifiers.new('s','SOLIDIFY').thickness=.09*s
    dk=box((0,0,1.05),(9.6,2.7,.08),ashlar('#8a623c',2.2,.2,.01,.45,axis='xy'),.0); dk.data.transform(M); pw=rock('#5a3e28','#7a5a3c',5,.2)
    def pole(a,b,r0,r1): a,b=Vector(a),Vector(b); d=b-a; o=lathe([(r0,0),(r1,d.length)],(0,0,0),pw,14); o.data.transform(M@Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
    pole((0,0,1),(0,0,8.6),.15,.08); pole((-4.1,-.12,7.7),(4.1,-.12,7.7),.075,.075); pole((5.6,0,2.0),(7.9,0,3.9),.09,.05); [pole((-5.0,s_*1.2,2.3),(-6.4,s_*1.5,-.7),.06,.05) for s_ in(-1,1)]
    for a in ((5.9,0,2.6),(-5.9,0,3.0),(1.2,1.6,1.5),(-1.2,1.6,1.5),(1.2,-1.6,1.5),(-1.2,-1.6,1.5)): pole(a,(0,0,8.3),.018,.018)
    sl=fabric('#e4d6b6',weave=.6); nx,nz=60,44; V=[];F=[]
    for i in range(nx):
        for j in range(nz): u=-1+2*i/(nx-1); v=j/(nz-1); V.append((u*3.9*(1-.05*v),-.15-1.35*math.sin(math.pi*min(1,v*.92+.05))*(1-.55*u*u)-.04*math.sin(u*28),7.65-4.9*v+.18*u*u*v))
    for i in range(nx-1):
        for j in range(nz-1): F.append((i*nz+j,(i+1)*nz+j,(i+1)*nz+j+1,i*nz+j+1))
    o=mesh('sail',V,F,sl); o.data.transform(M); o.modifiers.new('s','SOLIDIFY').thickness=.02
    rl=ashlar('#8a623c',9,9,0,.8,plain=True); return M
def mileto(night=False):
    reset(); HAZE[0]=('#b4c2cc' if not night else '#1a2c50',420,.6,.75 if not night else .5); coast(night,-126,16,6.4); h=sand(); sea(-.42,2.6,night,'#1f6472'); z=seat(h); barco(7.6,11.5,-14,.95,night)
    hm=lambda X,Y:-10+fbm(X*.007+4,Y*.007,5,8,True)**2*62*np.clip((Y-360)/160,0,1); grid(-700,700,360,900,320,120,hm,rock('#7a6a54','#a8957a',.03,.1)); rocks(80,(-9,9,-5,2.5),h,rock(),(.03,.26),5)
    who('kneelpray',-.55,-.15,28,z(-.55,-.15),0,tunic='#d9cdb2',aba='#7b3b2c',haircol='#30211a',hd=.95)
    for n,x,y,r,k in [('kneelpray',.65,-.35,-52,8),('bowup',1.45,.35,-60,2),('kneelpray',2.15,-.45,-66,5),('bow',-1.75,-.55,66,1),('kneelpray',-2.15,.5,55,6),('womkneel',-2.95,-.2,66,3),('manC',2.75,.75,-55,7),('womA',3.5,.1,-65,4),('publican',-3.55,.85,55,9),('kneelpray',.35,1.15,-15,4),('womkneel',-.95,1.35,20,1),('manB',-4.35,.05,68,0),('manC',4.35,.85,-65,2),('bow',.75,-1.35,-80,3),('childA',-2.6,1.45,40,5)]: who(n,x,y,r,z(x,y),k)
    if night: torchpole(-1.55,1.25,z(-1.55,1.25),1.7,110); torchpole(2.3,1.5,z(2.3,1.5),1.7,110); light('AREA',(0,-6,3.6),(0,0,.8),70,(1,.76,.5),3)
    cam((0,-9.4,1.6),(.1,0,1.5),44,9.4,6.3)
def agripa(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(20,10),mst=.6,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=38,rot=-112,st=.15,cloud=.4,sun=7.5,scol=(1,.88,.68),seed=3.3,ang=.008)
    mb=ashlar('#e6ddcc',9,9,0,.85,plain=True,var=.02); rd=plaster('#8a3228'); oc=plaster('#c9973e'); f1=ashlar('#dcd2bf',1.3,1.3,.006,.7,axis='xy',var=.06); P(f1.node_tree.nodes).inputs['Roughness'].default_value=.12; grid(-12,12,-10,9,2,2,lambda X,Y:X*0,f1); dk=simple('#3a3f4a',.14)
    for i in range(-8,9):
        for j in range(-6,6):
            if (i+j)%2==0: box((i*1.3+.65,j*1.3+.65,.002),(.62,.62,.006),dk,0,45)
    for a,b in ((-12,-3.3),(3.3,12)): box(((a+b)/2,7.2,3.2),(b-a,.5,6.4),rd,0); box(((a+b)/2,6.93,.55),(b-a,.06,1.1),simple('#2f3138',.4),0); [box(((a+b)/2,6.92,q),(b-a,.06,.09),oc,.01) for q in (1.14,4.9,5.1)]
    for x in (-7.2,-3.4,3.4,7.2): column(x,5.6,5.6,.38,mb,0,'ion')
    box((0,5.6,5.98),(20,.9,.75),mb,.04); box((0,5.12,5.98),(20,.05,.3),oc,.01); box((0,0,6.6),(20,20,.3),ashlar('#7a5632',1.2,1.2,.05,.4,axis='xy'),0); [box((s*9.5,0,3.2),(.5,18,6.4),rd,0) for s in (1,)]; [box((-9.5,y,3.2),(.5,1.7,6.4),mb,.02) for y in (-7,-3.6,-.2,3.2,6.6)]
    # mar de Cesarea al fondo
    grid(-60,60,9,90,2,2,lambda X,Y:X*0-1.2,water('#2a6f88' if not night else '#0c2742',.08,1,.4,.1)); mesh('fs',[(-5000,88,-1.2),(5000,88,-1.2),(5000,8000,-1.2),(-5000,8000,-1.2)],[(0,1,2,3)],water('#2a6f88' if not night else '#0c2742',.08,.2,.4,.3),False); [box((x,8.2,.5),(.16,.16,.9),mb,.02) for x in np.arange(-3,3.1,.5)]; box((0,8.2,1.0),(6.6,.3,.12),mb,.02); barco(4,46,20,1,night,-1.2)
    # estrado
    for i in range(3): box((3.6,2.6,.10+.2*i),(4.8-.5*i,3.4-.5*i,.2),mb,.02)
    gd=simple('#c9962e',.3,.9); pr=fabric('#6a2450')
    for x in (2.75,4.35):
        box((x,2.78,1.0),(.86,.72,.10),gd,.02); box((x,2.75,1.07),(.78,.66,.08),pr,.03); box((x,3.12,1.55),(.86,.09,1.15),gd,.03); box((x,3.06,1.52),(.70,.05,.95),pr,.02); [box((x+a*.38,2.78+b*.3,.78),(.09,.09,.40),gd,.02) for a in(-1,1) for b in(-1,1)]; [box((x+a*.42,2.72,1.30),(.08,.68,.07),gd,.02) for a in(-1,1)]
    e=who('sitting',2.75,2.62,-26,.62,0,tunic='#efe6d2',aba='#6a2450',belt='#c9962e',haircol='#1d1410',hd=.9); crown(e)
    b=who('womsit',4.35,2.62,-34,.62,0,tunic='#d8c8e0',aba='#2f6a72',belt='#c9962e',haircol='#1a100a',hd=.9); crown(b)
    who('manC',5.75,2.0,-50,0,0,tunic='#f2ecdf',aba='#f2ecdf',belt='#6a2450',haircol='#a9a196'); 
    p_=who('orator',-1.15,-.1,64,0,0,tunic='#d0c2a2',aba='#7b3b2c',haircol='#30211a',hd=.95)
    c=bpy.data.collections[p_['c']]; bpy.context.view_layer.update(); w=p_.matrix_world@Vector(c['wrist.L']); ir=simple('#4a4c52',.4,.9); ATT[0]=p_['ii']
    for i in range(16):
        bm=bpy.data.meshes.new('tq'); V=[];F=[]
        for u in range(16):
            for v in range(7): a,q=u/16*6.283,v/7*6.283; V.append(((.026+.0065*math.cos(q))*math.cos(a)*1.35,(.026+.0065*math.cos(q))*math.sin(a),.0065*math.sin(q)))
        F=[(u*7+v,((u+1)%16)*7+v,((u+1)%16)*7+(v+1)%7,u*7+(v+1)%7) for u in range(16) for v in range(7)]
        o=mesh('ch',V,F,ir); o.data.transform(Matrix.Translation(w+Vector((0,0,-.05-.052*i)))@Matrix.Rotation(1.5708*(i%2),4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    ATT[0]=None
    for x,y,r,k in ((-2.75,.35,62,3),(-3.75,-.25,68,7)): e=who('manA',x,y,r,0,k,tunic='#8a2f28',aba='#5a4438'); staff(e,'R',2.25)
    for n,x,y,r,k in [('manB',1.15,3.8,-10,6),('womA',.15,4.1,0,4),('publican',-1.6,3.9,20,9),('manC',-4.7,1.8,55,2),('womA',-5.4,.9,60,1),('manB',6.6,.4,-72,5)]: who(n,x,y,r,0,k,tunic=['#efe6d2','#e2d3b0','#d8dcd8'][k%3])
    if night: brazier(-2.0,2.4,0,1.35,190,1.15); brazier(1.35,1.75,0,1.35,150,1.15); light('AREA',(0,-7,4.4),(0,1.5,1),210,(1,.76,.48),4)
    else: light('AREA',(0,-7,4.4),(0,1.5,1),330,(1,.95,.86),5)
    cam((.1,-9.4,1.9),(.1,.6,1.5),42,9.8,6.3)
def roma(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(18,20),mst=1.0,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=30,rot=-38,st=.14,cloud=.42,sun=7,scol=(1,.84,.6),seed=4.8)
    pl=plaster('#c7a877'); rd=plaster('#93402f'); oc=plaster('#c9973e'); fl=ashlar('#a5764e',.5,.25,.010,.5,axis='xy',var=.16); grid(-9,9,-9,7,2,2,lambda X,Y:X*0,fl)
    def pared(a,b,z0,z1): box(((a+b)/2,3.9,(z0+z1)/2),(b-a,.45,z1-z0),pl,.0); 
    pared(-8,-2.3,0,4.2); pared(.7,8,0,4.2); pared(-2.3,.7,0,.95); pared(-2.3,.7,3.1,4.2)
    for a,b in ((-8,-2.3),(.7,8)): box(((a+b)/2,3.66,.55),(b-a,.04,1.1),rd,0); box(((a+b)/2,3.65,1.13),(b-a,.05,.06),oc,0)
    box((-.8,3.8,.98),(3.3,.75,.1),pl,.02); [box((-3.95 if s<0 else 2.35,3.6,2.05),(1.5 if s<0 else 1.5,.05,2.1),ashlar('#4f3521',.16,9,.012,.4,var=.12),.01) for s in (-1,1)]; box((-6.6,0,2.1),(.4,12,4.2),pl,0); box((6.6,0,2.1),(.4,12,4.2),pl,0); wd=ashlar('#54371f',.3,9,.02,.4); [box((x,0,4.0),(.2,12,.24),wd,.02) for x in np.arange(-6,6.4,1.2)]; box((0,0,4.2),(14,13,.12),ashlar('#6a4a2e',.24,9,.012,.4,axis='xy'),0)
    # Roma por la ventana
    HAZE[0]=('#c2cddc' if not night else '#1e3258',300,.6,.75 if not night else .5); grid(-300,300,9,500,2,2,lambda X,Y:X*0-14,earth('#8f8a5a','#a8a070','#5f6e3a',.5,.05)); r=np.random.RandomState(5); cs=[plaster('#d6bd92'),plaster('#c9a47a'),plaster('#dccdb0')]; tr=plaster('#a5583a')
    for i in range(130):
        x,y=r.uniform(-90,80),r.uniform(34,170); w,d,hh=r.uniform(6,12),r.uniform(6,10),r.uniform(6,16); box((x,y,-14+hh/2),(w,d,hh),cs[i%3],0); o=mesh('r',[(-w*.55,-d*.55,0),(w*.55,-d*.55,0),(w*.55,d*.55,0),(-w*.55,d*.55,0),(-w*.55,0,1.8),(w*.55,0,1.8)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],tr,False); o.location=(x,y,-14+hh)
    mw=ashlar('#e6dcc8',9,9,0,.85,plain=True)
    for j in range(3): [box((-46+7*i,150,-8+9*j),(2,4,9),mw,0) for i in range(12)]; box((-7,150,-3.5+9*j),(82,4.4,1.6),mw,0)
    HAZE[0]=None
    # mesa, rollos, lámparas
    tw=ashlar('#6a4426',2,.2,.01,.5,axis='xy'); box((-2.35,.55,.74),(1.5,.85,.07),tw,.015); [box((-2.35+a*.66,.55+b*.34,.36),(.07,.07,.72),tw,.01) for a in(-1,1) for b in(-1,1)]; pa=plaster('#e6d3a6',.9)
    for i in range(4): lathe([(.001,-.19),(.032,-.19),(.032,.19),(.001,.19)],(0,0,0),pa,18).data.transform(Matrix.Translation((-2.75+i*.16,.65+.04*(i%2),.81))@Matrix.Rotation(.25*i,4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    grid(-2.35,-1.85,.25,.58,14,6,lambda X,Y:.785+.012*np.sin(X*22),pa); lampobj((-1.8,.75,.78),1.8,True,40 if night else 14)
    box((-1.15,.75,.22),(.75,.55,.42),tw,.02); p_=who('sitspeak',-1.15,.52,28,.0,0,tunic='#d0c2a2',aba='#7b3b2c',haircol='#4a3a30',hd=.95)
    e=who('manA',-4.4,1.35,50,0,3,tunic='#8a2f28',aba='#5a4438',belt='#4a3020'); staff(e,'R',2.2)
    for n,x,y,r,k in [('sitblind',.55,-.35,-62,6),('bowup',1.35,.45,-62,2),('womkneel',2.15,-.25,-70,1),('manB',2.45,1.35,-52,5),('sitblind',2.95,.35,-70,8),('womA',3.5,1.5,-58,4),('publican',4.3,.7,-68,9),('childsit',.65,-1.2,-105,2),('kneelpray',3.65,-.55,-78,7),('sitblind',-2.05,-1.15,130,3),('manC',1.35,2.35,-35,7),('sitblind',-3.35,-.55,80,0)]: who(n,x,y,r,0,k)
    if night: lampobj((4.9,2.8,1.4),1.8,True,50); box((4.9,2.95,1.36),(.5,.35,.06),tw,.01)
    light('AREA',(0,-6.2,3.4),(0,1,.9),190 if night else 520,(1,.74,.46) if night else (1,.93,.82),4)
    cam((0,-7.8,1.6),(.05,0,1.32),40,8.2,6.3)
def orando(night=False):
    aposentoalto(night,True)
