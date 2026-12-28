# sermones por tema. línea: libro c:v | título | clave (c:v o c:v-v) | idea | intro | pt1 | pt2 | pt3 | ilus | apl | llamado | objetivo | pregunta inicial | q1; q2; q3; q4 | actividad | oración | [trad]
# punto: «Título ~ c:v-v ~ texto ~ ref; ref»
import json,sys,re
S='/home/claude/site/'; META=json.load(open(S+'meta.json'))['books']; T=json.load(open(S+'data/rvr1960.json')); NB={b[0]:i for i,b in enumerate(META)}
def slug(n):
    import unicodedata; return ''.join(c for c in unicodedata.normalize('NFD',n.lower()) if c.isalnum())
SL={slug(b[0]):i for i,b in enumerate(META)}
J={};D={};n=0;mal=0
def ver(b,r,w):
    global mal
    m=re.match(r'^(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$',r)
    try:
        c=int(m[1]);v=int(m[2] or 1);z=int(m[3] or v) if not m[4] else 1
        assert len(T[b][c-1])>=max(v,z)
        if m[4]: assert len(T[b][int(m[3])-1])>=int(m[4])
    except Exception: print('REF',w,r); mal+=1
for l in open(sys.argv[1]):
    l=l.strip()
    if not l: continue
    a=[x.strip() for x in l.split(' | ')]
    if len(a) not in (16,17): print('CAMPOS',len(a),l[:70]); mal+=1; continue
    lb,k=a[0].split(' '); b=SL[lb]; nm=META[b][0]
    if lb not in J: J[lb]=json.load(open(S+f'estudio/predica/{lb}.json')); D[lb]=json.load(open(S+f'estudio/{lb}.json'))
    e=[(e,p) for p in D[lb]['per'] for e in p['e'] if f'{e[0]}:{e[1]}'==k]
    if not e: print('TEMA',lb,k); mal+=1; continue
    e,p=e[0]
    if f"{p['d'][0]}:{p['d'][1]}"==k: print('ES EL PASAJE',lb,k); mal+=1; continue
    rg=f'{e[0]}:{e[1]}-'+(f'{e[2]}:' if e[2]!=e[0] else '')+str(e[3])
    ver(b,a[2],lb+k); m=re.match(r'(\d+):(\d+)(?:-(\d+))?',a[2]); c,v,z=int(m[1]),int(m[2]),int(m[3] or m[2])
    if not ((e[0],e[1])<=(c,v) and (c,z)<=(e[2],e[3])): print('CLAVE FUERA',lb,k,a[2]); mal+=1
    pts=[]
    for q in a[5:8]:
        x=[y.strip() for y in q.split(' ~ ')]
        if len(x)!=4: print('PUNTO',lb,k,q[:50]); mal+=1; continue
        ver(b,x[1],lb+k); rf=[r.strip() for r in x[3].split(';')]
        for r in rf:
            mm=re.match(r'^(.+?) (\d+(?::\d+)?(?:-\d+(?::\d+)?)?)$',r)
            if not mm or mm[1] not in NB: print('REF',lb,k,r); mal+=1
            else: ver(NB[mm[1]],mm[2],lb+k+' '+r)
        pts.append([x[0],x[1],x[2],rf])
    cita=' '.join(T[b][c-1][i-1].replace('\n',' ') for i in range(v,z+1))
    o={'clave':f'{nm} {a[2]}','t':a[1],'idea':a[3],'intro':a[4],'pts':pts,'ilus':a[8],'apl':a[9],'llamado':a[10],'ens':{'obj':a[11],'ini':a[12],'q':[x.strip() for x in a[13].split(';')],'act':a[14],'mem':f'{nm} {a[2]}','orar':a[15],'min':45},'texto':f'{nm} {rg}','cita':f'«{cita}» {nm} {a[2]}'}
    if len(o['ens']['q'])!=4: print('PREGUNTAS',lb,k,len(o['ens']['q'])); mal+=1
    if len(a)==17: o['trad']=a[16]
    J[lb]['s'][k]=o; n+=1
    for q in re.findall(r'«([^»]+)»',' '.join([a[1],a[3],a[4]]+[x[2]+' '+x[0] for x in pts]+a[8:11])):
        ac=str.maketrans('áéíóúü','aeiouu')
        lim=lambda x:re.sub(r'[^\wáéíóúñü ]','',re.sub(r'\s+',' ',x.lower())).translate(ac); 
        if lim(q) not in lim(' '.join(y.replace('\n',' ') for C in T[b] for y in C)): 
            if not any(lim(q) in lim(' '.join(y.replace('\n',' ') for C in B for y in C)) for B in T): print('CITA',lb,k,q); mal+=1
for lb in J:
    s=J[lb]['s']; J[lb]['s']=dict(sorted(s.items(),key=lambda x:[int(y) for y in x[0].split(':')])); json.dump(J[lb],open(S+f'estudio/predica/{lb}.json','w'),ensure_ascii=False,separators=(',',':'))
print(n,'sermones; problemas',mal)
