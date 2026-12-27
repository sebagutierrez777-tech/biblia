# mk.py en → site/i18n/en.json {d: exactos, g: con números (#), b: libros, r: patrones con nombres}
import json,re,glob,sys
B='/home/claude/b3/i18n/'; l=sys.argv[1]; L=json.load(open(B+'lote1.json')); d={}
for x in open(f'{B}{l}1.txt',encoding='utf8'):
    if '|' in x: i,t=x.rstrip('\n').split('|',1); d[L[int(i)]]=t
for f in sorted(glob.glob(f'{B}{l}_*.txt')):        # español ⇒ traducción
    for x in open(f,encoding='utf8'):
        x=x.rstrip('\n')
        if ' ⇒ ' in x: a,t=x.split(' ⇒ ',1); d[a.strip()]=t.strip()
es=[b[0] for b in json.load(open('/home/claude/site/meta.json'))['books']]; nb=open(f'{B}{l}_libros.lst',encoding='utf8').read().strip().split('|'); assert len(nb)==66
b=dict(zip(es,nb)); b['Salmo']='Psalm'if l=='en' else b['Salmos']; d.update({k:v for k,v in b.items()}); g={}
for a,t in d.items():
    if re.findall(r'\d+',a) and re.findall(r'\d+',a)==re.findall(r'\d+',t): g[re.sub(r'\d+','#',a)]=re.sub(r'\d+','#',t)
r=[x.rstrip('\n').split(' ⇒ ') for x in open(f'{B}{l}_patrones.lst',encoding='utf8') if ' ⇒ ' in x]
for a,_ in r: re.compile(a)
import os; os.makedirs('/home/claude/site/i18n',exist_ok=True); json.dump(dict(d=d,g=g,b=b,r=r),open(f'/home/claude/site/i18n/{l}.json','w'),ensure_ascii=False,separators=(',',':')); print(l,len(d),'textos',len(g),'con números',len(r),'patrones')
