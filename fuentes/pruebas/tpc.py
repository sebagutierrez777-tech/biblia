import sys
from playwright.sync_api import sync_playwright
W,H=map(int,(sys.argv[1] if len(sys.argv)>1 else '1920x950').split('x')); T=f'/tmp/v1/p{W}_'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':W,'height':H},screen={'width':W,'height':H+100},service_workers='block')
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','\"Sebastián\"')")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4000); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
    def f(n): g.wait_for_timeout(1100); g.screenshot(path=T+n+'.png')
    for n,t in (('ini','vFavs'),('leer','vRead'),('mas','vMore')): g.click(f'nav [data-tab={t}]'); f(n)
    for k in ('reto','juegos','oracion','mapa','dic','mis'): g.click(f'[data-lat={k}]'); f(k); print(k,g.locator('.lat-b[aria-current]').count(),g.locator('.lat-b[aria-current]').first.inner_text() if g.locator('.lat-b[aria-current]').count() else '')
    g.click('#flP .a'); g.wait_for_timeout(600); g.keyboard.type('gracia',delay=20); f('bus'); g.keyboard.press('Escape')
    g.click('nav [data-tab=vRead]'); g.wait_for_timeout(800); g.locator('#vRead .v[data-i="2"]').first.click(); f('sel'); g.locator('#actEst').click(); g.wait_for_timeout(1500); f('est'); g.keyboard.press('Escape'); g.evaluate("closeSheets&&0" if 0 else "0")
    g.evaluate("document.querySelector('#btnRef').click()"); f('ref')
