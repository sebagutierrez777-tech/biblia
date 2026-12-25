# prev.py k:d k2:n … | libro:todos → vistas rápidas en /tmp/pg/ y hoja /tmp/pg/hoja.png
import sys,time,os; sys.path.insert(0,'/home/claude/b3')
import guion as Z
from guion import *
os.makedirs('/tmp/pg',exist_ok=True); L=[]
for a in sys.argv[1:]:
    k,_,m=a.partition(':'); t=time.time()
    try:
        getattr(Z,k)(m=='n'); s=S(); s.render.resolution_percentage=50; s.cycles.samples=7; go(f'zz_{k}_{m}' if False else f'{k}_{m}',7); os.replace(f'out/{k}_{m}.png',f'/tmp/pg/{k}_{m}.png'); L.append(f'/tmp/pg/{k}_{m}.png'); s.render.resolution_percentage=100; print('OK',k,m,round(time.time()-t),flush=True)
    except Exception:
        import traceback; traceback.print_exc(limit=-3); print('MAL',k,flush=True)
from PIL import Image,ImageDraw
n=(len(L)+1)//2; W=Image.new('RGB',(1500,302*max(1,n)))
for i,f in enumerate(L): q=Image.open(f).convert('RGB').resize((746,298)); ImageDraw.Draw(q).text((6,4),os.path.basename(f)[:-4],fill=(255,40,40)); W.paste(q,(750*(i%2),302*(i//2)))
W.save('/tmp/pg/hoja.png')
