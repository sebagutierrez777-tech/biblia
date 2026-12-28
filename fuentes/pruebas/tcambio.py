# cambio de dirección con las direcciones reales (simuladas desde 8861) y la fecha adelantada
from playwright.sync_api import sync_playwright
import requests
V,N='https://sebagutierrez777-tech.github.io/biblia/','https://bibliamultiversion.pages.dev/'
def sirve(rt):
    u=rt.request.url; b=V if u.startswith(V) else N; q=requests.get('http://localhost:8861/'+u[len(b):].split('?')[0]); h={'content-type':q.headers.get('content-type','')}
    rt.fulfill(status=q.status_code,headers=h,body=q.content)
ANTES,DESP='2027-01-01T13:29:00Z','2027-01-01T13:31:00Z'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def nuevo(f):
        c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',locale='es-CL'); c.route(lambda u:u.startswith(V) or u.startswith(N),sirve); g=c.new_page(); g.er=[]; g.on('pageerror',lambda e:g.er.append(str(e)[:120])); g.on('dialog',lambda d:(print('   pregunta:',d.message[:80]),d.accept())); g.clock.set_system_time(f); return c,g
    qr="document.querySelector('#shQr img').getAttribute('src')"
    for nom,f in(('antes',ANTES),('después',DESP)):
        c,g=nuevo(f); g.goto(V+'#orar=ABCDEFGH234567'); g.wait_for_timeout(1500); print(nom,'persona nueva llega a:',g.url,g.evaluate(qr),g.er); c.close()
        c,g=nuevo(f); g.route(lambda u:u==V+'vacio',lambda r:r.fulfill(status=200,content_type='text/html',body='x')); g.goto(V+'vacio')
        g.evaluate("""()=>{const s=(k,v)=>localStorage.setItem('biblia.'+k,JSON.stringify(v));localStorage.setItem('biblia.bienvenidaVista','1');s('favs',['42.2.15']);s('notes',{'42.2.15':'Ñandú 🙏'});s('nombre','Marta');s('gruposOr',[{c:'K7M2QX9HWT4RBD',n:'Familia'}])}""")
        g.goto(V); g.wait_for_timeout(4500); g.evaluate("document.querySelector('[data-close]').click();document.querySelector('nav [data-tab=vFavs]').click()"); g.wait_for_timeout(900)
        print(nom,'quien ya la usaba:',g.url,'| botón',g.locator('#muIr').count(),'|',g.evaluate(qr),g.er)
        if g.locator('#muIr').count():
            g.evaluate("document.querySelectorAll('.reg,.pr-cel').forEach(e=>e.remove())"); g.wait_for_timeout(300); g.screenshot(path='/tmp/v1/cambio.png'); g.click('#muIr'); g.wait_for_url(N+'**'); g.wait_for_timeout(6000); print('  traspaso:',g.url,g.evaluate("['favs','notes','nombre','gruposOr'].map(k=>localStorage.getItem('biblia.'+k))"),'| botón',g.locator('#muIr').count(),g.evaluate(qr),g.er)
        c.close()
