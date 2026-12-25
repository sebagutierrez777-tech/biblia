# es.py libro… : estudios cortos por tema dentro de un pasaje largo. es/libro.txt: "c:v-v | título | texto | para meditar" (o c:v-c:v) -> P.e=[[c,v,c2,v2,t,texto,m]]
import json,re,sys,os
S='/home/claude/site/estudio/'; T=json.load(open('/home/claude/site/data/rvr1960.json')); LIB={}
for i,b in enumerate(json.load(open('/home/claude/site/meta.json'))['books']):
    import unicodedata; LIB[''.join(c for c in unicodedata.normalize('NFD',b[0].lower()) if c.isalnum())]=i
def ref(x):
    m=re.match(r'\s*(.+?) (\d+):(\d+)\s*$',x); assert m,x; i=LIB[''.join(c for c in unicodedata.normalize('NFD',m[1].lower()) if c.isalnum())]; assert int(m[3])<=len(T[i][int(m[2])-1]),x; return [i,int(m[2]),int(m[3])]
for b in sys.argv[1:]:
    p=f'{S}{b}.json'; raw=open(p,encoding='utf-8').read(); d=json.loads(raw); B=T[LIB[b]]
    for q in d['per']: q.pop('e',None)
    n=0; pal=[]
    for l in open(f'/home/claude/b3/es/{b}.txt',encoding='utf-8'):
        if not l.strip() or l[0]=='#': continue
        a=[x.strip() for x in l.split('|')]; assert len(a) in (4,6,7),(b,a[0],len(a)); m=re.match(r'(\d+):(\d+)-(?:(\d+):)?(\d+)$',a[0]); assert m,(b,a[0]); c,v,c2,v2=int(m[1]),int(m[2]),int(m[3] or m[1]),int(m[4])
        assert 1<=v<=len(B[c-1]) and v2<=len(B[c2-1]),(b,a[0]); P=[q for q in d['per'] if (q['d'][0],q['d'][1])<=(c,v) and (c2,v2)<=(q['d'][2],q['d'][3])]; assert P,(b,a[0],'cruza pasajes')
        P[0].setdefault('e',[]).append([c,v,c2,v2,a[1],a[2],a[3]]+a[4:6]+([[ref(x) for x in a[6].split(';')]] if len(a)>6 and a[6] else [])); n+=1; pal.append(len(a[2].split()))
        if len(a[2].split())<30 or len(a[2])>900: print('largo?',b,a[0],len(a[2].split()))
    for q in d['per']:
        E=q.get('e'); 
        if not E: continue
        x=(q['d'][0],q['d'][1])
        for e in E:
            if (e[0],e[1])!=x: print('HUECO/ORDEN',b,x,'->',e[:4])
            x=(e[2],e[3]+1) if e[3]<len(B[e[2]-1]) else (e[2]+1,1)
        f=(q['d'][2],q['d'][3]+1) if q['d'][3]<len(B[q['d'][2]-1]) else (q['d'][2]+1,1)
        if x!=f: print('FALTA FINAL',b,q['d'],x)
    open(p,'w',encoding='utf-8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')) if '\n' not in raw[:400] else json.dumps(d,ensure_ascii=False,indent=1)); print(b,n,'estudios, palabras prom',sum(pal)//n,'| pasajes largos sin dividir:',[q['d'] for q in d['per'] if not q.get('e') and sum(len(B[k-1]) for k in range(q['d'][0],q['d'][2]+1))-q['d'][1]+1-(len(B[q['d'][2]-1])-q['d'][3])>40])
