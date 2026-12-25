import sys; sys.path.insert(0,'/home/claude/b3')
import pases as Z
from pases import *
import guion as G,pasea,os
from env import S
for k in sys.argv[1:]:
    getattr(G,k)(False); S().render.resolution_percentage=100; pases(k,'d',False); print('CAM',k,G.G[k]['set'],{a:(round(b,2) if isinstance(b,float) else b) for a,b in (pasea.camino(k,'d') or {}).items()},flush=True); [os.remove(f'pas/{k}_d{s}') for s in ('.npz','_plato.png') if os.path.exists(f'pas/{k}_d{s}')]
