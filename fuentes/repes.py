# repes.py: capítulos que muestran la misma escena que otro capítulo
import json,glob,os,collections
S='/home/claude/site/'; ps=collections.defaultdict(list); name={}
for f in glob.glob(S+'estudio/*.json'):
    d=json.load(open(f))
    if not isinstance(d,dict) or 'per' not in d: continue
    b=d['libro']; name[b]=os.path.basename(f)[:-5]
    for i,p in enumerate(d['per']):
        c1,v1,c2,v2=p['d']; l=p.get('l') or {}
        for c in range(c1,c2+1):
            x=(l.get('c') or {}).get(str(c)); k=x['i'] if x else ('FOTO:'+l['f'] if l.get('f') else l.get('i')); ps[(b,c)].append((i,p['t'],p['d'],k))
use=collections.defaultdict(set)
for bc,L in ps.items():
    for x in L: use[x[3]].add(bc)
R=[]
for bc in sorted(ps):
    for i,t,d,k in ps[bc]:
        if len(use[k])>1 and not k.startswith('FOTO') and bc!=min(use[k]): R.append((name[bc[0]],bc[1],k,t,d))
F=[bc for bc in ps if all(len(use[x[3]])>1 for x in ps[bc])]
if __name__=='__main__':
    print('repiten (3D):',len(R),'| sin ninguna escena exclusiva:',len(F))
    for r in R: print(r)
    print('sin exclusiva:',[(name[b],c,[x[3] for x in ps[(b,c)]]) for b,c in sorted(F)])
    print('fotos en varios:',{k:[name[b]+str(c) for b,c in sorted(v)] for k,v in use.items() if k.startswith('FOTO') and len(v)>1})
