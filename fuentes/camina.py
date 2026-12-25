# camina.py n1 n2… : figuras que caminan de verdad (24 fases por ciclo de 2 pasos, tela simulada). lib/<n>.blend + anda/<n>.npz (desplazamiento absoluto respecto de la base)
import sys;sys.path.insert(0,'/home/claude/b3')
from cast import *
import actor,copy,time
from math import sin,cos,pi,radians as rd
NF=24
PASO={}                       # metros por ciclo
def fase(P,ph,A=24,brazo=18,codo=(12,26),carga=None,lean=4,bal=3):
    """ph 0..1: pierna izq. adelante en 0"""
    Q=copy.deepcopy(P); M=Q['aim']; R=Q['rot']
    for s,o in (('L',0),('R',.5)):
        w=2*pi*(ph+o); th=A*cos(w)+3                                   # cadera (adelante +)
        sw=max(0,-sin(w)); k=6+10*max(0,cos(w-.9))**2*(sin(w)>0)+54*sw**1.4   # rodilla: se dobla al traer la pierna
        v=lambda a,x:(x,-sin(rd(a)),-cos(rd(a))); kx=1 if s=='L' else -1
        M[f'upperleg01.{s}']=M[f'upperleg02.{s}']=v(th,.055*kx); M[f'lowerleg01.{s}']=M[f'lowerleg02.{s}']=v(th-k,.015*kx)
        pit=16*max(0,cos(w))**3-34*max(0,-cos(w))**2.2*(1 if sin(w)>-.5 else .4)      # punta arriba al apoyar talón, abajo al empujar
        M[f'foot.{s}']=(.12*kx,-cos(rd(pit-22)),sin(rd(pit-22)))
        if carga and s in carga: continue
        a=-brazo*cos(w)-2; c=codo[0]+codo[1]*max(0,-cos(w)); u=(.16*kx,-sin(rd(a)),-cos(rd(a))); l=(.05*kx,-sin(rd(a+c)),-cos(rd(a+c)))
        M[f'upperarm01.{s}']=M[f'upperarm02.{s}']=u; M[f'lowerarm01.{s}']=M[f'lowerarm02.{s}']=M[f'wrist.{s}']=l
    w=2*pi*ph
    for i,b in enumerate(('spine05','spine04','spine03','spine02','spine01')): R[b]=[((1,0,0),lean/5+.25*cos(2*w)),((0,0,1),(-1 if i<2 else 1)*1.5*cos(w)),((0,1,0),bal/5*sin(w))]
    for b in ('neck01','neck02','head'): R[b]=R.get(b,[])+[((1,0,0),-lean/3),((0,0,1),-1.0*cos(w))]
    return Q
def ciclo2(name,rig,pose,mov,body,layers,eyes,F2,out='/home/claude/b3/anda'):
    sc=bpy.context.scene; N=NF; REP=3; S=F2+12+N*REP; E=S+N; sc.frame_end=E+2; rb=rig.pose.bones['root']; loc0=rb.location.copy(); q0=rb.rotation_quaternion.copy()
    for l in layers: l.modifiers['cloth'].point_cache.frame_end=E+6
    cl=layers+eyes; [setattr(o,'hide_viewport',True) for o in cl]
    def piso():
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); m=body.evaluated_get(dg).data; v=np.zeros(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); return v.reshape(-1,3)[:,2].min()
    K={}
    def key(f,P,ph):
        apply_pose(rig,P,f); rb.location=loc0; rb.rotation_quaternion=q0
        i=None if ph is None else round(ph*N)%N
        if i not in K: sc.frame_set(f); rb.location=loc0; rb.rotation_quaternion=q0; K[i]=piso()
        M=rb.matrix.copy(); rb.matrix=Matrix.Translation((0,0,-K[i]+.004))@M; bpy.context.view_layer.update(); rb.keyframe_insert('location',frame=f); rb.keyframe_insert('rotation_quaternion',frame=f)
    ph0=lambda f:((f-S)%N)/N
    key(F2,pose,None)
    for f in range(F2+12,E+5,2): key(f,mov(pose,ph0(f),1),ph0(f))
    [setattr(o,'hide_viewport',False) for o in cl]
    def get():
        dg=bpy.context.evaluated_depsgraph_get(); r={}
        for o in [body]+layers+eyes: m=o.evaluated_get(dg).data; v=np.zeros(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); r[o.name]=v.reshape(-1,3)
        return r
    R=[]
    for f in range(F2,E+1):
        sc.frame_set(f)
        if f==F2: base=get()
        if f>=S: R.append(get())
    D={}
    for k in R[0]:
        A=np.stack([r[k] for r in R]); n=len(A)-1; t=np.arange(n+1)[:,None,None]/n; A=A-t*(A[-1]-A[0]); D[k]=(A[:-1]-base[k]).astype(np.float16); D[k+'_b']=base[k].astype(np.float32)
    # paso: cuánto retrocede el pie apoyado
    b=np.stack([r['body'] for r in R[:-1]]).astype(np.float32); z=b[...,2]; j=[np.argsort(z[i])[:60] for i in range(N)]; vy=np.median([np.median(b[(i+1)%N][j[i],1]-b[i][j[i],1]) for i in range(N)]); D['paso']=np.float32(abs(vy)*N)
    os.makedirs(out,exist_ok=True); np.savez(f'{out}/{name}.npz',**D); print('paso',name,float(D['paso'])); return max(abs(D[k]).max() for k in R[0])
actor.ciclo=ciclo2
bs=lambda **k:pose(DOWN('L',.16),DOWN('R',.16),*ST,bend=3,head=2,**k)
W={
'andaH':(dict(pose=bs(),aba={'hem':.34,'sl':.52},hair='mid',beard='full',age='mid',hem=.16),lambda P,ph,am:fase(P,ph,A=20,brazo=15)),
'andaV':(dict(pose=bs(),aba={'hem':.28,'sl':.52},hair='mid',beard='elder',age='old',hem=.14),lambda P,ph,am:fase(P,ph,A=19,brazo=12,lean=9)),
'andaJ':(dict(pose=bs(),hair='short',beard='short',belt=True,hem=.40,sleeve=(.07,.10),sl_len=.6),lambda P,ph,am:fase(P,ph,A=26,brazo=22)),
'andaM':(dict(pose=pose(arm('L',(.14,-.25,-1),(-.55,-.9,.25)),arm('R',(.14,-.25,-1),(-.55,-.9,.25)),*ST,head=5),sex='female',veil={'len':.62,'w':.30},beard='none',hem=.12),lambda P,ph,am:fase(P,ph,A=21,carga='LR',lean=3)),
'andaN':(dict(pose=bs(),age='child',hair='short',beard='none',belt=False,hem=.22),lambda P,ph,am:fase(P,ph,A=27,brazo=24)),
}
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time(); c,f=W[n]
        try:
            if not os.path.exists(f'lib/{n}.blend') or 'todo' in sys.argv: build(n,**c); print('LIB',n,round(time.time()-t),flush=True)
            r=build(n,mov=f,**c); print('OK',n,round(time.time()-t),round(float(r),3),flush=True)
        except Exception:
            import traceback; traceback.print_exc(); print('BAD',n,flush=True)
