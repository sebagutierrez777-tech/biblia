# ex14.py m [prueba]: Éxodo 14 con los carros en capas (S sin carros + capa lejana + capa de Faraón, 48 cuadros)
import sys,time,os; sys.path.insert(0,'/home/claude/b3')
import pases as Z; from pases import *; import guion as G, corcel as Q, bpy, cv2, numpy as np
m=sys.argv[1]; et=sys.argv[2]; pr=et=='prueba'; os.environ['E14']=et; k='exodo14c'; t0=time.time(); G.exodo14c(m=='n'); W,nI,CR=G.G.pop('exodo14c_w'); s=S(); print('arma',round(time.time()-t0),len(s.objects),flush=True)
car={o for w in W for o in w}
if pr: s.render.resolution_percentage=int(sys.argv[3]); s.cycles.samples=12; s.cycles.use_denoising=True; render(f'/tmp/e14_{m}.png'); print('prueba',round(time.time()-t0)); sys.exit()
del INST[nI:]
for o in car: 
    if 'att' in o: del o['att']
    o.visible_camera=False
Z.exodo14c=G.exodo14c
if et=='final': go(f'{k}_{m}',26); print('DONE final',round(time.time()-t0),flush=True); sys.exit()
if et=='pases': Z.pases(k,m,False); print('pases',round(time.time()-t0),flush=True); sys.exit()
from bpy_extras.object_utils import world_to_camera_view as wc
im=s.render.image_settings; r=s.render
if et!='capab':
    for q in list(INST[:nI]): 
        for o in list(bpy.data.collections[q[1]['c']].objects): bpy.data.objects.remove(o)
    for o in list(s.objects):
        if o not in car and o.name.split('.')[0] in('pil',): bpy.data.objects.remove(o)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
for o in s.objects: o.visible_camera=False
for o in s.objects:
    if o.type=='CURVES' and o not in car: o.hide_render=True
im.file_format='PNG'; im.color_mode='RGBA'; im.color_depth='8'; r.film_transparent=True; s.cycles.samples=14; s.cycles.use_denoising=True; r.use_persistent_data=et=='capab'; os.makedirs(f'/tmp/c14{m}',exist_ok=True)
for cp,ws in{'capab':[('b',[0])],'capaa':[('a',[1,2,3,4])],'capaf':[('f',list(range(5,len(W))))]}[et]:
    for i,w in enumerate(W):
        for o in w: o.visible_camera=i in ws
    for t in range(Q.K):
        if os.path.exists(f'/tmp/c14{m}/{cp}{t:02d}.png') or (cp=='f' and t%2): continue
        for c in Q.CORCELES: Q.pose(c,t)
        render(f'/tmp/c14{m}/{cp}{t:02d}.png')
    print('capa',cp,round(time.time()-t0),flush=True)
# puntos donde nace el polvo: ruedas y cascos, en pantalla
P=[]
for i,(x,y,rz,sc) in enumerate(CR):
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Scale(sc,4)
    for a,b in((-.74,.95),(.74,.95),(-.4,-1.1),(.4,-1.1),(-.4,-2.0),(.4,-2.0)):
        q=wc(s,s.camera,M@Vector((a,b,.08))); u=wc(s,s.camera,M@Vector((a,b,1.08))); P.append((i,q.x*1200,(1-q.y)*480,(u.y-q.y)*480))
np.save(f'pas/{k}_{m}_polvo.npy',np.array(P)); print('LISTO',round(time.time()-t0),flush=True)
