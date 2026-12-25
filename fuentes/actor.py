import bpy,json,gzip,numpy as np,math,sys,os
from mathutils import Vector,Matrix,Quaternion
from skimage.measure import marching_cubes
D='/home/claude/b3/mpfb2/src/mpfb/data/'
VG=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json'))
RIG=json.load(open(D+'rigs/standard/rig.default.json'))
WT=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def idx(g):
    o=[]
    for r in VG[g]: o+=list(range(r[0],r[1]+1))
    return np.array(o)
def loadbase():
    V=[];F=[];g=''
    for l in open(D+'3dobjs/base.obj'):
        if l[:2]=='v ': V.append([float(x) for x in l.split()[1:4]])
        elif l[:2]=='g ': g=l.split()[1]
        elif l[:2]=='f ': F.append((g,[int(x.split('/')[0])-1 for x in l.split()[1:]]))
    return np.array(V),F
BV,BF=loadbase()
def target(V,p,w):
    f=D+'targets/'+p+'.target.gz'
    for l in gzip.open(f,'rt'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); V[int(a[0])]+=w*np.array([float(x) for x in a[1:4]])
def body_verts(sex='male',age='young',face=(),muscle='average',weight='average'):
    V=BV.copy()
    ages={'young':[('young',1)],'old':[('old',1)],'mid':[('young',.5),('old',.5)],'child':[('child',1)]}[age]
    for a,w in ages:
        target(V,f'macrodetails/caucasian-{sex}-{a}',.75*w); target(V,f'macrodetails/african-{sex}-{a}',.25*w)
        target(V,f'macrodetails/universal-{sex}-{a}-{muscle}muscle-{weight}weight',w)
    for t,w in face: target(V,t,w)
    V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1
    V[:,2]-=V[idx('body'),2].min()
    return V
def link(o,col=None):
    (col or bpy.context.scene.collection).objects.link(o); return o
def mkmesh(n,V,F,col=None,smooth=True):
    m=bpy.data.meshes.new(n); m.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); m.update()
    if smooth: m.shade_smooth()
    return link(bpy.data.objects.new(n,m),col)
def bpos(V,s):
    if s['strategy']=='CUBE': return V[idx(s['cube_name'])].mean(0)
    if s['strategy']=='VERTEX': return V[s['vertex_index']]
    return V[s['vertex_indices']].mean(0)
def mkrig(V):
    a=bpy.data.armatures.new('rig'); o=link(bpy.data.objects.new('rig',a)); bpy.context.view_layer.objects.active=o
    bpy.ops.object.mode_set(mode='EDIT')
    for n,b in RIG.items():
        e=a.edit_bones.new(n); e.head=Vector(bpos(V,b['head'])); e.tail=Vector(bpos(V,b['tail'])); e.roll=b['roll']
        if e.length<.002: e.tail=e.head+Vector((0,0,.01))
    for n,b in RIG.items():
        if b['parent']: a.edit_bones[n].parent=a.edit_bones[b['parent']]
    bpy.ops.object.mode_set(mode='OBJECT'); return o
ORDER=['root','spine05','spine04','spine03','spine02','spine01','neck01','neck02','neck03','head']+[f'{b}.{s}' for s in 'LR' for b in ('pelvis','upperleg01','upperleg02','lowerleg01','lowerleg02','foot','clavicle','shoulder01','upperarm01','upperarm02','lowerarm01','lowerarm02','wrist')]
def apply_pose(rig,P,frame):
    """P: {'aim':{bone:dir}, 'rot':{bone:(axis,deg)}, 'loc':(x,y,z), 'curl':(L,R)}"""
    bpy.context.view_layer.update()
    pb=rig.pose.bones
    for b in pb: b.rotation_mode='QUATERNION'; b.rotation_quaternion=(1,0,0,0); b.location=(0,0,0)
    bpy.context.view_layer.update()
    for n in ORDER:
        if n in P.get('rot',{}):
            for ax,deg in ([P['rot'][n]] if not isinstance(P['rot'][n],list) else P['rot'][n]):
                M=pb[n].matrix.copy(); t=M.to_translation(); R=Quaternion(Vector(ax),math.radians(deg)).to_matrix().to_4x4()
                pb[n].matrix=Matrix.Translation(t)@R@Matrix.Translation(-t)@M; bpy.context.view_layer.update()
        if n in P.get('aim',{}):
            M=pb[n].matrix.copy(); t=M.to_translation(); y=(M.to_3x3()@Vector((0,1,0))).normalized()
            q=y.rotation_difference(Vector(P['aim'][n]).normalized()).to_matrix().to_4x4()
            pb[n].matrix=Matrix.Translation(t)@q@Matrix.Translation(-t)@M; bpy.context.view_layer.update()
    for s,c in zip('LR',P.get('curl',(14,14))):
        for f in range(2,6):
            for j in (1,2,3):
                b=pb.get(f'finger{f}-{j}.{s}')
                if b: b.rotation_quaternion=Quaternion((1,0,0),math.radians(c*(1 if j<3 else .7)))
    for b in pb: b.keyframe_insert('rotation_quaternion',frame=frame); b.keyframe_insert('location',frame=frame)
def mc(f,lo,hi,h):
    n=[int((b-a)/h)+1 for a,b in zip(lo,hi)]
    G=np.stack(np.meshgrid(*[a+h*np.arange(k) for a,k in zip(lo,n)],indexing='ij'),-1)
    v,fa,_,_=marching_cubes(f(G),0,spacing=(h,h,h)); return v+np.array(lo),fa
def smin(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cone(G,a,b,r1,r2):
    ab=b-a; t=((G-a)@ab)/(ab@ab); tc=np.clip(t,0,1.0); d=np.linalg.norm(G-(a+tc[...,None]*ab),axis=-1); return d-(r1+(r2-r1)*tc)
def clean(V,F,keep):
    kf=keep[F].all(1); F=F[kf]
    # largest component
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    n=len(V); e=np.concatenate([F[:,[0,1]],F[:,[1,2]]]); _,lab=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False)
    big=np.bincount(lab[F[:,0]]).argmax(); F=F[lab[F[:,0]]==big]
    u=np.unique(F); mp=-np.ones(n,int); mp[u]=np.arange(len(u)); return V[u],mp[F]
def quads(o,h):
    # retopo a rejilla más regular
    m=o.modifiers.new('t','TRIS_TO_QUADS') if False else None
def weights_from_body(o,V,bodyw,k=6):
    from scipy.spatial import cKDTree
    T=cKDTree(V[:13380]); P=np.array([v.co for v in o.data.vertices]); d,i=T.query(P,k=k); w=1/(d+.01)**2; w/=w.sum(1,keepdims=True)
    W=np.einsum('nk,nkb->nb',w,bodyw[i]); W/=W.sum(1,keepdims=True)+1e-9
    names=list(WT)
    for b in range(W.shape[1]):
        nz=np.nonzero(W[:,b]>.02)[0]
        if len(nz):
            g=o.vertex_groups.new(name=names[b])
            for v in nz: g.add([int(v)],float(W[v,b]),'REPLACE')
    return P
def grp(o,n,w):
    g=o.vertex_groups.new(name=n)
    for i,x in enumerate(w):
        if x>0: g.add([i],float(x),'REPLACE')
def cloth(o,pin,shrink=None,mass=.35,bend=.6,stiff=18,q=7,air=1.2,selfc=False,offs=.006):
    c=o.modifiers.new('cloth','CLOTH'); s=c.settings
    s.quality=q; s.mass=mass; s.tension_stiffness=stiff; s.compression_stiffness=stiff*.7; s.shear_stiffness=stiff*.3; s.bending_stiffness=bend; s.air_damping=air
    s.tension_damping=8; s.compression_damping=8
    s.vertex_group_mass=pin; s.pin_stiffness=1.0
    if shrink: s.vertex_group_shrink=shrink[0]; s.shrink_min=0; s.shrink_max=shrink[1]
    c.collision_settings.distance_min=offs; c.collision_settings.collision_quality=3; c.collision_settings.friction=12
    c.collision_settings.use_self_collision=selfc; c.collision_settings.self_distance_min=.005
    c.point_cache.frame_start=1; c.point_cache.frame_end=400
    return c
def collider(o,t=.008,fr=20):
    m=o.modifiers.new('col','COLLISION'); o.collision.thickness_outer=t; o.collision.thickness_inner=.05; o.collision.cloth_friction=fr; o.collision.damping=.8; return m
def frozen(o,name,col=None):
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=bpy.data.meshes.new_from_object(e); m.name=name
    return link(bpy.data.objects.new(name,m),col)
def smoothstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)

def build(name,pose,sex='male',age='young',face=(),weight='average',tunic=True,hem=.05,aba=None,veil=None,belt=True,hair='long',beard='full',chair=None,kilt=False,mov=None,out='/home/claude/b3/lib',F1=34,F2=78,h=.021,sleeve=(.075,.135),sl_len=.97,extra=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=F2
    V=body_verts(sex,age,face,weight=weight)
    names=list(WT); W=np.zeros((len(V),len(names)))
    for b,n in enumerate(names):
        for i,w in WT[n]: W[i,b]=w
    W/=W.sum(1,keepdims=True)+1e-9
    rig=mkrig(V)
    fb=[f for g,f in BF if g=='body']; body=mkmesh('body',V[:13380],fb)
    for b,n in enumerate(names):
        nz=np.nonzero(W[:13380,b]>.001)[0]
        if len(nz):
            g=body.vertex_groups.new(name=n)
            for v in nz: g.add([int(v)],float(W[v,b]),'REPLACE')
    body.modifiers.new('arm','ARMATURE').object=rig
    eyes=[]
    for s in 'lr':
        ii=idx(f'helper-{s}-eye'); f=[[x-ii[0] for x in ff] for g,ff in BF if g==f'helper-{s}-eye']
        e=mkmesh('eye_'+s,V[ii],f); g=e.vertex_groups.new(name='head'); g.add(list(range(len(ii))),1,'REPLACE'); e.modifiers.new('arm','ARMATURE').object=rig; eyes.append(e)
    J=lambda n:V[idx('joint-'+n)].mean(0)
    armb=[i for i,n in enumerate(names) if n.startswith(('upperarm','lowerarm','wrist','finger','metac'))]
    isarm=W[:,armb].sum(1)>.3
    bv=V[:13380]; ba=isarm[:13380]
    zsh=J('l-shoulder')[2]; zn=J('neck')[2]; zw=(J('spine-3')[2]+J('pelvis')[2])/2+.03; 
    # secciones del torso
    zs=np.linspace(.05,zn,60); A=[];B=[];Y=[]
    for z in zs:
        m=(abs(bv[:,2]-z)<.03)&~ba; p=bv[m]; A.append(abs(p[:,0]).max()); B.append((p[:,1].max()-p[:,1].min())/2); Y.append((p[:,1].max()+p[:,1].min())/2)
    A=np.array(A);B=np.array(B);Y=np.array(Y)
    def tsdf(ease,ha,hb,sr,arms,topz,rip=.085):
        def f(G):
            z=G[...,2]; a=np.interp(z,zs,A)+ease; b=np.interp(z,zs,B)+ease; y=np.interp(z,zs,Y)
            t=np.clip((zw-z)/(zw-.05),0,1); a=np.maximum(a,0)*(1-t)+ha*t if False else np.maximum(a,(A[np.searchsorted(zs,zw)]+ease)*(1-t)+ha*t); b=np.maximum(b,(B[np.searchsorted(zs,zw)]+ease)*(1-t)+hb*t)
            y=y*(1-t); th=np.arctan2(G[...,1]-y,G[...,0]); rp=1+rip*np.clip(t,.12,1)*(.6*np.sin(11*th+1.3+2*z)+.5*np.sin(17*th+.4-1.5*z)+.4*np.sin(7*th+z)); a=a*rp; b=b*rp
            d=(np.sqrt((G[...,0]/a)**2+((G[...,1]-y)/b)**2)-1)*np.minimum(a,b)
            d=np.maximum(d,z-topz)
            for s in 'lr':
                S,E,H=J(s+'-shoulder'),J(s+'-elbow'),J(s+'-hand')
                nk=J('neck'); d=smin(d,cone(G,nk*.6+S*.4+np.array([0,0,-.02]),S,.075+ease*.6,.07+ease*.7),.05)
                L=S+(H-S)*1.12; d=smin(d,cone(G,S,L,sr[0],sr[1]),arms)
            return d
        return f
    x=1.02; lo=(-x,-.55,-.0); hi=(x,.55,zn+.12)
    def armcut(P,frac):
        k=np.ones(len(P),bool)
        for s in 'lr':
            S,H=J(s+'-shoulder'),J(s+'-hand'); ax=(H-S); t=((P-S)@ax)/(ax@ax); near=np.linalg.norm(P-(S+np.clip(t,0,1.2)[:,None]*ax),axis=1)<.33
            k&=~((t>frac)&near&(abs(P[:,0])>.3))
        return k
    layers=[]
    def garment(nm,ease,ha,hb,sr,arms,hemz,front=None,neck=.075,hh=h,slf=sl_len):
        vv,ff=mc(tsdf(ease,ha,hb,sr,arms,zn+.03),lo,hi,hh)
        nc=J('neck'); keep=(vv[:,2]>hemz)&armcut(vv,slf)&((vv[:,2]<zw+.035) if kilt else True)
        r=np.sqrt((vv[:,0]/1.0)**2+(vv[:,1]-nc[1]+.0)**2); keep&=~((r<neck)&(vv[:,2]>zsh-.02))
        # escote delantero
        keep&=~((abs(vv[:,0])<neck*.75)&(vv[:,1]<nc[1])&(vv[:,2]>zn-.06-ease))
        if front: keep&=~((abs(vv[:,0])<front[0]+front[1]*np.clip((zn-vv[:,2])/zn,0,1))&(vv[:,1]<nc[1]-.02))
        vv,ff=clean(vv,ff,keep); o=mkmesh(nm,vv,ff)
        m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=6
        bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='s')
        P=weights_from_body(o,V,W); return o,P,nc
    if tunic:
        t,P,nc=garment('tunic',.045,.31,.27,sleeve,.06,hem)
        r=np.sqrt(P[:,0]**2+(P[:,1]-nc[1])**2)
        pin=np.where((r<.125)&(P[:,2]>zsh),1.0,0)
        grp(t,'pin',pin); wst=np.exp(-((P[:,2]-zw)/.022)**2)*(~(abs(P[:,0])>.3)); grp(t,'waist',np.where(wst>.05,wst,0))
        if belt:
            t.shape_key_add(name='Basis'); k=t.shape_key_add(name='cinch'); az=np.interp(P[:,2],zs,A)+.014; bz_=np.interp(P[:,2],zs,B)+.014; yz=np.interp(P[:,2],zs,Y)
            th=np.arctan2((P[:,1]-yz)/bz_,P[:,0]/az); w=wst*(wst>.05); Q=P.copy(); Q[:,0]+=(az*np.cos(th)-P[:,0])*w; Q[:,1]+=(yz+bz_*np.sin(th)-P[:,1])*w
            k.data.foreach_set('co',Q.reshape(-1).astype(np.float32)); k.value=0; k.keyframe_insert('value',frame=1); k.value=1; k.keyframe_insert('value',frame=18)
            t.vertex_groups.remove(t.vertex_groups['pin']); grp(t,'pin',np.maximum(pin,np.where(wst>.6,1.0,0)))
        t.modifiers.new('arm','ARMATURE').object=rig
        c=cloth(t,'pin'); layers.append(t)
        if belt: c.settings.rest_shape_key=t.data.shape_keys.key_blocks['Basis']
        t['zw']=zw
    if aba:
        o,P,nc=garment('aba',.085,.37,.34,(.11,.21),.10,aba.get('hem',.2),front=aba.get('front',(.055,.10)),neck=.095,hh=.024,slf=aba.get('sl',.82))
        r=np.sqrt(P[:,0]**2+(P[:,1]-nc[1])**2)
        pin=np.where((r<.17)&(P[:,2]>zsh-.02),1.0,0); grp(o,'pin',pin)
        o.modifiers.new('arm','ARMATURE').object=rig; cloth(o,'pin',mass=.45,bend=1.0,offs=.010); layers.append(o)
    if veil:
        hc=(J('l-eye')+J('r-eye'))/2; hv=bv[bv[:,2]>hc[2]-.03]; top=hv[:,2].max(); yc=(hv[:,1].max()+hv[:,1].min())/2; bz=hc[2]+.035
        ax=abs(hv[:,0]).max()+.017; ay=(hv[:,1].max()-hv[:,1].min())/2+.017; L=veil.get('len',.48); zbot=hc[2]-L
        def f(G):
            z=G[...,2]; up=np.clip((z-bz)/(top+.02-bz),0,1.5); s=np.sqrt(np.clip(1-up**2,1e-4,1)); t=np.clip((bz-z)/(bz-zbot),0,1)
            wA=ax+ (veil.get('w',.27)-ax)*t**.85; wB=ay+(.23-ay)*t**.85; y=yc+.0*t
            d=(np.sqrt((G[...,0]/(wA*s))**2+((G[...,1]-y)/(wB*s))**2)-1)*np.minimum(wA*s,wB*s); return np.maximum(d,z-top-.025)
        vv,ff=mc(f,(-.4,-.4,zbot-.03),(.4,.45,top+.06),.0145)
        z=vv[:,2]; fr=(vv[:,1]<yc-.012-veil.get('open',.0))&(z<hc[2]+.042)
        if veil.get('wrap'): fr&=(z>hc[2]-.125)
        keep=(z>zbot)&~fr
        vv,ff=clean(vv,ff,keep); o=mkmesh('veil',vv,ff)
        m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=5; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='s')
        P=np.array([v.co for v in o.data.vertices]); g=o.vertex_groups.new(name='head'); g.add(list(range(len(P))),1,'REPLACE')
        pin=((P[:,2]>hc[2]+.03)).astype(float); grp(o,'pin',pin); o.modifiers.new('arm','ARMATURE').object=rig
        cloth(o,'pin',mass=.25,bend=.25,stiff=12,offs=.008,air=2); layers.append(o)
    collider(body)
    if tunic and (aba or veil): collider(t,.006,8)
    if aba and veil: collider(layers[1],.006,8)
    gnd=mkmesh('gnd',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)]); collider(gnd,.01,40)
    if chair:
        for (cx,cy,cz,sx,sy,sz) in chair:
            q=[(cx+a*sx/2,cy+b*sy/2,cz+c*sz/2) for c in(-1,1) for b in(-1,1) for a in(-1,1)]
            collider(mkmesh('ch',q,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],smooth=False),.01,30)
    # pose
    apply_pose(rig,{},1); apply_pose(rig,{},4); apply_pose(rig,pose,F1)
    # apoyar en el suelo
    sc.frame_set(F1); dg=bpy.context.evaluated_depsgraph_get(); zz=np.array([v.co.z for v in body.evaluated_get(dg).data.vertices]).min()
    rb=rig.pose.bones['root']; sc.frame_set(F1); rb.matrix=Matrix.Translation((0,0,-zz+.004+pose.get('dz',0)))@rb.matrix.copy(); bpy.context.view_layer.update(); rb.keyframe_insert('location',frame=F1); rb.keyframe_insert('rotation_quaternion',frame=F1)
    for fr in range(1,F2+1): sc.frame_set(fr)
    if mov: return ciclo(name,rig,pose,mov,body,layers,eyes,F2)
    col=bpy.data.collections.new(name); sc.collection.children.link(col)
    bo=frozen(body,name+'_body',col); es=[frozen(e,name+'_'+e.name,col) for e in eyes]
    gs=[]
    for l in layers:
        g=frozen(l,name+'_'+l.name,col); g.modifiers.new('sm','SMOOTH').iterations=2; g.modifiers['sm'].factor=.4
        s=g.modifiers.new('so','SOLIDIFY'); s.thickness=.005; s.offset=1; u=g.modifiers.new('su','SUBSURF'); u.levels=0; u.render_levels=1; gs.append(g)
    # pelo en coordenadas de reposo -> matriz de la cabeza
    HM=(rig.matrix_world@rig.pose.bones['head'].matrix)@rig.data.bones['head'].matrix_local.inverted()
    mkhair(name,V,HM,hair,beard,col,sex,veil is not None)
    hc=(J('l-eye')+J('r-eye'))/2; col['eye']=[*(HM@Vector(hc))]
    # cinturón
    if tunic and belt:
        Pm=np.array([v.co for v in frozen(t,'tmp').data.vertices]); P0=np.array([v.co for v in t.data.vertices]); 
        mkbelt(name,P0,Pm,zw,col)
    for n in ('wrist.L','wrist.R','head'): col[n]=[*(rig.matrix_world@rig.pose.bones[n].head)]
    os.makedirs(out,exist_ok=True); bpy.data.libraries.write(f'{out}/{name}.blend',{col},fake_user=True)
    return col
def mkbelt(name,P0,Pm,zw,col):
    m=(abs(P0[:,2]-zw)<.022)&(abs(P0[:,0])<.3); p0=P0[m]; pm=Pm[m]; th=np.arctan2(p0[:,1],p0[:,0]); N=96; ring=[]
    c=pm.mean(0)
    for k in range(N):
        a=-math.pi+2*math.pi*k/N; d=np.abs((th-a+math.pi)%(2*math.pi)-math.pi); w=np.exp(-(d/.13)**2); ring.append((pm*w[:,None]).sum(0)/w.sum())
    ring=np.array(ring); 
    u,s,vt=np.linalg.svd(ring-c); n=vt[2]; n=n*np.sign(n[2]+1e-6)
    r=ring-c; hgt=(r@n); rad=r-np.outer(hgt,n); rl=np.linalg.norm(rad,axis=1); V=[];F=[]
    prof=[(.010,-.030),(.021,-.022),(.024,-.008),(.021,0),(.025,.010),(.021,.024),(.010,.030)]
    for k in range(N):
        d=rad[k]/rl[k]
        for (o,z) in prof: V.append(c+d*(rl[k]+o)+n*(z+hgt[k]*.6))
    M=len(prof)
    for k in range(N):
        for j in range(M-1): F.append((k*M+j,((k+1)%N)*M+j,((k+1)%N)*M+j+1,k*M+j+1))
    o=mkmesh('btmp',V,F); o.modifiers.new('su','SUBSURF').levels=1; q=frozen(o,name+'_belt',col); q.data.shade_smooth()
def mkhair(name,V,HM,hair,beard,col,sex,veiled):
    rng=np.random.default_rng(abs(hash(name))%2**31); B=V[:13380]; J=lambda n:V[idx('joint-'+n)].mean(0)
    le,re=J('l-eye'),J('r-eye'); e=(le+re)/2; mouth=np.array([0,B[B[:,2]>e[2]-.09][:,1].min()+.02,e[2]-.0735]); fb=np.array([f for g,f in BF if g=='body' and len(f)==4]); C=B[fb].mean(1)
    Nn=np.cross(B[fb[:,2]]-B[fb[:,0]],B[fb[:,3]]-B[fb[:,1]]); ar=np.linalg.norm(Nn,axis=1)/2; Nn/=2*ar[:,None]+1e-12
    hd=C[:,2]>mouth[2]-.09
    top=B[:,2].max(); ys=B[(B[:,2]>e[2])]; yf,yb=ys[:,1].min(),ys[:,1].max(); yc=(yf+yb)/2; ctr=np.array([0,yc,e[2]+.02])
    z=C[:,2]-e[2]; y=(C[:,1]-yf)/(yb-yf); x=abs(C[:,0]); 
    outr=np.einsum('ij,ij->i',Nn,C-ctr)>0
    def strands(dens,n,fn,lab,rad,seg=7):
        p=dens*ar; p=p/p.sum(); q=rng.choice(len(fb),n,p=p); u=rng.random((n,2)); a=B[fb[q]]; P=(a[:,0]*(1-u[:,:1])+a[:,1]*u[:,:1])*(1-u[:,1:])+(a[:,3]*(1-u[:,:1])+a[:,2]*u[:,:1])*u[:,1:]
        S=fn(P,Nn[q],n,seg); S=np.einsum('ij,nkj->nki',np.array(HM.to_3x3()),S)+np.array(HM.to_translation())
        cu=bpy.data.hair_curves.new(name+'_'+lab); cu.add_curves([seg]*n); cu.attributes['position'].data.foreach_set('vector',S.reshape(-1).astype(np.float32))
        ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT'); t=np.linspace(0,1,seg); ra.data.foreach_set('value',np.tile(rad*(1-.75*t**2),n).astype(np.float32))
        link(bpy.data.objects.new(name+'_'+lab,cu),col)
    cl=lambda n:rng.normal(size=(n,3))
    clump=lambda P,k:np.round(P/k)
    def noise(P,sc,a): # rizo coherente por mechón
        c=np.floor(P/sc); s=np.sin(c@np.array([12.9,78.2,37.7]))*43758.5; f=s-np.floor(s); return f*2*math.pi
    if hair!='none' :
        scalp=hd&outr&(((z>.066+.012*0)&(y<.35))|((z>.0)&(y>=.35)&(y<.5)&(z>.045-.0))|((y>=.5)&(z>-.075-(0.03)*(y>.7))&~((x>.065)&(z<.02)&(y<.60))))
        Ln={'long':.47,'short':.055,'mid':.36}[hair]
        if veiled and sex=='male': Ln=.12
        def fn(P,N,n,seg):
            S=np.zeros((n,seg,3)); S[:,0]=P-N*.002; L=Ln*(.72+.34*rng.random(n))*(1-.42*np.clip((e[2]+.03-P[:,2])/.09,0,1)*(Ln>.2)); ph=noise(P,.013,1); st=L/(seg-1); pos=S[:,0].copy(); d=N*.25+np.array([0,.25,-.1]); 
            part=np.sign(P[:,0]+.004)
            for k in range(1,seg):
                t=k/(seg-1); rel=pos-ctr; ro=rel/np.linalg.norm(rel,axis=1,keepdims=True)
                g=np.array([0,.30,-1.0]); tang=g-ro*(ro@g)[:,None]; tang/=np.linalg.norm(tang,axis=1,keepdims=True)+1e-6; hang=np.array([0,.06,-1.0]); lo_=pos[:,2]<e[2]-.02; tang[lo_]=hang
                tang[:,0]+=part*.45*(P[:,2]>e[2]+.06); d=d*.25+tang*1.0; d+=(.55 if Ln>.2 else .35)*np.stack([np.cos(ph+k*1.7),np.sin(ph+k*1.7),0*ph],1)*min(1,t*1.8); d+=cl(n)*.07; d/=np.linalg.norm(d,axis=1,keepdims=True)
                pos=pos+d*st[:,None]
                # no entrar en el cráneo / cuello
                rel=pos-ctr; el=np.array([.080,(yb-yf)/2+.004,top-ctr[2]+.004]); q=np.linalg.norm(rel/el,axis=1); lay=1.03+.09*rng.random(n); bad=(q<lay)&(pos[:,2]>e[2]-.05); pos[bad]=ctr+rel[bad]/q[bad][:,None]*lay[bad][:,None]
                q=np.linalg.norm((pos-ctr)/el,axis=1); mxq=1.16; b3=(q>mxq)&(pos[:,2]>e[2]-.05); pos[b3]=ctr+(pos[b3]-ctr)/q[b3][:,None]*(mxq-.05*rng.random(b3.sum()))[:,None]
                low=pos[:,2]<=e[2]-.05; rr=np.sqrt(pos[:,0]**2+(pos[:,1]-yc-.02)**2); mn=.080+.030*rng.random(n); b2=low&(rr<mn); pos[b2,:2]=np.array([0,yc+.02])+(pos[b2,:2]-np.array([0,yc+.02]))*(mn[b2]/rr[b2])[:,None]
                if Ln>.2:
                    fz=(pos[:,1]<yf+.075)&(pos[:,2]<e[2]+.050)&(np.abs(pos[:,0])<.070); pos[fz,0]=part[fz]*(.070+.012*rng.random(fz.sum())); pos[fz,1]=np.maximum(pos[fz,1],yf+.045)
                S[:,k]=pos
            return S
        strands(scalp.astype(float),24000,fn,'hair',.00046,13 if Ln>.2 else 7)
    if beard!='none':
        mz=mouth[2]-e[2]; d_m=np.sqrt((C[:,0]/.030)**2+((C[:,2]-mouth[2])/.0095)**2)
        front=(C[:,1]<yc-.0)
        bz=hd&outr&front&(z<-.012)&(z>mz-.056)&(d_m>1)&( (z<mz+.004) | ((x<.036)&(z<mz+.022)&(z>mz)) | ((x>.050)&(z<mz+.055+ (x-.05)*1.2)) | ((x>.036)&(z<mz+.018)) )
        Lb={'full':.055,'short':.022,'elder':.12}[beard]
        def fb2(P,N,n,seg):
            S=np.zeros((n,seg,3)); S[:,0]=P-N*.002; zz=P[:,2]-mouth[2]; L=Lb*(.55+.6*rng.random(n))*np.where(zz>0,.42,1.0)*np.clip(1.25-abs(P[:,0])/.075*.8,.3,1.2); ph=noise(P,.010,1); pos=S[:,0].copy(); st=L/(seg-1); d=N*1.0
            for k in range(1,seg):
                d=d*.55+np.stack([np.sign(P[:,0])*np.where(zz>0,.5,-.12*(k/seg)),np.full(n,-.18),np.full(n,-.75)],1); d+=.28*np.stack([np.cos(ph+k*1.6),np.sin(ph+k*1.6),0*ph],1)+cl(n)*.10; d/=np.linalg.norm(d,axis=1,keepdims=True); pos=pos+d*st[:,None]; S[:,k]=pos
            return S
        strands(bz.astype(float),13000,fb2,'beard',.00040,7)
    br=hd&outr&(abs(z-.022+.0)<.0075-.0)&(x>.014)&(x<.055)&(y<.3)
    if br.sum():
        strands(br.astype(float),1100,lambda P,N,n,seg:np.stack([P+(N*.35+np.stack([np.sign(P[:,0])*1.0,.15*np.ones(n),.12*np.ones(n)],1))*.010*k/(seg-1)+cl(n)*.0004 for k in range(seg)],1),'brow',.00036,4)

def ciclo(name,rig,pose,mov,body,layers,eyes,F2,T=96,step=4,out='/home/claude/b3/mov'):
    """un ciclo de movimiento con tela simulada; guarda desplazamientos por vértice"""
    sc=bpy.context.scene; S=F2+T//2; sc.frame_end=S+T+1; rb=rig.pose.bones['root']; loc=rb.location.copy(); q=rb.rotation_quaternion.copy()
    for l in layers: l.modifiers['cloth'].point_cache.frame_end=S+T+5
    ks=list(range(F2-T//2+0,S+T+17,8))
    def key(f,P):
        apply_pose(rig,P,f); rb.location=loc; rb.rotation_quaternion=q; rb.keyframe_insert('location',frame=f); rb.keyframe_insert('rotation_quaternion',frame=f)
    hid=[body]+layers+eyes; [setattr(o,'hide_viewport',True) for o in hid]
    key(F2,pose)
    for f in range(F2+8,S+T+17,8):
        ph=((f-S)%T)/T; am=min(1,(f-F2)/(T/2)); key(f,mov(pose,ph,am))
    [setattr(o,'hide_viewport',False) for o in hid]
    def get():
        dg=bpy.context.evaluated_depsgraph_get(); r={}
        for o in [body]+layers+eyes: m=o.evaluated_get(dg).data; v=np.zeros(len(m.vertices)*3,np.float32); m.vertices.foreach_get('co',v); r[o.name]=v.reshape(-1,3)
        return r
    R=[]
    from time import time as _t; t0=_t()
    for f in range(F2,S+T+1):
        sc.frame_set(f)
        if f==F2: base=get()
        if f>=S and (f-S)%step==0: R.append(get())
    os.makedirs(out,exist_ok=True); D={}
    for k in R[0]:
        A=np.stack([r[k] for r in R]); n=len(A)-1; t=np.arange(n+1)[:,None,None]/n; A=A-t*(A[-1]-A[0]); A=A[:-1]; mean=A.mean(0); D[k]=(A-mean).astype(np.float16); D[k+'_b']=base[k].astype(np.float32)
    np.savez(f'{out}/{name}.npz',**D); return max(abs(D[k]).max() for k in R[0])
