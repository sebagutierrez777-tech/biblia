# cierre de la app antigua, con las direcciones reales simuladas desde 8861
from playwright.sync_api import sync_playwright
import requests
V,N='https://sebagutierrez777-tech.github.io/biblia/','https://bibliamultiversion.pages.dev/'
def sirve(rt):
    u=rt.request.url; b=V if u.startswith(V) else N; q=requests.get('http://localhost:8861/'+u[len(b):].split('?')[0]); rt.fulfill(status=q.status_code,headers={'content-type':q.headers.get('content-type','')},body=q.content)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def nuevo():
        c=b.new_context(viewport={'width':390,'height':844},service_workers='block',locale='es-CL'); c.route(lambda u:u.startswith(V) or u.startswith(N),sirve); g=c.new_page(); g.dl=[]; g.er=[]
        g.on('dialog',lambda d:(g.dl.append(d.message[:40]),d.accept())); g.on('pageerror',lambda e:g.er.append(str(e)[:120])); return c,g
    c,g=nuevo(); g.goto(V+'?x=1#orar=ABCDEFGH234567'); g.wait_for_timeout(2500); print('1 sin datos ->',g.url,g.er); c.close()
    c,g=nuevo(); g.route(lambda u:u==V+'vacio',lambda r:r.fulfill(status=200,content_type='text/html',body='x')); g.goto(V+'vacio')
    g.evaluate("()=>{const s=(k,v)=>localStorage.setItem('biblia.'+k,JSON.stringify(v));s('bienvenidaVista',1);s('favs',['42.2.15']);s('notes',{'42.2.15':'Ñandú 🙏'});s('nombre','Marta');s('predMis',{'42:2:15#a':{t:'Sermón',imp:1}})}")
    L="JSON.stringify(['favs','notes','nombre','predMis'].map(k=>localStorage.getItem('biblia.'+k)))"
    g.goto(V); g.wait_for_url(N+'**',timeout=20000); g.wait_for_timeout(7000); print('2 con datos ->',g.url,g.dl,g.evaluate(L),g.er)
    g.goto(V+'#orar=ABCDEFGH234567'); g.wait_for_timeout(5000); print('3 segunda vez ->',g.url,'preguntas',len(g.dl))
    g.goto(V+'?traer'); g.wait_for_timeout(9000); print('4 repetir ->',g.url,'preguntas',len(g.dl),g.evaluate(L)); c.close()
    c,g=nuevo(); g.goto(N); g.wait_for_timeout(3000); print('5 la nueva abre normal ->',g.url,g.er); c.close()
