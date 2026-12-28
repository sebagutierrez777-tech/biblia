# igual.py : comprueba que lo publicado (site/estudio) sea igual a la fuente (es/). Correr SIEMPRE antes de publicar; si hay diferencias, repetir es.py
import json,glob,os
tot=0
for f in sorted(glob.glob('/home/claude/b3/es/*.txt')):
    lb=os.path.basename(f)[:-4]; p=f'/home/claude/site/estudio/{lb}.json'
    if not os.path.exists(p): continue
    J={f'{e[0]}:{e[1]}':e for q in json.load(open(p))['per'] for e in q.get('e',[])}
    for l in open(f):
        a=[x.strip() for x in l.split('|')]
        if len(a)<4 or l[0]=='#': continue
        e=J.get(a[0].split('-')[0])
        if not e or any(k<len(a) and i<len(e) and a[k]!=e[i] for k,i in((1,4),(2,5),(3,6),(4,7),(5,8))): print('DISTINTO',lb,a[0]); tot+=1
print('diferencias fuente/publicado:',tot)
