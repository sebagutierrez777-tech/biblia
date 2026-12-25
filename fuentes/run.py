import sys;sys.path.insert(0,'/home/claude/b3')
import time
from sc84 import *
sp=int(sys.argv[1])
for a in sys.argv[2:]:
    f,md=a.split(':')
    for m in md:
        t=time.time()
        try: globals()[f](m=='n'); go(f'{f}_{m}',sp); print('DONE',f,m,round(time.time()-t),flush=True)
        except Exception:
            import traceback; traceback.print_exc()
