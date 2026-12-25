# jesc.py: enlaza cada cita de los juegos con su escena 3D → juegos.json "esc" (correr en cada publicación)
import json,os,glob
S='/home/claude/site/'; J=json.load(open(S+'juegos.json',encoding='utf-8')); N=json.load(open(S+'meta.json',encoding='utf-8'))['books']
E={json.load(open(f))['libro']:json.load(open(f)) for f in glob.glob(S+'estudio/*.json') if 'per' in json.load(open(f))}
J['parRef']={'Abel':[57,11,4]}
R=[q['r'] for k in ('trivia','reto','pizza') for q in J.get(k,[]) if q.get('r')]+[h[2] for h in J['hechos']]+[t[3] for t in J['trio']]+[c[1] for c in J['crono']]+[d[4] for d in J['donde']]+[p for p in J['puzzle']]+[q['r'] for r in J['rutas'] for q in r['s'] if q.get('r')]+list(J['parRef'].values())
o={};f=0
for b,c,v in R:
    ps=[p for p in E.get(b,{'per':[]})['per'] if (p['d'][0],p['d'][1])<=(c,v)<=(p['d'][2],p['d'][3])]; k=None
    for p in ps[::-1]:
        l=p.get('l') or {}; q=(l.get('c') or {}).get(str(c)); k=(q or l).get('i')
        if k and os.path.exists(S+f'img/esc/{k}-d.webp'): break
        k=None
    if k: o[f'{b}.{c}.{v}']=k
    else: f+=1
J['esc']=o; open(S+'juegos.json','w',encoding='utf-8').write(json.dumps(J,ensure_ascii=False,separators=(',',':'))); print('escenas en juegos',len(o),'sin',f)
