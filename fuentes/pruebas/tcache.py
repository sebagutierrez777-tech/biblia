# Una escena corregida debe llegar aunque el navegador guarde la antigua (max-age 7 dias).
import http.server,threading,re,sys
from playwright.sync_api import sync_playwright
SW=open('/home/claude/site/sw.js').read()
if len(sys.argv)>1: SW=SW.replace(', cache: "no-cache" }).then(function (res) {\n    if','}).then(function (res) {\n    if').replace('fetch(u, { cache: "no-cache" })','fetch(u)')
st={'v':'VIEJA','n':1}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        p=s.path.split('?')[0]; h={}
        if p=='/sw.js': b=re.sub(r'var SHELL_FILES = \[.*?\];','var SHELL_FILES = [];',SW,flags=re.S).replace('https://biblia-escenas.sebastian-a59.workers.dev','http://localhost:8902').replace('biblia-shell-v','biblia-shell-t%d-v'%st['n']); h={'Content-Type':'text/javascript','Cache-Control':'no-cache'}
        elif '/img/esc/' in p:
            e='"%s"'%st['v']; h={'Content-Type':'video/mp4','Cache-Control':'public, max-age=604800','Access-Control-Allow-Origin':'*','ETag':e}
            if s.headers.get('If-None-Match')==e:
                s.send_response(304); [s.send_header(*x) for x in h.items()]; s.end_headers(); return
            b=st['v']
        else: b='<p>x'; h={'Content-Type':'text/html'}
        b=b.encode(); s.send_response(200); [s.send_header(*x) for x in h.items()]; s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
for q in(8901,8902): threading.Thread(target=http.server.ThreadingHTTPServer(('localhost',q),H).serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(); g=b.new_page(); g.goto('http://localhost:8901/')
    g.evaluate("navigator.serviceWorker.register('/sw.js').then(()=>navigator.serviceWorker.ready)"); g.wait_for_function("navigator.serviceWorker.controller")
    f="fetch('/img/esc/2reye2c-d.mp4',{headers:{Range:'bytes=0-'}}).then(r=>r.text())"
    print('antes:',g.evaluate(f)); st.update(v='NUEVA',n=2)
    g.evaluate("navigator.serviceWorker.getRegistration().then(r=>r.update())"); g.wait_for_timeout(2500)
    r=g.evaluate(f); print('tras actualizar:',r,'BIEN' if r=='NUEVA' else 'MAL')
