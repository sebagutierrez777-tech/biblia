import sys;sys.path.insert(0,'.')
from mats import *
import resource
for n in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); setup(200,200,2); actor(n,(0,0,0)); cam((0,-8,1.7),(0,0,.9),80); world((1,1,1))
    dg=bpy.context.evaluated_depsgraph_get()
    for o in bpy.data.collections[n].objects:
        d=o.data; print(n,o.name,len(d.vertices) if o.type=='MESH' else len(d.points),max((max(abs(c) for c in v.co) for v in d.vertices),default=0) if o.type=='MESH' else (lambda a:(d.attributes['position'].data.foreach_get('vector',a),abs(a).max(),abs(a).min()))(np.zeros(len(d.points)*3,np.float32)))
    render('/tmp/m.png'); print(n,'MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1000)
