# Estante del Resumen de la Biblia y descripciones de Genealogías
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h,md in((393,850,'dia'),(360,740,'noche'),(1238,742,'dia'),(1440,900,'noche')):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=w<1300,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.pos',JSON.stringify({b:11,c:1}))"); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:'Content Security' in m.text and print('CSP',m.text[:200]))
        g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}') if 0 else None
        if g.evaluate("document.documentElement.dataset.modo")!=md: g.evaluate("()=>{[...document.querySelectorAll('header button')].find(b=>/claro|oscuro|noche|d[ií]a|modo|tema/i.test((b.getAttribute('aria-label')||'')+(b.title||'')+b.id)).click()}")
        ir=lambda s:g.evaluate("s=>{document.querySelector('[data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",s)
        ir('resumen'); g.wait_for_timeout(1800); t=f'/tmp/q/e{w}'
        g.wait_for_timeout(4000); g.screenshot(path=t+'_a.png')
        print(w,'libros',g.locator('[data-rl]').count(),'ancho mín',g.evaluate("Math.min(...[].map.call(document.querySelectorAll('.el-b'),x=>x.offsetWidth))"),'rótulo largo',g.evaluate("[].filter.call(document.querySelectorAll('.el-b span'),x=>{const r=document.createRange();r.selectNodeContents(x);return r.getBoundingClientRect().height>x.parentNode.offsetHeight-22}).map(x=>x.textContent).join()"),'desborda',g.evaluate("document.documentElement.scrollWidth>innerWidth"),'ficha al entrar',g.evaluate("!!document.querySelector('.el-f b')"))
        g.evaluate("document.querySelector('[data-rl=\"51\"]').scrollIntoView({block:'center'})"); g.click('[data-rl="51"]'); g.wait_for_timeout(700); g.screenshot(path=t+'_b.png')
        g.click('[data-rl="11"]') ; g.click('.el-f [data-rs]'); g.wait_for_timeout(1800); print(' libro',g.evaluate("[document.querySelector('.rs-po h3').textContent,document.querySelector('.rs-po video')&&document.querySelector('.rs-po video').className,document.querySelectorAll('.cim img').length].join()")); g.screenshot(path=t+'_c.png')
        g.click('.mas-h .icon'); g.wait_for_timeout(600); print(' vuelve:',g.evaluate("(document.querySelector('.el-f b')||{}).textContent"))
        if w==393:
            g.locator('zz').count(); ir('gen'); g.wait_for_timeout(1500); n=0
            for i in range(6):
                sin=g.evaluate("[...document.querySelectorAll('#agX span.nm,#agX div.ag-p')].map(x=>x.innerText)")
                q=g.locator('#agX button.nm, #agX button.ag-p'); k=q.count()
                for z in range(k):
                    nm=q.nth(z).inner_text().split('\n')[-1 if 0 else 0]; q.nth(z).click(); g.wait_for_timeout(60); d=g.evaluate("[document.getElementById('fiT').textContent,(document.querySelector('.fi-d')||{}).textContent,document.querySelectorAll('#fiBody .chip').length]"); n+=1
                    if not d[1] or not d[2]: print('vacía',nm,d)
                    if (i,z)==(5,20): print('  ej.',d)
                    g.click('#shFicha button[aria-label*=errar]'); g.wait_for_timeout(330)
                print(' línea',i,'sin descripción:',sin,'tocables',k)
                if i==0: g.screenshot(path=t+'_g.png')
                if i<5: g.click('[data-ag="+"]'); g.wait_for_timeout(450)
            print('fichas abiertas',n)
        c.close()
