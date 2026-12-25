from sc17 import *
def trigal(z,n,x0,x1,y0,y1,hh0=.75,col='#d8b050',seed=6):
    r=np.random.RandomState(seed); V=[];F=[]
    for i in range(n): x,y=r.uniform(x0,x1),r.uniform(y0,y1); zz=z(x,y); hh=r.uniform(.85,1.15)*hh0; a,b=r.normal(0,.07,2); i0=len(V); V+=[(x-.008,y,zz),(x+.008,y,zz),(x+a,y+b,zz+hh),(x+a-.024,y+b,zz+hh-.02),(x+a+.024,y+b,zz+hh-.02),(x+a*1.4,y+b*1.4,zz+hh+.17)]; F+=[(i0,i0+1,i0+2),(i0+3,i0+4,i0+5)]
    mesh('g',V,F,simple(col,.7),False)
def gavilla(x,y,z,s=1,seed=1):
    r=np.random.RandomState(seed); V=[];F=[]
    for i in range(420):
        a=r.uniform(0,6.283); q=.13*s*r.uniform(.1,1)**.5; b=a+r.normal(0,.2); p0=np.array([x+q*1.6*math.cos(b),y+q*1.6*math.sin(b),z]); p1=np.array([x+q*.6*math.cos(a),y+q*.6*math.sin(a),z+.42*s]); p2=np.array([x+q*2.3*math.cos(a),y+q*2.3*math.sin(a),z+.95*s*r.uniform(.9,1.1)]); u=np.array([.008,0,0]); i0=len(V); V+=[p0-u,p0+u,p1+u,p1-u,p2+u,p2-u,p2-u*3.2,p2+u*3.2,p2*1+np.array([0,0,.14*s])]; F+=[(i0,i0+1,i0+2,i0+3),(i0+3,i0+2,i0+4,i0+5),(i0+6,i0+7,i0+8)]
    mesh('gv',V,F,simple('#d6b058',.7),False); lathe([(.095*s,-.03),(.105*s,0),(.095*s,.03)],(x,y,z+.42*s),simple('#a8843a',.8),20)
def jordansec3(night=False):
    reset(); w=cielo(night,34,-126,.5,5.8,'#c4cfd0'); f=lambda X,Y:(fbm(X*.4,Y*.4,3,6)-.5)*.30+(fbm(X*1.7,Y*1.7,7,4)-.5)*.10+1.5*np.clip((Y-9-.6*np.sin(X*.4))/2.2,0,1)**.8+np.clip((Y-12)/40,0,1)*1.5; grid(-50,50,-9,80,440,420,f,earth('#8a7656','#b8a27c','#66763a',.12,.8)); z=seat(f); rocks(520,(-9,9,-5,9),f,rock('#7c7a74','#b9b4a8',1.3,.15),(.05,.24),5); grass(2600,(-16,16,10.6,20),f,'#6f7c38',.24,5); montes(H=58,g=.3)
    [juncos([(x,10.4,1.0,.6)],70,1.6,i) for i,x in enumerate((-6,-2.5,2.8,6.5))]; [tree((x,y,z(x,y)),5.2,3.8,5+i,leaf='#5f7a3c',leaf2='#93a75c',leaves=26000,ls=.09,tw=.5,gnarl=.4,lw=.28) for i,(x,y) in enumerate(((-11,15),(12,16),(5.5,20)))]
    # las aguas detenidas en un montón
    wt=water('#3f818a' if not night else '#2a5a7a',.12,3,.5,.05,(2.2,2.2,.4)); _p=P(wt.node_tree.nodes); _p.inputs['Emission Color'].default_value=lin('#6fc0c8' if not night else '#3f7aa8'); _p.inputs['Emission Strength'].default_value=.08; o=wall(-6,9,-.4,5.6,lambda X,Z:(fbm(X*2.6,Z*.35,11,6)-.5)*.75+(fbm(X*.5,Z*.4,5,4)-.5)*.9+(fbm(X*7,Z*1.3,9,4)-.5)*.16+1.3*np.clip((Z-3.2)/2.4,0,1)**2-.55*np.clip((1-Z),0,1)**2,wt,560,240,0); o.data.transform(Matrix.Translation((-5.4,3.2,0))@Matrix.Rotation(math.radians(66),4,'Z')); mark('aguas',(-5.0,1.2,2.6)); mark('aguas2',(-4.6,4.5,3.4))
    fm=simple('#f2f8fa',.7,0,'#dff0ff',.12); r=np.random.RandomState(4); M=Matrix.Translation((-5.4,3.2,0))@Matrix.Rotation(math.radians(66),4,'Z')
    for i in range(520): u=r.uniform(-6,9); p=M@Vector((u,-.35-abs(r.normal(0,.35)),.02+abs(r.normal(0,.13)))); q=r.uniform(.02,.075); boulder(tuple(p),(q*1.3,q,q*.8),fm,i%23,0,2,.4)
    # arca firme en medio
    ax,ay=.35,1.35; zz=z(ax,ay); arkmodel((ax,ay,zz+1.02),0,.95); mark('arca',(ax,ay,zz+1.5)); light('POINT',(ax,ay-.9,zz+2.5),e=60,col=(1,.88,.6),size=.3)
    for x,y in ((-1.2,-.40),(1.2,-.40),(-1.2,.43),(1.2,.43)): who('manA',ax+x,ay+y,4,z(ax+x,ay+y),int(abs(x*10)+y*3),tunic='#f0eadb',aba='#e6dcc4',belt='#2f4f86')
    who('jspeak',-1.75,-.10,52,z(-1.7,0),0,tunic='#c9b48c',aba='#7a3a2a',belt='#4a2f1c',haircol='#3a2c22',tone='#a06c48',hd=.95); mark('josue',(-1.75,-.1,1.7))
    # pueblo que pasa
    for i,(n,x,y,rz,k) in enumerate((('walk',2.6,.2,84,3),('womA',3.35,.55,80,1),('childB',2.95,-.45,86,2),('walk',4.2,.1,84,5),('womA',4.9,.75,82,4),('manB',2.35,2.7,70,6),('walk',3.6,2.2,80,7),('womA',4.6,2.6,76,2),('walk',5.6,1.6,82,8))): who(n,x,y,rz,z(x,y),k)
    animal('asno',5.5,.35,z(5.5,.3),84,.74,'#8d8478',.4,'#4a4038'); rebano([(3.9,-.75,84,.9,0),(4.7,-.95,80,.9,1)],f)
    for i in range(16): x,y=1.2+.62*i*.8,6.5+.6*(i%4); who(('walk','womA','manB')[i%3],x,y,84,z(x,y),i,lo=True)
    # doce piedras
    [boulder((-.95+.32*(i%5)+.16*(i//5),-.95+.02*i,z(-.5,-.9)+.13+.24*(i//5)),(.18,.17,.135),rock('#8a8074','#c0b6a4',1.6,.2),i+3,0,4,.35) for i in range(12)]; mark('piedras',(-.3,-.9,.6))
    if night: torchpole(-2.6,.9,z(-2.6,.9),1.9,140); torchpole(2.0,3.2,z(2,3.2),1.9,140)
    frente(night,250,180); cam((.1,-8.8,1.75),(.1,0,1.62),40,9.6,6.3)
def sanson3(night=False):
    reset(); HAZE[0]=HZ(night,'#d2bb96',a=70,s=.8)
    if night: w=dusk(-46); HAZE[0]=('#8a6470',70,.6,.6)
    else: w,*_=skyday(elev=48,rot=-118,cloud=.4,sun=6,scol=(1,.88,.64),seed=3.7,ang=.01)
    fl=ashlar('#a88f68',1.1,1.0,.014,.5,axis='xy',var=.14); grid(-20,20,-9,40,2,2,lambda X,Y:X*0,fl); mb=ashlar('#c9ae7e',1.4,.9,.02,.5,var=.1); rd=ashlar('#8a3a2a',9,9,0,.8,plain=True,var=.05); r=np.random.RandomState(5)
    # dos columnas de en medio, ya vencidas
    for s,a in ((-1,.13),(1,-.12)):
        n0=set(bpy.context.scene.objects); column(0,0,4.7,.36,mb,0,'ion',rd)
        for o in bpy.context.scene.objects:
            if o not in n0: o.data.transform(Matrix.Translation((s*1.12,.55,0))@Matrix.Rotation(-a,4,'Y'))
        bloques([(s*(1.0+r.uniform(-.5,.7)),.3+r.uniform(-.5,.6),.12+r.uniform(0,.15),.3,.24,.2) for _ in range(9)],mb,4+s)
    [column(x,y,4.8,.36,mb,0,'ion',rd) for x,y in ((-4.0,1.9),(4.0,1.9),(-6.8,2.2),(6.8,2.2),(-2.6,6.4),(2.6,6.4),(-5.2,6.4),(5.2,6.4))]
    # techo que se parte
    for x0,x1,ry,dz in ((-9,-1.5,.03,0),(-1.35,1.2,-.13,-.12),(1.4,9,-.03,0)):
        L=x1-x0; o=box((0,0,0),(L,4.2,.42),mb,.04); o2=box((0,-2.12,.0),(L,.06,.22),rd,.01); [k.data.transform(Matrix.Translation(((x0+x1)/2,2.4,5.02+dz))@Matrix.Rotation(ry,4,'Y')) for k in (o,o2)]
    box((0,9.5,2.7),(20,.6,5.4),plaster('#b8935f'),.02); bloques([(r.normal(0,1.9),r.uniform(-.6,2.4),r.uniform(2.3,4.6),*(r.uniform(.12,.36,3))) for _ in range(34)],mb,7); mark('polvo',(0,1,4.4)); mark('polvo2',(-1.4,.6,.6)); mark('polvo3',(1.4,.6,.6))
    # Dagón al fondo: figura de piedra con cola de pez
    box((0,7.6,.45),(1.8,1.4,.9),mb,.03); st=rock('#8a8478','#b5ad9c',1.4,.04); g=who('jfold',0,7.4,0,.95,0,1.25,tunic='#a09a8c',belt='#8a8478',haircol='#8a8478',tone='#a09a8c',hd=.2); tubo3([(.0,7.25,1.9),(0,7.1,1.4),(.15,6.95,1.05),(.5,6.9,.98),(.85,6.9,1.15)],lambda t:.42*(1-t)**.7+.05,st,16)
    e=who('cruz',0,.34,0,.0,0,1.12,tunic='#c2a878',belt='#4a2f1c',haircol='#20130b',tone='#a8744c',hd=1); mark('sanson',(0,.3,1.7)); bpy.context.view_layer.update(); c=bpy.data.collections[e['c']]; hp=Vector(c['head']); ATT[0]=e['ii']; o=tubo3([(hp.x+.098*math.cos(a),hp.y+.022+.108*math.sin(a),hp.z+.055) for a in np.linspace(0,6.283,30)],lambda t:.022,fabric('#d8ccb0'),8); o.data.transform(e.matrix_world); bz=simple('#a8742c',.3,.9)
    for sd in 'LR':
        p=e.matrix_world@Vector(c['wrist.'+sd]); lathe([(.050,-.03),(.062,0),(.050,.03)],(0,0,0),bz,20).data.transform(Matrix.Translation(p)@Matrix.Rotation(1.5708,4,'Y'))
        for k in range(9): lathe([(.022,-.005),(.028,0),(.022,.005)],(0,0,0),bz,12).data.transform(Matrix.Translation((p.x,p.y-.03,p.z-.06-.05*k))@Matrix.Rotation(1.5708*(k%2),4,'Z')@Matrix.Rotation(1.5708,4,'X'))
    ATT[0]=None
    cs=('#6a2f5a','#8a3a2a','#2f5a6a','#b8862e'); 
    for i,(n,x,y,rz,k) in enumerate((('raise',-2.35,.25,-60,3),('caido',-3.1,-.45,-50,4),('raise',2.35,.35,58,5),('manC',-3.4,.95,-64,1),('caido',3.2,-.45,52,2),('publican',3.45,1.05,60,9),('womA',-4.6,.55,-70,2),('raise',4.5,.45,66,8),('womA',5.2,1.0,62,3),('raise',-5.3,.3,-60,6),('manB',-1.9,3.6,-20,2),('raise',2.0,3.8,20,7),('womA',.9,4.2,0,1),('raise',-.7,4.5,0,9))): 
        if n=='caido': who('bow',x,y,rz,0,k,tunic='#e0d0a8',aba=cs[i%4]); continue
        e=who(n,x,y,rz,0,k,**(dict(aba=cs[i%4],tunic='#e6d8b4') if n in('manC','publican','manB') else {}))
    [who(('raise','manC','womA')[i%3],-7.5+1.05*i+(1.5 if i>5 else 0),1.2+.6*(i%3),r.uniform(-20,20),5.24,i,lo=True) for i in range(13) if abs(-7.5+1.05*i+(1.5 if i>5 else 0))>1.9]
    [brazier(x,1.1,0,1.2,190 if night else 60,1.1) for x in (-6.0,6.0)]
    light('AREA',(0,-7,3.7),(0,.3,1.4),250 if night else 300,(1,.80,.58) if night else (1,.92,.78),4); cam((0,-8.4,1.8),(0,0,2.12),38,10,6.3)
def ana3(night=False):
    reset(); HAZE[0]=HZ(night,'#cfccb8',a=240,s=.66)
    if night: w=dusk(-36); HAZE[0]=('#a07a84',240,.6,.6)
    else: w,*_=skyday(elev=32,rot=-126,cloud=.4,sun=5,scol=(1,.88,.66),seed=6.2)
    h,z=campo(earth('#94794e','#c4a872','#6f7c3a',.12,.8),amp=.12,piedras=70,hier=300); montes(H=48,g=.35)
    # tabernáculo de Silo: columnas y cortina bordada
    gd=simple('#d2a138',.3,.95); sv=simple('#c8ccd2',.3,.9); [ (lathe([(.12,0),(.12,3.6),(.17,3.68),(.17,3.86),(.08,3.9)],(x,2.7,z(x,2.7)),gd,28),box((x,2.7,z(x,2.7)+.08),(.42,.42,.18),sv,.02)) for x in (-3.0,-1.5,0,1.5,3.0)]
    li=[fabric('#2f4778',weave=.6),fabric('#6a2a62',weave=.6),fabric('#8a2f2a',weave=.6),fabric('#e6dcc4',weave=.6)]
    for i in range(8): 
        if i in (3,): continue
        linen(-3.05+.76*i,2.95,-3.05+.76*(i+1)+.03,2.95,3.65,li[i%4])
    o=grid(-3.6,3.6,-.4,8,70,70,lambda X,Y:.10*np.sin(X*2.1)**2-.35*np.clip(np.abs(X)-3.0,0,1),fabric('#6a3a2c','#8a5a44'),'tent'); o.data.transform(Matrix.Translation((0,2.9,3.92))); [linen(s*3.35,2.9,s*3.35,10.6,3.9,fabric('#8a6a4c')) for s in (-1,1)]
    light('POINT',(-.42,4.4,1.9),e=150,col=(1,.70,.36),size=.3); lx,ly=-.42,4.9; lathe([(.2,0),(.16,.05),(.03,.12),(.025,1.35),(.05,1.4)],(lx,ly,0),gd,24)
    for k in (1,2,3): tubo3([(lx+.17*k*math.cos(a),ly,1.42-.17*k*math.sin(a)) for a in np.linspace(0,3.1416,18)],lambda t:.018,gd,8)
    [flame((lx+.17*k,ly,1.44),.14,4,light_=False) for k in range(-3,4)]
    who('womkneel',-.15,.05,-28,z(0,0),0,tunic='#7f8fa8',veil='#c9b48c',belt='#5a3a24',haircol='#20130b',tone='#b07c52',hd=.95); mark('ana',(-.15,0,1.2)); light('AREA',(-1.2,-2.4,3.4),(-.15,0,.8),60,(1,.92,.76),.8)
    box((1.95,1.75,z(1.9,1.7)+.24),(.8,.6,.46),ashlar('#6a4426',2,.2,.01,.5),.03); box((1.95,2.05,z(1.9,2)+.85),(.8,.08,1.0),ashlar('#6a4426',2,.2,.01,.5),.03); e=who('sitspeak',1.95,1.42,-52,z(1.9,1.4)+.05,0,tunic='#f0eadb',aba='#2f4f86',belt='#c9962e',haircol='#c8c0b4',tone='#a8744c',hd=.95); turbante(e,'#f0eadb','#d2a138'); mark('eli',(1.95,1.4,1.7))
    altar(-3.9,1.1,z(-3.9,1.1),rock('#8a7c6a','#c0b298',1.4,.2),3); flame((-3.95,1.0,z(-3.9,1)+1.0),.55,60); flame((-3.7,1.05,z(-3.9,1)+1.0),.42,20); mark('humo',(-3.9,1.05,1.7))
    for n,x,y,rz,k in (('manC',-5.0,.8,58,3),('womA',-4.6,1.9,40,1),('manB',3.75,.85,-58,5),('womA',4.45,1.3,-52,2),('childA',4.0,.25,-60,1),('childB',4.75,.55,-56,4),('manA',3.3,2.0,-34,6)): who(n,x,y,rz,z(x,y),k)
    olivo(-7.2,3.6,z(-7.2,3.6),1.15,5); olivo(7.4,4.2,z(7.4,4.2),1.2,8); jar(.95,.25,z(.9,.2),.55); [boulder((1.25,.05,z(1.2,0)+.08),(.17,.14,.06),plaster('#c89a58'),3,0,4,.3)]
    if night: torchpole(3.0,1.6,z(3,1.6),2.0,120)
    frente(night,220,170); cam((0,-8.0,1.6),(0,0,1.52),41,8.8,6.3)
def rut3(night=False):
    reset(); w=cielo(night,26,-124,.5,7.3,'#d8c8aa',scol=(1,.84,.58)); h,z=campo(earth('#9a7c52','#cbb07c','#77783e',.18,.8),amp=.3,hier=1100); hm=montes(('#8a6c50','#b89a74','#7a744a'),.08,70)
    V=[];F=[]
    for i in range(110): y=-8+i*.55; cx=.3+.9*math.sin(y*.13)+.012*max(0,y)**1.4; V+=[(cx-1.25,y,z(cx-1.25,y)+.05),(cx,y,z(cx,y)+.06),(cx+1.25,y,z(cx+1.25,y)+.05)]
    F=[(3*i+a,3*i+a+1,3*i+a+4,3*i+a+3) for i in range(109) for a in (0,1)]; mesh('senda',V,F,earth('#c4a676','#e0c89a','#8a7a4a',.0,1.4))
    who('womA',.42,.10,-66,z(.4,.1),0,tunic='#5a5560',veil='#3f3a44',belt='#2a2024',haircol='#a39c90',tone='#a8744c',hd=.95); mark('noemi',(.42,.1,1.55)); who('womkneel',-.42,-.02,76,z(-.4,0),1,tunic='#b8663f',veil='#d9b98a',belt='#5a3a24',haircol='#1a100a',tone='#b07c52',hd=.95); mark('rut',(-.42,0,1.15)); light('AREA',(-2.2,-3.2,3.2),(0,0,1),70,(1,.86,.62),.9)
    who('womA',2.85,3.4,150,z(2.8,3.4),2,tunic='#4f7a78',veil='#8a4a3a',belt='#2a2024',haircol='#1a100a',tone='#a8704a',hd=.95); mark('orfa',(2.85,3.4,1.5))
    # equipaje
    boulder((1.35,.15,z(1.3,.1)+.16),(.26,.22,.2),fabric('#8a5a3a'),4,0,5,.4); boulder((1.68,.32,z(1.6,.3)+.12),(.2,.17,.15),fabric('#c9b48c'),7,0,5,.4); jar(1.15,-.25,z(1.1,-.2),.42); o=lathe([(.016,-.8),(.02,.8)],(0,0,0),rock('#5a3d26','#7a5a3a',6,.2),8); o.data.transform(Matrix.Translation((1.0,-.6,z(1,-.6)+.05))@Matrix.Rotation(.35,4,'Z')@Matrix.Rotation(1.5708,4,'Y'))
    animal('asno',-2.75,1.25,z(-2.7,1.2),72,.74,'#8d8478',.1,'#4a4038'); [box((-2.75,1.25,z(-2.7,1.2)+1.02),(.6,.62,.3),fabric('#7a4a3a'),.1)]
    olivo(-6.9,2.9,z(-6.9,2.9),1.25,5); olivo(5.9,2.4,z(5.6,2.4),1.15,8); palm3(-9.5,9,5.4,z(-9.5,9)-.1); cs=[plaster('#d6c096'),plaster('#c4aa7e')]; r=np.random.RandomState(4); [box((x,y,float(hm(np.array(x),np.array(y)))+s*.3),(s,s,s*.85),cs[i%2],0,r.uniform(-9,9)) for i in range(26) for x,y,s in [(r.uniform(-52,-22),r.uniform(96,122),r.uniform(3.6,5.6))]]; mark('belen',(-36,105,14))
    [box((x,y,z(x,y)+s_*.4),(s_,s_,s_*.85),cs[i%2],0,8*i) for i,(x,y,s_) in enumerate(((12,26,3),(15,29,3.6),(18,27,3),(14.5,34,4)))]
    if night: lampobj((-1.1,-.75,z(-1.1,-.7)),2.2,True,40)
    frente(night,250,190,(1,.90,.74)); cam((.2,-7.2,1.5),(.2,0,1.22),41,7.9,6.3)
def booz3(night=False):
    reset(); w=cielo(night,36,-124,.45,2.2,'#d8d0b0',scol=(1,.9,.68)); h,z=campo(earth('#a08450','#cdb076','#8a8040',.2,.8),amp=.22,piedras=40,hier=0); hm=montes(('#8f8050','#b8a468','#6b7a3e'),.4,48); r=np.random.RandomState(2)
    trigal(z,7200,-13,13,4.2,15,.95); trigal(z,1500,-10,-4.2,1.6,4.2,.9,seed=3); trigal(z,1300,5.0,10,1.6,4.2,.9,seed=4); trigal(z,3000,-9,9,-3,4.2,.13,'#c9a452',5)
    who('womkneel',.42,-.02,-64,z(.4,0),0,tunic='#b8663f',veil='#d9b98a',belt='#5a3a24',haircol='#1a100a',tone='#b07c52',hd=.95); mark('rut',(.42,0,1.15)); who('jspeak',-.62,.15,62,z(-.6,.1),1,tunic='#efe6d2',aba='#2f5a6a',belt='#c9962e',haircol='#4a3a2c',tone='#a8744c',hd=.95); mark('booz',(-.62,.1,1.7)); V=np.random.RandomState(3)
    mesh('haz',*(lambda V_,F_:(V_,F_))(*(lambda L:([p for q in L for p in q],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(len(L))]))([[(a-.006,b,zz),(a+.006,b,zz),(a+c_+.012,b+d_,zz+.05+e_),(a+c_-.012,b+d_,zz+.05+e_)] for a,b,c_,d_,e_ in [(1.05+V.normal(0,.10),-.55+V.normal(0,.09),V.uniform(.35,.6),V.normal(0,.08),V.uniform(0,.1)) for _ in range(170)] for zz in [z(1,-.5)+.06+V.uniform(0,.1)]])),simple('#d6b058',.7),False)
    for i,(x,y,s) in enumerate(((-2.35,1.5,1.15),(-3.0,2.0,1.2),(1.85,1.7,1.15),(2.5,2.3,1.2),(-1.65,2.7,1.1),(3.7,1.4,1.15),(-4.1,.9,1.15),(.6,3.2,1.1))): gavilla(x,y,z(x,y),s,i+1)
    hz=simple('#8a8f98',.3,.9)
    for i,(n,x,y,rz,k) in enumerate((('jreach',-1.9,3.5,20,3),('manB',-3.75,3.5,-10,5),('jreach',2.9,3.6,-150,1),('womA',1.4,3.7,-20,2),('jreach',4.6,3.2,40,4),('womA',-5.0,2.3,60,4),('manC',-2.3,.35,66,8),('womA',2.65,.75,-58,1),('womA',3.35,.35,-62,3),('jreach',-.1,5.0,150,6))): who(n,x,y,rz,z(x,y),k)
    carro if False else None; animal('asno',5.4,1.3,z(5.4,1.3),-70,.74,'#8d8478',.1,'#4a4038'); olivo(-6.9,1.6,z(-6.9,1.6),1.2,5); jar(-3.1,-.35,z(-3.1,-.3),.75); jar(-3.5,-.1,z(-3.5,0),.6,'#8a5a3a'); boulder((-2.65,-.55,z(-2.6,-.5)+.09),(.2,.16,.06),plaster('#c89a58'),2,0,4,.3)
    cs=[plaster('#d6c096'),plaster('#c4aa7e')]; [box((x,y,float(hm(np.array(x),np.array(y)))+s*.3),(s,s,s*.85),cs[i%2],0,r.uniform(-9,9)) for i in range(26) for x,y,s in [(r.uniform(14,46),r.uniform(98,124),r.uniform(3.4,5.4))]]
    if night: torchpole(-1.75,1.0,z(-1.7,1),1.9,120)
    frente(night,260,190,(1,.92,.76)); cam((.05,-7.8,1.6),(.05,0,1.30),41,8.5,6.3)
def arcadavid3(night=False):
    reset(); w=cielo(night,40,-124,.42,8.1,'#cfcfc2'); fl=ashlar('#b89c70',.85,.62,.02,.45,axis='xy',var=.14); grid(-20,20,-9,60,360,360,lambda X,Y:(fbm(X*1.1,Y*1.1,5,5)-.5)*.05,fl); A_=ashlar('#cbb288',.95,.42,.016,.5,var=.16); C_1=plaster('#dac8a4')
    house(-7.4,5.4,5.6,5,3.9,C_1,1.4,8,[(-.7,2.8,.6,.8)]); house(-2.6,14,5,5,4.6,A_,.8,5,[(-1,3.2,.6,.8)]); house(3.2,16,5.2,5,5.0,C_1,-.8,-5,[(1,3.4,.6,.8)]); house(0,30,8,5,5.6,A_,0,0,[(-2,3.6,.7,.9),(2,3.6,.7,.9)])
    # palacio con la ventana de Mical
    wx,wz,Y=4.55,3.15,2.7; box((3.15,Y+.5,2.7),(1.7,1.0,5.4),A_,.03); box((6.6,Y+.5,2.7),(3.0,1.0,5.4),A_,.03); box((wx,Y+.5,1.2),(1.12,1.0,2.4),A_,.02); box((wx,Y+.5,4.75),(1.12,1.0,1.3),A_,.02); box((wx,Y+1.4,3.2),(1.6,.1,2.4),plaster('#a86a3a'),0); [box((wx+s*.60,Y-.06,wz+.12),(.12,.16,1.75),simple('#d8c8a0',.7),.01) for s in (-1,1)]; box((wx,Y-.12,2.36),(1.5,.4,.12),simple('#d8c8a0',.7),.02); box((wx,Y-.06,4.06),(1.4,.2,.14),simple('#d8c8a0',.7),.02); light('POINT',(wx,Y+.3,3.8),e=30,col=(1,.74,.44),size=.15)
    e=who('womA',wx,Y+.32,-30,1.52+.1,2,tunic='#7a2f5a',veil='#d9b25a',belt='#c9962e',haircol='#1a100a',tone='#b07c52',hd=.95); mark('mical',(wx,Y+.2,3.15)); crown(e,'#d2a138',.9)
    d=who('raise',-.05,-.10,8,0,0,tunic='#f7f3ea',belt='#d8c8a0',haircol='#5a2f18',tone='#b07c52',hd=.95); crown(d); mark('david',(-.05,-.1,1.8))
    ax,ay=-1.85,1.55; arkmodel((ax,ay,1.02),0,.95); mark('arca',(ax,ay,1.5)); light('POINT',(ax,ay-.9,2.5),e=46,col=(1,.88,.6),size=.3)
    for x,y in ((-1.2,-.40),(1.2,-.40),(-1.2,.43),(1.2,.43)): who('walk',ax+x,ay+y,72 if False else 40,0,int(abs(x*10)+y*3),tunic='#f0eadb',aba='#e6dcc4',belt='#2f4f86')
    for i,(x,y,rz) in enumerate(((1.15,1.15,-24),(1.95,1.75,-28),(2.5,1.0,-34))): e=who('trompa',x,y,rz,0,i,tunic='#f0eadb',belt='#2f4f86'); cuerno(e,1.15,'#d2a138' if i==1 else '#cdb890')
    for x,y,r_,k,t,v in ((-3.35,.25,34,1,'#c8553a','#e6d3a2'),(-2.55,-.45,30,3,'#3f7a78','#e0b45c'),(1.45,-.35,-26,5,'#c9862e','#d9cfb8'),(2.55,-.30,-34,4,'#6a3f7a','#e6d3a2')):
        e=who('dance',x,y,r_,0,k,tunic=t,veil=v)
        ATT[0]=e['ii']; c=bpy.data.collections[e['c']]; bpy.context.view_layer.update(); q=e.matrix_world@(Vector(c['wrist.R'])+Vector((0,-.06,.10))); o=lathe([(.001,-.01),(.15,-.01),(.16,.0),(.16,.03),(.15,.03),(.001,.02)],(0,0,0),fabric('#e0cfa8'),30); o.data.transform(Matrix.Translation(q)@Matrix.Rotation(1.2,4,'X')); ATT[0]=None
    for n,x,y,rz,k in (('raise',-4.45,.75,46,4),('womA',-5.1,.25,54,2),('childB',-3.9,-.55,50,3),('manC',3.75,.55,-46,7),('raise',4.5,.15,-52,8),('childA',3.3,-.75,-46,1),('womA',5.2,.7,-54,1),('manB',-3.9,1.75,40,6),('raise',.45,2.6,0,5),('manC',.0,3.4,4,3)): who(n,x,y,rz,0,k)
    for i in range(12): x,y=-3.6+.55*i,5.2+.4*(i%4); who(('raise','womA','manC')[i%3],x,y,(-1)**i*12,0,i,lo=True)
    if night: torchpole(-4.0,2.6,0,2.2,130); torchpole(2.7,2.2,0,2.2,130)
    frente(night,290,190); cam((.35,-8.6,1.7),(.35,0,1.72),40,9.4,6.3)
def natan3(night=False):
    reset(); HAZE[0]=None
    if night: skynight(moon=(24,16),mst=.4,low='#2a4877',high='#070e22',stars=1.2)
    else: skyday(elev=42,rot=-70,st=.14,cloud=.3,sun=7,scol=(1,.88,.66),ang=.01)
    H=5.0; mb=ashlar('#c9b084',1.3,.6,.014,.5,var=.1); ce=ashlar('#7a4a28',.5,9,.012,.45,var=.12); fl=ashlar('#9a8260',1.0,1.0,.010,.55,axis='xy',var=.1); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.22; grid(-10,10,-9,8,2,2,lambda X,Y:X*0,fl); gd=simple('#d2a138',.3,.95)
    box((-4.6,5,H/2),(4.4,.5,H),mb,.02); box((3.6,5,H/2),(6.6,.5,H),mb,.02); box((-1.05,5,.45),(2.7,.5,.9),mb,.02); box((-1.05,5,H-.5),(2.7,.5,1.0),mb,.02); [column(x,4.9,3.1,.12,ce,.9,'ion') for x in (-2.0,-1.05,-.1)]; [box((s*6.9,1,H/2),(.5,14,H),mb,.02) for s in(-1,1)]; [box((x,0,H-.2),(.26,12,.3),ce,.02) for x in np.arange(-6,6.5,1.3)]; box((0,0,H),(15,13,.12),ce,0)
    jeru(night,26,110,-60,60,-7,110,5,muro=False,templo=False); [box((x,4.72,2.5),(1.05,.05,3.4),fabric(c),.01) for x,c in ((-5.3,'#5c2a62'),(4.9,'#5c2a62'))]
    [column(x,2.9,H-.3,.26,ce,0,'ion',gd) for x in (-3.4,.75,4.3)]
    [box((2.3,2.35+.22*i,.09+.18*i),(3.0-.5*i,2.4-.5*i,.18),mb,.02) for i in range(2)]; zt=.36; box((2.3,2.6,zt+.42),(.95,.8,.10),ce,.02); box((2.3,2.95,zt+1.1),(.95,.10,1.5),ce,.03); box((2.3,2.88,zt+1.05),(.76,.04,1.2),fabric('#6d2a30'),.02); [box((2.3+a*.46,2.55,zt+.55),(.10,.72,.7),ce,.02) for a in (-1,1)]; [boulder((2.3+a*.46,2.92,zt+1.92),(.08,.08,.08),gd,2,0,3,.02) for a in(-1,1)]
    e=who('sitblind',2.3,2.3,-34,zt+.05,0,tunic='#e6d8b8',aba='#5a2a5e',belt='#c9a24c',haircol='#5a2f18',tone='#b07c52',hd=.95) if False else who('kneelpray',1.15,.25,-72,0,0,tunic='#e6d8b8',aba='#5a2a5e',belt='#c9a24c',haircol='#5a2f18',tone='#b07c52',hd=.95); mark('david',(1.15,.25,1.1))
    lathe([(.105,0),(.112,.0),(.115,.07)]+[(.112,.075),(.103,.07),(.103,0)],(.55,-.35,.0),gd,40); [boulder((.55+.11*math.cos(a),-.35+.11*math.sin(a),.09),(.018,.018,.035),gd,1,0,3,.02) for a in np.arange(0,6.2,.785)]; mark('corona',(.55,-.35,.1))
    who('jreach',-.95,.20,74,0,1,tunic='#cfc3a6',aba='#6a4a34',belt='#3a2416',haircol='#a39c90',tone='#a06c48',hd=.95); mark('natan',(-.95,.2,1.7))
    for x,y,rz,k in ((-3.05,1.7,40,0),(4.35,1.6,-46,1)): guerrero(x,y,0,rz,1,k,'#a8803a',tun='#6d2a30',escudo=k==1,grebas=False)
    for n,x,y,rz,k in (('publican',3.35,.75,-58,9),('womA',-3.75,.6,64,3),('manC',4.35,.35,-62,7),('manB',-4.6,1.0,58,5)): who(n,x,y,rz,0,k)
    # arpa
    wd=simple('#7a4a26',.4); T=[(-2.35,2.1,.05),(-2.2,2.1,.6),(-2.3,2.1,1.2),(-2.0,2.1,1.35),(-1.55,2.1,.95),(-1.75,2.1,.5),(-2.35,2.1,.05)]; cu=bpy.data.curves.new('h','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.038; sp=cu.splines.new('NURBS'); sp.points.add(len(T)-1); [setattr(sp.points[i],'co',(*t,1)) for i,t in enumerate(T)]; sp.use_endpoint_u=True; cu.materials.append(wd); link(bpy.data.objects.new('h',cu)); [lathe([(.004,0),(.004,.80-.08*i)],(-2.12+.075*i,2.1,.47),simple('#e6d8b0',.4),6) for i in range(6)]
    [brazier(x,3.3,0,1.3,190 if night else 70,1.1) for x in (-5.4,5.6)]; brazier(-1.05 if False else -2.75,3.4,0,1.3,120 if night else 50,1)
    light('AREA',(-1.5,-6.5,3.6),(0,.4,1),330 if night else 620,(1,.80,.55) if night else (1,.92,.80),3); 
    if not night: light('AREA',(-1,4.4,3.2),(.2,0,.6),160,(1,.93,.8),1.6)
    cam((.1,-8.0,1.6),(.1,0,1.50),41,8.8,6.3)
