# junta todas las palabras de los textos propios de la app (no el texto bíblico) con un ejemplo de dónde salen
import json,re,glob,collections,html
S='/home/claude/site/'; W=collections.defaultdict(list); FR=[]
def add(o,s):
    s=html.unescape(re.sub(r'<[^>]+>',' ',s)); FR.append((o,s))
    for m in re.finditer(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+(?:-[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*",s):
        w=m[0]
        if len(W[w])<2: W[w].append(o+': '+s[max(0,m.start()-40):m.end()+30].replace('\n',' '))
def baja(o,x):
    if isinstance(x,str):
        if ' ' in x.strip() or x[:1].isupper(): add(o,x)
    elif isinstance(x,list): [baja(o,y) for y in x]
    elif isinstance(x,dict): [baja(o,y) for y in x.values()]
for f in sorted(glob.glob(S+'*.json')+glob.glob(S+'estudio/*.json')+glob.glob(S+'estudio/predica/*.json')):
    n=f[len(S):]
    if n in('manifest.json','es-dic.json','mapabase.json','meta.json','pasajes.json','intenciones.json','necesidades.json','i18n.json'): continue
    baja(n,json.load(open(f)))
s=open(S+'index.html',encoding='utf8').read()
for m in re.finditer(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'|>([^<>{}]{3,})<',s):
    t=m[1] or m[2] or m[3] or ''
    if re.search(r'[a-záéíóúñ]{3,} [a-záéíóúñ]{2,}',t): add('index',re.sub(r'\\[nu"\']\w{0,4}',' ',t))
json.dump(W,open('pal.json','w'),ensure_ascii=False); json.dump(FR,open('frases.json','w'),ensure_ascii=False); print(len(W),'palabras',len(FR),'textos')
