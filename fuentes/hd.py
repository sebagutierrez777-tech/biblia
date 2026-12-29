# hd.py k:m … → imagen fija en alta calidad (2400x960) para Historia: hd/<k>-<m>.webp
import sys,time,os; sys.path.insert(0,'/home/claude/b3')
import pases as Z
from pases import *
import guion as _G, grade
[setattr(Z,k,getattr(_G,k)) for k in _G.G]
os.makedirs('/home/claude/b3/hd',exist_ok=True); SP=int(os.environ.get('SPP','40'))
for a in sys.argv[1:]:
    k,m=a.split(':'); t=time.time()
    try:
        getattr(Z,k)(m=='n'); r=S().render; print('base',r.resolution_x,r.resolution_y,r.resolution_percentage,flush=True)
        r.resolution_x,r.resolution_y=2400,960; r.resolution_percentage=100; t1=time.time(); go('hd_'+k+'_'+m,SP)
        grade.grade(f'out/hd_{k}_{m}.png',f'hd/{k}-{m}.webp',m=='n',None); print('LISTO',k,m,round(t1-t),round(time.time()-t1),flush=True)
    except Exception:
        import traceback; traceback.print_exc(); print('MAL',k,m,flush=True)
