import sys;sys.path.insert(0,'/home/claude/b3')
from mats import *
import time
names=sys.argv[1].split(','); face=len(sys.argv)>2 and sys.argv[2]=='face'
bpy.ops.wm.read_factory_settings(use_empty=True); setup(300*len(names) if not face else 500*len(names),520 if not face else 500,40)
for i,n in enumerate(names): actor(n,(i*1.35,0,0),0,tunic='#d9cfba',aba='#7a4632')
g=bpy.data.meshes.new('g'); g.from_pydata([(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('g',g); bpy.context.scene.collection.objects.link(o); g.materials.append(simple('#a08a6a',.9))
world((.35,.45,.6),.6); light('SUN',(-3,-5,6),(0,0,1),3.5,(1,.9,.75),.03)

m=(len(names)-1)*.675
if face: cam((m+.35,-4.6,1.65),(m,0,1.58),220)
else: cam((m,-8,1.7),(m,0,.88),50 if len(names)<3 else 50)
if not face: bpy.context.scene.camera.data.sensor_fit='VERTICAL'; bpy.context.scene.camera.data.sensor_height=24; bpy.context.scene.camera.data.lens=78 if len(names)<5 else 90
t=time.time(); render('/home/claude/b3/look.png'); print('R',time.time()-t)
