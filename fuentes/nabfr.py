import sys;sys.path.insert(0,'/home/claude/b3')
import pases as pz,time
from col import *
import col
pz.nabuco=nabuco
m=sys.argv[1]; D=f'/home/claude/b3/nab_{m}/'; os.makedirs(D,exist_ok=True) if (os:=__import__('os')) else 0
t0=time.time(); log=lambda *a:print('NAB',m,round(time.time()-t0),*a,flush=True)
if not os.path.exists(D+'still.ok'):
    nabuco(m=='n'); go(f'nabuco_{m}',26); open(D+'still.ok','w').write('1'); log('imagen')
pz.pases('nabuco',m); log('pases'); s=S(); T=col.ST; eo,ob,ce,pi,mg=T['eo'],T['ob'],T['ce'],T['pi'],T['mg']
s.cycles.samples=12; eo.hide_render=True; render(D+'vacio.png'); mg.hide_render=False; render(D+'monte.png'); log('fondos')
# máscara del monte
for o in s.objects: o.pass_index=0
mg.pass_index=10; w0=s.world; s.world=None; vl=s.view_layers[0]; mt,_,n,l=nt('ov'); em=n.new('ShaderNodeEmission'); l.new(em.outputs[0],next(x for x in n if x.type=='OUTPUT_MATERIAL').inputs[0]); cb=n.new('ShaderNodeMath'); cb.operation='MULTIPLY'; cb.inputs[1].default_value=.1; l.new(n.new('ShaderNodeObjectInfo').outputs['Object Index'],cb.inputs[0]); l.new(cb.outputs[0],em.inputs[0]); vl.material_override=mt; vt=s.view_settings.view_transform; ex=s.view_settings.exposure; lk=s.view_settings.look; s.view_settings.look='None'; s.view_settings.view_transform='Raw'; s.view_settings.exposure=0; q=s.cycles.use_denoising; s.cycles.use_denoising=False; render(D+'mascara.png'); s.cycles.use_denoising=q; s.view_settings.view_transform=vt; s.view_settings.look=lk; s.view_settings.exposure=ex; vl.material_override=None; s.world=w0; mg.hide_render=True; log('mascara')
# ---- cuadros
s.render.use_persistent_data=True; s.render.use_border=True; s.render.use_crop_to_border=False; s.render.border_min_y=0; s.render.border_max_y=1; s.cycles.samples=9
pi.hide_render=False; eo.hide_render=False; s.render.border_min_x=.60; s.render.border_max_x=1.0
A=Vector((X0+62,170,44)); Bp=Vector((X0+2.6,Y0-1.4,.9)); I0,I1=44,76
for f in range(I0,I1):
    p=D+f'f{f:03d}.png'; u=((f-I0)/(I1-I0)); u=u**1.35; pi.location=A.lerp(Bp,u)+Vector((0,0,9*4*u*(1-u))); pi.rotation_euler=(u*5,u*3.4,-u*4); 
    if not os.path.exists(p): render(p)
log('piedra'); eo.hide_render=True; [setattr(o,'hide_render',False) for o in ob]; s.render.border_min_x=.40; s.render.border_max_x=.86
r=np.random.RandomState(7); N=len(ob); h=(ce[:,2]+1.25)/28.; ts=.02+h*.42+r.uniform(0,.06,N); low=h<.2
v=np.stack([-2.0+r.normal(0,2.4,N),r.normal(0,2.0,N),r.normal(.4,1.4,N)],1); v[low]=np.stack([-8+r.normal(0,5,N),r.normal(-1,4,N),r.uniform(3,10,N)],1)[low]
ax=r.normal(size=(N,3)); ax/=np.linalg.norm(ax,axis=1)[:,None]; om=r.uniform(.6,3.4,N); td=1.75+r.uniform(0,.95,N)+.25*h; P_=ce.copy(); ang=np.zeros(N); sc=np.ones(N); t=0; sub=8; dt=1/20*1.2/sub
pr=Vector(Bp)
for f in range(I1,I1+58):
    for _ in range(sub):
        t+=dt; g=t>ts; v[g,2]-=9.8*dt; w=t>td; v[w,0]+=(-22-v[w,0])*dt*1.6; v[w,2]+=(3-v[w,2])*dt*2.2; P_[g]+=v[g]*dt; ang[g]+=om[g]*dt
        hit=(P_[:,2]<-.6)&(v[:,2]<0)&~w; v[hit,2]*=-.22; v[hit,0]*=.72; v[hit,1]*=.72; om[hit]*=.6; P_[hit,2]=-.6; sc[w]=np.clip(1-(t-td[w])/.75,0.001,1)
    for i,o in enumerate(ob): o.location=P_[i]; o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(ang[i],*ax[i]); o.scale=(sc[i],)*3; o.hide_render=bool(sc[i]<.01)
    k=min(1,(f-I1)/14); pi.location=pr+Vector((-2.2*k,.6*k,.35*abs(math.sin(k*6))*(1-k))); pi.rotation_euler=(5+k,3.4-k*.8,-4)
    p=D+f'f{f:03d}.png'
    if not os.path.exists(p): render(p)
log('derrumbe')
