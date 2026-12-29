# tnoti.py: noticias con sesión vencida, con error, vacías y con caché
import json,time
from playwright.sync_api import sync_playwright
N={"document":{"name":"x/noticias/abc","fields":{"t":{"stringValue":"Noticia de prueba"},"x":{"stringValue":"Texto"},"c":{"integerValue":str(int(time.time()*1000)-1000)},"n":{"stringValue":"A"},"k":{"stringValue":"B"},"h":{"stringValue":"h"}}}}
def caso(p,nom,ref,q,guard=None):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860},service_workers='block')
    c.add_init_script("if(!localStorage.getItem('zz')){localStorage.setItem('zz','1');localStorage.setItem('biblia.bienvenidaVista','true');localStorage.setItem('biblia.rkAuth',JSON.stringify({uid:'viejo',id:'x',rt:'viejo',exp:1}));"+(f"localStorage.setItem('biblia.ntGuard',JSON.stringify({json.dumps(guard)}));" if guard else '')+"}")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); L=[]; H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    def ruta(r):
        u=r.request.url
        if r.request.method=='OPTIONS': return r.fulfill(status=200,headers=H)
        j=lambda s,d:r.fulfill(status=s,headers={**H,'content-type':'application/json'},body=json.dumps(d))
        if 'securetoken' in u: L.append('renueva'); return j(*ref)
        if 'signUp' in u: L.append('nueva'); return j(200,dict(localId='u2',idToken='t2',refreshToken='r2',expiresIn='3600'))
        if ':runQuery' in u and 'noticias' in (r.request.post_data or ''): L.append('noticias'); return j(*q)
        return j(200,[] if 'runQuery' in u else {})
    g.route('**/*googleapis.com/**',ruta); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500)
    g.evaluate("(()=>{document.querySelector('nav button[data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='noticias';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(1800)
    print(nom,'|',L,'|',' / '.join(g.inner_text('#vMore').split('\n'))[:260]); g.screenshot(path=f'/tmp/noti_{nom}.png')
    if g.locator('[data-nt=otra]').count(): n=len(L); g.evaluate("document.querySelector('[data-nt=otra]').click()"); g.wait_for_timeout(900); print('   reintento pide otra vez:',len(L)>n)
    b.close()
with sync_playwright() as p:
    venc=(400,{"error":{"code":400,"message":"USER_NOT_FOUND","status":"INVALID_ARGUMENT"}}); ok=(200,dict(user_id='viejo',id_token='t',refresh_token='r',expires_in='3600'))
    caso(p,'vencida',venc,(200,[N])); caso(p,'error',ok,(403,{"error":{"status":"PERMISSION_DENIED"}})); caso(p,'vacia',ok,(200,[{}]))
    caso(p,'cache',ok,(503,{"error":{"status":"UNAVAILABLE"}}),dict(at=1,L=[dict(id='a',t='Guardada',x='t',c=int(time.time()*1000)-9e6,n='A',k='B',h='h')]))
