# rp.py k:m  → final + pases en un solo proceso (no vuelve a armar la escena)
import sys,time,os
sys.path.insert(0,'/home/claude/b3')
import pases as Z
from pases import *
import guion as _G
[setattr(Z,k,getattr(_G,k)) for k in _G.G]
os.makedirs('/home/claude/b3/pas',exist_ok=True)
for a in sys.argv[2:]:
    k,md=a.split(':')
    for m in md:
        t=time.time()
        try:
            getattr(Z,k)(m=='n'); t1=time.time(); S().render.use_persistent_data=os.environ.get('PD','1')=='1'; go(f'{k}_{m}',int(sys.argv[1])); t2=time.time(); print('DONE',k,m,flush=True)
            pases(k,m,False); print('PASE',k,m,'arma',round(t1-t),'final',round(t2-t1),'pases',round(time.time()-t2),flush=True)
        except Exception:
            import traceback; traceback.print_exc(); print('MAL',k,m,flush=True)
        S().render.use_persistent_data=False
