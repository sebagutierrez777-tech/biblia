import sys,json,re; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
from PIL import Image
f=FS(); QUE=sys.argv[1] if len(sys.argv)>1 else 'cs'; O='/tmp/v1/'
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(uid,n,w=390,h=844,t=True,q='',sub=''):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t,device_scale_factor=1.5 if t else 1,service_workers='block'); f.en(c)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+S('duNombre',n))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',n,str(e)[:400])); g.on('dialog',lambda d:d.accept()); g.goto('http://localhost:8861/index.html'+q); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
        if sub: g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",sub); g.wait_for_timeout(1500)
        return g
    def bien(g,acierta=True):
        return g.evaluate("""a=>{var V=window.__vv&&0;var B=[...document.querySelectorAll('#crQ [data-cro]')];if(!B.length||B.some(x=>x.classList.contains('good')))return 0;return 1}""",acierta)
    if 'c' in QUE:
        A=abre('uidaaaaaa','Sebastián',sub='carrera'); A.screenshot(path=O+'cr1.png'); A.click('[data-vvcrea]'); A.wait_for_timeout(900); cod=re.sub(r'\s','',A.inner_text('.vv-c')); print('código',cod)
        B=abre('uidbbbbbb','Camila',q='?vivo='+cod); B.wait_for_timeout(3500); print('camila en',B.inner_text('#vMore h2')); B.click('[data-crp="4"]'); A.wait_for_timeout(2200); A.screenshot(path=O+'cr2.png')
        A.click('[data-vvya]'); A.wait_for_timeout(1500); A.screenshot(path=O+'cr3.png'); A.wait_for_timeout(3500)
        # respuestas correctas desde el JSON
        J=json.load(open('/home/claude/site/juegos.json')); R={}
        for q in J['trivia']: R[q['q']]=q['o'][0]
        for x in J['hechos']: R['«'+x[1]+'». ¿De quién se trata?']=x[0]
        for x in J['trio']: R[f'Objeto: «{x[0]}». Lo que pasó: «{x[2]}». ¿Con qué personaje se relaciona?']=x[1]
        orden={x[0]:i for i,x in enumerate(J['crono'])}
        def juega(g,ok=True):
            if not g.locator('#crQ [data-cro]').count(): return
            q=g.inner_text('#crQ .du-qs'); L=g.locator('#crQ [data-cro]').all_inner_texts(); a=R.get(q) or min(L,key=lambda t:orden.get(t,999)); i=L.index(a) if ok else (L.index(a)+1)%len(L); g.evaluate("i=>document.querySelectorAll('#crQ [data-cro]')[i].click()",i)
        for v in range(4): juega(A); juega(B,v%2==0); A.wait_for_timeout(1900)
        A.screenshot(path=O+'cr4.png'); B.screenshot(path=O+'cr5.png'); A.click('[data-gira]'); A.wait_for_timeout(1000); A.screenshot(path=O+'cr6.png')
        for v in range(14):
            if A.locator('.cr-fi').count(): break
            juega(A); juega(B,v%3>0); A.wait_for_timeout(2300)
        A.wait_for_timeout(3500); A.screenshot(path=O+'cr7.png'); B.screenshot(path=O+'cr8.png'); print('fin A',A.locator('.cr-fi').count(),'fin B',B.locator('.cr-fi').count()); print({k:v['a']['stringValue'] for k,v in f.D.items() if '/m/' in k})
        A.click('.gz-x'); A.wait_for_timeout(400); A.click('[data-vvya]'); B.wait_for_timeout(2500); print('revancha B',B.locator('#crC').count()); A.go_back(); A.wait_for_timeout(500)
        A.evaluate("document.querySelector('[data-vvsal]')&&document.querySelector('[data-vvsal]').click()")
    if 's' in QUE:
        H=abre('hosthost','Sebastián',1280,760,False,sub='sala'); H.screenshot(path=O+'sl1.png'); H.click('[data-sln="5"]'); H.click('[data-vvcrea]'); H.wait_for_timeout(900); cod=re.sub(r'\s','',H.inner_text('.vv-c')); 
        for i,n in enumerate(('Matías','Abuela Rosa','Benja','Tía Paty','Lucas','Antonia')): f.pon(f'/grupos/{cod}/m/x{i}zzzzz',dict(n=n,l='',d=0,u=int(__import__('time').time()*1000),a='{}'))
        T=abre('telefono1','Camila',q='?vivo='+cod); T.wait_for_timeout(3500); H.wait_for_timeout(2600); H.screenshot(path=O+'sl2.png'); T.screenshot(path=O+'sl3.png')
        H.click('[data-gira]'); H.wait_for_timeout(500)
        for v in range(5):
            H.click('[data-slsig]'); H.wait_for_timeout(700); T.wait_for_timeout(2200)
            a=json.loads(f.D[f'/grupos/{cod}/m/hosthost']['a']['stringValue']); print(a['e'],a['i'],a['n'],H.inner_text('.sl-pa h3'),T.locator('[data-slo]').all_inner_texts())
            if v==0: H.screenshot(path=O+'sl4.png'); T.screenshot(path=O+'sl5.png')
            if v==1: H.screenshot(path=O+'sl6.png')
            T.locator('[data-slo]').nth(v%4).click(); 
            for i in range(6): f.D[f'/grupos/{cod}/m/x{i}zzzzz'].update(a={'stringValue':json.dumps(dict(v=a['v'],i=a['i'],o=(i*v+i)%4,p=100*v+i*7,g=0))},u={'integerValue':str(int(__import__('time').time()*1000))})
            H.wait_for_timeout(2600); T.wait_for_timeout(1500)
            if v==0: H.screenshot(path=O+'sl7.png'); T.screenshot(path=O+'sl8.png')
        H.click('[data-slsig]'); H.wait_for_timeout(1500); T.wait_for_timeout(1900); H.screenshot(path=O+'sl9.png'); T.screenshot(path=O+'sl10.png')
        H.click('[data-vvsal]'); H.wait_for_timeout(1500); T.wait_for_timeout(2500); print('cerrada:',T.inner_text('#vvMsg') if T.locator('#vvMsg').count() else T.inner_text('#vMore')[:80], [k for k in f.D if cod in k])
