import sys;sys.path.insert(0,'.')
from mats import *
import resource
drop=sys.argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True); setup(200,200,2); actor('jspeak',(0,0,0)); cam((0,-8,1.7),(0,0,.9),80); world((1,1,1))
for o in list(bpy.data.collections['jspeak'].objects):
    k=o.name[7:]
    if drop=='hair' and o.type=='CURVES' or drop=='cloth' and k in('tunic','aba') or drop=='mats' or drop=='den':
        if drop=='mats': o.data.materials.clear()
        elif drop!='den': bpy.data.objects.remove(o)
if drop=='den': bpy.context.scene.cycles.use_denoising=False
if drop=='noribbon': bpy.context.scene.cycles_curves.shape='THICK_LINEAR'
render('/tmp/m.png'); print(drop,'MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1000)
