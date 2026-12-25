# avescielo.py : los pájaros solo vuelan donde hay cielo (detrás de muros y rocas no se ven). Re-ejecutable; escribe escenas.js
import json,re,sys,os,numpy as np
from PIL import Image
f='escenas.js'; E=json.loads(open(f,encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';'))
D='/home/claude/site/img/esc/'
def cielo(k,y):
    I=np.asarray(Image.open(f'{D}{k}-d.webp').convert('RGB').resize((600,240),Image.BOX)).astype(float)
    B=I[max(0,y-6):y+16]; r,g,b=B[...,0],B[...,1],B[...,2]
    claro=(B.mean(2)>120)&((B.mean(2)<232)|(b>r+4)); frio=(b>r*.86); liso=np.abs(np.diff(B.mean(2),axis=0,prepend=B[:1].mean(2)))<5
    c=(claro&frio&liso).mean(0)>.85
    c=np.convolve(c,np.ones(9)/9,'same')>.6
    return c
res={}
for k,h in E.items():
    h0=re.sub(r'<g class="e3cl"[^>]*><clipPath.*?</clipPath>(<g class="e3b".*?</g></g>)</g>',r'\1',h,flags=re.S); h=h0
    m=re.search(r'<g class="e3b"[^>]*><g transform="translate\(0,(\d+)\).*?</g></g>',h,re.S)
    if not m or not os.path.exists(f'{D}{k}-d.webp'): E[k]=h; continue
    c=cielo(k,int(m[1])); fr=c.mean(); L=[];a=None
    for x in range(601):
        v=x<600 and c[x]
        if v and a is None: a=x
        if not v and a is not None:
            if x-a>=44: L.append((a,x))
            a=None
    res[k]=(round(float(fr),2),L)
    if fr>=.97: pass
    elif sum(b-a for a,b in L)<70: h=h.replace(m[0],'')
    else:
        q=re.sub(r'\W','',k); h=h.replace(m[0],f'<g class="e3cl" clip-path="url(#av{q})"><clipPath id="av{q}">'+''.join(f'<rect x="{a}" y="0" width="{b-a}" height="90"/>' for a,b in L)+f'</clipPath>{m[0]}</g>')
    E[k]=h
s=[v[0] for v in res.values()]; print(len(res),'libres',sum(x>=.97 for x in s),'recortadas',sum('e3cl' in h for h in E.values()),'sin aves ahora',sum('class="e3b"' not in E[k] for k in res))
json.dump(res,open('/tmp/aves.json','w'))
if '-n' not in sys.argv: open(f,'w',encoding='utf-8').write('window.ESCENAS={\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+':'+json.dumps(v,ensure_ascii=False) for k,v in E.items())+'\n};\n')
