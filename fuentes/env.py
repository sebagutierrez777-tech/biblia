import sys;sys.path.insert(0,'/home/claude/b3')
from mats import *
from mathutils import noise as mn, Matrix
S=lambda:bpy.context.scene
INST=[]; ATT=[None]
def link(o):
    S().collection.objects.link(o)
    if ATT[0] is not None: o['att']=ATT[0]
    return o
class att:
    def __init__(s,e): s.i=e.get('ii',None)
    def __enter__(s): ATT[0]=s.i
    def __exit__(s,*a): ATT[0]=None
def mesh(n,V,F,mat=None,smooth=True):
    m=bpy.data.meshes.new(n); m.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(int(i) for i in f) for f in F]); m.update()
    if smooth: m.shade_smooth()
    if mat: m.materials.append(mat)
    return link(bpy.data.objects.new(n,m))
MK={}
def reset(**k): bpy.ops.wm.read_factory_settings(use_empty=True); setup(**{'look':'AgX - Medium High Contrast',**k}); MK.clear(); INST.clear(); ATT[0]=None
def mark(n,p): MK.setdefault(n,[]).append(p)
# ---- ruido vectorizado
def vnoise(X,Y,seed=0):
    r=np.random.RandomState(seed); T=r.rand(256,256); xi=np.floor(X).astype(int); yi=np.floor(Y).astype(int); f=X-xi; g=Y-yi; f=f*f*f*(f*(f*6-15)+10); g=g*g*g*(g*(g*6-15)+10)
    t=lambda a,b:T[a%256,b%256]; return (t(xi,yi)*(1-f)+t(xi+1,yi)*f)*(1-g)+(t(xi,yi+1)*(1-f)+t(xi+1,yi+1)*f)*g
def fbm(X,Y,seed=0,o=6,ridge=False,g=.5):
    s=0;a=1;n=0
    for i in range(o):
        v=vnoise(X*2**i+i*17.3,Y*2**i+i*9.1,seed+i); v=1-abs(2*v-1) if ridge else v; s=s+a*v; n+=a; a*=g
    return s/n
def grid(x0,x1,y0,y1,nx,ny,h,mat,name='terr'):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); Z=h(X,Y); V=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange(nx*ny).reshape(ny,nx); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    m=bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set('co',V.astype(np.float32).ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); m.update(calc_edges=True); m.shade_smooth(); m.materials.append(mat); return link(bpy.data.objects.new(name,m))
HAZE=[None]
def haze(m):
    if not HAZE[0]: return m
    col,d0,mx,st=HAZE[0]; n=m.node_tree.nodes; l=m.node_tree.links; o=next(x for x in n if x.type=='OUTPUT_MATERIAL'); src=o.inputs[0].links[0].from_socket
    c=n.new('ShaderNodeCameraData'); a=n.new('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=-d0; l.new(c.outputs['View Distance'],a.inputs[0]); e=n.new('ShaderNodeMath'); e.operation='EXPONENT'; l.new(a.outputs[0],e.inputs[0])
    s=n.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1; l.new(e.outputs[0],s.inputs[1]); k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=mx; l.new(s.outputs[0],k.inputs[0])
    em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=lin(col); em.inputs[1].default_value=st; mi=n.new('ShaderNodeMixShader'); l.new(k.outputs[0],mi.inputs[0]); l.new(src,mi.inputs[1]); l.new(em.outputs[0],mi.inputs[2]); l.new(mi.outputs[0],o.inputs[0]); return m
def earth(a='#8d7350',b='#b79a6e',c='#6d6a3a',green=.0,scale=1,rough=.95):
    m,t,n,l=nt('earth'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; r=ramp(n,l,noise(n,l,.5*scale,10,.65,tc).outputs[0],[(.3,a),(.7,b)])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; g=ramp(n,l,noise(n,l,.32*scale,8,.7,tc).outputs[0],[(.62-green*.5,0.),(.72-green*.45,1.)]); l.new(g.outputs[0],mx.inputs[0]); l.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin(c)
    f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; q=ramp(n,l,noise(n,l,14*scale,8,.7,tc).outputs[0],[(.25,.55),(.75,1.2)]); l.new(mx.outputs[2],f.inputs[6]); l.new(q.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=rough; p.inputs['Specular IOR Level'].default_value=.15; b1=bump(n,l,noise(n,l,3*scale,12,.65,tc).outputs[0],.7,.12); b2=bump(n,l,noise(n,l,38*scale,6,.7,tc).outputs[0],.6,.02,b1); l.new(b2.outputs[0],p.inputs['Normal']); return haze(m)
def rock(a='#6d5a46',b='#a58c6c',scale=1,crack=.6):
    m,t,n,l=nt('rock'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; no=noise(n,l,1.4*scale,12,.68,tc,.4); r=ramp(n,l,no.outputs[0],[(.25,a),(.55,b),(.8,a)])
    v=n.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=1.6*scale; mpv=n.new('ShaderNodeVectorMath'); mpv.operation='ADD'; sc=n.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=.35; l.new(noise(n,l,2.5*scale,6,.6,tc).outputs[1],sc.inputs[0]); l.new(tc,mpv.inputs[0]); l.new(sc.outputs[0],mpv.inputs[1]); l.new(mpv.outputs[0],v.inputs['Vector']); k=ramp(n,l,v.outputs[0],[(.0,1-crack),(.05,1.)])
    f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; l.new(r.outputs[0],f.inputs[6]); l.new(k.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9; p.inputs['Specular IOR Level'].default_value=.2
    b0=bump(n,l,k.outputs[0],.5,.05); b1=bump(n,l,noise(n,l,5*scale,14,.7,tc).outputs[0],.9,.10,b0); b2=bump(n,l,noise(n,l,45*scale,6,.7,tc).outputs[0],.5,.012,b1); l.new(b2.outputs[0],p.inputs['Normal']); return haze(m)
def ashlar(col='#c2a67c',bw=1.1,bh=.45,mortar=.012,dark=.55,scale=1,axis='xz',plain=False,var=.18):
    m,t,n,l=nt('ashlar'); p=P(n); g=n.new('ShaderNodeTexCoord').outputs['Object']; s=n.new('ShaderNodeSeparateXYZ'); l.new(g,s.inputs[0]); c=n.new('ShaderNodeCombineXYZ')
    if axis=='xz':
        ad=n.new('ShaderNodeMath'); ad.operation='ADD'; l.new(s.outputs[0],ad.inputs[0]); l.new(s.outputs[1],ad.inputs[1]); l.new(ad.outputs[0],c.inputs[0]); l.new(s.outputs[2],c.inputs[1])
    else: l.new(s.outputs[0],c.inputs[0]); l.new(s.outputs[1],c.inputs[1])
    b=n.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=bw; b.inputs['Row Height'].default_value=bh; b.inputs['Mortar Size'].default_value=mortar if not plain else 0; b.inputs['Mortar Smooth'].default_value=.6; C=np.array(lin(col)); b.inputs['Color1'].default_value=(*C[:3]*(1+var),1); b.inputs['Color2'].default_value=(*C[:3]*(1-var*1.4),1); b.inputs['Mortar'].default_value=(*C[:3]*dark*.6,1); l.new(c.outputs[0],b.inputs['Vector'])
    f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; q=ramp(n,l,noise(n,l,1.3*scale,12,.7,g).outputs[0],[(.25,.58),(.7,1.15)]); l.new(b.outputs[0],f.inputs[6]); l.new(q.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.88; p.inputs['Specular IOR Level'].default_value=.2
    inv=n.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; l.new(b.outputs[1],inv.inputs[1]); b0=bump(n,l,inv.outputs[0],.6,.02); b1=bump(n,l,noise(n,l,7*scale,12,.72,g).outputs[0],.55,.03,b0); l.new(b1.outputs[0],p.inputs['Normal']); return haze(m)
def plaster(col,var=.8,rough=.85):
    m,t,n,l=nt('pl'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; r=ramp(n,l,noise(n,l,2.2,12,.7,tc).outputs[0],[(.25,var*.75),(.7,1.12)]); f=n.new('ShaderNodeMix'); f.data_type='RGBA'; f.blend_type='MULTIPLY'; f.inputs[0].default_value=1; f.inputs[6].default_value=lin(col); l.new(r.outputs[0],f.inputs[7]); l.new(f.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; b=bump(n,l,noise(n,l,16,10,.7,tc).outputs[0],.35,.012); l.new(b.outputs[0],p.inputs['Normal']); return haze(m)
def water(deep='#16333a',rough=.06,sc=3,st=.35,dist=.05,stretch=(1,1,1)):
    m,t,n,l=nt('water'); p=P(n); p.inputs['Base Color'].default_value=lin(deep); p.inputs['Roughness'].default_value=rough; p.inputs['IOR'].default_value=1.33; p.inputs['Specular IOR Level'].default_value=.6
    tc=n.new('ShaderNodeTexCoord').outputs['Object']; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; l.new(tc,mp.inputs[0]); b1=bump(n,l,noise(n,l,sc,5,.55,mp.outputs[0],.3).outputs[0],st,dist); b2=bump(n,l,noise(n,l,sc*6,4,.6,mp.outputs[0]).outputs[0],st*.6,dist*.15,b1); l.new(b2.outputs[0],p.inputs['Normal']); return haze(m)
# ---- cielos
def skyday(elev=35,rot=140,st=.12,cloud=.45,ccol='#fff6ea',cdark='#a8adb8',sun=3.2,scol=(1,.93,.82),turb=1.5,cs=1.1,grad=None,seed=0,ang=.012,cloudst=1.0):
    """rot: azimut del sol en grados (0=+Y al fondo, 90=+X)"""
    w=bpy.data.worlds.new('w'); S().world=w
    try: w.use_nodes=True
    except Exception: pass
    n=w.node_tree.nodes; l=w.node_tree.links; bg=next(x for x in n if x.type=='BACKGROUND'); tc=n.new('ShaderNodeTexCoord').outputs['Generated']; sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc,sp.inputs[0])
    if grad:
        mz=n.new('ShaderNodeMapRange'); mz.inputs[1].default_value=0; mz.inputs[2].default_value=.62; l.new(sp.outputs[2],mz.inputs[0]); base=ramp(n,l,mz.outputs[0],grad).outputs[0]; k=1
    else:
        s=n.new('ShaderNodeTexSky'); s.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in [i.identifier for i in s.bl_rna.properties['sky_type'].enum_items] else 'NISHITA'; s.sun_disc=False; s.sun_elevation=math.radians(elev); s.sun_rotation=math.radians(rot); s.aerosol_density=turb
        mu=n.new('ShaderNodeVectorMath'); mu.operation='SCALE'; mu.inputs['Scale'].default_value=st; l.new(s.outputs[0],mu.inputs[0]); base=mu.outputs[0]
    # nubes proyectadas a un plano
    dv=n.new('ShaderNodeMath'); dv.operation='ADD'; dv.inputs[1].default_value=.09; l.new(sp.outputs[2],dv.inputs[0]); cx=n.new('ShaderNodeMath'); cx.operation='DIVIDE'; l.new(sp.outputs[0],cx.inputs[0]); l.new(dv.outputs[0],cx.inputs[1]); cy=n.new('ShaderNodeMath'); cy.operation='DIVIDE'; l.new(sp.outputs[1],cy.inputs[0]); l.new(dv.outputs[0],cy.inputs[1]); cv=n.new('ShaderNodeCombineXYZ'); l.new(cx.outputs[0],cv.inputs[0]); l.new(cy.outputs[0],cv.inputs[1]); cv.inputs[2].default_value=seed*3.7
    c1=noise(n,l,cs,12,.58,cv.outputs[0],.25); d=ramp(n,l,c1.outputs[0],[(.62-cloud*.35,0.),(.80-cloud*.3,1.)]); sh=ramp(n,l,c1.outputs[0],[(.5-cloud*.2,ccol),(.82-cloud*.12,cdark)])
    fade=n.new('ShaderNodeMapRange'); fade.inputs[1].default_value=.0; fade.inputs[2].default_value=.12; l.new(sp.outputs[2],fade.inputs[0]); dm=n.new('ShaderNodeMath'); dm.operation='MULTIPLY'; l.new(d.outputs[0],dm.inputs[0]); l.new(fade.outputs[0],dm.inputs[1])
    cc=n.new('ShaderNodeVectorMath'); cc.operation='SCALE'; cc.inputs['Scale'].default_value=cloudst; l.new(sh.outputs[0],cc.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; l.new(dm.outputs[0],mx.inputs[0]); l.new(base,mx.inputs[6]); l.new(cc.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=1
    if sun:
        e,a=math.radians(elev),math.radians(rot); d=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); light('SUN',d*50,(0,0,0),sun,scol,ang)
    return w,n,l,mx,bg,sp,tc
def skynight(*a,**k):
    S().view_settings.exposure=.7; return skynight_(*a,**k)
def skynight_(moon=(35,40),mst=.55,mcol=(.55,.7,1),low='#22385e',high='#060b1d',stars=1,milky=0,mdir=(.5,.8,.35),cloud=0,glow=None,amb=1):
    w=bpy.data.worlds.new('w'); S().world=w
    try: w.use_nodes=True
    except Exception: pass
    n=w.node_tree.nodes; l=w.node_tree.links; bg=next(x for x in n if x.type=='BACKGROUND'); tc=n.new('ShaderNodeTexCoord').outputs['Generated']; sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc,sp.inputs[0]); mz=n.new('ShaderNodeMapRange'); mz.inputs[2].default_value=.6; l.new(sp.outputs[2],mz.inputs[0])
    st=[(0,low),(1,high)] if not glow else [(0,glow),(.16,low),(1,high)]; base=ramp(n,l,mz.outputs[0],st).outputs[0]
    def add(a,b):
        m=n.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='ADD'; m.inputs[0].default_value=1; l.new(a,m.inputs[6]); l.new(b,m.inputs[7]); return m.outputs[2]
    def scale(a,k):
        s=n.new('ShaderNodeVectorMath'); s.operation='SCALE'; l.new(a,s.inputs[0])
        if isinstance(k,(int,float)): s.inputs['Scale'].default_value=k
        else: l.new(k,s.inputs['Scale'])
        return s.outputs[0]
    lp=n.new('ShaderNodeLightPath')
    out=base
    if stars:
        for sc_,th,k in ((130,.075,2.2),(55,.040,5)):
            v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc_; l.new(tc,v.inputs['Vector']); r=ramp(n,l,v.outputs[0],[(0.,1.),(th,0.)]); sep=n.new('ShaderNodeSeparateColor'); l.new(v.outputs[1],sep.inputs[0]); pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=3; l.new(sep.outputs[0],pw.inputs[0]); mm=n.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=k*stars; l.new(pw.outputs[0],mm.inputs[0]); m2=n.new('ShaderNodeMath'); m2.operation='MULTIPLY'; l.new(mm.outputs[0],m2.inputs[0]); l.new(lp.outputs[0],m2.inputs[1]); out=add(out,scale(r.outputs[0],m2.outputs[0]))
    if milky:
        dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=Vector(mdir).normalized(); l.new(tc,dt.inputs[0]); nz=noise(n,l,3.2,12,.66,tc,.1); ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.34; ad.inputs[2].default_value=-.17; l.new(nz.outputs[0],ad.inputs[0]); a2=n.new('ShaderNodeMath'); l.new(dt.outputs['Value'],a2.inputs[0]); l.new(ad.outputs[0],a2.inputs[1]); ab=n.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; l.new(a2.outputs[0],ab.inputs[0]); r=ramp(n,l,ab.outputs[0],[(0,'#c9b6c4'),(.07,'#8a86b8'),(.17,'#33406e'),(.32,'#000000')]); 
        dk=ramp(n,l,noise(n,l,4.2,12,.70,tc,.25).outputs[0],[(.38,.08),(.62,1.)]); ml=n.new('ShaderNodeMix'); ml.data_type='RGBA'; ml.blend_type='MULTIPLY'; ml.inputs[0].default_value=1; l.new(r.outputs[0],ml.inputs[6]); l.new(dk.outputs[0],ml.inputs[7]); out=add(out,scale(ml.outputs[2],milky))
        v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=260; l.new(tc,v.inputs['Vector']); r2=ramp(n,l,v.outputs[0],[(0.,1.),(.13,0.)]); m3=n.new('ShaderNodeMix'); m3.data_type='RGBA'; m3.blend_type='MULTIPLY'; m3.inputs[0].default_value=1; l.new(r2.outputs[0],m3.inputs[6]); l.new(r.outputs[0],m3.inputs[7]); out=add(out,scale(m3.outputs[2],milky*3))
    l.new(out,bg.inputs[0]); bg.inputs[1].default_value=amb
    if mst:
        e,a=math.radians(moon[0]),math.radians(moon[1]); d=Vector((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); light('SUN',d*50,(0,0,0),mst,mcol,.01)
    return w
# ---- objetos
def box(c,s,mat,bev=.02,rz=0,sub=0):
    x,y,z=[k/2 for k in s]; o=mesh('box',[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat,False)
    # hornear posición en malla para que la textura de objeto sea continua
    M=Matrix.Translation(c)@Matrix.Rotation(math.radians(rz),4,'Z'); o.data.transform(M)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def lathe(prof,c,mat,n=48,flutes=0,depth=.05,smooth=True,sc=1):
    V=[];F=[]; pr=np.array(prof,float)*sc
    for (r,z) in pr:
        for k in range(n):
            a=2*math.pi*k/n; rr=r*(1-depth*abs(math.sin(a*flutes/2))) if flutes and pr[2][1]<z<pr[-3][1] else r; V.append((c[0]+rr*math.cos(a),c[1]+rr*math.sin(a),c[2]+z))
    for j in range(len(pr)-1):
        for k in range(n): F.append((j*n+k,j*n+(k+1)%n,(j+1)*n+(k+1)%n,(j+1)*n+k))
    F.append(tuple(range((len(pr)-1)*n,len(pr)*n))); o=mesh('lathe',V,F,mat,smooth); return o
def column(x,y,h,r,mat,z=0,style='doric',mat2=None):
    if style=='doric': pr=[(r*1.02,0),(r*1.02,.02*h),(r,.03*h)]+[(r*(1-.17*t**1.5),h*(.03+.87*t)) for t in np.linspace(0,1,12)]+[(r*.86,h*.905),(r*1.02,h*.93),(r*1.28,h*.955)]; o=lathe(pr,(x,y,z),mat,100,20,.09)
    else: pr=[(r*1.3,0),(r*1.32,.02*h),(r*1.2,.035*h),(r*1.22,.05*h),(r*1.0,.065*h)]+[(r*(1-.13*t),h*(.07+.80*t)) for t in np.linspace(0,1,8)]+[(r*.98,h*.88),(r*.92,h*.89),(r*1.05,h*.92),(r*1.32,h*.95)]; o=lathe(pr,(x,y,z),mat,48)
    box((x,y,z+h*.975),(r*2.75,r*2.75,h*.05),mat2 or mat,.015); 
    if style!='doric': box((x,y,z+.03),(r*2.9,r*2.9,.08),mat,.015)
    return o
def rocks(n,area,h,mat,size=(.05,.3),seed=1,avoid=None):
    r=np.random.RandomState(seed); base=[]
    import bmesh
    for k in range(5):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); off=r.rand(3)*50
        for v in bm.verts:
            d=v.co.normalized(); q=mn.fractal(d*1.3+Vector(off),1,2,4)*.55+mn.fractal(d*4+Vector(off),1,2,3)*.12; v.co=Vector((d.x*(1+q),d.y*(.8+q),d.z*(.62+q*.8)))
        m=bpy.data.meshes.new('rk'); bm.to_mesh(m); bm.free(); m.shade_smooth(); m.materials.append(mat); base.append(m)
    i=0
    while i<n:
        x,y=r.uniform(area[0],area[1]),r.uniform(area[2],area[3])
        i+=1
        if avoid and avoid(x,y): continue
        s=size[0]+(size[1]-size[0])*r.rand()**4; o=link(bpy.data.objects.new('rk',base[r.randint(5)])); o.location=(x,y,float(h(np.array(x),np.array(y)))+s*.12); o.scale=(s*r.uniform(.8,1.3),s*r.uniform(.8,1.3),s); o.rotation_euler=(r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(0,6.28))
def boulder(c,s,mat,seed=0,rot=0,det=5,amp=1):
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=det,radius=1); r=np.random.RandomState(seed); off=Vector(r.rand(3)*90)
    for v in bm.verts:
        d=v.co.normalized(); q=(mn.fractal(d*1.1+off,1,2,5)*.45+mn.fractal(d*3.5+off,.9,2,5)*.16)*amp; c0=max(abs(d.x),abs(d.y),abs(d.z)); d2=d/c0*.35+d*.72; v.co=Vector((d2.x*(1+q)*s[0],d2.y*(1+q)*s[1],d2.z*(1+q)*s[2]))
    m=bpy.data.meshes.new('bl'); bm.to_mesh(m); bm.free(); m.shade_smooth(); m.materials.append(mat); m.transform(Matrix.Translation(c)@Matrix.Rotation(math.radians(rot),4,'Z')); return link(bpy.data.objects.new('bl',m))
def grass(n,area,h,col='#7d7a3c',size=.16,seed=2,avoid=None,mask=None,col2='#b49f5c'):
    r=np.random.RandomState(seed); m,t,nn,l=nt('gr'); p=P(nn); oi=nn.new('ShaderNodeObjectInfo'); rr=ramp(nn,l,oi.outputs['Random'],[(0,col),(1,col2)]); l.new(rr.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.7; haze(m)
    Ms=[]
    for k in range(6):
        V=[];F=[]
        for b in range(26):
            a=r.uniform(0,6.28); R=r.uniform(0,.5); x,y=R*math.cos(a),R*math.sin(a); L=r.uniform(.5,1.2); bx,by=r.normal(0,.35),r.normal(0,.35); w=.022; ca,sa=math.cos(a+1.5)*w,math.sin(a+1.5)*w; i=len(V)
            V+=[(x-ca,y-sa,-.05),(x+ca,y+sa,-.05),(x+bx*.35-ca*.8,y+by*.35-sa*.8,L*.55),(x+bx*.35+ca*.8,y+by*.35+sa*.8,L*.55),(x+bx,y+by,L)]; F+=[(i,i+1,i+3,i+2),(i+2,i+3,i+4)]
        me=bpy.data.meshes.new('g'); me.from_pydata(V,[],F); me.materials.append(m); Ms.append(me)
    for i in range(n):
        x,y=r.uniform(area[0],area[1]),r.uniform(area[2],area[3])
        if (avoid and avoid(x,y)) or (mask and r.rand()>mask(x,y)): continue
        o=link(bpy.data.objects.new('g',Ms[r.randint(6)])); s=size*r.uniform(.5,1.4); o.location=(x,y,float(h(np.array(x),np.array(y)))); o.scale=(s*1.2,s*1.2,s); o.rotation_euler=(0,0,r.uniform(0,6.28))
def tree(c,H=5,spread=3,seed=1,leaf='#5d6b3a',leaf2='#8a9560',bark='#5a4836',leaves=26000,ls=.09,tw=.28,gnarl=.35,lw=.35):
    r=np.random.RandomState(seed); V=[];F=[];tips=[]
    def tube(p,d,L,rad,dep):
        ns=9 if dep<2 else 5; seg=6; pts=[p.copy()]; dd=d.copy()
        for i in range(seg): dd=dd+r.normal(0,gnarl*.45,3)+np.array([0,0,.05]); dd/=np.linalg.norm(dd); pts.append(pts[-1]+dd*L/seg)
        rs=np.linspace(rad,rad*.62,seg+1); 
        if dep==0: rs[0]*=1.7; rs[1]*=1.15
        for i,(q,ra) in enumerate(zip(pts,rs)):
            t=(pts[min(i+1,seg)]-pts[max(i-1,0)]); t/=np.linalg.norm(t); u=np.cross(t,[.3,.9,.1]); u/=np.linalg.norm(u); v=np.cross(t,u)
            for k in range(ns): a=2*math.pi*k/ns; w=1+.16*math.sin(3*a+i*.7+dep) if dep<2 else 1; V.append(q+(u*math.cos(a)+v*math.sin(a))*ra*w)
        b=len(V)-(seg+1)*ns
        for i in range(seg):
            for k in range(ns): F.append((b+i*ns+k,b+i*ns+(k+1)%ns,b+(i+1)*ns+(k+1)%ns,b+(i+1)*ns+k))
        if dep>=3: tips.append((pts[-1],dd)); tips.append((pts[3],dd))
        if dep<4:
            for k in range(3 if dep<3 else 3):
                s=pts[-1] if k<2 else pts[r.randint(3,6)]; nd=dd*.55+r.normal(0,1,3)*np.array([spread/H*1.5,spread/H*1.5,.55])*.62; nd[2]=abs(nd[2])*.7 if dep<2 else nd[2]*.6+.12; nd/=np.linalg.norm(nd); tube(s,nd,L*r.uniform(.62,.82),rs[-1]*r.uniform(.6,.8),dep+1)
    tube(np.array(c,float)-[0,0,.15],np.array([r.normal(0,.12),r.normal(0,.12),1.]),H*.30,tw,0)
    o=mesh('trunk',V,F,rock(bark,'#7d6a52',3,.4))
    T=np.array([t[0] for t in tips]); q=r.randint(len(T),size=leaves); C=T[q]+r.normal(0,1,(leaves,3))*np.array([.20,.20,.15])*H*.17*1.15; a=r.normal(size=(leaves,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,r.normal(size=(leaves,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s=ls*r.uniform(.6,1.3,(leaves,1)); LV=np.stack([C-a*s,C+b*s*lw,C+a*s,C-b*s*lw],1).reshape(-1,3); LF=np.arange(leaves*4).reshape(-1,4)
    m,t,n,l=nt('leaf'); p=P(n); g=n.new('ShaderNodeNewGeometry'); rr=ramp(n,l,g.outputs['Random Per Island'],[(0,leaf),(1,leaf2)]); l.new(rr.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=.5; tr=n.new('ShaderNodeBsdfTranslucent'); l.new(rr.outputs[0],tr.inputs[0]); mi=n.new('ShaderNodeMixShader'); mi.inputs[0].default_value=.35; ou=next(x for x in n if x.type=='OUTPUT_MATERIAL'); l.new(p.outputs[0],mi.inputs[1]); l.new(tr.outputs[0],mi.inputs[2]); l.new(mi.outputs[0],ou.inputs[0]); haze(m)
    mesh('leaves',LV,LF,m,False); return o
def lampobj(c,s=1,on=True,e=8,mat=None,rz=0):
    """lámpara herodiana de aceite"""
    m=mat or plaster('#a5673c'); pr=[(0.001,0),(.035,0),(.045,.012),(.044,.026),(.030,.036),(.014,.037),(.012,.030)]; lathe([(r,z) for r,z in pr],c,m,28,sc=s)
    a=math.radians(rz-90); d=np.array([math.cos(a),math.sin(a),0]); q=np.array(c)+d*.052*s+np.array([0,0,.020*s]); box(tuple(np.array(c)+d*.042*s+np.array([0,0,.018*s])),(.022*s,.045*s,.02*s),m,.006*s,rz)
    if on: flame(tuple(q+np.array([0,0,.02*s])),.055*s,e)
def flame(c,h,e=8,col=(1,.55,.2),light_=True,st=40):
    mark('fuego',(c[0],c[1],c[2])); mark('fh',(c[0],c[1],c[2]+h))
    if light_: light('POINT',(c[0],c[1],c[2]+h*.6),e=e,col=col,size=.04)
    return
    pr=[(.001,0),(.16,.08),(.22,.25),(.19,.45),(.10,.72),(.001,1)]; m,t,n,l=nt('fl'); p=P(n); em=n.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.62,.22,1); em.inputs[1].default_value=st; l.new(em.outputs[0],next(x for x in n if x.type=='OUTPUT_MATERIAL').inputs[0]); o=lathe(pr,c,m,16,sc=h); o.visible_shadow=False
    if light_: light('POINT',(c[0],c[1],c[2]+h*.6),e=e,col=col,size=.03)
def robeset(k):
    R=[('#cdbf9f','#6f3b2b'),('#a98f68','#3d4a5a'),('#d8cdb4','#4e5a3a'),('#8c7355','#a8794a'),('#c9b48c','#5b3448'),('#b8a27c','#2f4752'),('#dcd3bf','#7d5a35'),('#94826a','#6b2f2a'),('#bfae8c','#44505e'),('#a37c56','#d2c3a0')]; return R[k%len(R)]
VST=[None,('#8a5a3a',9),None,('#4a5a6a',7),None]
def who(n,x,y,rz=0,z=0,k=0,s=1,**kw):
    t,a=robeset(k); d=dict(tunic=t,aba=a,veil=['#d9cfb8','#b9a27a','#8a4a3a','#cfc6b2','#5a6670'][k%5],belt=['#4a3020','#6b2f2a','#2f3b46'][k%3],haircol=['#1d130c','#2a1a10','#120d0a','#3a2716'][k%4],tone=['#a8754f','#9a6843','#b8865f','#8a5a3a'][k%4],hd=.45); d.update(kw); q=actor(n,(x,y,z),rz,s,**d); q['ii']=len(INST); INST.append((n,q))
    if n=='womkneel' and abs((rz+180)%360-180)>105 and kw.get('veil',1): [bpy.data.objects.remove(o) for o in list(bpy.data.collections[q['c']].objects) if o.name.split('.')[0].endswith('_hair')]
    return q
JES=dict(tunic='#e9e2d0',aba='#7a2f2a',belt='#6b4a30',haircol='#2e1c10',tone='#ad7a54',hd=.8)
def go(out,spp=72):
    import json; from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update(); json.dump({k:[[round(q.x*600,1),round((1-q.y)*240,1),round(600*S().camera.data.lens/36/q.z,2)] for q in [wc(S(),S().camera,Vector(p)) for p in v]] for k,v in MK.items()},open(f'/home/claude/b3/out/{out}.json','w'))
    S().cycles.samples=spp; render(f'/home/claude/b3/out/{out}.png')

def glow(w,d,col,k,st):
    """halo direccional en el cielo"""
    n=w.node_tree.nodes; l=w.node_tree.links; bg=next(x for x in n if x.type=='BACKGROUND'); src=bg.inputs[0].links[0].from_socket; tc=next(x for x in n if x.type=='TEX_COORD').outputs['Generated']
    dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=Vector(d).normalized(); l.new(tc,dt.inputs[0]); mx=n.new('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.inputs[1].default_value=0; l.new(dt.outputs['Value'],mx.inputs[0]); pw=n.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=k; l.new(mx.outputs[0],pw.inputs[0]); s=n.new('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs[0].default_value=[c*st for c in lin(col)[:3]]; l.new(pw.outputs[0],s.inputs['Scale'])
    m=n.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='ADD'; m.inputs[0].default_value=1; l.new(src,m.inputs[6]); l.new(s.outputs[0],m.inputs[7]); l.new(m.outputs[2],bg.inputs[0])
def moon(w,d,size=.9995,st=6):
    n=w.node_tree.nodes; l=w.node_tree.links; bg=next(x for x in n if x.type=='BACKGROUND'); src=bg.inputs[0].links[0].from_socket; tc=next(x for x in n if x.type=='TEX_COORD').outputs['Generated']
    dt=n.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=Vector(d).normalized(); l.new(tc,dt.inputs[0]); g=n.new('ShaderNodeMapRange'); g.inputs[1].default_value=size; g.inputs[2].default_value=size+(1-size)*.12; l.new(dt.outputs['Value'],g.inputs[0]); tx=ramp(n,l,noise(n,l,70,5,.6,tc).outputs[0],[(.38,'#a9aebb'),(.6,'#fffaf0')]); s=n.new('ShaderNodeVectorMath'); s.operation='SCALE'; s.inputs['Scale'].default_value=st; l.new(tx.outputs[0],s.inputs[0]); m=n.new('ShaderNodeMix'); m.data_type='RGBA'; l.new(g.outputs[0],m.inputs[0]); l.new(src,m.inputs[6]); l.new(s.outputs[0],m.inputs[7]); l.new(m.outputs[2],bg.inputs[0])
def brazier(x,y,z,h=1.05,e=70,s=1):
    lathe([(.09*s,0),(.05*s,.06),(.035*s,h*.5),(.05*s,h),(.16*s,h+.07),(.21*s,h+.18),(.18*s,h+.18),(.05*s,h+.10)],(x,y,z),simple('#5a4128',.45,.7),28); flame((x,y,z+h+.14),.42*s,e)
def torchpole(x,y,z,h=1.7,e=60):
    lathe([(.022,0),(.022,h-.25),(.05,h-.2),(.06,h),(.03,h)],(x,y,z),simple('#4a3320',.8),16); flame((x,y,z+h-.04),.34,e)
def wall(x0,x1,z0,z1,f,mat,nx=420,nz=300,y=0):
    X,Zz=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(z0,z1,nz)); Y=y+f(X,Zz); o=grid(0,1,0,1,nx,nz,lambda a,b:a*0,mat); V=np.stack([X,Y,Zz],-1).reshape(-1,3).astype(np.float32); o.data.vertices.foreach_set('co',V.ravel()); o.data.update(); return o
