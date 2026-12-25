# coches.py: autos deportivos ORIGINALES (diseño y nombres propios, sin marcas) para Carretera → /home/claude/b3/coches/*.png
from guion import *
import sys
from PIL import Image
from scipy.interpolate import PchipInterpolator as PC, CubicSpline
OUT='/home/claude/b3/coches/'
def laca(col,met=.35,nm='laca'):
    m=simple(col,.28,met); b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    for k,v in (('Coat Weight',1.0),('Coat Roughness',.03)):
        if k in b.inputs: b.inputs[k].default_value=v
    return m
def loft(nm,secs,mat):
    n=len(secs[0]); V=[p for s in secs for p in s]; k=len(secs); F_=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple(range((k-1)*n,k*n))]
    o=mesh(nm,V,F_,mat); [setattr(q,'use_smooth',True) for q in o.data.polygons]; return o
def curva(P,n):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T)**.5)]; c=CubicSpline(d,P,bc_type='natural'); return c(np.linspace(0,d[-1],n))
def coche(c):
    pt=laca(c['col'],c.get('met',.4)); p2=laca(c['col2'],.2); vi=simple('#0c1118',.04,.3); ne=simple('#101113',.45); go_=simple('#141416',.85); cr=simple(c.get('rin','#d5dae2'),.30,.35); luz=simple('#ffffff',.2,0,'#dff0ff',6); roja=simple('#d01010',.25,0,'#ff1c10',5)
    X=np.linspace(-2.28,2.30,96)
    hom=PC([-2.28,-2.1,-1.4,-.6,.5,1.38,2.0,2.30],c['hom']); cen=PC([-2.28,-2.1,-1.4,-.6,.5,1.38,2.0,2.30],c['cen'])
    an=PC([-2.28,-2.12,-1.38,-.3,1.38,2.05,2.30],c.get('an',[.78,.93,1.03,.90,.98,.90,.62])); bajo=PC([-2.28,-2.0,-1.5,1.6,2.1,2.30],[.42,.26,.17,.17,.20,.34])
    S_=[]
    for x in X:
        w,s,z,b=float(an(x)),float(hom(x)),float(cen(x)),float(bajo(x)); h=s-b
        Q=curva([(0,b),(w*.80,b),(w*.965,b+.10*h),(w*(.955 if abs(x)<.95 else 1),b+.48*h),(w*.985,s-.10*h),(w*.86,s),(w*.45,z+.35*(s-z)*.4),(0,z)],22)
        S_.append([(x,-y,zz) for y,zz in Q]+[(x,y,zz) for y,zz in Q[::-1][1:-1]])
    o=loft('casco',S_,pt)
    for x in (-1.38,1.38):
      for sy in (-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.44,depth=.9,location=(x,sy*1.175,.385),rotation=(math.pi/2,0,0),vertices=64); q=bpy.context.object; q.data.materials.append(ne); m=o.modifiers.new('b','BOOLEAN'); m.object=q; m.operation='DIFFERENCE'; m.solver='EXACT'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier=m.name); bpy.data.objects.remove(q)

    # cabina
    a,b_=c['cab']; XX=np.linspace(a,b_,48); tz=PC([a,a+(b_-a)*.22,a+(b_-a)*.48,a+(b_-a)*.66,b_],[float(cen(a))-.03,c['alto']-c.get('caida',.17),c['alto'],c['alto']-.035,float(cen(b_))-.05]); S_=[]
    for x in XX:
        t=(x-a)/(b_-a); w=.80-.10*abs(t-.4)*2; z0=float(cen(x))-.10; z1=max(float(tz(x)),z0+.02); wt=w*(.70+.16*(1-min(1,(z1-z0)/.5)))
        Q=curva([(0,z0-.02),(w*.9,z0),(w,z0+.10*(z1-z0)),(wt*1.03,z0+.80*(z1-z0)),(wt*.82,z1-.015),(0,z1)],16); S_.append([(x,-y,zz) for y,zz in Q]+[(x,y,zz) for y,zz in Q[::-1][1:-1]])
    g=loft('vidrio',S_,vi); g.data.materials.append(pt if not c.get('techo2') else p2); g.data.materials.append(pt)
    for q in g.data.polygons:
        u=(q.center.x-a)/(b_-a); up=q.normal.z
        if up>.80 and .30<u<.68: q.material_index=1
        elif u<c.get('cola',.0) : q.material_index=2
    # faldón, difusor, spliter, tomas
    for y in (-.93,.93): box((0,y,.215),(1.75,.10,.075),ne,.02); box((-.62,y*.985,.56),(.50,.05,.20),ne,.04)
    box((2.12,0,.215),(.42,1.62,.045),ne,.015); box((2.235,0,.36),(.10,1.05,.14),ne,.04)
    box((-2.17,0,.36),(.16,1.45,.20),ne,.03); [box((-2.25,y,.32),(.07,.022,.18),pt,.0) for y in (-.5,-.25,0,.25,.5)]
    for y in c.get('esc',(-.28,.28)):
        bpy.ops.mesh.primitive_torus_add(major_radius=.062,minor_radius=.016,location=(-2.27,y,.44),rotation=(0,math.pi/2,0)); bpy.context.object.data.materials.append(cr)
    # luces pegadas a la carrocería
    for y in (-1,1):
        L=[(x,y*yy) for x,yy in c.get('faro',[(1.80,.80),(1.95,.70),(2.08,.56)])]
        for (x0,y0),(x1,y1) in zip(L,L[1:]):
            for t in np.linspace(0,1,7): x=x0+(x1-x0)*t; yy=y0+(y1-y0)*t; z=float(hom(x))-.02*0; k=abs(yy)/float(an(x)); z=float(cen(x))+(float(hom(x))-float(cen(x)))*min(1,(k/.86))**1.5-(0 if k<.86 else (k-.86)*.6); bpy.ops.mesh.primitive_uv_sphere_add(radius=.036,location=(x,yy,z+.002),segments=16,ring_count=8); s_=bpy.context.object; s_.scale=(1.3,1,.45); s_.data.materials.append(luz)
    zt=float(hom(-2.2))-.10; box((-2.235,0,zt),(.075,1.46,.035),roja,.012); [box((-2.215,y,zt),(.09,.30,.075),roja,.02) for y in (-.62,.62)]
    # alerón
    al=c.get('aleron')
    if al=='alto':
        z=float(cen(-1.95))+.30; box((-2.02,0,z),(.34,1.86,.030),ne,.012); [box((-1.98,y,z-.17),(.16,.025,.34),ne,.005) for y in (-.52,.52)]; [box((-2.02,y,z+.02),(.36,.02,.14),pt,.005) for y in (-.93,.93)]
    elif al=='pato': box((-2.12,0,float(cen(-2.1))+.045),(.22,1.55,.045),pt,.02)
    # franjas
    if c.get('franja'):
        for y in c['franja']:
            for rg in ((b_+.0,2.22),(-2.2,a)):
                P_=np.linspace(rg[0],rg[1],24); V=[(x,y+d,float(cen(x))+(float(hom(x))-float(cen(x)))*(min(1,abs(y+d)/(float(an(x))*.86)))**2+.012) for x in P_ for d in (-c.get('fw',.09),c.get('fw',.09))]; mesh('fr',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P_)-1)],p2)
            P_=np.linspace(a+(b_-a)*.30,a+(b_-a)*.68,16); V=[(x,y+d,float(tz(x))+.010-(abs(y+d)**2)*.05) for x in P_ for d in (-c.get('fw',.09),c.get('fw',.09))]; mesh('fr',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P_)-1)],p2)
    # ruedas
    for x in (-1.38,1.38):
        for y in (-1,1):
            yy=y*(.86 if x>0 else .89)
            lathe([(.31,-.13),(.375,-.135),(.392,-.10),(.397,0),(.392,.10),(.375,.135),(.31,.13)],(0,0,0),go_,64).matrix_world=Matrix.Translation((x,yy,.395))@Matrix.Rotation(math.pi/2,4,'X')
            lathe([(.29,-.12),(.325,-.137),(.325,.137),(.29,.12)],(0,0,0),cr,64).matrix_world=Matrix.Translation((x,yy,.395))@Matrix.Rotation(math.pi/2,4,'X')
            lathe([(.001,0),(.295,0),(.295,.02),(.001,.02)],(0,0,0),simple('#3a3d42',.4,.6),48).matrix_world=Matrix.Translation((x,yy,.395))@Matrix.Rotation(math.pi/2,4,'X')
            nr=c.get('rayos',5)
            for i in range(nr):
                an_=2*math.pi*i/nr+.3
                for dd in ((-.10,.10) if nr<=6 else (0,)):
                    q=box((0,0,0),(.27,.044,.035),cr,.01); q.matrix_world=Matrix.Translation((x,yy+y*.115,.395))@Matrix.Rotation(an_+dd,4,'Y')@Matrix.Translation((.155,0,0))
            bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=.05,location=(x,yy+y*.12,.395),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(p2)
    for y in (-1,1): e=box((b_-.36,y*.95,float(cen(.5))+.12),(.14,.20,.10),pt,.04); box((b_-.40,y*.84,float(cen(.5))+.05),(.05,.18,.03),ne,.01)
B=dict(hom=[.80,.88,.96,.82,.82,.90,.72,.50],cen=[.78,.84,.84,.80,.78,.70,.58,.46])
C={
 'fuego':dict(B,col='#d8260c',col2='#ffb21e',cab=(-1.55,1.12),alto=1.17,franja=(0,),fw=.13,aleron='alto',rin='#e0a02a',rayos=5),
 'leon':dict(col='#e6a412',col2='#17181b',met=.55,hom=[.84,.92,.97,.85,.85,.92,.76,.54],cen=[.82,.88,.88,.84,.84,.78,.64,.48],cab=(-1.95,.62),alto=1.24,franja=(-.22,.22),fw=.10,aleron='pato',rayos=10,rin='#2a2b2e',techo2=True),
 'aguila':dict(B,col='#f2f4f7',col2='#1c4fd6',met=.1,cab=(-1.75,1.05),alto=1.14,franja=(0,),fw=.22,aleron='pato',rayos=7),
 'gacela':dict(col='#0f8a4a',col2='#e9d9a8',met=.5,hom=[.76,.86,.96,.81,.80,.92,.72,.50],cen=[.74,.82,.84,.80,.78,.70,.58,.46],cab=(-1.85,.80),alto=1.20,cola=.12,aleron=None,rayos=6,rin='#d8c48a'),
 'relampago':dict(col='#16181f',col2='#38d3ff',met=.7,hom=[.74,.84,.97,.79,.78,.92,.70,.46],cen=[.72,.80,.84,.78,.74,.66,.52,.40],cab=(-1.45,1.25),alto=1.10,franja=(-.40,.40),fw=.035,aleron='alto',rayos=5,rin='#38d3ff'),
}
def luces(): light('AREA',(1,-5,5),(0,0,.5),700,(1,.97,.92),4); light('AREA',(5,2,4),(0,0,.5),420,(.85,.92,1),3); light('AREA',(-5,1,4.5),(0,0,.8),420,(1,.92,.85),3); light('AREA',(0,0,7),(0,0,0),420,(1,1,1),(5))
def saca(nm,cam_,rx,ry,spp,sz):
    s=S(); cam(*cam_); s.render.resolution_x=rx; s.render.resolution_y=ry; s.render.resolution_percentage=100; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; go('co_x',spp); a=Image.open('/home/claude/b3/out/co_x.png').convert('RGBA'); a=a.crop(a.getbbox()); a=a.resize((sz,int(a.height*sz/a.width)),Image.LANCZOS); a.save(OUT+nm+'.png'); print('OK',nm,a.size,flush=True)
if __name__=='__main__':
    K=[k for k in sys.argv[1:] if k in C] or list(C); spp=int(next((q[4:] for q in sys.argv if q.startswith('spp=')),'48'))
    for k in K:
        reset(); HAZE[0]=None; coche(C[k]); luces()
        saca(k+'_f',((6.4,-6.6,2.7),(.05,0,.55),62,9,11),1000,560,spp,760); saca(k+'_a',((-8.6,0,4.9),(.05,0,.55),54,10,8),440,440,spp,300)
