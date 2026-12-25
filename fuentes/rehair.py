import sys;sys.path.insert(0,'.')
from cast import *
for n in (sys.argv[1:] or [f[:-6] for f in os.listdir('lib') if f[:-6] in C]):
    c=C[n]; bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f'lib/{n}.blend') as (a,b): b.collections=[n]
    col=b.collections[0]; bpy.context.scene.collection.children.link(col)
    V=body_verts(c.get('sex','male'),c.get('age','young'),c.get('face',()),weight=c.get('weight','average'))
    w=np.zeros(13380); 
    for i,x in WT['head']: 
        if i<13380: w[i]=x
    s=w>.98; bo=next(o for o in col.objects if '_body' in o.name); Q=np.array([v.co for v in bo.data.vertices]); A,B=V[:13380][s],Q[s]; ca,cb=A.mean(0),B.mean(0); U,_,Vt=np.linalg.svd((A-ca).T@(B-cb)); R=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T
    HM=Matrix.Translation(cb)@Matrix(R.tolist()).to_4x4()@Matrix.Translation(-ca)
    for o in list(col.objects):
        if o.type=='CURVES': bpy.data.objects.remove(o)
    for cu in list(bpy.data.hair_curves): bpy.data.hair_curves.remove(cu)
    mkhair(n,V,HM,c.get('hair','long'),c.get('beard','full'),col,c.get('sex','male'),c.get('veil') is not None)
    bpy.data.libraries.write(f'lib/{n}.blend',{col},fake_user=True); print('H',n,s.sum(),round(float(abs((A-ca)@R.T+cb-B).max()),4),flush=True)
