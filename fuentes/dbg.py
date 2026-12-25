import sys;sys.path.insert(0,'.')
from actor import *
V=body_verts();J=lambda n:V[idx('joint-'+n)].mean(0)
for n in ('l-eye','neck','head','l-shoulder','spine-1','spine-2','spine-3','spine-4','pelvis','l-upper-leg','l-hand','mouth'): print(n,J(n).round(3))
with bpy.data.libraries.load('lib/jtest.blend') as (a,b): b.collections=a.collections
for o in b.collections[0].objects:
    if o.type=='MESH':
        P=np.array([v.co for v in o.data.vertices]); print(o.name,P.min(0).round(2),P.max(0).round(2),len(P), 'nrm out', np.mean([ (p.normal.dot(p.center-Vector((P.mean(0)))))>0 for p in list(o.data.polygons)[::50]]))
