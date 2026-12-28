# tildes.py: citas «…» de los textos propios que calzan con la RVR1960 salvo por una tilde o la ñ
import json,re,glob,unicodedata
T=json.load(open('/home/claude/site/data/rvr1960.json')); W=lambda s:re.findall(r'\w+',s.lower()); N=lambda w:''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn')
A=[w for B in T for c in B for v in c for w in W(v)]; an=' '+' '.join(map(N,A))+' '; pos={}; p=1
import bisect; ini=[]
for w in A: ini.append(p); p+=len(N(w))+1
n=0
def ve(o,x):
    global n
    if isinstance(x,list): [ve(o,y) for y in x]
    elif isinstance(x,dict): [ve(o,y) for y in x.values()]
    elif isinstance(x,str):
        for q in re.findall('«([^»]+)»',x):
            for f in re.split('…',q):
                w=W(f)
                if len(w)<4: continue
                k=' '+' '.join(map(N,w))+' '; n+=1; i=an.find(k); L=[]; 
                while i>=0 and len(L)<9: j=bisect.bisect_left(ini,i+1); L.append(A[j:j+len(w)]); i=an.find(k,i+1)
                if L and w not in L: print(o,[(a,b) for a,b in zip(w,L[0]) if a!=b],'|',f[:80])
for f in sorted(glob.glob('/home/claude/site/*.json')+glob.glob('/home/claude/site/estudio/*.json')+glob.glob('/home/claude/site/estudio/predica/*.json')): ve(f.split('site/')[1],json.load(open(f)))
print(n,'citas revisadas')
