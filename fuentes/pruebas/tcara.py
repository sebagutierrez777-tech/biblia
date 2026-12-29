# Retrato en la ficha de personaje
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':393,'height':700},service_workers='block',device_scale_factor=2); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')"); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('response',lambda r:r.status==404 and print('404',r.url)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500)
    g.evaluate("document.querySelector('[data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='gen';document.querySelector('#vMore').appendChild(x);x.click()"); g.wait_for_timeout(1500); R=[]
    for i in range(6):
        q=g.locator('#agX button.nm, #agX button.ag-p')
        for z in range(q.count()):
            q.nth(z).click(); g.wait_for_timeout(90); R.append(g.evaluate("document.getElementById('fiT').textContent+'='+((document.querySelector('#fiC img')||{}).src||document.getElementById('fiC').textContent).split('/').pop()"))
            if (i,z) in((0,1),): g.wait_for_timeout(400); g.screenshot(path='/tmp/q/c2.png')
            if (i,z)==(0,6): g.wait_for_timeout(400); g.screenshot(path='/tmp/q/c1.png')
            g.click('#shFicha button[aria-label*=errar]'); g.wait_for_timeout(330)
        if i<5: g.click('[data-ag="+"]'); g.wait_for_timeout(450)
    print(' '.join(R))
