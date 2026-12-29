from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); F=[]
    for w,h,md in((390,1500,'noche'),(360,1500,'dia'),(1366,900,'dia')):
        c=b.new_context(viewport={'width':w,'height':h},service_workers='block',bypass_csp=True); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')"); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e))
        g.goto('http://localhost:8861/index.html#/1/5/1'); g.wait_for_timeout(4000); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}')
        if g.evaluate("document.documentElement.dataset.modo")!=md: g.evaluate("()=>{[...document.querySelectorAll('header button')].find(b=>/claro|oscuro|noche|d[ií]a|modo|tema/i.test((b.getAttribute('aria-label')||'')+(b.title||'')+b.id)).click()}")
        g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.click('#vMore [data-mas=gen]'); g.wait_for_timeout(1500)
        for i in range(6):
            g.screenshot(path=f'/tmp/gn_{w}_{i}.png'); 
            if g.evaluate('document.documentElement.scrollWidth')>w: print('ancho',w,i)
            if i<5: g.click('[data-ag="+"]'); g.wait_for_timeout(600)
        if w==390: g.click('.ag-n button:first-child'); g.wait_for_timeout(500); print(g.evaluate("document.getElementById('agL').textContent")); g.click('.ag-p >> nth=0'); g.wait_for_timeout(900); g.screenshot(path='/tmp/gn_f.png'); print('ficha',g.locator('.sheet.on').count())
    S=Image.new('RGB',(6*394,1500+1200),'gray')
    for i in range(6): S.paste(Image.open(f'/tmp/gn_390_{i}.png').convert('RGB'),(i*394,0))
    for i,j in enumerate((3,5)): S.paste(Image.open(f'/tmp/gn_360_{j}.png').convert('RGB').resize((288,1200)),(i*292,1504))
    S.paste(Image.open('/tmp/gn_1366_0.png').convert('RGB').resize((1090,718)),(590,1504)); S.paste(Image.open('/tmp/gn_f.png').convert('RGB').resize((312,1200)),(1700,1504)); S.save('/tmp/gn.jpg',quality=86)
