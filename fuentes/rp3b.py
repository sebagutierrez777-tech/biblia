# rp.py k:m  → final + pases en un solo proceso (no vuelve a armar la escena)
import sys,time,os
sys.path.insert(0,'/home/claude/b3')
import pases as Z
from pases import *
import guion as _G
[setattr(Z,k,getattr(_G,k)) for k in _G.G]
import re
AFUERA={'calle','puerta','atrio','templo','ciudad','campamento','tiendas','egipto'}; LIBRE={'campo','cerro','flores','rio','mar','pasto','desierto'}
def mueve(k,m):
    E=_G.G[k]; __import__('gestos3').gestos(k,m); n=len(E['per'].split()); t=E.get('alt','')+' '+E['cos']
    if E['sol'] or re.search(r'cruz|sepul|tumba|muer|entierr|llora|lament|féretro|Getsemaní|batalla|ejército|huye|cautiv|visión|noche',t): return
    if E['set'] in AFUERA or (E['set'] in LIBRE and n>=4): __import__('pasea').sprites(k,m)
os.makedirs('/home/claude/b3/pas',exist_ok=True)
for a in sys.argv[2:]:
    k,md=a.split(':')
    for m in md:
        t=time.time()
        try:
            getattr(Z,k)(m=='n'); t1=time.time(); S().render.use_persistent_data=os.environ.get('PD','1')=='1'; (None if k=='hecho7v1c' else go(f'{k}_{m}',int(sys.argv[1]))); t2=time.time(); print('DONE',k,m,flush=True)
            pases(k,m,False); os.environ.get('PASEA') and k in _G.G and mueve(k,m); print('PASE',k,m,'arma',round(t1-t),'final',round(t2-t1),'pases',round(time.time()-t2),flush=True)
        except Exception:
            import traceback; traceback.print_exc(); print('MAL',k,m,flush=True)
        S().render.use_persistent_data=False
