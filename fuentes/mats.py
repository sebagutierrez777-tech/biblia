import bpy,math,numpy as np
from mathutils import Vector
def nt(n):
    m=bpy.data.materials.new(n); 
    try: m.use_nodes=True
    except Exception: pass
    t=m.node_tree; return m,t,t.nodes,t.links
def P(ns): return next(n for n in ns if n.type=='BSDF_PRINCIPLED')
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def noise(ns,ls,scale,det=6,rough=.6,vec=None,dist=0):
    n=ns.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist
    if vec: ls.new(vec,n.inputs['Vector'])
    return n
def ramp(ns,ls,src,stops):
    r=ns.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for x,(p,c) in zip(e,stops): x.position=p; x.color=lin(c) if isinstance(c,str) else (c,c,c,1)
    ls.new(src,r.inputs[0]); return r
def bump(ns,ls,src,st,dist,prev=None):
    b=ns.new('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=dist; ls.new(src,b.inputs['Height'])
    if prev: ls.new(prev.outputs[0],b.inputs['Normal'])
    return b
def skin(tone='#b07a55',hcol='#1d130c'):
    m,t,n,l=nt('skin'); p=P(n); c=lin(tone); tc=n.new('ShaderNodeTexCoord').outputs['Object']
    a=noise(n,l,22,5,.6,tc); r=ramp(n,l,a.outputs[0],[(.3,.82),(.7,1.12)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=c; l.new(r.outputs[0],mx.inputs[7]); at=n.new('ShaderNodeAttribute'); at.attribute_name='pelo'; m2=n.new('ShaderNodeMix'); m2.data_type='RGBA'; l.new(at.outputs['Fac'],m2.inputs[0]); l.new(mx.outputs[2],m2.inputs[6]); hc=lin(hcol); m2.inputs[7].default_value=(hc[0]*.8,hc[1]*.8,hc[2]*.8,1); l.new(m2.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.52; p.inputs['Subsurface Weight'].default_value=.18; p.inputs['Subsurface Radius'].default_value=(.012,.005,.003); p.inputs['Subsurface Scale'].default_value=1
    b=bump(n,l,noise(n,l,900,3,.6,tc).outputs[0],.12,.0006); l.new(b.outputs[0],p.inputs['Normal']); return m
def fabric(col,col2=None,stripes=None,rough=.92,weave=1):
    m,t,n,l=nt('fab'); p=P(n); tc=n.new('ShaderNodeTexCoord').outputs['Object']; c=lin(col)
    a=noise(n,l,9,8,.65,tc); r=ramp(n,l,a.outputs[0],[(.25,.72),(.75,1.14)]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; mx.inputs[6].default_value=c
    if stripes:
        s=n.new('ShaderNodeSeparateXYZ'); l.new(tc,s.inputs[0]); at=n.new('ShaderNodeMath'); at.operation='ARCTAN2'; l.new(s.outputs[1],at.inputs[0]); l.new(s.outputs[0],at.inputs[1])
        mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=stripes; l.new(at.outputs[0],mu.inputs[0]); fr=n.new('ShaderNodeMath'); fr.operation='FRACT'; l.new(mu.outputs[0],fr.inputs[0])
        rr=ramp(n,l,fr.outputs[0],[(0,col),(.62,col),(.64,col2),(.9,col2),(.92,col)]); rr.color_ramp.interpolation='CONSTANT'; l.new(rr.outputs[0],mx.inputs[6])
    l.new(r.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough; p.inputs['Sheen Weight'].default_value=.25; p.inputs['Sheen Roughness'].default_value=.5; p.inputs['Specular IOR Level'].default_value=.2
    w=n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=160; w.inputs['Distortion'].default_value=1.2; l.new(tc,w.inputs['Vector']); b=bump(n,l,w.outputs[1],.25*weave,.0012); b=bump(n,l,noise(n,l,45,6,.6,tc).outputs[0],.35,.006,b); l.new(b.outputs[0],p.inputs['Normal']); return m
def hairm(col='#1c120b',rough=.42):
    m,t,n,l=nt('hair'); p=P(n); n.remove(p); h=n.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; c=lin(col); h.inputs['Color'].default_value=c; h.inputs['Roughness'].default_value=rough; h.inputs['Radial Roughness'].default_value=.5; [setattr(i,'default_value',.4) for i in h.inputs if 'Random' in i.name and i.name.endswith('Color')]
    o=next(x for x in n if x.type=='OUTPUT_MATERIAL'); l.new(h.outputs[0],o.inputs[0]); return m
def eyem():
    m,t,n,l=nt('eye'); p=P(n); p.inputs['Base Color'].default_value=(.12,.07,.045,1); p.inputs['Roughness'].default_value=.12; return m
def simple(col,rough=.6,metal=0,em=None,es=0):
    m,t,n,l=nt('s'); p=P(n); p.inputs['Base Color'].default_value=lin(col); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if em: p.inputs['Emission Color'].default_value=lin(em); p.inputs['Emission Strength'].default_value=es
    return m
def actor(name,loc,rz=0,s=1,tunic='#b9a78a',aba='#6a4a34',veil='#cfc3ab',belt='#4a3020',tone='#a8754f',haircol='#2a1a10',tstripe=None,astripe=None,vstripe=None,z=None,hd=.3,lo=False,lib='/home/claude/b3/lib'):
    with bpy.data.libraries.load(f'{lib}/{name}.blend') as (a,b): b.collections=[name]
    c=b.collections[0]; e=bpy.data.objects.new('A_'+name,None); bpy.context.scene.collection.objects.link(e); bpy.context.scene.collection.children.link(c)
    M=dict(body=skin(tone,haircol),eye_l=eyem(),eye_r=eyem(),tunic=fabric(tunic,*(tstripe or ())),aba=fabric(aba,*(astripe or ())),veil=fabric(veil,*(vstripe or ()),weave=.6),belt=fabric(belt),hair=hairm(haircol),beard=hairm(haircol),brow=hairm(haircol))
    from scipy.spatial import cKDTree
    bo=next(o for o in c.objects if '_body' in o.name); BV=np.zeros(len(bo.data.vertices)*3,np.float32); bo.data.vertices.foreach_get('co',BV); BV=BV.reshape(-1,3); pe=np.zeros(len(BV),np.float32)
    for o in c.objects:
        if o.type=='CURVES':
            q=np.zeros(len(o.data.points)*3,np.float32); o.data.attributes['position'].data.foreach_get('vector',q); sg=len(o.data.points)//len(o.data.curves); d,_=cKDTree(q.reshape(-1,3)[::sg]).query(BV); f=1.0 if 'hair' in o.name else .75; pe=np.maximum(pe,f*np.clip(1.6-d/.006,0,1))
    bo.data.attributes.new('pelo','FLOAT','POINT').data.foreach_set('value',pe)
    for o in c.objects:
        k=o.name.split('.')[0][len(name)+1:]; mt=M.get(k)
        for u in o.modifiers:
            if u.type=='SUBSURF':
                u.use_limit_surface=False; u.quality=1
                if lo: u.render_levels=0
        if o.type=='CURVES' and hd<1:
            n=len(o.data.curves); rs=np.random.RandomState(1); o.data.remove_curves(indices=[int(i) for i in np.nonzero(rs.rand(n)>hd)[0]]); a=o.data.attributes['radius']; v=np.zeros(len(a.data),np.float32); a.data.foreach_get('value',v); a.data.foreach_set('value',v*hd**-.6)
        if mt: o.data.materials.clear(); o.data.materials.append(mt)
        o.parent=e; o.matrix_parent_inverse.identity(); o.animation_data_clear()
    e.location=loc; e.rotation_euler=(0,0,math.radians(rz)); e.scale=(s,)*3; e['c']=c.name; return e
def setup(w=1200,h=480,spp=64,view='AgX',look=None,exp=0):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05
    s.cycles_curves.shape='RIBBONS'; s.cycles_curves.subdivisions=1; s.cycles.debug_use_hair_bvh=False
    s.cycles.max_bounces=6; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=3; s.cycles.transmission_bounces=4; s.cycles.transparent_max_bounces=12; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.view_settings.view_transform=view; s.view_settings.exposure=exp
    if look:
        try: s.view_settings.look=look
        except Exception as ex: print(ex)
    s.render.resolution_percentage=int(__import__('os').environ.get('PCT','100'))
    s.render.image_settings.file_format='PNG'; s.render.threads_mode='AUTO'
def cam(loc,to,lens=50,dof=None,f=4):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); c.lens=lens; c.clip_end=5000
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=f
    bpy.context.scene.camera=o; return o
def light(kind,loc,to=None,e=100,col=(1,1,1),size=1,spot=60,blend=.6):
    L=bpy.data.lights.new('l',kind); L.energy=e; L.color=col; o=bpy.data.objects.new('l',L); bpy.context.scene.collection.objects.link(o); o.location=loc
    if to: o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='SUN': L.angle=size
    elif kind=='AREA': L.size=size
    else: L.shadow_soft_size=size
    if kind=='SPOT': L.spot_size=math.radians(spot); L.spot_blend=blend
    return o
def world(col,st=1):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; 
    try: w.use_nodes=True
    except Exception: pass
    b=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=st; return w
def render(p): bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
