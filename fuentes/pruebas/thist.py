import sys
from playwright.sync_api import sync_playwright
from PIL import Image
T=['judaismo','hallazgos','cuadros','evidencias']
def foto(r):
    n=abs(hash(r.request.url))%30; r.fulfill(path=f'/home/claude/site/img/hallazgos/{n}.jpg')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h,md in((390,1900,'noche'),(360,1900,'dia'),(1366,1000,'dia')):
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block',bypass_csp=True); c.route('**/*wikimedia.org/**',foto); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')"); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
        g.goto('http://localhost:8861/index.html#/1/5/1'); g.wait_for_timeout(4000); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}')
        if g.evaluate("document.documentElement.dataset.modo")!=md: g.evaluate("()=>{[...document.querySelectorAll('header button')].find(b=>/claro|oscuro|noche|d[ií]a|modo|tema/i.test((b.getAttribute('aria-label')||'')+(b.title||'')+b.id)).click()}")
        g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.click('#vMore [data-mas=historia]'); g.wait_for_timeout(1500)
        for t in T:
            g.evaluate("t=>document.querySelector('[data-hs='+t+']').click()",t); g.evaluate("document.getElementById('main').scrollTop=0"); g.wait_for_timeout(1500); g.screenshot(path=f'/tmp/hs_{w}_{t}.png')
            if g.evaluate('document.documentElement.scrollWidth')>w: print('ancho',w,t)
            if t=='judaismo': g.click('[data-jd="4"]'); g.locator('[data-xa]').nth(1).click()
            if t=='hallazgos': g.click('[data-mf=j]'); g.wait_for_timeout(300); g.locator('#muG [data-mz]').nth(1).click()
            if t=='cuadros': g.click('[data-cqp="1"]')
            if t=='evidencias': g.locator('[data-xa]').nth(1).click()
            g.wait_for_timeout(1300); g.screenshot(path=f'/tmp/hs_{w}_{t}2.png')
        g.click('.ab [data-hth]'); g.wait_for_timeout(1500); print('al museo',g.locator('#muG .ab b').first.inner_text())
        g.evaluate("""()=>{var x=document.createElement('button');x.dataset.tmh='4';document.body.appendChild(x);x.click()}"""); g.wait_for_timeout(1000); print('desde buscar',g.locator('#muG .ab').count())
    S=Image.new('RGB',(8*394,1900),'gray')
    for i,t in enumerate(T):
        for j in(0,1): S.paste(Image.open(f'/tmp/hs_390_{t}{"2" if j else ""}.png').convert('RGB'),((i*2+j)*394,0))
    S.save('/tmp/h1.jpg',quality=85); S=Image.new('RGB',(4*364+2*960,1900),'gray')
    for i,t in enumerate(T): S.paste(Image.open(f'/tmp/hs_360_{t}.png').convert('RGB'),(i*364,0)); S.paste(Image.open(f'/tmp/hs_1366_{t}.png').convert('RGB').resize((950,695)),(1460+i%2*960,i//2*705))
    S.save('/tmp/h2.jpg',quality=85)
