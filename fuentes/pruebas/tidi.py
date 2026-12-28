import json; from playwright.sync_api import sync_playwright
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':393,'height':873},has_touch=True,is_mobile=True,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2800); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
    g.evaluate("document.querySelector('nav [data-tab=vRead]').click()"); g.wait_for_timeout(600)
    for i,v in enumerate(('kjv','blivre','biblla')):
        g.click('#btnVer'); g.wait_for_timeout(500)
        if i==0: g.evaluate("document.querySelector('#vrBody [data-v=kjv]').scrollIntoView({block:'center'})"); g.wait_for_timeout(300); g.screenshot(path='/tmp/v1/i0.png')
        g.evaluate("v=>document.querySelector('#vrBody [data-v='+v+']').click()",v); g.wait_for_timeout(1800); print(v,g.inner_text('#verLabel'),g.locator('#vRead .v').nth(15).inner_text()[:80])
    g.screenshot(path='/tmp/v1/i1.png'); g.evaluate("document.querySelector('nav [data-tab=vSearch]').click()"); g.wait_for_timeout(500); g.fill('#vSearch input','Bondye renmen'); g.keyboard.press('Enter'); g.wait_for_timeout(5000); print(g.inner_text('#results')[:160]); g.screenshot(path='/tmp/v1/i2.png')
