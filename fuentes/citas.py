# citas.py libro… : revisa que cada cita «…» de es/*.txt esté tal cual en la RVR1960 (en el rango, o avisa si está en otro lado)
import json,re,sys,unicodedata
T=json.load(open('/home/claude/site/data/rvr1960.json')); BK=[b[0] for b in json.load(open('/home/claude/site/meta.json'))['books']]
k=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalnum())
LIB={k(b):i for i,b in enumerate(BK)}; w=lambda s:' '.join(re.findall(r'\w+',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')))
ALL=' '.join(w(v) for B in T for c in B for v in c)
for b in sys.argv[1:]:
    B=T[LIB[b]]; n=0
    for l in open(f'es/{b}.txt',encoding='utf-8'):
        if '|' not in l: continue
        a=[x.strip() for x in l.split('|')]; m=re.match(r'(\d+):(\d+)-(?:(\d+):)?(\d+)$',a[0]); c,v,c2,v2=int(m[1]),int(m[2]),int(m[3] or m[1]),int(m[4])
        R=' '+w(' '.join(B[x-1][y-1] for x in range(c,c2+1) for y in range(v if x==c else 1,(v2 if x==c2 else len(B[x-1]))+1)))+' '
        for f in range(1,min(6,len(a))):
            for q in re.findall('«([^»]+)»',a[f]):
                for p in re.split('…',q):
                    p=w(p); 
                    if len(p.split())<2: continue
                    n+=1
                    if ' '+p+' ' not in R: print(b,a[0],'OTRO LADO' if p in ALL else '*** NO',f,q)
    print(b,n,'citas')
