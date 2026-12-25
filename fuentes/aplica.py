# aplica.py: pone cada escena principal en su lugar (l.v), extiende temas vecinos y avisa lo que queda descubierto. Correr DESPUÉS de armac con gu_22…25.
import json,re,sys
from reubica import S,T,MB,k,E,lab
prop=json.load(open('/home/claude/b3/reub.json'))['prop']
MANO={'hai3':(8,18,29),'natan3':(12,7,12),'salomoncae3':(11,9,13),'pared3':(5,1,9),'agripa':(26,1,11),'josue24':(24,14,23),'eraornan3':(21,26,30),'saba3':(9,7,12),'fuentesvalles3':(104,10,13),'babel3':(11,1,4),'betel3':(35,1,8),'amalec3':(17,8,13),'gabaon3':(10,10,15),'siclag3':(30,1,6),'nabot3':(21,17,19),'diezintribus3':(17,1,6),'cartacautivos3':(29,15,32),'compracampo3':(32,1,15),'rolloquemado3':(36,20,26),'corazonnuevo3':(36,26,32),'naufrago3':(11,16,27),'reposo3':(4,1,8),'dagon3':(5,1,5),'oseas3':(3,1,2),'mefiboset3':(9,9,13),'sanson3':(16,29,31)}
RECORTA={'josue8v1c':(8,1,17),'1reye11v1c':(11,1,8),'1cron21v18c':(21,18,25),'2cron9v1c':(9,1,6),'salmo104v10c':(104,14,23),'exodo40v1c':(40,17,33),'2samu18v19c':(18,19,30),'2reye25v22c':(25,27,30),'ester9v1c':(9,1,10),'isaia55v6c':(55,8,13),'juece16v4c':(16,1,22),'esdra8v21c':(8,24,36)}
TITU={'1reye11v1c':'Inclinaron su corazón','salomoncae3':'No has guardado mi pacto','salmo104v10c':'El pan que sustenta la vida','fuentesvalles3':'Él riega los montes'}
GL={l.split('=')[0]:l.split('=')[1] for l in open('/home/claude/b3/globos2.txt').read().split('\n') if '=' in l}
EXT={a:b for a,b in (x.split('=') for x in '''genes27v30c=27:30-46 genes34v1c=34:1-31 genes39v7c=39:7-23 exodo16v13c=16:13-36 exodo35v4c=35:1-29 levit8v1c=8:1-36 levit19v32c=19:19-37 numer5v5c=5:1-31 numer7v1c=7:1-89 deute12v1c=12:1-32 juece9v7c=9:1-21 2samu19v31c=19:31-43 1reye20v1c=20:1-22 2reye18v1c=18:1-12 salmo69v1c=69:1-36 isaia49v13c=49:13-26 ezequ40v1c=40:1-49 danie4v4c=4:1-27 1timo2v1c=2:1-15 2reye11v1c=11:1-21 isaia41v1c=41:1-29'''.split())}
D={}
for b in MB: n=k(b); D[n]=json.load(open(S+'estudio/'+n+'.json'))
tema={}
for n,d in D.items():
    for q in d['per']:
        for x in q['l'].get('v') or []: tema[x[3]['i']]=(n,q,x)
for a,r in RECORTA.items():
    if a in tema: tema[a][2][:3]=list(r)
for a in RECORTA:
    if a in tema:
        x=tema[a][2]; o=x[3].get('dl') or []; x[3]['dl']=[g for g in o if (lambda m:int(m[1])==x[0] and x[1]<=int(m[2])<=x[2])(re.match(r'(\d+):(\d+)',g[1]))]
        if not x[3]['dl'] : print('RECORTA SIN GLOBO',a,x[:3],[g[:2] for g in o])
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
    if not dl and M not in GL: print('SIN GLOBO',n,M,h,[g[:2] for g in q['l'].get('dl') or []])
for a,r in EXT.items():
    if a not in tema: print('EXT no está',a); continue
    c,v=r.split(':'); n,q,x=tema[a]; x[:3]=[int(c),*map(int,v.split('-'))]
for q in D['hechos']['per']:   # 22:30 abre el pasaje del concilio
    if q['l']['i']=='escolta3':
        V=q['l']['v']; V[:]=[x for x in V if x[:2]!=[22,30]]; y=[p for p in D['hechos']['per'] if (p['l'].get('c') or {}).get('22')][0]['l']['c']['22']; V.insert(0,[22,30,30,dict(i=y['i'],t='Pablo ante el concilio',dl=[])])
from auto import dltxt,globo,corta
import mapa
def mk(n,i,r):
    o=[]
    for g in r.split(';'):
        w,x=g.strip().rsplit(' ',1); m=re.match(r'(\d+):(\d+)(#(\d+))?(@(\d*))?$',x); nt=int(m[4] or m[6] or 1); en=int(bool(m[5])); t=mapa.g(n,int(m[1]),int(m[2])); tx=dltxt(t,nt,en); sd,css,p=globo(i,tx); co=0
        if p>20 and len(tx)>66:
            t2=corta(tx[:tx.rfind(' ',0,62)]); r2=globo(i,t2)
            if r2[2]<p-5: sd,css,p=r2; co=1; tx=t2
        print('  globo',i,w,x,'→',tx,p); o.append([w,m[1]+':'+m[2],sd,css]+([nt,en,1] if co else [nt,en] if en else [nt] if nt>1 else []))
    return o
usad=set()
for n,d in D.items():
    for q in d['per']:
        l=q['l']
        for x in [x[3] for x in l.get('v') or []]+list((l.get('c') or {}).values())+[l]:
            if x['i'] in TITU and 't' in x and x is not l: x['t']=TITU[x['i']]
            if x['i'] in GL and (x is not l or x['i'] not in [z[3]['i'] for z in l.get('v') or []]): x['dl']=mk(n,x['i'],GL[x['i']]); usad.add(x['i'])
print('globos sin usar',set(GL)-usad)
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
