# junta los textos de la interfaz que se ven al recorrer la app → i18n/ui.json {texto: [donde]}
from playwright.sync_api import sync_playwright
import re,json,collections
s=open('/home/claude/site/index.html',encoding='utf8').read()
i=s.index('  function renderMore(sub, opt){'); subs=sorted(set(re.findall(r'sub === "([a-z0-9]+)"',s[i:i+9000])))
JS="""()=>{const R=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentElement;if(!p||p.closest('script,style,noscript'))continue;const t=n.data.replace(/\\s+/g,' ').trim();if(t&&/[a-záéíóúñ]/i.test(t))R.push(t)}document.querySelectorAll('[placeholder],[aria-label],[title],[alt]').forEach(e=>['placeholder','aria-label','title','alt'].forEach(a=>{const t=(e.getAttribute(a)||'').trim();if(t)R.push(t)}));return R}"""
D=collections.OrderedDict()
def toma(g,d):
    for t in g.evaluate(JS): D.setdefault(t,[]); (d in D[t]) or D[t].append(d)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((390,844),(1366,800)):
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        g=c.new_page(); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500); toma(g,'inicio')
        for t in g.evaluate("[...document.querySelectorAll('nav [data-tab]')].map(x=>x.dataset.tab)"):
            g.evaluate("t=>document.querySelector('nav [data-tab='+t+']').click()",t); g.wait_for_timeout(900); toma(g,t)
        for x in subs:
            g.evaluate("document.querySelectorAll('.pr-cel').forEach(x=>x.remove());document.querySelector('nav [data-tab=vMore]').click()"); g.wait_for_timeout(100)
            g.evaluate("x=>{const b=document.createElement('button');b.dataset.mas=x;document.getElementById('vMore').appendChild(b);b.click()}",x); g.wait_for_timeout(700); toma(g,x)
        c.close()
json.dump(D,open('i18n/ui.json','w'),ensure_ascii=False,indent=0)
C=collections.Counter(d[0] for d in D.values()); print(len(D),sum(len(t.split()) for t in D)); print(C.most_common(60))
