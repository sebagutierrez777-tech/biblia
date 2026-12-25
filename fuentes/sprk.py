import sys;sys.path.insert(0,'/home/claude/b3')
from andar import *
from env import *
import cv2,time
reset(); skyday(elev=38,rot=-140,cloud=.3,cs=.8,sun=4.2,scol=(1,.92,.78),grad=[(0,'#dfe6ea'),(.4,'#a8c0d8'),(1,'#5f86b8')],ccol='#ffffff',cdark='#c0c8d0',seed=3,cloudst=.5); s=S()
light('AREA',(-2,-5,4),(0,0,1),260,(1,.96,.9),3); light('AREA',(2.5,2.5,3.5),(0,0,1.2),160,(1,.9,.7),1.5)
cam((0,-7.2,1.05),(0,0,.95),62,7.2,16); r=s.render; r.resolution_x=360; r.resolution_y=440; r.resolution_percentage=100; r.film_transparent=True; im=r.image_settings; im.file_format='PNG'; im.color_mode='RGBA'; s.cycles.samples=24; s.cycles.use_denoising=True; r.use_persistent_data=True
s.camera.data.sensor_fit='VERTICAL'; s.camera.data.lens=24/2.15*7.2*.98
import os; os.makedirs('/tmp/spr',exist_ok=True)
P=[]
for f in ('andaJ','andaM','andaN'):
    for k in range(6):
        try: e=who(f,0,0,90,0,k,1.0,lo=False)
        except Exception as x: print(f,k,x); continue
        F=Fig(f,e,f'/home/claude/b3/anda/{f}.npz'); F.pon(0); s.cycles.samples=8; render('/tmp/spr/x.png'); P.append(cv2.imread('/tmp/spr/x.png',-1))
        for o in list(bpy.data.collections[e['c']].objects): bpy.data.objects.remove(o)
        bpy.data.objects.remove(e)
R=[np.concatenate(P[i:i+6],1) for i in range(0,len(P)-len(P)%6,6)]; I=np.concatenate(R,0).astype(float); a=I[...,3:]/255; cv2.imwrite('/tmp/v1/k.png',I[...,:3]*a+np.array([106,168,154])*(1-a))
