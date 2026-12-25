# abre todas las secciones de Más y todos los juegos en sus niveles; informa errores
from playwright.sync_api import sync_playwright
import re
s=open('/home/claude/site/index.html',encoding='utf8').read()
i=s.index('  function renderMore(sub, opt){'); subs=sorted(set(re.findall(r'sub === "([a-z0-9]+)"',s[i:i+9000])))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); bad=0
    for lv in 'ae':
        c=b.new_context(viewport={'width':390,'height':844},service_workers='block',is_mobile=True,has_touch=True); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.jNivel','\"%s\"')"%lv)
        g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3000)
        for x in subs:
            er.clear(); g.evaluate("document.querySelectorAll('.pr-cel').forEach(x=>x.remove());document.querySelector('nav [data-tab=vMore]').click()"); g.wait_for_timeout(120)
            g.evaluate("x=>{const b=document.createElement('button');b.dataset.mas=x;document.getElementById('vMore').appendChild(b);b.click()}",x); g.wait_for_timeout(700)
            n=g.evaluate("document.getElementById('vMore').innerText.length")
            if er or n<20: bad+=1; print(lv,x,n,er[:2])
        c.close()
    print('secciones',len(subs),'con problema',bad)
