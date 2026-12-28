from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844},service_workers='block',is_mobile=True,has_touch=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('http://localhost:8861/index.html'); g.wait_for_selector('#iniBien:not([hidden])'); g.wait_for_timeout(600); g.screenshot(path='/tmp/v1/i1.png'); g.click('#iniBien [data-idi=en]'); g.wait_for_timeout(1500); g.screenshot(path='/tmp/v1/i2.png'); g.fill('#iniNombre','Mary'); g.click('#iniIr'); g.wait_for_timeout(1500); g.evaluate("document.querySelectorAll('[data-close]')[0].click()"); g.wait_for_timeout(700); g.screenshot(path='/tmp/v1/i3.png')
    for i,t in enumerate(['vHome','vMore']): 
        g.evaluate("t=>{const x=document.querySelector('nav [data-tab='+t+']');x&&x.click()}",t); g.wait_for_timeout(900); g.screenshot(path=f'/tmp/v1/i{4+i}.png')
    g.evaluate("document.getElementById('btnSize').click()"); g.wait_for_timeout(700); g.screenshot(path='/tmp/v1/i6.png')
    print(g.evaluate("[...document.querySelectorAll('nav [data-tab]')].map(x=>x.dataset.tab)"), g.evaluate("localStorage.getItem('biblia.pos')"), er)
    g.reload(); g.wait_for_timeout(3500); print(g.evaluate("[document.documentElement.lang,document.getElementById('refLabel').innerText,document.getElementById('verLabel').innerText,IDI.cita('John 3:16'),IDI.cita('1 Kings 4'),IDI.cita('psalm 23')]"),er)
