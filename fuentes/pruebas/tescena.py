import sys
from playwright.sync_api import sync_playwright
INI="localStorage.setItem('biblia.bienvenidaVista','true')"
out='/tmp/v1/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    def ctx(w,h,touch=True):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=1.5 if touch else 1,service_workers='block'); c.add_init_script(INI)
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500)
        g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'); return c,g
    c,g=ctx(400,860)
    g.evaluate("document.querySelector('nav button[data-tab=vMore]').click()"); g.wait_for_timeout(500)
    def abre(g):
        g.evaluate("(()=>{var x=document.createElement('button');x.dataset.mas='escena';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(1500)
    abre(g); g.wait_for_timeout(5000); g.screenshot(path=out+'e1.png')
    # contestar bien leyendo el json
    import json
    J=json.load(open('/home/claude/site/juegos.json'))['escena']; M={x[0]:x[1] for x in J}
    def bien(g):
        k=g.eval_on_selector('#ejC img','e=>e.src.split("/").pop().replace("-d.webp","")'); g.evaluate("t=>[...document.querySelectorAll('#ejC [data-ejo]')].find(b=>b.textContent===t).click()",M[k]); return k
    print('puntos',g.inner_text('#ejP')); g.evaluate("k=>[...document.querySelectorAll('#ejC [data-ejo]')].find(b=>b.textContent!==k).click()",M[g.eval_on_selector('#ejC img','e=>e.src.split("/").pop().replace("-d.webp","")')])
    print('tras error',g.inner_text('#ejP')); print(bien(g)); g.wait_for_timeout(1200); g.screenshot(path=out+'e2.png')
    g.click('#vMore [data-gira]'); g.wait_for_timeout(800); g.screenshot(path=out+'e3.png'); g.click('[data-ejsig]'); g.wait_for_timeout(4500); g.screenshot(path=out+'e4.png')
    for i in range(7):
        bien(g); g.wait_for_timeout(200); g.click('[data-ejsig]'); g.wait_for_timeout(300)
    g.wait_for_timeout(1500); g.screenshot(path=out+'e5.png'); g.click('.gz-x'); g.wait_for_timeout(400); g.screenshot(path=out+'e6.png')
    g.evaluate("(()=>{var x=document.createElement('button');x.dataset.mas='donde';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(2500); g.screenshot(path=out+'d1.png'); g.evaluate("document.querySelector('#vMore [data-gira]').click()"); g.wait_for_timeout(2500); g.screenshot(path=out+'d2.png'); g.click('.dn-o >> nth=1'); g.wait_for_timeout(1500); g.screenshot(path=out+'d3.png'); g.click('[data-dnnext]'); g.wait_for_timeout(1500); g.screenshot(path=out+'d4.png'); g.go_back(); g.wait_for_timeout(1500); g.screenshot(path=out+'d5.png'); print('gz',g.locator('.gz').count(), g.evaluate("document.querySelector('#vMore').parentNode.className+document.querySelector('#vMore').parentNode.id"))
    g.go_back(); g.wait_for_timeout(500); print('atras',g.evaluate("document.querySelector('#vMore h2')&&document.querySelector('#vMore h2').textContent"))
    c.close()
    b.close()
