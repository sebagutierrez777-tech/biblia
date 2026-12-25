from sc6 import *
import bmesh
def estatua(scale=16.5,loc=(0,0,0),rz=0,n=230,seed=3):
    """coloso de Daniel 2: devuelve piezas (objetos) y sus centros"""
    with bpy.data.libraries.load('/home/claude/b3/lib/coloso.blend') as (a,b): b.collections=['coloso']
    c=b.collections[0]; dg=None; V=[];F=[];o0=0; hp=Vector(c['head']); S().collection.children.link(c); 
    for o in c.objects:
        if o.type!='MESH' or 'eye' in o.name: continue
        for u in list(o.modifiers):
            if u.type in('SOLIDIFY','SUBSURF'): o.modifiers.remove(u)
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in list(c.objects):
        if o.type!='MESH' or 'eye' in o.name: continue
        m=o.evaluated_get(dg).data; V+=[tuple(v.co) for v in m.vertices]; F+=[tuple(i+o0 for i in p.vertices) for p in m.polygons]; o0=len(V)
    Bv=np.array([v.co for v in next(o for o in c.objects if '_body' in o.name).data.vertices]); hd=Bv[(Bv[:,2]>hp.z+.03)&(abs(Bv[:,0])<.13)]; top=hd[:,2].max(); yf,yb=hd[:,1].min(),hd[:,1].max(); yc=(yf+yb)/2; cx=(hd[:,0].min()+hd[:,0].max())/2
    def add(v,f):
        global_=len(V); V.extend(map(tuple,v)); F.extend(tuple(i+global_ for i in q) for q in f)
    def ring(prof,n=64,fx=1.0,fy=1.0,rid=0,nr=0,x0=cx,y0=yc,half=False):
        v=[];f=[]
        for r,z in prof:
            for k in range(n): a=2*math.pi*k/n; rr=r*(1+rid*math.sin(a*nr)); v.append((x0+rr*fx*math.cos(a),y0+rr*fy*math.sin(a),z))
        for j in range(len(prof)-1):
            for k in range(n): f.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
        return v,f
    # tiara, melena y barba al estilo mesopotámico
    ez=top-.115; add(*ring([(.098,ez+.035),(.104,ez+.05),(.100,ez+.10),(.094,ez+.17),(.082,ez+.215),(.05,ez+.235),(.012,ez+.262),(.001,ez+.265)],64,.95,1.1,.018,16)); add(*ring([(.101,ez+.03),(.110,ez+.034),(.110,ez+.056),(.101,ez+.06)],64,.95,1.1))
    v,f=ring([(.092,ez+.04),(.108,ez+.0),(.118,ez-.06),(.128,ez-.12),(.125,ez-.155),(.09,ez-.16)],64,.98,.92,.05,18,cx,yc+.028); keep=[i for i,q in enumerate(v) if not (q[1]<yc-.045)]; ks=set(keep); add(v,[q for q in f if all(i in ks for i in q)])
    bv=[];bf=[];nx,nz=18,20
    for j in range(nz):
        t=j/(nz-1); w=.058*(1-.22*t); z=ez-.055-.205*t
        for i in range(nx): u=-1+2*i/(nx-1); bv.append((cx+u*w,yf+.012-.035*math.sqrt(max(0,1-u*u))-.012*math.sin(t*20)*.3-.006*abs(math.sin(u*9))+.02*t,z))
    for j in range(nz-1):
        for i in range(nx-1): bf.append((j*nx+i,(j+1)*nx+i,(j+1)*nx+i+1,j*nx+i+1))
    add(bv,bf)
    nor=len(V)-len(bv)
    for o in list(c.objects): bpy.data.objects.remove(o)
    V=np.array(V); me=bpy.data.meshes.new('t'); me.from_pydata([tuple(v) for v in V],[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces); big=[e for e in bm.edges if e.calc_length()>.03]; bmesh.ops.subdivide_edges(bm,edges=big,cuts=1); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    P_=np.array([v.co for v in me.vertices]); T=np.array([p.vertices[:] for p in me.polygons]); C=P_[T].mean(1); r=np.random.RandomState(seed); sd=C[r.choice(len(C),n,False)]
    nzv=np.array([[mn.noise(Vector(q*9)),mn.noise(Vector(q*9+7)),mn.noise(Vector(q*9+19))] for q in C])*.035
    from scipy.spatial import cKDTree; lab=cKDTree(sd).query(C+nzv)[1]
    def metal(col,ro,me_=1,b=.35,sc=8,col2=None):
        m,t_,nn,l=nt('met'); p=P(nn); g=nn.new('ShaderNodeTexCoord').outputs['Object']; q=ramp(nn,l,noise(nn,l,sc/ scale*3,12,.7,g).outputs[0],[(.3,col2 or col),(.65,col)]); l.new(q.outputs[0],p.inputs['Base Color']); p.inputs['Metallic'].default_value=me_; p.inputs['Roughness'].default_value=ro; bu=bump(nn,l,noise(nn,l,sc*2/scale*3,10,.65,g).outputs[0],b,.06); l.new(bu.outputs[0],p.inputs['Normal']); return haze(m)
    M=[metal('#e3ad35',.30,1,.2,8,'#c98f22'),metal('#c9ced6',.38,1,.3,8,'#a9b0bc'),metal('#b0692f',.38,1,.3,8,'#7e4a22'),metal('#4c4f55',.50,1,.5,8,'#3a3c40'),None]
    # pies: hierro mezclado con barro cocido
    m,t_,nn,l=nt('pie'); p=P(nn); g=nn.new('ShaderNodeTexCoord').outputs['Object']; q=ramp(nn,l,noise(nn,l,.9,5,.6,g,.6).outputs[0],[(.47,0.),(.51,1.)]); mx=nn.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(q.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=lin('#54575d'); mx.inputs[7].default_value=lin('#b5673f'); l.new(mx.outputs[2],p.inputs['Base Color']); iv=nn.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; l.new(q.outputs[0],iv.inputs[1]); l.new(iv.outputs[0],p.inputs['Metallic']); p.inputs['Roughness'].default_value=.55; bu=bump(nn,l,q.outputs[0],.6,.08); l.new(bu.outputs[0],p.inputs['Normal']); M[4]=haze(m)
    H=top; ph=P_[:,2]; zc=C[:,2]; ar=(abs(C[:,0])>.20)&(zc>.7)&(zc<1.5); gold=(zc>ez-.27)&(abs(C[:,0]-cx)<.062)&(C[:,1]<yf+.03)&(C[:,1]<yc-.06); mat=np.where((zc>hp.z-.075)|gold,0,np.where((zc>1.10)|ar,1,np.where(zc>.50,2,np.where(zc>.13,3,4))))
    MW=Matrix.Translation(loc)@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(scale,4); PW=P_@np.array(MW.to_3x3()).T+np.array(MW.to_translation()); ob=[];ce=[]
    en=bpy.data.meshes.new('entera'); en.from_pydata([tuple(v) for v in PW],[],[tuple(int(a) for a in f) for f in T]); [en.materials.append(z) for z in M]; en.polygons.foreach_set('material_index',mat.astype(np.int32)); en.shade_smooth(); en.update(); eo=link(bpy.data.objects.new('entera',en))
    for k in range(n):
        s=lab==k
        if not s.any(): continue
        t=T[s]; u,iv_=np.unique(t,return_inverse=True); q=PW[u]; c0=q.mean(0); m_=bpy.data.meshes.new('pz'); m_.from_pydata([tuple(v) for v in q-c0],[],[tuple(int(a) for a in f) for f in iv_.reshape(-1,3)]); 
        for z in M: m_.materials.append(z)
        m_.polygons.foreach_set('material_index',mat[s].astype(np.int32)); m_.shade_smooth(); m_.update(); o=link(bpy.data.objects.new('pz',m_)); o.location=c0; sm=o.modifiers.new('s','SOLIDIFY'); sm.thickness=.55; sm.offset=-1; ob.append(o); ce.append(c0)
    return eo,ob,np.array(ce),H*scale

X0,Y0=15.5,77.
ST={}
def nabuco(night=False):
    reset(); HAZE[0]=('#b9b2ae' if not night else '#1c2a4c',420,.7,.62 if not night else .5)
    if night: w=skynight(moon=(36,-128),mst=1.15,low='#2b4675',high='#070d20',stars=1.1); light('AREA',(-6,30,14),(X0,Y0,13),26000,(1,.74,.44),12); light('AREA',(40,34,20),(X0,Y0,12),9000,(.6,.74,1),14)
    else: w,*_=skyday(elev=27,rot=-126,st=.12,cloud=.74,sun=5.2,scol=(1,.83,.58),seed=7.7,cs=.9); glow(w,(.42,1,.22),'#ffd99a',10,.35)
    e=earth('#8f7850','#b99f6e','#6b7038',.28,.35); hp_=lambda X,Y:-1.25+(fbm(X*.04,Y*.04,3,6)-.5)*1.1*np.clip((Y-12)/20,0,1)*np.clip(np.hypot(X-X0,Y-Y0)/14-.5,0,1); grid(-260,260,6,420,420,420,hp_,e); rocks(120,(-30,60,24,110),hp_,rock(),(.2,1.1),5)
    # serranía de la que se desprende la piedra
    rk=rock('#6a5442','#9c8064',.05,.12); hm=lambda X,Y:-3+66*np.exp(-(((X-122)/58)**2+((Y-225)/60)**2))*(.6+.7*fbm(X*.022,Y*.022,8,8,True))+(fbm(X*.02,Y*.02,4,7,True))*18*np.clip((Y-190)/120,0,1)-6*(Y<120); o=grid(-330,330,110,430,460,300,hm,rk)
    # gran monte (visible solo al final)
    r2=rock('#5f4b3a','#a08364',.04,.12); hg=lambda X,Y:-4+43*np.exp(-(((X-X0-4)/88)**2+((Y-190)/62)**2)*1.05)*(.62+.62*fbm(X*.02+7,Y*.02,18,9,True))+15*np.exp(-(((X-X0-3)/17)**2+((Y-186)/22)**2)); mg=grid(-240,270,96,300,520,320,hg,r2,'monte'); mg.hide_render=True
    # Babilonia: murallas, puerta azul, zigurat y jardines
    bw=ashlar('#b58d60',2.4,1.0,.02,.6,var=.1); bl=plaster('#1f4f9c',.8,.35); gd=simple('#d2a138',.3,.9); haze(gd); r=np.random.RandomState(4)
    box((-62,118,5),(96,5,13),bw,.1); [box((x,115.2,12.4),(2.2,1,2),bw,.05) for x in np.arange(-108,-14,4.4)]; [box((x,117,7.5),(8,8,19),bw,.1) for x in (-106,-84,-62,-18)]
    for s in (-1,1): box((-40+s*7,115,8.5),(6.5,7,21),bl,.1); [box((-40+s*7,111.3,z),(6.6,.3,.7),gd,.02) for z in (1.5,8,17.6)]; [box((-40+s*7+a,111.6,19.8),(1.4,.8,1.7),bl,.05) for a in (-2.3,0,2.3)]
    box((-40,115.5,13),(8,5,6),bl,.05); box((-40,113.4,4.2),(6.2,.4,11),simple('#241a12',.9),0); [box((-40,112.9,z),(8,.3,.7),gd,.02) for z in (10.6,15.4)]
    for k in range(6): box((-66,176,-2+8*k+4),(64-9.5*k,64-9.5*k,8),bw if k<5 else bl,.1)
    cs=[plaster(c) for c in ('#c9a272','#b58a5c','#d6b689')]; [box((x,y,-1+hh/2),(s,s,hh),cs[i%3],0,a) for i in range(120) for x,y,s,hh,a in [(r.uniform(-120,-14),r.uniform(126,170),r.uniform(5,9),r.uniform(8,19),r.uniform(-10,10))]]
    for i in range(26): palm3(r.uniform(-64,-4),r.uniform(76,108),r.uniform(6,11),-1.2)
    HAZE[0]=None
    # terraza del palacio
    fl=ashlar('#c4ac86',1.0,1.0,.008,.6,axis='xy',var=.07); P(fl.node_tree.nodes).inputs['Roughness'].default_value=.30; box((-2,-1.5,-.25),(26,13,.5),fl,.03); b2=plaster('#1c4a94',.75,.32); g2=simple('#d2a138',.32,.9); [box((x,4.4+.42*i,-.12-.24*i-.2),(11,.44,.4),fl,.02) for i in range(4) for x in (6.5,)]
    box((-6.5,4.6,.45),(11.6,.5,.95),b2,.03); box((-6.5,4.6,.98),(11.9,.66,.13),g2,.02); [lathe([(.001,0),(.13,0),(.13,.03),(.05,.05),(.001,.05)],(0,0,0),g2,12).data.transform(Matrix.Translation((x,4.33,.48))@Matrix.Rotation(1.5708,4,'X')) for x in np.arange(-11.6,-1,.85)]
    for x,y in ((-6.35,3.4),(-9.6,3.4)): lathe([(.62,0),(.62,.2),(.5,.3),(.44,.42),(.42,7.5)],(x,y,0),b2,48); [lathe([(.45,z),(.455,z+.14),(.45,z+.15)],(x,y,0),g2,48) for z in (.5,1.5,3.4,5.2)]
    linen(-9.6,3.35,-6.4,3.35,7,fabric('#7a1f2a'))
    box((-4.35,1.25,.12),(2.7,2.5,.24),b2,.03); box((-4.35,1.25,.26),(2.5,2.3,.06),g2,.02); pr=fabric('#6a1f3a')
    tx,ty=-4.5,1.45; box((tx,ty,.80),(.95,.80,.10),g2,.02); box((tx,ty-.02,.87),(.84,.70,.08),pr,.03); box((tx-.35,ty+.36,1.55),(.12,.14,1.5),g2,.02); box((tx+.35,ty+.36,1.55),(.12,.14,1.5),g2,.02); box((tx,ty+.38,1.6),(.66,.08,1.35),pr,.03); box((tx,ty+.38,2.36),(1.0,.14,.16),g2,.03); [box((tx+a*.41,ty+b*.33,.53),(.10,.10,.5),g2,.02) for a in(-1,1) for b in(-1,1)]; [box((tx+a*.44,ty-.03,1.12),(.09,.72,.08),g2,.02) for a in(-1,1)]
    k_=who('sitting',tx+.02,ty-.20,38,.42,0,tunic='#efe2c4',aba='#5a1f4a',belt='#d2a138',haircol='#120c08',tone='#a06c44',hd=1); crown(k_)
    who('orator',-1.55,-.35,-34,0,0,tunic='#e4d8bd',aba='#2f5a78',belt='#8a3a2a',haircol='#1d120a',tone='#ad7a54',hd=1)
    for n,x,y,r_,k,q in [('manC',-5.95,.3,48,2,dict(tunic='#d9c9a4',aba='#7a4a24',haircol='#a39c90')),('manB',-3.0,3.2,15,5,dict(tunic='#c9b58c',veil='#8a2f3a')),('publican',5.35,-.15,-62,9,dict(tunic='#cbb893')),('manC',4.5,.95,-55,7,dict(tunic='#d9cfb4',aba='#4a2f5a'))]: who(n,x,y,r_,0,k,**q)
    g_=who('manA',-6.6,2.2,40,0,3,tunic='#7a2f28',aba='#3f3a34',belt='#d2a138'); staff(g_,'R',2.3)
    if night: brazier(-2.65,2.15,0,1.2,190,1.15); brazier(5.9,1.6,0,1.2,130,1.1); light('AREA',(-2,-7,4.2),(-2.5,0,1.2),150,(1,.76,.48),3)
    else: light('AREA',(-3,-7,4.2),(-3,0,1.2),120,(1,.93,.82),4)
    eo,ob,ce,H=estatua(16.6,(X0,Y0,-1.25),-9); [setattr(o,'hide_render',True) for o in ob]
    pi=boulder((0,0,0),(2.5,2.3,2.2),rock('#6a5442','#a88c6c',.7,.2),12,0,5,.8); pi.location=(74,150,44); pi.hide_render=True; ST.update(eo=eo,ob=ob,ce=ce,H=H,pi=pi,mg=mg)
    mark('pies',(X0,Y0-1,0)); mark('cabeza',(X0,Y0,26)); cam((0,-10,1.6),(0,0,2.50),28)
if __name__=='__main__' and len(sys.argv)>1:
    nabuco(sys.argv[1]=='n'); go('nabuco_'+sys.argv[1],int(sys.argv[2])); raise SystemExit
if __name__=='__main__':
    reset(w=500,h=700); skyday(elev=35,rot=-130,st=.12,sun=4.5); eo,ob,ce,H=estatua(); [setattr(o,'hide_render',True) for o in ob]; print(len(ob),H); grid(-60,60,-40,80,2,2,lambda X,Y:X*0,earth()); cam((0,-75,10),(0,0,15),70); S().camera.data.sensor_fit='VERTICAL'; S().camera.data.sensor_height=36; S().cycles.samples=24; render('/home/claude/b3/v.png')
