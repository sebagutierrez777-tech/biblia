# aplica.py: pone cada escena principal en su lugar (l.v), extiende temas vecinos y avisa lo que queda descubierto. Correr DESPUÉS de armac con gu_22…25.
import json,re,sys
from reubica import S,T,MB,k,E,lab
prop=json.load(open('/tmp/reub.json'))['prop']
MANO={'hai3':(8,18,29),'natan3':(12,7,12),'salomoncae3':(11,9,13),'pared3':(5,1,9),'agripa':(26,1,11)}
RECORTA={'josue8v1c':(8,1,17),'1reye11v1c':(11,1,8)}
EXT={a:b for a,b in (x.split('=') for x in '''genes27v30c=27:30-46 genes34v1c=34:1-31 genes39v7c=39:7-23 exodo16v13c=16:13-36 exodo35v4c=35:1-29 levit8v1c=8:1-36 levit19v32c=19:19-37 numer5v5c=5:1-31 numer7v1c=7:1-89 deute12v1c=12:1-32 juece9v7c=9:1-21 2samu19v31c=19:31-43 1reye20v1c=20:1-22 2reye18v1c=18:1-12 salmo69v1c=69:1-36 isaia49v13c=49:13-26 ezequ40v1c=40:1-49 danie4v4c=4:1-27 1timo2v1c=2:1-15'''.split())}
D={}
for b in MB: n=k(b); D[n]=json.load(open(S+'estudio/'+n+'.json'))
tema={}
for n,d in D.items():
    for q in d['per']:
        for x in q['l'].get('v') or []: tema[x[3]['i']]=(n,q,x)
for a,r in RECORTA.items():
    if a in tema: tema[a][2][:3]=list(r)
def tit(q,c,v):
    for e in q.get('e') or []:
        if (e[0],e[1])<=(c,v)<=(e[2],e[3]): return e[4]
    return q['l'].get('t') or ''
P=set()
for n,dd,M,_,h,_u in prop:
    q=[q for q in D[n]['per'] if q['d']==dd][0]; assert q['l']['i']==M,(n,M); P.add((n,tuple(dd)))
    if h in('QUITAR','?'):
        if h=='?': print('SINREF',n,dd,M)
        continue
    h=MANO.get(M,tuple(h)); V=q['l'].setdefault('v',[]); V[:]=[x for x in V if x[3]['i']!=M]
    dl=[g for g in q['l'].get('dl') or [] if (lambda m:m and int(m[1])==h[0] and h[1]<=int(m[2])<=h[2])(re.match(r'(\d+):(\d+)',str(g[1])))]
    for x in V:
        if x[0]==h[0] and x[1]<=h[2] and h[1]<=x[2]: print('PISA',n,M,h,x[:3],x[3]['i'])
    V.append([h[0],h[1],h[2],dict(i=M,t=tit(q,h[0],h[1]),dl=dl)]); V.sort(key=lambda x:x[:2])
    if not dl: print('SIN GLOBO',n,M,h,[g[:2] for g in q['l'].get('dl') or []])
for a,r in EXT.items():
    if a not in tema: print('EXT no está',a); continue
    c,v=r.split(':'); n,q,x=tema[a]; x[:3]=[int(c),*map(int,v.split('-'))]
for n,d in D.items():   # descubiertos en pasajes de varios capítulos
    bi=[k(b) for b in MB].index(n); B=T[bi]
    for q in d['per']:
        if (n,tuple(q['d'])) not in P: continue
        a,v1,c2,v2=q['d']; V=q['l'].get('v') or []; cs=q['l'].get('c') or {}; des=[]
        for i,x in enumerate(V):
            for y in V[i+1:]:
                if x[0]==y[0] and y[1]<=x[2]: print('CHOCAN',n,x[:3],x[3]['i'],y[:3],y[3]['i'])
        for c in range(a,c2+1):
            if str(c) in cs: continue
            for v in range(v1 if c==a else 1,(v2 if c==c2 else len(B[c-1]))+1):
                if not any(x[0]==c and x[1]<=v<=x[2] for x in V):
                    if des and des[-1][0]==c and des[-1][2]==v-1: des[-1][2]=v
                    else: des.append([c,v,v])
        for z in des: print('DESCUBIERTO',n,z,'principal',q['l']['i'],'| vecinos',[(x[1],x[2],x[3]['i']) for x in V if x[0]==z[0]])
if 'ya' in sys.argv:
    for n,d in D.items():
        fp=S+'estudio/'+n+'.json'; raw=open(fp,encoding='utf-8').read(); open(fp,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1))
    print('GUARDADO')
