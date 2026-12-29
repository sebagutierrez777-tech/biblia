# La sincronización de sermones no debe sacar a nadie de la sección que tiene abierta
import sys,json; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8861/index.html'
f=FS(); S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
f.pon('/respaldos/ABCD2345',dict(d=json.dumps({'predMis':json.dumps({'42:3:16':{'t':'De tal manera amó','ts':1766900000000}}),'presDeck':json.dumps({'0:1:1':{'x':[1]}})}),c=1,v=1))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':844},service_workers='block',bypass_csp=True); f.en(c)
    c.add_init_script("if(!localStorage.getItem('biblia.nubeCod')){localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='genesis1',id='t',rt='r',exp=9e15))+S('nubeCod','ABCD2345')+"}")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto(U); g.wait_for_timeout(1500)
    T=lambda:g.evaluate("(document.querySelector('#vMore h2')||{}).textContent")
    g.evaluate("document.querySelector('nav [data-tab=vMore]').click()"); g.wait_for_timeout(300)
    for s in('juegos','resp'):
        g.evaluate("s=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",s); g.wait_for_timeout(500); a=T(); g.wait_for_timeout(3500)
        g.evaluate("localStorage.removeItem('biblia.predMis')"); g.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); g.wait_for_timeout(1500); print(s,'|',a,'->',T(),'BIEN' if a==T() else 'MAL')
    print('sermón recibido:','42:3:16' in (g.evaluate("localStorage.getItem('biblia.predMis')") or ''))
