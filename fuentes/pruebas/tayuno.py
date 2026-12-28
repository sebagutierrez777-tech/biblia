# ayuno en el grupo privado: proponer, sumarse, acompañar, Inicio, cada semana, varios días, borrar, y que el servidor no vea nada
import sys,json,re,datetime; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
f=FS(); O='/tmp/v1/'; S=lambda k,v:f"localStorage.getItem('biblia.{k}')||localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"; hoy=datetime.date.today()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(uid,n,q=''):
        c=b.new_context(viewport={'width':393,'height':873},has_touch=True,is_mobile=True,service_workers='block',timezone_id='America/Santiago'); f.en(c)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');window.__c=[];navigator.share=o=>{__c.push(o.text);return Promise.resolve()};"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+S('duNombre',n))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',n,str(e)[:400])); g.on('dialog',lambda d:(print('  dlg',d.message[:60]),d.accept())); g.goto('http://localhost:8861/index.html'+q); g.wait_for_timeout(4300); g.add_style_tag(content='.reg,.pr-cel{display:none!important}'); return g
    def ir(g,s): g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",s); g.wait_for_timeout(1000)
    def T(g,s,w=1300): g.evaluate("s=>{var e=document.querySelector(s);if(!e)throw 'falta '+s;e.click()}",s); g.wait_for_timeout(w)
    H=abre('hosthost','Sebastián'); ir(H,'grupos'); T(H,'[data-otv="nuevo"]',400); H.fill('#otG','Familia de fe'); T(H,'#otCrear',2300); cod=re.sub(r'[^A-Z0-9]','',H.inner_text('.ot-k'))
    T(H,'[data-otw="a"]',400); print('vacío:',H.inner_text('#vMore .note')[:60]); T(H,'[data-otay="n"]',400); T(H,'#ayOk',300); print('sin motivo:',H.inner_text('#toast')); H.fill('#ayT','Por la salud de la hermana Rosa'); T(H,'[data-ayk="2"]',300); print('motivo sigue:',H.input_value('#ayT')); T(H,'[data-ayk="0"]',300); H.screenshot(path=O+'a1.png')
    H.fill('#ayD',hoy.isoformat()); H.fill('#ayH','23:59'); T(H,'#ayOk',2300); print('creado:',H.inner_text('.ot-p').replace('\n',' / ')); T(H,'[data-otav]',300); print('WhatsApp:',H.evaluate('__c[0]').replace('\n',' / '))
    G=abre('invitada1','Camila','#orar='+cod); G.wait_for_timeout(1500); T(G,'#otUnir',2300); T(G,'[data-otw="a"]',500); G.screenshot(path=O+'a2.png'); T(G,'[data-otsu$="|2"]',2000); print('Camila:',G.inner_text('.ot-q'))
    T(G,'[data-otay="n"]',400); G.fill('#ayT','Por el año que empieza'); T(G,'[data-aym="v"]',300); G.select_option('#ayN','7'); T(G,'[data-ayk="1"]',300); T(G,'#ayOk',2300)
    T(G,'[data-otay="n"]',400); G.fill('#ayT','Por nuestra iglesia'); T(G,'[data-aym="s"]',300); G.fill('#ayD',(hoy+datetime.timedelta(3)).isoformat()); T(G,'#ayOk',2300)
    H.evaluate("document.querySelector('nav [data-tab=vFavs]').click()"); H.wait_for_timeout(1300); H.screenshot(path=O+'a3.png'); print('Inicio:',H.inner_text('[data-otini]').replace('\n',' / ')); T(H,'[data-otini]',2300); print('abre en ayuno:',H.locator('.ot-p').count()); print([x.replace('\n',' / ')[:170] for x in H.locator('.ot-p').all_inner_texts()]); H.screenshot(path=O+'a4.png',full_page=True)
    T(H,'[data-otsu$="|1"]',2000); print('sumado:',H.locator('.ot-q').all_inner_texts())
    t=json.dumps(f.D,ensure_ascii=False); print('servidor ve algo:',any(x in t for x in('Rosa','Camila','Familia de fe','iglesia')),'| largo máx',max(len(d['a']['stringValue']) for d in f.D.values() if 'a' in d))
    T(H,'[data-otaq]',2000); print('tras borrar',H.locator('.ot-p').count()); T(H,'[data-otw="p"]',400); H.fill('#otT','Por trabajo'); T(H,'#otPub',2000); print('peticiones siguen:',H.locator('.ot-p').count()); T(H,'[data-otw="r"]',300)
    # ayuno ya terminado
    H.evaluate("()=>{const n=Date.now.bind(Date),D=Date;const k=10*864e5;window.Date=class extends D{constructor(...a){a.length?super(...a):super(n()+k)}static now(){return n()+k}}}"); ir(H,'oracion'); ir(H,'grupos'); T(H,f'[data-otv="{cod}"]',1500); T(H,'[data-otw="a"]',500); print('en 10 días:',H.inner_text('#vMore').replace('\n',' / ')[150:700])
