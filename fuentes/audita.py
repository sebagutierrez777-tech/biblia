# audita.py: revisión automática de todo (escenas por versículo, archivos, sonidos, globos, estudios)
import json,glob,re,os,collections,unicodedata
S='/home/claude/site/'; CF='/home/claude/biblia-escenas/public/img/esc/'
T=json.load(open(S+'data/rvr1960.json')); MB=[b[0] for b in json.load(open(S+'meta.json'))['books']]
k=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum())
E=json.loads(open('escenas.js',encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); SON=json.load(open('sonmap.json'))
uso=collections.defaultdict(list); R=collections.defaultdict(list); largos=[]; nv=0
def ref(b,c,v): return f'{MB[b]} {c}:{v}'
for bi,b in enumerate(MB):
    d=json.load(open(S+'estudio/'+k(b)+'.json')); B=T[bi]; P=d['per']; cub={}
    for pi,q in enumerate(P):
        a,v1,c2,v2=q['d']; l=q.get('l') or {}
        for x in ('t','c','m'): 
            if not q.get(x): R['pasaje sin '+x].append((b,q['d']))
        rng=[(c,v) for c in range(a,c2+1) for v in range(v1 if c==a else 1,(v2 if c==c2 else len(B[c-1]))+1)]
        for cv in rng:
            if cv in cub: R['versículo en 2 pasajes'].append((b,cv))
            cub[cv]=pi
            z=[x for x in l.get('v') or [] if x[0]==cv[0] and x[1]<=cv[1]<=x[2]]
            if len(z)>1: R['2 temas en un versículo'].append((b,cv,[x[3]['i'] for x in z]))
            o=z[0][3] if z else (l.get('c') or {}).get(str(cv[0])) or l; key=o.get('i') or l.get('i')
            uso[key].append((bi,cv[0],cv[1])); nv+=1
        def dls(o,r,w):
            for g in o.get('dl') or []:
                m=re.match(r'(\d+):(\d+)',str(g[1])); 
                if not m: R['globo sin ref'].append((b,w,g[:2])); continue
                cv=(int(m[1]),int(m[2]))
                if cv not in r: R['globo fuera del rango'].append((b,w,g[0],g[1]))
        for x in l.get('v') or []: dls(x[3],{(x[0],v) for v in range(x[1],x[2]+1)},x[3]['i'])
        for c,x in (l.get('c') or {}).items(): dls(x,{cv for cv in rng if cv[0]==int(c)},x['i'])
        if not l.get('c'): dls(l,set(rng),l.get('i'))
        ex=q.get('e') or [[a,v1,c2,v2,q['t']]]
        for e in ex:
            n=sum(len(B[c-1]) for c in range(e[0],e[2]+1))-(e[1]-1)-(len(B[e[2]-1])-e[3])
            if n>30: largos.append((n,b,f'{e[0]}:{e[1]}-{e[2]}:{e[3]}',e[4]))
    for c,C in enumerate(B):
        for v in range(1,len(C)+1):
            if (c+1,v) not in cub: R['versículo sin estudio'].append((b,c+1,v))
print('versículos',nv,'escenas usadas',len(uso),'de',len(E))
for key,L in uso.items():
    if key not in E: R['escena inexistente'].append((key,ref(*L[0])))
    ch=sorted({x[:2] for x in L})
    if len(ch)>1: R['escena en varios capítulos'].append((key,[ref(b,c,'')[:-1] for b,c in ch]))
for key in E:
    if key not in uso: R['escena sin uso en estudio'].append(key)
    if not os.path.exists(S+f'esc/{key}.html'): R['sin html'].append(key)
    if 'es-3d' in E[key]:
        for z in ('d','n'):
            for x in ('webp','mp4'):
                f=f'{key}-{z}.{x}'
                if not os.path.exists(CF+f): R['falta en Cloudflare'].append(f)
                elif os.path.getsize(CF+f)<3000: R['archivo vacío'].append(f)
    else: R['no es 3D'].append(key)
    if not SON.get(key) or not SON[key][0] or not SON[key][1]: R['sin sonido'].append(key)
for a,L in R.items(): print('\n##',a,len(L),L[:25])
largos.sort(reverse=True); print('\nestudios >30 v:',len(largos),largos[:40]); json.dump({'uso':uso,'largos':largos},open('/tmp/aud.json','w'))
