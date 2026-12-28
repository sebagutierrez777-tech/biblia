# idiomas.py: suma versiones libres en otros idiomas (textos de github.com/scrollmapper/bible_databases)
import json,re,os,glob
S='/home/claude/site/'; F='/tmp/idi/sm/formats/json/'
R=json.load(open(S+'data/rvr1960.json')); m=json.load(open(S+'meta.json'))
V=[('kjv','KJV','King James Version','en','Inglés','KJV'),('blivre','BLIVRE','Bíblia Livre','pt','Portugués','PorBLivre'),('biblla','BIB LA','Bib La','ht','Creole haitiano','Haitian')]
raro={}
def lim(t):
    t=re.sub(r'/fn/key.*?/\*fn','',t); t=re.sub(r'<[^>]+>','',t).replace('[','').replace(']','').replace('«','').replace('»','').replace('´',"'").replace('¶','').replace('\u200b',''); return re.sub(r'\s+',' ',t).strip()
for id,cod,nom,l,ln,f in V:
    B=json.load(open(F+f+'.json'))['books'][:66]; D=[]
    for i,b in enumerate(B):
        L=[]
        for j,c in enumerate(b['chapters']):
            vs=[lim(x['text']) for x in c['verses']]; n=len(R[i][j]); 
            assert [x['verse'] for x in c['verses']]==list(range(1,len(vs)+1)),(id,i,j)
            if len(vs)>n: vs=vs[:n-1]+[' '.join(vs[n-1:])]
            for x in vs:
                for ch in re.findall(r"[^\w\s.,;:!?'’‘\"“”()\-–—]",x): raro.setdefault(id,{}).setdefault(ch,[0,x[:90]])[0]+=1
            L.append(vs)
        D.append(L)
    if id=='blivre': x=D[18][45][1].split('; Ainda que suas'); D[18][45][1]=x[0]+';'; D[18][45][2]='Ainda que suas'+x[1]
    json.dump(D,open(S+f'data/{id}.json','w'),ensure_ascii=False,separators=(',',':')); os.makedirs(S+f'data/{id}',exist_ok=True)
    for i,b in enumerate(D): json.dump(b,open(S+f'data/{id}/{i}.json','w'),ensure_ascii=False,separators=(',',':'))
    m['versions']=[v for v in m['versions'] if v['id']!=id]+[dict(id=id,code=cod,name=nom,verses=sum(1 for b in D for c in b for v in c if v),books=[1]*66,lang=l,ln=ln)]
    print(id,D[42][2][15][:90],'|',D[18][22][0][:60],'| vacíos',[(i,j+1,k+1) for i,b in enumerate(D) for j,c in enumerate(b) for k,v in enumerate(c) if not v][:20])
print(raro)
open(S+'meta.json','w').write(json.dumps(m,ensure_ascii=False,separators=(',',':')))
