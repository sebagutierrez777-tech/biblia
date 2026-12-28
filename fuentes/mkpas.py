import json,re,unicodedata,math,glob
from collections import Counter
SITE='/home/claude/site/'; from sucesos import S
nm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
M=json.load(open(SITE+'meta.json')); B=[re.sub(r'[^a-z0-9]','',nm(b[0])) for b in M['books']]
R=json.load(open(SITE+'data/rvr1960.json')); ix=open(SITE+'index.html',encoding='utf-8').read()
ES=json.loads(open('/home/claude/b3/escenas.js',encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); K3={k:re.search(r'data-k="(\w+)',v)[1] for k,v in ES.items() if 'es-3d"' in v}
P=[]; D=[]
def cortos(q):  # un pasaje con estudios cortos entra al buscador por partes, cada una con su escena
    if not q.get('e'): return [q]
    l=q.get('l',{}); o=[]
    for c,v,c2,v2,t,tx,*_ in q['e']:
        V=[x[3] for x in l.get('v') or [] if x[0]==c and v<=x[1]<=(v2 if c==c2 else 999)] or [x[3] for x in l.get('v') or [] if x[0]==c and x[1]<=v<=x[2]]; k=V[0] if V else (l.get('c') or {}).get(str(c)) or l
        o.append(dict(d=[c,v,c2,v2],t=t,c=tx,l=k))
    return o
for b,n in enumerate(B):
    for q in [z for y in json.load(open(f'{SITE}estudio/{n}.json')).get('per') or [] for z in cortos(y)]:
        c1,v1,c2,v2=q['d']; ws=Counter()
        for c in range(c1,c2+1):
            for v,t in enumerate(R[b][c-1],1):
                if t and c*1000+v>=c1*1000+v1 and c*1000+v<=c2*1000+v2: ws.update(set(w for w in re.findall(r'[a-z]{4,}',nm(t))))
        l=q.get('l',{}); D.append(ws); P.append([b,c1,v1,c2,v2,q['t'],q['c'],K3.get(l.get('i'),''),' '.join(dict.fromkeys(x[0] for x in l.get('dl') or []))])
df=Counter(w for d in D for w in d)
for p,d in zip(P,D):
    seen=set(re.findall(r'[a-z]{4,}',nm(p[5]+' '+p[6]))); top=sorted(((n*math.log(len(D)/df[w]),w) for w,n in d.items() if w not in seen and n>=1),reverse=True)[:16]; p[8]=(p[8]+' '+' '.join(w for _,w in top)).strip()
    p.append(' '.join(w for _,w in sorted(((n*math.log(len(D)/df[w]),w) for w,n in d.items() if n>=3 and df[w]<len(D)*.12),reverse=True)[:8]))  # p[9]: palabras que más se repiten en el pasaje
bad=0; E=[]
for s in S:
    t,r,ck,k=s.split('|'); bk,cv=r.rsplit(' ',1); c,v=map(int,cv.split(':')); b=B.index(bk); tx=R[b][c-1][v-1]
    if nm(ck) not in nm(tx): bad+=1; print('REVISAR',t,r,ck,'→',tx[:110])
    E.append([b,c,v,t,k])
json.dump({'p':P,'s':E},open(SITE+'pasajes.json','w'),ensure_ascii=False,separators=(',',':')); import os; print(len(P),len(E),'malos',bad,os.path.getsize(SITE+'pasajes.json'),sum(bool(p[7]) for p in P))

# títulos de sección para la lectura (versiones que no los traen)
TL={}; _b=None
for x in open('/home/claude/b3/titulos_lectura.txt',encoding='utf-8'):   # títulos descriptivos propios: mandan sobre los del estudio
    x=x.strip()
    if x.startswith('@'): _b=int(x[1:])
    elif x and x[0]!='#': cv,t=x.split(' ',1); c,v=map(int,cv.split(':')); TL[f'{_b}:{c-1}:{v-1}']=t
_K={f'{p[0]}:{p[1]-1}:{p[2]-1}' for p in P}; print('títulos de lectura',len(TL),'sin pasaje',[k for k in TL if k not in _K],'libros a medias',[b for b in {int(k.split(':')[0]) for k in TL} if any(k.startswith(f'{b}:') and k not in TL for k in _K)])
json.dump({f'{p[0]}:{p[1]-1}:{p[2]-1}':[TL.get(f'{p[0]}:{p[1]-1}:{p[2]-1}',p[5])] for p in P},open(SITE+'titulos.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
