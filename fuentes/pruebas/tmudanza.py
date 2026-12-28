# app antigua (8861) → app nueva en el simulador de Cloudflare Pages (8788): traspaso, sin internet, páginas con redirección
from playwright.sync_api import sync_playwright
import json
VIEJA,NUEVA='http://localhost:8861/','http://localhost:8788/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:140])); g.on('dialog',lambda d:(print('  pregunta:',d.message[:90]),d.accept()))
    html=open('/home/claude/site/index.html',encoding='utf8').read().replace('var MU_A = "";','var MU_A = "%s";'%NUEVA)
    import re,hashlib,base64  # se vuelve a firmar el script cambiado, como hace csp.py
    HS=lambda t:["'sha256-%s'"%base64.b64encode(hashlib.sha256(m.group(2).encode()).digest()).decode() for m in re.finditer(r'<script([^>]*)>(.*?)</script>',t,re.S) if 'src=' not in m.group(1)]
    for v,n in zip(HS(open('/home/claude/site/index.html',encoding='utf8').read()),HS(html)): html=html.replace(v,n)
    c.route(VIEJA,lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=html)) if 0 else None
    c.route(lambda u:u in(VIEJA,VIEJA+'index.html'),lambda r:r.fulfill(status=200,content_type='text/html; charset=utf-8',body=html))
    g.goto(VIEJA); g.evaluate("""()=>{const s=(k,v)=>localStorage.setItem('biblia.'+k,JSON.stringify(v));localStorage.setItem('biblia.bienvenidaVista','1');s('favs',['42.2.15','0.0.0']);s('notes',{'42.2.15':'Ñandú, corazón y más 🙏'});s('nombre','Marta');s('juegos',{trivia:9});s('gruposOr',[{c:'K7M2QX9HWT4RBD',n:'Familia'}])}""")
    g.goto(VIEJA); g.wait_for_timeout(4500); g.evaluate("document.querySelector('[data-close]').click();document.querySelector('nav [data-tab=vFavs]').click()"); g.wait_for_timeout(900); g.screenshot(path='/tmp/v1/m0.png')
    g.click('#muIr'); g.wait_for_url(NUEVA+'**'); g.wait_for_timeout(6000); g.screenshot(path='/tmp/v1/m1.png')
    print('nueva',g.url,g.evaluate("['favs','notes','nombre','juegos','gruposOr'].map(k=>localStorage.getItem('biblia.'+k))"))
    print('mudanza visible en la nueva:',g.locator('#muIr').count(),'| guardián',g.evaluate("navigator.serviceWorker.ready.then(r=>[r.scope,!!navigator.serviceWorker.controller,!!r.active])"))
    g.wait_for_timeout(9000); g.reload(); g.wait_for_timeout(5000); print('controla',g.evaluate("!!navigator.serviceWorker.controller"),g.evaluate("caches.keys()"),g.evaluate("caches.match('index.html').then(r=>r&&r.redirected)"))
    print('página esc:',g.evaluate("fetch('esc/1cori10c.html').then(r=>[r.status,r.redirected])"))
    f=c.new_page(); f.goto(NUEVA+'esc/1cori10c.html'); f.wait_for_timeout(800); print('abre página:',f.url,len(f.content())); f.close()
    c.set_offline(True); g.reload(); g.wait_for_timeout(4500); print('sin internet:',g.evaluate("[document.getElementById('refLabel').innerText,document.querySelectorAll('#vRead .v, #vRead [data-v]').length]")); g.goto(NUEVA+'index.html'); g.wait_for_timeout(3500); print('index.html sin internet:',g.title()); c.set_offline(False)
    print(er)
