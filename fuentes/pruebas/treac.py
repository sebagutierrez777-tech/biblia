# treac.py: el nombre de quien reacciona va a /nreacn y no a /nreac; sin reglas nuevas queda anónimo; el publicador lo ve
import sys,json,time,hashlib; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
T=int(time.time()*1000); H=hashlib.sha256(b'ABCDE12345').hexdigest(); S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for cerrado in (0,1):
        f=FS(); f.pon('/pub/'+H,dict(n='Marta',k='Dircom',on=1,u=1)); f.pon('/noticias/n1',dict(t='Convención',x='Texto',n='Marta',k='Dircom',h=H,c=T-9**9,s='p1t0l1c0i1e0y0v1b2f0m0r3')); f.pon('/nreac/n1_viejo1',dict(n='n1',r=2,c=T,nm='Pedro'))
        o=f.ruta
        def hace(o,cerrado):
          def ruta(rt):
            if cerrado and '/nreacn' in rt.request.url and rt.request.method!='OPTIONS': return rt.fulfill(status=403,headers={'Access-Control-Allow-Origin':'*'},content_type='application/json',body='{"error":{"status":"PERMISSION_DENIED"}}')
            return o(rt)
          return ruta
        f.ruta=hace(o,cerrado)
        def ab(uid,extra=''):
            c=b.new_context(viewport={'width':390,'height':1100},service_workers='block'); f.en(c); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+extra); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
            g.evaluate("()=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='noticias';document.querySelector('#vMore').appendChild(x);x.click()}"); g.wait_for_timeout(2500); return g
        g=ab('viejo1',S('nombre','Pedro')); print('cerrado' if cerrado else 'abierto','| limpieza del antiguo:',f.D['/nreac/n1_viejo1'].get('nm'),'| aparte:',{k:v['nm']['stringValue'] for k,v in f.D.items() if '/nreacn/' in k})
        g=ab('nuevo2',S('nombre','Camila')); q=g.locator('[data-rx] button'); print('botones',q.count()); q.first.evaluate('e=>e.click()'); g.wait_for_timeout(1200); print('nreac',{k:v.get('nm') for k,v in f.D.items() if '/nreac/' in k},'nreacn',[k for k in f.D if '/nreacn/' in k])
        m=ab('marta',S('ntCod','ABCDE12345')); print('publicador ve:',m.locator('[data-qr]').all_text_contents()[:2]); print('quien no publica ve:',g.locator('[data-qr]').count())
        g.locator('[data-rx] button').first.evaluate('e=>e.click()'); g.wait_for_timeout(900); print('quitar:',[k for k in f.D if 'nuevo2' in k])
