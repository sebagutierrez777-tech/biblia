# lámpara de aceite (apagada/encendida) y 4 piedras de memoria, con fondo transparente
import bpy,math,random,sys
from mathutils import Vector,noise
O='/home/claude/oyp/r/'
def base(res):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=96; s.cycles.use_denoising=True; s.render.film_transparent=True
    s.render.resolution_x,s.render.resolution_y=res; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=-.55
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55; return s
def luz(p,e,t,c):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=t; l.color=c; o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
def cam(p,q,sc):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=sc; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
def mat(col,rug=.8,bump=.25,esc=14,var=.25):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rug
    t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=esc; t.inputs['Detail'].default_value=8; r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.75
    r.color_ramp.elements[0].color=[c*(1-var) for c in col]+[1]; r.color_ramp.elements[1].color=[min(1,c*(1+var)) for c in col]+[1]; n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color'])
    bu=n.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.05; n.links.new(t.outputs[0],bu.inputs['Height']); n.links.new(bu.outputs[0],b.inputs['Normal']); return m
def malla(vs,fs,m):
    me=bpy.data.meshes.new('x'); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new('x',me); bpy.context.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    return o
def lampara(on):
    s=base((240,200)); M=mat((.50,.22,.105),.78,.3,18)
    # cuerpo: perfil girado, estirado hacia el pico
    P=[(.0,-.30),(.50,-.30),(.62,-.27),(.86,-.12),(.95,.03),(.86,.17),(.62,.26),(.44,.27),(.38,.22),(.33,.20),(.30,.10),(.0,.06)]; N=72; vs=[];fs=[]
    for i in range(N):
        a=2*math.pi*i/N; c,sn=math.cos(a),math.sin(a); k=max(0,-c)**9
        for j,(r,z) in enumerate(P):
            f=1+ (.98*k if 2<=j<=6 else .35*k if j==1 else 0); vs.append((c*r*f,sn*r*(1-.12*k),z*1.55+(.13*k if 2<=j<=6 else 0)))
    L=len(P)
    for i in range(N):
        for j in range(L-1): fs.append((i*L+j,((i+1)%N)*L+j,((i+1)%N)*L+j+1,i*L+j+1))
    o=malla(vs,fs,M); o.modifiers.new('s','SUBSURF').render_levels=2
    # asa
    bpy.ops.mesh.primitive_torus_add(major_radius=.27,minor_radius=.075,location=(1.03,0,.08),rotation=(math.pi/2,0,0),major_segments=48,minor_segments=20); t=bpy.context.object; t.data.materials.append(M); [setattr(p,'use_smooth',True) for p in t.data.polygons]
    # aceite y mecha
    bpy.ops.mesh.primitive_cylinder_add(radius=.31,depth=.02,location=(0,0,.2),vertices=48); q=bpy.context.object; m=bpy.data.materials.new('a'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.10,.045,.01,1); b.inputs['Roughness'].default_value=.12; q.data.materials.append(m)
    X=-1.66; bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.22,location=(X,0,.30),vertices=16); q=bpy.context.object; m=bpy.data.materials.new('w'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.05,.035,.025,1) if on else (.55,.47,.36,1); q.data.materials.append(m)
    if on:
        def fl(k,h,col,e,y):
            vs=[];fs=[];n=32;R=24
            for j in range(R+1):
                u=j/R; r=k*(math.sin(math.pi*u**.62))**.9*(1-u*.35)+.001
                for i in range(n): a=2*math.pi*i/n; vs.append((X+math.cos(a)*r+.03*math.sin(u*4),y+math.sin(a)*r*.6,.30+u*h))
            for j in range(R):
                for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
            m=bpy.data.materials.new('f'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0],out.inputs[0]); malla(vs,fs,m)
        fl(.27,1.02,(1,.20,.004),2.1,0); fl(.15,.62,(1,.62,.08),5,-.3)
        l=bpy.data.lights.new('p','POINT'); l.energy=55; l.color=(1,.55,.18); l.shadow_soft_size=.2; q=bpy.data.objects.new('p',l); bpy.context.collection.objects.link(q); q.location=(X+.1,-.35,.95)
    luz((-3,-4,5),420 if on else 330,3,(1,.93,.82)); luz((4,-2,3),120,3,(.8,.88,1)); cam((0,-6,3.1),(-.22,0,.34),3.55)
    s.render.filepath=O+('lam_on.png' if on else 'lam_off.png'); bpy.ops.render.render(write_still=True)
def piedra(i,col,sx,sz,sem):
    s=base((330,270)); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1); o=bpy.context.object; random.seed(sem); D=Vector((sem*3.1,sem*1.7,sem))
    C=[Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-.2,1))).normalized() for _ in range(9)]
    for v in o.data.vertices:
        p=v.co.normalized(); r=1+.22*noise.noise(p*1.4+D)+.07*noise.noise(p*4+D)+.022*noise.noise(p*13+D)
        for c in C:
            d=p.dot(c); 
            if d>.80: r-= (d-.80)*.55
        q=p*r; v.co=(q.x*sx,q.y*.9,max(q.z,-.55)*sz)
    for f in o.data.polygons: f.use_smooth=True
    o.data.materials.append(mat(col,.9,.55,7,.35)); luz((-3,-4,5),520,2.4,(1,.92,.80)); luz((4,-1,2.5),110,3,(.78,.86,1)); cam((0,-6,2.3),(0,0,.18*sz),3.15)
    s.render.filepath=O+f'pie{i}.png'; bpy.ops.render.render(write_still=True)
lampara(True); lampara(False)
for i,a in enumerate([((.46,.31,.19),1.22,1.0,3),((.36,.34,.29),1.3,.86,8),((.42,.25,.15),1.02,1.22,14),((.30,.31,.34),1.28,.95,21)]): piedra(i,*a)
