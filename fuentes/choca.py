# choca.py gu… : temas nuevos que pisan otro tema existente o reubicado
import json,sys,re
R=json.load(open('/tmp/reub.json'))['prop']; H={}
for n,d,M,_,h,_u in R:
    if isinstance(h,list): H.setdefault(n,[]).append((h[0],h[1],h[2],M))
for g in sys.argv[1:]:
    for l in open(g):
        if '|' not in l: continue
        b,c=l.split('|')[0].split(); c,r=c.split(':'); c=int(c); a,z=map(int,r.split('-')); d=json.load(open(f'/home/claude/site/estudio/{b}.json'))
        V=[(x[0],x[1],x[2],x[3]['i']) for q in d['per'] for x in (q['l'].get('v') or [])]+H.get(b,[])
        for x in V:
            if x[0]==c and x[1]<=z and a<=x[2]: print(b,f'{c}:{a}-{z}','pisa',x)
        if not any((q['d'][0],q['d'][1])<=(c,a) and (c,z)<=(q['d'][2],q['d'][3]) for q in d['per']): print('CRUZA',b,c,a,z)
