# manual.py: después de armac.py. Escenas que ya existían y calzan con un tema (l.c[cap].s → l.v). Se puede correr mil veces.
import json
for lib,c,a,b in (('mateo','8',23,27),('lucas','5',1,11),('lucas','13',10,17)):
    p=f'/home/claude/site/estudio/{lib}.json'; raw=open(p).read(); d=json.loads(raw)
    for q in d['per']:
        C=(q['l'].get('c') or {}).get(c,{}); s=C.get('s')
        if s:
            V=q['l'].setdefault('v',[]); e=dict(s); e['dl']=[x for x in s['dl'] if a<=int(x[1].split(':')[1])<=b]
            V[:]=sorted([x for x in V if (x[0],x[1])!=(int(c),a)]+[[int(c),a,b,e]],key=lambda x:x[:2]); C.pop('s')
    open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1))
