# tpolitica.py: recorre la app completa con la política puesta y anota todo bloqueo o error
import json,sys; from playwright.sync_api import sync_playwright
import re; html=open('/home/claude/site/index.html',encoding='utf8').read()
MAS=sorted(set(re.findall(r'data-mas="([a-z0-9]+)"',html))|set(re.findall(r'masSub === "([a-z0-9]+)"',html)))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860})
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');window.__v=[];document.addEventListener('securitypolicyviolation',e=>__v.push(e.violatedDirective+' '+String(e.blockedURI).slice(0,90)+' '+(e.sample||'')))")
    g=c.new_page(); E=[]; donde='inicio'
    g.on('pageerror',lambda e:E.append((donde,str(e)[:200]))); g.on('dialog',lambda d:d.dismiss()); g.on('console',lambda m:E.append((donde,m.text[:220])) if m.type=='error' and 'Failed to load' not in m.text and 'CORS' not in m.text else None)
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(6000); V=set()
    def mira():
        for x in g.evaluate('()=>window.__v.splice(0)'): V.add((donde,x))
    mira()
    for t in g.evaluate("()=>[...document.querySelectorAll('nav button[data-tab]')].map(b=>b.dataset.tab)"): donde=t; g.evaluate("t=>document.querySelector('nav [data-tab='+t+']').click()",t); g.wait_for_timeout(900); mira()
    for m in MAS:
        donde=m; g.evaluate("m=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=m;document.querySelector('#vMore').appendChild(x);x.click()}",m); g.wait_for_timeout(1000); mira()
    print('secciones',len(MAS)); print('bloqueos',len(V)); [print('  ',x) for x in sorted(V)]; print('errores',len(E)); [print('  ',x) for x in sorted(set(E))[:15]]
    donde='mapa'; print('leaflet',g.evaluate("()=>new Promise(r=>{var s=document.createElement('script');s.src='lib/leaflet/leaflet.js';s.onload=()=>r(L.version);s.onerror=()=>r('NO');document.head.appendChild(s)})"))
    print('script inyectado:',g.evaluate("()=>{window.__y=0;var d=document.createElement('div');d.innerHTML='<img src=zz onerror=\"window.__y=1\">';document.body.appendChild(d);return new Promise(r=>setTimeout(()=>r(window.__y?'SE EJECUTA':'bloqueado'),700))}"))
    b.close()
