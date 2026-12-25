# prueba del plan de oración y ayuno con servidor simulado. uso: tplan.py [dia|noche] [ancho]
import sys,json,re,datetime
from playwright.sync_api import sync_playwright
from PIL import Image
modo=sys.argv[1] if len(sys.argv)>1 else 'dia'; W=int(sys.argv[2]) if len(sys.argv)>2 else 400
sh=[]; DB={}; log=[]
def enc(v): return {'stringValue':v} if isinstance(v,str) else {'integerValue':str(v)}
DB['grupos/ABC123']={'nm':enc('Jóvenes Osorno'),'bk':enc(40),'o':enc('yo'),'c':enc(1)}
for i,(n,h) in enumerate([('Camila',2),('Daniel',9),('Ruth',16),('Marcos',20),('Ana',20)]): DB[f'grupos/ABC123/m/u{i}']={'n':enc(n),'l':enc(''),'d':enc(i),'u':enc(1),'a':enc(json.dumps({'cad0':{'h':h}}))}
DB['grupos/ABC123/x/cad0']={'ty':enc('reto'),'t':enc('Cadena: Por el matrimonio de Luis'),'d':enc('Cadena de oración de 24 horas. Cada persona toma una hora.'),'k':enc('orar'),'n':enc(21),'c':enc(5),'u':enc('yo')}
def srv(r):
    q=r.request; u=q.url
    if 'firestore' not in u:
        return r.fulfill(json={'idToken':'t','localId':'yo','refreshToken':'r','expiresIn':'3600','id_token':'t','user_id':'yo','refresh_token':'r','expires_in':'3600'})
    path=u.split('/documents')[1].split('?')[0].strip('/'); log.append(q.method+' '+path)
    if path.endswith(':runQuery'):
        col=json.loads(q.post_data)['structuredQuery']['from'][0]['collectionId']; base=path.split(':')[0]; pre=(base+'/' if base else '')+col+'/'
        return r.fulfill(json=[{'document':{'name':'x/documents/'+k,'fields':v}} for k,v in DB.items() if k.startswith(pre) and '/' not in k[len(pre):]] or [{'readTime':'x'}])
    if q.method=='GET': return r.fulfill(json={'name':path,'fields':DB[path]}) if path in DB else r.fulfill(status=404,json={'error':{'status':'NOT_FOUND'}})
    if q.method=='PATCH':
        ex='currentDocument.exists=true' in u
        if ex and path not in DB: return r.fulfill(status=404,json={'error':{'status':'NOT_FOUND'}})
        DB.setdefault(path,{}).update(json.loads(q.post_data)['fields']); return r.fulfill(json={'name':path,'fields':DB[path]})
    r.fulfill(json={})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':W,'height':860},device_scale_factor=1.5,service_workers='block',is_mobile=True,has_touch=True,timezone_id='America/Santiago')
    c.add_init_script("""if(!localStorage.getItem('t0')){localStorage.setItem('t0','1');localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','1');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.modo','"%s"');localStorage.setItem('biblia.rkPerfil','{"n":"Sebastián","l":"Osorno"}');localStorage.setItem('biblia.rkAuth','{"uid":"yo","rt":"r","id":"t","exp":9999999999999,"x":9999999999999}');localStorage.setItem('biblia.grupos','[{"c":"ABC123","n":"Jóvenes Osorno","b":40}]')}"""%modo)
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:m.type=='error' and 'ERR_' not in m.text and '404' not in m.text and print('CON',m.text[:200])); g.on('dialog',lambda d:d.accept())
    g.route(re.compile('googleapis.com/'),lambda r: srv(r) if ('firestore' in r.request.url or 'token' in r.request.url) else r.abort())
    g.route('**/*.workers.dev/**',lambda r:r.fulfill(path='/home/claude/biblia-escenas/public/'+r.request.url.split('.dev/')[1],headers={'Access-Control-Allow-Origin':'*'}))
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500)
    g.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.pr-cel{display:none!important}';document.head.append(s)})"); g.reload(); g.wait_for_timeout(3000); V=g.locator('#vMore')
    def f(alto=True):
        g.evaluate("()=>document.querySelectorAll('.pr-cel').forEach(x=>x.remove())")
        o=g.evaluate("()=>{const m=document.getElementById('vMore');return [...m.querySelectorAll('*')].filter(e=>!e.closest('svg')&&!e.closest('.op-e')&&!e.closest('.op-ce')&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).display!='inline').map(e=>e.className+':'+e.scrollWidth+'>'+e.clientWidth).slice(0,6)}"); 
        if o: print('desborde',len(sh),o)
        n=g.evaluate("()=>document.getElementById('main').scrollHeight")
        if alto: g.set_viewport_size({'width':W,'height':min(1500,n+190)}); g.wait_for_timeout(1200)
        q=f'/tmp/pv/n{len(sh)}.png'; g.screenshot(path=q); sh.append(q); g.set_viewport_size({'width':W,'height':860})
    def T(s): V.locator(s).first.click(); g.wait_for_timeout(700)
    def B(t): V.get_by_text(t).first.click(); g.wait_for_timeout(900)
    def gt(): return g.evaluate("()=>[document.querySelector('#vMore h2').textContent,Math.round(document.getElementById('main').scrollTop)]")
    def at(): g.evaluate("history.back()"); g.wait_for_timeout(1200)
    g.locator('nav button:has-text("Más")').first.click(); g.wait_for_timeout(500); g.locator('[data-mas="oracion"]').first.click(); g.wait_for_timeout(1500)
    T('.op-t'); g.wait_for_timeout(1200); print(gt()); f(); V.locator('[data-opg="ABC123"]').click(); g.wait_for_timeout(300); g.fill('#opT','Por la salud del pastor y su familia'); T('[data-opa="0"]'); T('[data-opw="5"]'); T('[data-opn="14"]'); f()
    T('#opEmp'); g.wait_for_timeout(1500); k=[q for q in DB if '/x/' in q and 'cad0' not in q][0]; print(k,DB[k]); pid=k.split('/')[-1]
    f(); at(); print('atras de crear',gt()); g.wait_for_timeout(300)
    DB[k]['c']=enc(int(DB[k]['c']['integerValue'])-5*86400000)
    for i,(qq,yy) in enumerate([([1,2,3,4,5,6],[1]),([1,3,4,6],[]),([2,3,6],[]),([1,2,4,5],[]),([6],[])]):
        m=f'grupos/ABC123/m/u{i}'; A=json.loads(DB[m]['a']['stringValue']); A[pid]={'q':qq,'n':len(qq),'y':yy}; DB[m]['a']=enc(json.dumps(A))
    T('.op-t'); g.wait_for_timeout(1500); f(); T('[data-opgo]'); g.wait_for_timeout(600); 
    if V.locator('[data-opgy]').count(): T('[data-opgy]')
    f(); print(DB['grupos/ABC123/m/yo']['a']); V.locator('[data-opgd="3"]').click(); g.wait_for_timeout(500); f(); V.get_by_text('Volver a hoy').click(); g.wait_for_timeout(300)
    T('[data-opgr="resp"]'); g.fill('#opTe','El pastor salió del hospital y ya está en casa.'); f(); T('[data-opgk]'); g.wait_for_timeout(1500); f(); T('[data-opgp]'); g.wait_for_timeout(1500); f(); print('memorial',gt()); at(); print('atras de memorial',gt())
    T('[data-mas="grupos"]'); T('[data-grv]'); g.wait_for_timeout(900); f(); T('[data-opgv]'); g.wait_for_timeout(1200); print('desde el grupo',gt()); at(); print(gt())
    # otra persona (no encargada) y reto normal siguen bien
    DB['grupos/ABC123']['o']=enc('u0'); g.reload(); g.wait_for_timeout(3000); g.locator('nav button:has-text("Más")').first.click(); g.wait_for_timeout(500); g.locator('[data-mas="oracion"]').first.click(); g.wait_for_timeout(1500); T('.op-t'); g.wait_for_timeout(1200); T('[data-op="crear"]'); g.wait_for_timeout(1000); f(); print('no encargado',V.locator('.op-q button').all_inner_texts())
    b.close()
I=[Image.open(q).convert('RGB') for q in sh]; n=6
for s in range(0,len(I),n):
    L=I[s:s+n]; h=max(i.height for i in L); w=max(i.width for i in L); o=Image.new('RGB',((w+10)*len(L),h),(120,120,120)); [o.paste(i,(k*(w+10),0)) for k,i in enumerate(L)]; o.resize((o.width*2//3,o.height*2//3)).save(f'/tmp/pv/gr_{modo}{W}_{s//n}.png')
print(len(sh))
