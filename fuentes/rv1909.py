# rv1909.py: suma la Reina-Valera 1909 (dominio público). Texto: github.com/seven1m/open-bibles (USFX de eBible), igual palabra por palabra a scrollmapper/SpaRV. Se ajusta a la numeración de la 1960.
import re,json,os
S='/home/claude/site/'; x=open('/tmp/rv09/spa-rv1909.usfx.xml',encoding='utf-8-sig').read(); R=json.load(open(S+'data/rvr1960.json'))
lim=lambda t:re.sub(r'\s+',' ',t).strip()
U=[]
for bk in re.split(r'(?=<book id=)',x)[1:]:
    C=[]
    for ch in re.split(r'<c id="\d+"\s*/>',bk)[1:]:
        V=[]
        for m in re.finditer(r'<v id="([\d\-]+)"\s*/>(.*?)(?=<v id=|$)',ch,re.S):
            t=re.sub(r'<f .*?</f>|<x .*?</x>','',m[2],flags=re.S); V.append(lim(re.sub(r'\s+([.,;:?!)])',r'\1',re.sub(r'<[^>]+>','',t))))
        C.append(V)
    U.append(C)
# la primera palabra de cada capítulo venía en mayúsculas por la imprenta
may=0
for b in U:
    for c in b: c[0],n=re.subn(r'\b[A-ZÁÉÍÓÚÑÜ]{2,}\b',lambda m:m[0][0]+m[0][1:].lower(),c[0],count=1); may+=n
CORTES={(3,12,13):['También vimos allí'],(3,29,30):['Estas son las ordenanzas'],(8,23,24):['Entonces David juró'],(13,33,33):['por lo cual Jehová trajo'],(17,38,41):['Ella habita y está','Desde allí acecha','Sus pollos chupan','A más de eso respondió','¿Es sabiduría contender','Y respondió Job á Jehová, y dijo: He','He aquí que yo soy vil','Una vez hablé'],(27,11,12):['Enojado ha Ephraim'],(31,1,2):['Y mandó Jehová al pez'],(46,13,13):['Todos los santos os']}
for (i,a,b),cs in CORTES.items():
    f=[t for j in range(a,b+1) for t in U[i][j-1]]
    for c in cs:
        k=[q for q,t in enumerate(f) if t.find(c)>0]; assert len(k)==1,(i,c,k); q=k[0]; p=f[q].index(c); f[q:q+1]=[f[q][:p].strip(),f[q][p:]]
    for j in range(a,b+1): n=len(R[i][j-1]); U[i][j-1]=f[:n]; f=f[n:]
    assert not f,(i,a,b,len(f))
for i in range(66):
    assert len(U[i])==len(R[i])
    for j in range(len(R[i])):
        assert len(U[i][j])==len(R[i][j]),(i,j); assert all(len(t)>7 for t in U[i][j]),(i,j,[t for t in U[i][j] if len(t)<8])
print('mayúsculas ajustadas',may)
json.dump(U,open(S+'data/rv1909.json','w'),ensure_ascii=False,separators=(',',':')); os.makedirs(S+'data/rv1909',exist_ok=True)
for i,b in enumerate(U): json.dump(b,open(S+f'data/rv1909/{i}.json','w'),ensure_ascii=False,separators=(',',':'))
m=json.load(open(S+'meta.json')); m['versions']=[v for v in m['versions'] if v['id']!='rv1909']; m['versions'].insert(1,dict(id='rv1909',code='RV1909',name='Reina-Valera 1909',verses=sum(len(c) for b in U for c in b),books=[1]*66)); open(S+'meta.json','w').write(json.dumps(m,ensure_ascii=False,separators=(',',':')))
for r in((0,1,1),(18,23,1),(42,3,16),(3,13,33),(17,40,1),(17,40,6),(17,41,1),(27,12,1),(31,2,1),(31,2,10),(46,13,14),(18,51,1),(18,3,1)): print(r,U[r[0]][r[1]-1][r[2]-1][:110])
