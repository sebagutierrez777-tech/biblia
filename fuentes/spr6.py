# spr6.py: los seis personajes de la Carrera al templo (hoja 8x3, cuadros de 270x330)
import sys;sys.path.insert(0,'/home/claude/b3')
from andar import *
from env import *
import cv2,time
reset(); skyday(elev=38,rot=-140,cloud=.3,cs=.8,sun=4.2,scol=(1,.92,.78),grad=[(0,'#dfe6ea'),(.4,'#a8c0d8'),(1,'#5f86b8')],ccol='#ffffff',cdark='#c0c8d0',seed=3,cloudst=.5); s=S()
light('AREA',(-2,-5,4),(0,0,1),260,(1,.96,.9),3); light('AREA',(2.5,2.5,3.5),(0,0,1.2),160,(1,.9,.7),1.5)
cam((0,-7.2,1.05),(0,0,.95),62,7.2,16); r=s.render; r.resolution_x=540; r.resolution_y=660; r.resolution_percentage=100; r.film_transparent=True; im=r.image_settings; im.file_format='PNG'; im.color_mode='RGBA'; s.cycles.samples=24; s.cycles.use_denoising=True; r.use_persistent_data=True
s.camera.data.sensor_fit='VERTICAL'; s.camera.data.lens=24/2.15*7.2*.98
import os; os.makedirs('/tmp/spr',exist_ok=True)
from PIL import Image
for n,(f,k) in enumerate((('andaJ',3),('andaM',4),('andaN',0),('andaJ',4),('andaM',2),('andaN',3))):
    if len(sys.argv)>1 and str(n) not in sys.argv[1:]: continue
    e=who(f,0,0,90,0,k,1.0,lo=False); F=Fig(f,e,f'/home/claude/b3/anda/{f}.npz'); L=[]
    for t in range(24): F.pon(t); render('/tmp/spr/x.png'); L.append(cv2.resize(cv2.imread('/tmp/spr/x.png',-1),(270,330),interpolation=cv2.INTER_AREA))
    S_=np.concatenate([np.concatenate(L[i*8:i*8+8],1) for i in range(3)],0); Image.fromarray(cv2.cvtColor(S_,cv2.COLOR_BGRA2RGBA)).save(f'/home/claude/site/img/vivo/anda{n}.webp',quality=82,method=6); print('SPR',n,flush=True)
    for o in list(bpy.data.collections[e['c']].objects): bpy.data.objects.remove(o)
    bpy.data.objects.remove(e)
