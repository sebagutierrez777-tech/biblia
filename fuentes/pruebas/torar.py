# torar.py: Sala de la iglesia (solo, con código de 6 en Duelo, reloj atrasado) y grupo de oración privado, con Firestore falso
import sys,json,re,time; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
f=FS(); O='/tmp/v1/'; S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(uid,n,q='',osc=False):
        c=b.new_context(viewport={'width':393,'height':873},has_touch=True,is_mobile=True,device_scale_factor=1,service_workers='block'); f.en(c)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+(f"if(!localStorage.getItem('biblia.duNombre')){S('duNombre',n)}" if n else ''))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',n,str(e)[:400])); g.on('dialog',lambda d:(print('  dlg',d.message[:60]),d.accept())); g.goto('http://localhost:8861/index.html'+q); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini,#toast{}.reg,.pr-cel,.ini{display:none!important}'); return g
    def ir(g,s): g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",s); g.wait_for_timeout(1300)
    T=lambda g,s:g.evaluate("s=>{var e=document.querySelector(s);if(!e)throw 'falta '+s;e.scrollIntoView({block:'center'});e.click()}",s)
    # ---- Sala, solo
    H=abre('hosthost','Sebastián'); ir(H,'sala'); T(H,'[data-sln="5"]'); T(H,'[data-vvcrea]'); H.wait_for_timeout(1500); H.screenshot(path=O+'o1.png'); T(H,'[data-slsig]'); H.wait_for_timeout(900); H.screenshot(path=O+'o2.png')
    for i in range(5):
        T(H,'[data-slyo="1"]'); H.wait_for_timeout(700)
        if i==0: H.screenshot(path=O+'o3.png')
        T(H,'[data-slsig]'); H.wait_for_timeout(700)
    print('solo termina:',H.inner_text('.sl-g')); H.screenshot(path=O+'o4.png'); T(H,'[data-vvsal]'); H.wait_for_timeout(900)
    # ---- Sala con alguien que escribe el código en Duelo en vivo y con reloj 5 min atrasado
    T(H,'[data-vvcrea]'); H.wait_for_timeout(1200); cod=re.sub(r'\s','',H.inner_text('.vv-c')); G=abre('invitada1','Camila'); G.evaluate("()=>{var n=Date.now.bind(Date);Date.now=()=>n()-300000}"); ir(G,'duelo'); G.fill('#duCod',cod); T(G,'[data-duunir]'); G.wait_for_timeout(2500); print('invitada:',G.inner_text('#vvE')[:60].replace('\n',' ')); H.wait_for_timeout(9000); print('la ve el que dirige:',H.inner_text('.sl-ge')); H.screenshot(path=O+'o5.png'); T(H,'[data-slsig]'); G.wait_for_timeout(2600); print('opciones invitada',G.locator('[data-slo]').count(),'botones del que dirige',H.locator('[data-slyo]').count()); T(G,'[data-slo="0"]'); H.wait_for_timeout(3500); print('pasa sola a la respuesta:',H.locator('[data-slsig]').count()); T(H,'[data-vvsal]'); H.wait_for_timeout(1200)
    # ---- Grupo de oración
    ir(H,'grupos'); H.screenshot(path=O+'g1.png'); T(H,'[data-otv="nuevo"]'); H.wait_for_timeout(500); H.screenshot(path=O+'g2.png'); H.fill('#otG','Hermanos de Schilling'); T(H,'#otCrear'); H.wait_for_timeout(2500); cod=re.sub(r'[^A-Z0-9]','',H.inner_text('.ot-k')); print('código',cod,len(cod))
    H.fill('#otT','Por la salud de mi mamá, que se opera el martes.'); T(H,'#otPub'); H.wait_for_timeout(1800); H.screenshot(path=O+'g3.png')
    G=abre('invitada1','','#orar='+cod); G.wait_for_timeout(3500); G.screenshot(path=O+'g4.png'); G.fill('#otN','Camila'); T(G,'#otUnir'); G.wait_for_timeout(2500); print('Camila lee:', 'mi mamá' in G.inner_text('#vMore')); T(G,'[data-oto]'); G.wait_for_timeout(1500); G.fill('#otT','Por trabajo para mi hermano.'); T(G,'#otPub'); G.wait_for_timeout(1600); G.screenshot(path=O+'g5.png')
    X=abre('intruso11','Pedro'); mal=cod[:6]+'AAAAAAAA'; X.evaluate('1'); ir(X,'grupos'); T(X,'[data-otv="nuevo"]'); X.wait_for_timeout(300); X.fill('#otC',mal); T(X,'#otUnir'); X.wait_for_timeout(2000); print('intruso sigue afuera:',X.locator('#otUnir').count(), 'intruso11' not in str(f.D))
    print('en el servidor:',{k:{a:list(v.values())[0][:26] if isinstance(list(v.values())[0],str) else v for a,v in d.items()} for k,d in f.D.items() if cod[:6] in k}); print('se filtra texto:', 'mamá' in json.dumps(f.D,ensure_ascii=False) or 'Schilling' in json.dumps(f.D,ensure_ascii=False) or 'Camila' in json.dumps(f.D,ensure_ascii=False)); print('largo a:',max(len(d['a']['stringValue']) for k,d in f.D.items() if cod[:6]+'/m' in k))
    ir(H,'oracion'); ir(H,'grupos'); T(H,f'[data-otv="{cod}"]'); H.wait_for_timeout(1500); H.screenshot(path=O+'g6.png'); print('H ve:',H.locator('.ot-p').count(),H.locator('.ot-q').all_inner_texts()); T(H,'[data-otk]'); H.wait_for_timeout(1300); H.screenshot(path=O+'g7.png')
    T(H,'[data-otx]'); H.wait_for_timeout(1500); print('quedan',H.locator('.ot-g>div').count()); ir(G,'oracion'); ir(G,'grupos'); T(G,f'[data-otv="{cod}"]'); G.wait_for_timeout(1500); print('Camila afuera:',G.inner_text('#vMore .note')); T(H,'#otSal'); H.wait_for_timeout(1500); print('servidor limpio:',not [k for k in f.D if cod[:6] in k])
