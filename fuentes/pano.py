import sys;sys.path.insert(0,'/home/claude/b3')
import guion as Z
from guion import *
from sc17 import *
reset(); HAZE[0]=('#d8dcd0',420,.8,.5); skyday(elev=32,rot=-128,cloud=.4,cs=.8,sun=6.4,scol=(1,.86,.62),grad=[(0,'#f0dcb8'),(.25,'#c9d2d8'),(1,'#7f9fc0')],ccol='#fff4e0',cdark='#b8c0c8',seed=3.3,cloudst=.6)
S().render.film_transparent=True; r=np.random.RandomState(8)
g=earth('#94794e','#c9ad78','#6f7c3a',.42,.8); f=lambda X,Y:.10*(fbm(X*.25,Y*.4,3,4)-.5)*np.clip((Y-1.2)/2,0,1)+.05*np.clip(Y-6,0,40)
grid(-26,26,-30,44,900,560,f,g); z=lambda x,y:float(f(np.array([x]),np.array([y]))[0])
rd=earth('#b89a6a','#d8bf90','#a88a5a',.2,.5); grid(-26,26,-2.6,1.0,700,60,lambda X,Y:.012+.02*(fbm(X*1.2,Y*2,5,3)-.5)-.05*np.clip(np.abs(Y+.8+.12*np.sin(X*.7))-1.5,0,1),rd)
hm=lambda X,Y:-2+3.9*np.exp(-((Y-52)/16)**2)*(.25+1.3*fbm(X*.13+3,Y*.05,7,6)); grid(-46,46,30,75,700,220,hm,earth('#7f8050','#b0a468','#5f7a3e',.4,.05))
for x,y,s in ((-19,4.6,1.5),(-9,5.4,1.6),(-2.6,4.2,1.3),(6.8,5.6,1.6),(12.4,4.4,1.3)): olivo(x,y,z(x,y),s,int(abs(x)*3)%20)
rk=rock('#8a7c68','#bdae92',1.5,.3); [boulder((x,y,z(x,y)+.08),(s,s*.8,s*.6),rk,i%17,1,4,.35) for i,(x,y,s) in enumerate(((-15,2.2,.4),(-11,3.1,.3),(-5.8,2.0,.35),(1.6,2.3,.42),(4.4,3.2,.3),(9.4,2.1,.36),(-21,2.4,.3)))]
tent(-23,5.0,10,fabric('#a88a60'),0,1.15); tent(-20.4,7.4,-8,fabric('#6a4a34'),0,1.0)
rebano([(-13.6,3.4,40,1,0),(-12.5,3.9,-30,1,1),(-14.4,4.1,70,1,1),(-13.0,4.8,10,1,0)],lambda X,Y:X*0)
# pozo
st=ashlar('#a89070',.4,.22,.012,.5); lathe([(.62,0),(.62,.72),(.46,.72),(.46,.2)],(3.0,2.6,0),st,28); lathe([(.44,.55),(.001,.55)],(3.0,2.6,0),simple('#1a2a30',.1),20)
palm3(10.6,4.8,5.2,0) if 'palm3' in globals() else None
# la ciudad al final
wl=ashlar('#c9a878',1.1,.55,.02,.45); box((20.8,5.4,2.4),(9.6,2.2,4.8),wl,.04); box((17.6,5.0,3.1),(2.4,2.8,6.2),wl,.05); box((23.6,5.0,3.1),(2.4,2.8,6.2),wl,.05); box((20.6,4.2,1.5),(2.2,.3,3.0),simple('#1b120c',.9),.02)
for i in range(11): box((16.4+.92*i,4.4,(5.05 if 1.6<i<7 else 0)+0.0 if 1.6<i<7 else 6.35),(.5,.4,.5),wl,.03)
for i,(x,y,w,h) in enumerate(((19,9,3,7.4),(22,10,3.4,8.2),(25,9.5,3,7.0),(16.8,10,2.6,6.6),(20.6,12,2.2,9.6))): box((x,y,h/2),(w,w,h),plaster(('#d8c09a','#c9a878','#e0cda8')[i%3]),.04)
c=S().camera or bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); 
if c.name not in S().collection.objects: S().collection.objects.link(c)
S().camera=c; c.data.type='ORTHO'; c.data.ortho_scale=48; c.location=(0,-40,5.75); c.rotation_euler=(math.radians(86.2),0,0); r_=S().render; r_.resolution_x=3000; r_.resolution_y=500; r_.resolution_percentage=int(sys.argv[1]); im=r_.image_settings; im.file_format='PNG'; im.color_mode='RGBA'; S().cycles.samples=int(sys.argv[2]); S().cycles.use_denoising=True
c.data.clip_end=500; render('/tmp/spr/pano.png'); print('PANO ok')
