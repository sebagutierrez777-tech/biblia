import sys;sys.path.insert(0,'.')
from cast import *
bpy.ops.wm.read_factory_settings(use_empty=True)
V=body_verts();rig=mkrig(V);P=C['sitblind']['pose']
apply_pose(rig,{},1);apply_pose(rig,{},4)
apply_pose(rig,P,34)
def rep(t):
    print(t)
    for n in ('root','spine01','head','upperarm01.L','lowerarm01.L','wrist.L','upperleg01.L','lowerleg01.L','foot.L'):
        b=rig.pose.bones[n]; print('  ',n,[round(x,2) for x in b.head],[round(x,2) for x in b.tail],'loc',[round(x,3) for x in b.location])
rep('direct'); bpy.context.scene.frame_set(34); rep('frame')
names=list(WT);W=np.zeros((len(V),len(names)))
for b,n in enumerate(names):
    for i,w in WT[n]: W[i,b]=w
print('nowt',(W[:13380].sum(1)<.01).sum(), 'sum',W[:13380].sum(1).min(),W[:13380].sum(1).max())
body=mkmesh('body',V[:13380],[f for g,f in BF if g=='body'])
for b,n in enumerate(names):
    nz=np.nonzero(W[:13380,b]>.001)[0]
    if len(nz):
        g=body.vertex_groups.new(name=n)
        for v in nz: g.add([int(v)],float(W[v,b]),'REPLACE')
m=body.modifiers.new('arm','ARMATURE'); m.object=rig; print('env',m.use_bone_envelopes,m.use_vertex_groups,m.use_deform_preserve_volume)
def bb(t):
    dg=bpy.context.evaluated_depsgraph_get(); P=np.array([v.co for v in body.evaluated_get(dg).data.vertices]); print(t,P.min(0).round(2),P.max(0).round(2),'head',P[:13380][V[:13380,2]>1.7].mean(0).round(2))
bb('pose'); rig.location=(0,0,-.8); bb('loc-.8')
rig.location=(0,0,0); rig.keyframe_insert('location',frame=4); rig.location=(0,0,-.8); rig.keyframe_insert('location',frame=34); bpy.context.scene.frame_set(34); bb('key'); 
col=body.modifiers.new('c','COLLISION'); bpy.context.scene.frame_set(35); bb('col')
