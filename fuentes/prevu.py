# prev.py k:d k2:n … | libro:todos → vistas rápidas en /tmp/pg/ y hoja /tmp/pg/hoja.png
import sys,time,os; sys.path.insert(0,'/home/claude/b3')
import guion as Z
from guion import *
os.makedirs('/tmp/pg',exist_ok=True); L=[]
for a in sys.argv[1:]:
    k,m=a,'d'; t=time.time()
    try:
        getattr(Z,k)(m=='n'); s=S(); s.render.resolution_percentage=34; s.cycles.samples=7; go(f'zz_{k}_{m}' if False else f'{k}_{m}',7); os.replace(f'out/{k}_{m}.png',f'/tmp/ptn/{k}.png'); print('OK',k,flush=True)
    except Exception:
        import traceback; traceback.print_exc(limit=-3); print('MAL',k,flush=True)
