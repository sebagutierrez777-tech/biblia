# meta.json tarda 4 s: tocar todas las pestañas antes no debe congelar la app
from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for ui in('es','en'):
        c=b.new_context(viewport={'width':390,'height':844},service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.ui','%s')"%ui)
        g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:120])); g.route('**/meta.json*',lambda r:(time.sleep(4),r.continue_())); g.goto('http://localhost:8861/index.html',wait_until='commit'); g.wait_for_selector('nav [data-tab=vFavs]',state='attached'); g.wait_for_timeout(700)
        for t in('vFavs','vRead','vSearch','vMore','vFavs'): g.evaluate("t=>document.querySelector('nav [data-tab='+t+']').click()",t); g.wait_for_timeout(200)
        g.wait_for_timeout(6500); print(ui,g.evaluate("document.getElementById('vFavs').innerText.length"),er)
