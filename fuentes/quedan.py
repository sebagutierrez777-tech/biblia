# pasajes que aún comparten escena, contando lo planificado en dNN
import json,glob,collections
C=collections.defaultdict(list); PL={}
for f in glob.glob('d[4-9]?.py'):
    d={}; exec(open(f).read(),d); PL.update(d['PAS'])
T={}
for f in sorted(glob.glob('../site/estudio/*.json')):
    b=f.split('/')[-1][:-5]
    for i,p in enumerate(json.load(open(f))['per']): C[PL.get((b,i)) or p['l']['i']].append((b,i)); T[(b,i)]='%d:%d-%d:%d %s'%(*p['d'],p['t'])
n=0
for k,v in C.items():
    if len(v)>1: n+=len(v)-1; print(k,'|',' ; '.join(f'{b}{i} {T[(b,i)]}' for b,i in v))
print('faltan',n)
