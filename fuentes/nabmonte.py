import sys;sys.path.insert(0,'/home/claude/b3')
import pases as pz,time
from col import *
import col
pz.nabuco=nabuco
m=sys.argv[1]; D=f'/home/claude/b3/nab_{m}/'; os.makedirs(D,exist_ok=True) if (os:=__import__('os')) else 0
t0=time.time(); log=lambda *a:print('NAB',m,round(time.time()-t0),*a,flush=True)
nabuco(m=='n'); s=S(); T=col.ST; eo,ob,ce,pi,mg=T['eo'],T['ob'],T['ce'],T['pi'],T['mg']
s.cycles.samples=12; eo.hide_render=True; [setattr(o,'visible_camera',False) for _,e in INST for o in bpy.data.collections[e['c']].objects]; [setattr(o,'visible_camera',False) for o in s.objects if 'att' in o]; mg.hide_render=False; render(D+'monte.png'); log('fondos')
# máscara del monte
for o in s.objects: o.pass_index=0
mg.pass_index=10; w0=s.world; s.world=None; vl=s.view_layers[0]; mt,_,n,l=nt('ov'); em=n.new('ShaderNodeEmission'); l.new(em.outputs[0],next(x for x in n if x.type=='OUTPUT_MATERIAL').inputs[0]); cb=n.new('ShaderNodeMath'); cb.operation='MULTIPLY'; cb.inputs[1].default_value=.1; l.new(n.new('ShaderNodeObjectInfo').outputs['Object Index'],cb.inputs[0]); l.new(cb.outputs[0],em.inputs[0]); vl.material_override=mt; vt=s.view_settings.view_transform; ex=s.view_settings.exposure; lk=s.view_settings.look; s.view_settings.look='None'; s.view_settings.view_transform='Raw'; s.view_settings.exposure=0; q=s.cycles.use_denoising; s.cycles.use_denoising=False; render(D+'mascara.png'); s.cycles.use_denoising=q; s.view_settings.view_transform=vt; s.view_settings.look=lk; s.view_settings.exposure=ex; vl.material_override=None; s.world=w0; mg.hide_render=True; log('monte listo')
