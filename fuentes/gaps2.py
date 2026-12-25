# gaps2.py [libros]: estudios que comparten escena con otro del mismo libro (cada uno debería tener la suya)
import json,re,sys,unicodedata,collections,glob
M=json.load(open('/home/claude/site/meta.json'))['books']; N=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum()); nk=[]
for g in ('gu_26faltan.txt','gu_27propias.txt','gu_28propias.txt'):
    try: L=open(g)
    except OSError: continue
    for l in L:
        if '|' in l:
            b,c=l.split('|')[0].strip().split(' ',1); m=re.match(r'(\d+):(\d+)-(?:(\d+):)?(\d+)',c)
            if m: nk.append((N(b),int(m[1])*1000+int(m[2]),int(m[3] or m[1])*1000+int(m[4])))
def esc(P,c,v,b):
    x=c*1000+v
    for bb,a,z in nk[::-1]:
        if bb==b and a<=x<=z: return 'NEW%d'%a
    l=P.get('l') or {}
    for q in l.get('v') or []:
        if q[0]*1000+q[1]<=x<=q[0]*1000+q[2]: return q[3]['i']
    q=(l.get('c') or {}).get(str(c)); return q['i'] if q else l.get('i')
n=0
for b in M:
    k=N(b[0])
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    d=json.load(open(f'/home/claude/site/estudio/{k}.json')); U=collections.OrderedDict()
    for P in d['per']:
        for e in P.get('e') or [P['d']+[P['t']]]:
            s=collections.Counter()
            for c in range(e[0],e[2]+1):
                for v in range(e[1] if c==e[0] else 1,(e[3] if c==e[2] else b[1][c-1])+1): s[esc(P,c,v,k)]+=1
            U.setdefault(s.most_common(1)[0][0],[]).append(e)
    for s,L in U.items():
        if len(L)>1: n+=len(L)-1; print(k,s,'·'.join(f" {e[0]}:{e[1]}-{str(e[2])+':' if e[2]!=e[0] else ''}{e[3]} {e[4]}" for e in L))
print(n)
