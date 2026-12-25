# autos.py: arte 3D para Pizza, Carretera, Persecución y Ruta → site/img/jg
from guion import *
import sys
from PIL import Image
OUT='/home/claude/site/img/jg/'
def pinta(nm,cam_,rx,ry,box_=None,sz=None,spp=60,op=False):
    s=S(); cam(*cam_); s.render.resolution_x=rx; s.render.resolution_y=ry; s.render.resolution_percentage=100; s.render.film_transparent=not op; s.render.image_settings.color_mode='RGBA'; go('au_x',spp)
    a=Image.open('/home/claude/b3/out/au_x.png').convert('RGBA')
    if not op: a=a.crop(a.getbbox())
    if sz: a=a.resize((sz,int(a.height*sz/a.width)),Image.LANCZOS)
    (a if not op else a.convert('RGB')).save(OUT+nm+'.webp',quality=86); a.save(f'/tmp/pg/{nm}.png'); print(nm,a.size,flush=True)
def luces(): light('AREA',(-3,-4,6),(0,0,.5),620,(1,.95,.86),3); light('AREA',(4,-2,4),(0,0,.5),260,(.8,.88,1),3); light('AREA',(0,5,5),(0,0,.8),260,(1,.92,.8),2)
def perfil(pts,w,mat,nm,bev=.05):
    """silueta lateral (x,z) extruida en y"""
    n=len(pts); V=[(x,-w,z) for x,z in pts]+[(x,w,z) for x,z in pts]; F_=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh(nm,V,F_,mat); 
    m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=4; m.limit_method='ANGLE'; return o
def auto(col,col2,sirena):
    pt=simple(col,.22,.15); p2=simple(col2,.22,.1); vi=simple('#16202c',.06,.2); go_=simple('#17181a',.8); cr=simple('#c8ccd2',.15,1); luz=simple('#fff4cf',.3,0,'#fff0b8',1.6); roja=simple('#c01818',.3,0,'#ff2a1a',1.0)
    perfil([(-2.15,.34),(-2.2,.82),(-2.05,.98),(-1.25,1.04),(1.0,1.02),(2.05,.88),(2.2,.66),(2.18,.34)],.86,pt,'casco',.09)
    perfil([(-1.55,1.0),(-1.05,1.50),(.35,1.52),(1.05,1.0)],.72,vi,'vidrio',.05); perfil([(-1.02,1.47),(-.98,1.55),(.30,1.57),(.36,1.48)],.70,p2,'techo',.03)
    for x in (-.36,): box((x,0,1.26),(.07,1.47,.52),pt,.01)
    for y in (-.875,.875): box((-.35,y,.66),(1.75,.02,.52),p2,.03); [box((q,y*1.012,.86),(.2,.02,.035),cr,.01) for q in (-.85,.1)]
    for x in (-1.35,1.35):
        for y in (-.80,.80):
            for r_,w,m in ((.40,.26,go_),(.24,.28,cr)):
                bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=w,location=(x,y,.40),rotation=(math.pi/2,0,0),vertices=48); o=bpy.context.object; o.data.materials.append(m); b=o.modifiers.new('b','BEVEL'); b.width=.04; b.segments=3; [setattr(q,'use_smooth',True) for q in o.data.polygons]
    for y in (-.6,.6): box((2.17,y,.72),(.08,.34,.15),luz,.03); box((-2.17,y,.78),(.08,.36,.14),roja,.03)
    box((2.2,0,.45),(.10,1.6,.16),cr,.04); box((-2.2,0,.45),(.10,1.6,.16),cr,.04); box((-2.24,0,.68),(.03,.46,.14),simple('#f2f2ee',.5),.01)
    if sirena: box((-.35,0,1.62),(.30,1.1,.07),go_,.02); box((-.35,-.30,1.70),(.24,.46,.13),simple('#1c5cff',.2,0,'#2a6bff',2.2),.04); box((-.35,.30,1.70),(.24,.46,.13),simple('#ff2020',.2,0,'#ff2a20',2.2),.04)
A=sys.argv[1:]
if 'lado' in A:
    for nm,c1,c2,si in (('patrulla','#17263f','#f1f1ec',True),('fuga','#b3261e','#8f1b15',False)):
        reset(); HAZE[0]=None; auto(c1,c2,si); luces(); pinta(nm+'l',((.6,-11,2.2),(0,0,.85),60,11,8),640,320,sz=260)
if 'atras' in A:
    reset(); HAZE[0]=None; auto('#17263f','#f1f1ec',True); luces(); light('AREA',(-6,0,4),(-1,0,.8),300,(1,.95,.86),3); pinta('patrullaa',((-8.2,0,6.6),(.15,0,.7),52,10,8),400,460,sz=190)
if 'pizza' in A:
    reset(); HAZE[0]=None; r=np.random.RandomState(4); ma=rock('#b8742f','#e2a85a',3.0,.18); qu=rock('#e0962a','#f8d26a',2.4,.10); sa=simple('#a8261a',.45); pe=rock('#8f1d14','#c43a26',4,.08); ol=simple('#23211c',.3); al=simple('#3f7a2e',.55)
    lathe([(.001,0),(2.55,0),(2.72,.08),(2.76,.20),(2.68,.33),(2.50,.36),(2.38,.26),(2.34,.16),(.001,.16)],(0,0,0),ma,160); lathe([(.001,.17),(2.40,.17),(2.42,.20),(.001,.21)],(0,0,0),sa,120)
    V=[];nr,na=70,240
    for j in range(nr):
        for k in range(na): a=2*math.pi*k/na; R=(2.33+.05*math.sin(9*a)+.03*math.sin(17*a+1))*j/(nr-1); x,y=R*math.cos(a),R*math.sin(a); V.append((x,y,.262+.06*(float(vnoise(np.array(x*1.7+9),np.array(y*1.7),3))-.5)-.06*(j/(nr-1))**12))
    mesh('queso',V,[(j*na+k,(j+1)*na+k,(j+1)*na+(k+1)%na,j*na+(k+1)%na) for j in range(nr-1) for k in range(na)],qu)
    for i in range(8):
        for R,da in ((1.05,.0),(1.78,.21),(1.80,-.21)): a=math.radians(22.5*0+45*i)+da; lathe([(.001,.05),(.20,.05),(.235,.035),(.24,.0),(.001,0)],(R*math.cos(a),R*math.sin(a),.25),pe,40)
        a=math.radians(45*i+22.5*.62); R=1.42; [lathe([(.045,.0),(.09,.0),(.10,.03),(.09,.06),(.045,.06),(.04,.03),(.045,0)],(R*math.cos(a)+dx,R*math.sin(a)+dy,.26),ol,24) for dx,dy in ((0,0),)]
        a=math.radians(45*i-14); boulder((2.08*math.cos(a),2.08*math.sin(a),.27),(.13,.07,.02),al,i,i,4,.4)
    ne=simple('#7a3a16',.8)
    for i in range(4): a=math.radians(45*i+22.5); u=Vector((math.cos(a),math.sin(a),0)); v=Vector((-u.y,u.x,0))*.024; mesh('corte%d'%i,[tuple(u*2.70*s1+v*s2+Vector((0,0,.40 if 0 else .385))) for s1,s2 in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],ne)
    light('AREA',(-3,3,6),(0,0,0),700,(1,.94,.82),2.4); light('AREA',(3,-3,5),(0,0,0),200,(1,.9,.8),3); pinta('pizza',((0,0,14),(0,0.0001,0),85,14,16),900,900,sz=560)
if 'camino' in A:
    reset(); HAZE[0]=None; asf=rock('#3a3a3c','#5c5a58',8,.10); f=lambda X,Y:np.where(np.abs(X)<3.05,0,.10+.35*(fbm(X*.8,np.sin(Y*math.pi/5)*1.2+np.cos(Y*math.pi/5)*.4,4,5)))*1.0; grid(-5,5,-6,6,300,360,f,earth('#a8763f','#d8ac6c','#8a7a48',.15,.9)); box((0,0,.02),(6.1,12,.04),asf,.0)
    bl=simple('#f2efe4',.7); am=simple('#e8b030',.6)
    for x in (-1,1):
        for y in np.arange(-5.625,6,1.25): box((x,y,.045),(.09,.70,.01),bl,.0)
    for x in (-2.92,2.92): box((x,0,.045),(.08,12,.01),am,.0)
    r=np.random.RandomState(2); rk=rock('#8a6a48','#c8a67a',2,.2)
    for i in range(14): s=(-1)**i; x=s*r.uniform(3.25,3.7); y=r.uniform(-4.4,4.4); q=r.uniform(.08,.22); boulder((x,y,.12),(q,q,q*.7),rk,i,i,4,.4)
    for i in range(10): s=(-1)**i; planta(s*r.uniform(3.25,3.6),r.uniform(-4.3,4.3),.12,.16,i,240,'#7f8a48',('#9aa25c','#b8b070'))
    light('SUN',(-4,3,8),(0,0,0),3.2,(1,.93,.8),.02) if 0 else light('AREA',(-9,6,14),(0,0,0),5200,(1,.92,.78),4); light('AREA',(6,-6,12),(0,0,0),1400,(.85,.9,1),8)
    s=S(); pinta('camino',((0,0,24),(0,.0001,0),85,24,16),480,667,sz=480,op=True)
