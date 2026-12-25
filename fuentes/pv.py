import sys,importlib,os
sys.path.insert(0,'/home/claude/b3')
import g3,grade
from PIL import Image
class _T(dict): __missing__=lambda s,k:k
class m: TIT=_T();TG={}
S={}
for q in sys.argv[1].split(','):
    x=importlib.import_module(q); S.update(x.S3); m.TIT.update(x.TIT); m.TG.update(x.TG)
os.makedirs('/home/claude/b3/web/img/esc',exist_ok=True)
for k in S:
    for x in 'dn': grade.grade(f'out/{k}_{x}.png',f'web/img/esc/{k}-{x}.webp',x=='n',m.TG.get(k+x))
root=':root{--so:1}'
h='<!doctype html><meta charset=utf-8><style>body{background:#0e1220;margin:0;padding:10px;font:600 15px system-ui;color:#e8ecf6;max-width:1220px}h2{font-size:17px;margin:18px 0 8px}small{font-weight:400;color:#a9b3c9}.es-rl{display:block}'+g3.CSS3D.replace(':root[data-modo="noche"]','.noche')+'.g{display:grid;gap:8px}</style>'
for k,s in S.items():
    n=s.replace('id="','id="z').replace('url(#','url(#z'); h+=f'<h2>{m.TIT[k]}</h2><div class=g><div>{s}</div><div class=noche>{n}</div></div>'
open('web/index.html','w').write(h+'<script>'+g3.JS3D+'</script>')
