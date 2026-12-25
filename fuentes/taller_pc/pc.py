import sys
from playwright.sync_api import sync_playwright
css=open(sys.argv[2]).read() if len(sys.argv)>2 and sys.argv[2]!='-' else ''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':1920,'height':950},service_workers='block')
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','\"Sebastián\"')")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(5000); g.add_style_tag(content='.reg,.pr-cel{display:none!important}'+css)
    js=open(sys.argv[3]).read() if len(sys.argv)>3 else ''
    if js: g.evaluate(js)
    for n,q in (('ini','Inicio'),('leer','Leer'),('bus','Buscar'),('mas','Más')):
        g.evaluate("q=>[...document.querySelectorAll('nav button[data-tab]')].find(b=>b.textContent.trim()===q).click()",q); g.wait_for_timeout(1500); g.screenshot(path=f'/tmp/v1/{sys.argv[1]}_{n}.png')
    g.evaluate("q=>[...document.querySelectorAll('nav button[data-tab]')].find(b=>b.textContent.trim()===q).click()",'Leer'); g.wait_for_timeout(1200); g.locator('#vRead .v[data-i="2"]').first.click(); g.wait_for_timeout(500); g.locator('#actEst').click(); g.wait_for_timeout(2500); g.screenshot(path=f'/tmp/v1/{sys.argv[1]}_est.png')
