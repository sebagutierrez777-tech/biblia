# El código de publicador no se pide de nuevo por un corte de conexión
import json,hashlib
from playwright.sync_api import sync_playwright
K='ABCDE12345'; HH=hashlib.sha256(K.encode()).hexdigest(); PUB={"name":"x/pub/"+HH,"fields":{"n":{"stringValue":"Marta"},"k":{"stringValue":"IBDL"},"on":{"integerValue":"1"},"u":{"integerValue":"1"}}}
def caso(p,nom,pub,yo=None,cod=K,escribe=False):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860},service_workers='block')
    c.add_init_script("if(!localStorage.getItem('zz')){localStorage.setItem('zz','1');localStorage.setItem('biblia.bienvenidaVista','true');localStorage.setItem('biblia.rkAuth',JSON.stringify({uid:'yo',id:'t',rt:'r',exp:9e15}));"+(f"localStorage.setItem('biblia.ntCod','\"{cod}\"');" if cod else '')+(f"localStorage.setItem('biblia.ntYo',JSON.stringify({json.dumps(yo)}));" if yo else '')+"}")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    def ruta(r):
        u=r.request.url
        if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
        if '/pub/' in u: return r.abort() if pub=='corte' else r.fulfill(status=200 if pub=='ok' else 404,headers={**H,'content-type':'application/json'},body=json.dumps(PUB if pub=='ok' else {}))
        r.fulfill(status=200,headers={**H,'content-type':'application/json'},body='[]' if 'runQuery' in u else '{}')
    g.route('**/*googleapis.com/**',ruta); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500)
    g.evaluate("(()=>{document.querySelector('nav button[data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='noticias';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(1500)
    if escribe: g.evaluate("k=>{document.getElementById('ntC').value=k;document.querySelector('[data-nt=entrar]').click()}",K); g.wait_for_timeout(1200)
    print(nom,'| publica:',g.locator('[data-nt=irpub]').count(),'| pide código:',g.locator('#ntC').count(),'| guardado:',g.evaluate("localStorage.getItem('biblia.ntCod')"),'|',g.evaluate("[].map.call(document.querySelectorAll('#vMore .pr-lab,#vMore details .note'),x=>x.textContent).join(' / ').slice(0,150)")); b.close()
with sync_playwright() as p:
    caso(p,'normal','ok'); caso(p,'corte, ya conocido','corte',dict(n='Marta',k='IBDL',h=HH,u=1)); caso(p,'corte, sin recuerdo','corte'); caso(p,'desactivado','no'); caso(p,'escribe con corte','corte',cod='',escribe=True); caso(p,'escribe bien','ok',cod='',escribe=True)
