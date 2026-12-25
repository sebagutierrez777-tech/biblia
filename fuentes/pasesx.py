import sys;sys.path.insert(0,'/home/claude/b3')
import time,json,os
from sc40 import *
import OpenEXR
PART=dict(body=0,eye_l=0,eye_r=0,brow=4,hair=4,beard=4,tunic=1,belt=1,aba=2,veil=3)
def pases(k,m):
    globals()[k](m=='n'); s=S(); bpy.context.view_layer.update(); acts=set()
    for i,(n,e) in enumerate(INST):
        c=bpy.data.collections[e['c']]
        for o in c.objects: o.pass_index=1000+i*10+PART.get(o.name.split('.')[0][len(n)+1:],0); acts.add(o); [(setattr(u,'render_levels',0),setattr(u,'levels',0)) for u in o.modifiers if u.type=='SUBSURF' and len(INST)>11]
    for o in s.objects:
        if 'att' in o and o['att'] is not None: o.pass_index=1000+int(o['att'])*10+5; acts.add(o)
        elif o in acts or o.type!='MESH': continue
        else:
            b=o.name.split('.')[0]; mt=(o.data.materials[0].name if o.data.materials and o.data.materials[0] else '').split('.')[0]
            o.pass_index={'leaves':1,'fr':1,'g':2,'tent':3,'li':3,'sail':4,'tor':6,'pil':8,'pared':8,'ov':7}.get(b,5 if mt=='water' else 9)
    # pases de posición e índice
    vl=s.view_layers[0]
    q=(s.cycles.samples,s.cycles.use_denoising,s.cycles.pixel_filter_type,s.cycles.use_adaptive_sampling); s.cycles.samples=1; s.cycles.use_denoising=False; s.cycles.pixel_filter_type='BOX'; s.cycles.filter_width=.01; s.cycles.use_adaptive_sampling=False
    im=s.render.image_settings
    im.file_format='OPEN_EXR'; im.color_depth='32'; w0=s.world; s.world=None; R={}
    for t in ('pos','idx'):
        mt,t_,n,l=nt('ov'+t); mt.cycles.emission_sampling='NONE'; em=n.new('ShaderNodeEmission'); l.new(em.outputs[0],next(x for x in n if x.type=='OUTPUT_MATERIAL').inputs[0])
        if t=='pos': l.new(n.new('ShaderNodeNewGeometry').outputs['Position'],em.inputs[0])
        else: cb=n.new('ShaderNodeCombineXYZ'); l.new(n.new('ShaderNodeObjectInfo').outputs['Object Index'],cb.inputs[0]); l.new(cb.outputs[0],em.inputs[0])
        E_=os.environ.get('ETAPA'); f=f'/tmp/p_{k}_{m}_{t}.exr'
        if E_ and E_ not in ('fin',t): continue
        if E_!='fin': vl.material_override=mt; render(f)
        if E_ in ('pos','idx'): os._exit(0)
        ch=OpenEXR.File(f,separate_channels=True).channels(); R[t]=np.stack([ch[c].pixels for c in 'RGB'],-1); os.remove(f)
    vl.material_override=None; s.world=w0; idx=R['idx'][...,0]; pos=R['pos']; cam_=s.camera; vm=np.array(cam_.matrix_world.inverted())
    np.savez_compressed(f'/home/claude/b3/pas/{k}_{m}.npz',idx=np.round(idx).astype(np.int32),pos=pos.astype(np.float32),vm=vm,f=cam_.data.lens/36*1200,names=np.array([n for n,_ in INST]),mats=np.array([np.array(e.matrix_world) for _,e in INST]) if INST else np.zeros((0,4,4)))
    # fondo limpio (sin figuras a la vista, pero con sus sombras)
    im.file_format='PNG'; im.color_depth='8'; s.cycles.samples=9; s.cycles.use_denoising=True; s.cycles.pixel_filter_type='BLACKMAN_HARRIS'; s.cycles.filter_width=1.5; s.cycles.use_adaptive_sampling=True
    if acts:
        for o in acts: o.visible_camera=False
        render(f'/home/claude/b3/pas/{k}_{m}_plato.png')
if __name__=='__main__':
    os.makedirs('/home/claude/b3/pas',exist_ok=True)
    for a in sys.argv[1:]:
        k,md=a.split(':')
        for m in md:
            t=time.time()
            try: pases(k,m); print('PASE',k,m,round(time.time()-t),flush=True)
            except Exception:
                import traceback; traceback.print_exc(); print('MAL',k,m,flush=True)
