import json,re,collections,unicodedata,sys
N=lambda w:''.join(c for c in unicodedata.normalize('NFD',w) if c!='\u0301')
S='/home/claude/site/data/'; B=[b[0] for b in json.load(open('/home/claude/site/meta.json'))['books']]
for v in sys.argv[1:]:
    T=json.load(open(S+v+'.json')); C=collections.Counter(); V=[]; raro=[]; vac=[]
    for b,L in enumerate(T):
        for c,M in enumerate(L):
            for i,x in enumerate(M):
                x=x or ''; V.append((b,c,i,x)); C.update(re.findall(r'\w+',x.lower()))
                if not x.strip(): vac.append(f'{B[b]} {c+1}:{i+1}')
                if re.search(r'  | [,;:.!?](?!\.)|[a-záéíóúñ][A-ZÁÉÍÓÚ]|[,;:][a-zA-Zá-ú]|\?\?|,,|\ufffd|Ã|&\w+;|<|\.[a-záéíóú]',x): raro.append(f'{B[b]} {c+1}:{i+1}')
    G=collections.defaultdict(list)
    for w in C: G[N(w)].append(w)
    mal=collections.defaultdict(list)
    for k,g in G.items():
        if len(g)<2 or len(k)<4: continue
        m=max(g,key=lambda w:C[w])
        for w in g:
            if w!=m and C[w]<=3 and C[m]>=12*C[w]: mal[w]=m
    out=[]
    for b,c,i,x in V:
        for w in re.findall(r'\w+',x.lower()):
            if w in mal: out.append(f'{w}/{mal[w]} {B[b][:5]} {c+1}:{i+1}')
    cap=collections.Counter(w for *_,x in V for w in re.findall(r'\b(?:Angel|Angeles|Exodo|Aguila|Aguilas|Arbol|Oseas|Oyeme|Oyelo|Animo|Ultimo|Unico|Idolos|Oleo|Asperas|El)\b',x))
    print('==',v,'| vacíos',len(vac),vac[:6],'| puntuación',len(raro),raro[:14],'| tildes raras',len(out),out[:60],'|',dict(cap),'Él',sum(len(re.findall(r'\bÉl\b',x)) for *_,x in V))
