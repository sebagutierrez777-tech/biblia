# Noticias con una sola noticia importante: la cinta corre
import sys; sys.path.insert(0,'/home/claude/b3/pruebas')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.5,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')"); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e))
    s=open('/home/claude/site/index.html',encoding='utf-8').read(); a='  function renderNoticias(){'; s=s.replace(a,a+' if (window.__no){ var S0=ntEnc({ p: 4, t: 0, l: 1, c: 0, i: 1, e: 0, y: 0, v: 1, b: 0, f: 1, m: 0, r: 0 }); NT.me=null; NT.L=[{id:"x1",t:"Convención",k:"Administración",c:Date.now(),s:S0,x:"Prueba"}]; masSub="noticias"; $("vMore").innerHTML=masHead("Noticias","")+ntVista(NT.L,""); ntInit(); return; }',1)
    import re; s=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',s)
    g.route('**/index.html',lambda r:r.fulfill(body=s,content_type='text/html')); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'); g.evaluate("window.__no=1"); g.click('nav [data-tab=vMore]'); g.wait_for_timeout(400); g.evaluate("(()=>{var x=document.createElement('button');x.dataset.mas='noticias';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(1200)
    q="(()=>{var t=document.querySelector('.nt-tk > div');return t?t.getBoundingClientRect().x:null})()"; x=g.evaluate(q); g.wait_for_timeout(1000); print('cinta',x,g.evaluate(q)); g.screenshot(path='/tmp/v1/noti.png')
