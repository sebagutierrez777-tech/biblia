# recorre la app en inglés y lista lo que sigue en español (menús y juegos; no contenidos)
from playwright.sync_api import sync_playwright
import re,json,collections,sys
s=open('/home/claude/site/index.html',encoding='utf8').read()
i=s.index('  function renderMore(sub, opt){'); subs=sorted(set(re.findall(r'sub === "([a-z0-9]+)"',s[i:i+9000])))
JS=open('/home/claude/b3/junta_txt.py').read().split('JS="""')[1].split('"""')[0].replace('\\\\s','\\s')
ES=re.compile(r"[áéíóúñ¿¡]|\b(el|la|los|las|de|del|que|un|una|en|con|para|por|tu|tus|se|es|no|y|al|su|lo|más|sin|como|puntos?|juego)\b",re.I)
D=collections.OrderedDict()
def toma(g,d):
    print('.',d,file=sys.stderr,flush=True)
    for t in g.evaluate(JS):
        if len(t)<320 and ES.search(t): D.setdefault(t,d)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((390,844),(1366,800)):
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.ui','en');localStorage.setItem('biblia.pos','{\"v\":\"kjv\",\"b\":42,\"c\":2}');localStorage.setItem('biblia.nombre','\"Mary\"')")
        g=c.new_page(); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3800); toma(g,'inicio')
        for t in g.evaluate("[...document.querySelectorAll('nav [data-tab]')].map(x=>x.dataset.tab)"):
            g.evaluate("t=>document.querySelector('nav [data-tab='+t+']').click()",t); g.wait_for_timeout(900); toma(g,t)
        for x in subs:
            g.evaluate("document.querySelectorAll('.pr-cel').forEach(x=>x.remove());document.querySelector('nav [data-tab=vMore]').click()"); g.wait_for_timeout(100)
            g.evaluate("x=>{const b=document.createElement('button');b.dataset.mas=x;document.getElementById('vMore').appendChild(b);b.click()}",x); g.wait_for_timeout(700); toma(g,x)
        c.close()
json.dump(D,open('/home/claude/b3/i18n/falta.json','w'),ensure_ascii=False,indent=0)
ex=set('dic nec creemos gen devoimg otros az historia salv ruta biblio impserm mapa resumen'.split()); n=0
print(collections.Counter(D.values()).most_common())
for t,d in D.items():
    if d not in ex: print(d,'|',t)
