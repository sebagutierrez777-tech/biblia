# prueba de Carretera, ¿Quién soy? y Sopa en tamaño teléfono. uso: jnuevos.py [dia|noche] [ancho]
import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
modo=sys.argv[1] if len(sys.argv)>1 else 'dia'; W=int(sys.argv[2]) if len(sys.argv)>2 else 400
J=json.load(open('/home/claude/site/juegos.json')); sh=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':W,'height':860},device_scale_factor=1.5,service_workers='block',is_mobile=True,has_touch=True)
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','1');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.modo','\"%s\"')"%modo)
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:m.type=='error' and 'ERR_' not in m.text and print('CON',m.text[:200]))
    g.route('**/*.workers.dev/**',lambda r:r.fulfill(path='/home/claude/biblia-escenas/public/'+r.request.url.split('.dev/')[1],headers={'Access-Control-Allow-Origin':'*'}))
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500); print(g.evaluate("document.documentElement.getAttribute('data-modo')+' '+document.documentElement.getAttribute('data-tone')"))
    def f():
        q=f'/tmp/pv/n{len(sh)}.png'; g.screenshot(path=q); sh.append(q)
    def ov(): print('desborde',g.evaluate("()=>{const m=document.getElementById('vMore');return [...m.querySelectorAll('*')].filter(e=>!e.closest('svg')&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).display!='inline').map(e=>e.className+':'+e.scrollWidth+'>'+e.clientWidth).slice(0,6)}"))
    def abre(j):
        g.evaluate("()=>document.querySelectorAll('.pr-cel').forEach(x=>x.remove())"); g.locator('nav button:has-text("Más")').first.click(); g.wait_for_timeout(400); g.locator('[data-mas="juegos"]').first.click(); g.wait_for_timeout(500)
        q=g.locator(f'[data-mas="{j}"]').first
        for n in ('ae' if modo=='dia' else 'ea'):
            if not q.is_visible(): g.locator(f'[data-jn="{n}"]').first.click(); g.wait_for_timeout(400)
        q.click(); g.wait_for_timeout(1500)
    abre('carretera'); f(); ov()
    g.locator('[data-gj="leon"]').click(); g.wait_for_timeout(700); f()
    g.locator('[data-gj="gacela"]').click(); g.wait_for_timeout(300); g.locator('[data-cago]').click(); g.wait_for_timeout(3000); f(); ov()
    P={q['q']:q['o'][0] for k in ('trivia','reto','pizza') for q in J.get(k,[]) if isinstance(q,dict)}
    for i in range(8):
        for _ in range(100):
            if g.locator('.ca-fin').count() or not g.locator('.ca-gate.ok').count(): break
            g.wait_for_timeout(100)
        if g.locator('.ca-fin').count(): break
        t=g.locator('#caQ').inner_text(); a=P.get(t); G=[x.strip() for x in g.locator('.ca-gate').all_text_contents()]
        if a in G and i==2: a=[x for x in G if x!=a][0]
        if a in G:
            l=G.index(a); r=g.locator('#caRoad').bounding_box(); g.mouse.click(r['x']+r['width']*(l+.5)/3,r['y']+r['height']*.6)
        g.wait_for_timeout(150)
        for _ in range(150):
            if g.locator('.ca-gate.ok').count(): break
            g.wait_for_timeout(100)
        g.wait_for_timeout(250)
        if i in (1,2): f()
    g.wait_for_selector('.ca-fin',timeout=20000); g.wait_for_timeout(1500); f(); ov(); print('suma',g.evaluate("localStorage.getItem('biblia.caSum')"))
    g.locator('[data-cagar]').click(); g.wait_for_timeout(700); f()
    abre('quien'); f(); ov(); g.locator('[data-qmas]').click(); g.wait_for_timeout(1200); f()
    F=json.load(open('/home/claude/site/fichas.json'))['fichas']; pt=g.locator('.qs-l li').first.inner_text()
    k=g.locator('#qsE').get_attribute('data-k'); N=[n for n,v in J['qs'].items() if v==k]; O=g.locator('.qs-b b').all_text_contents(); i=[q for q,o in enumerate(O) if any(n.split(',')[0]==o for n in N)][0]
    g.locator('.qs-b').nth(i).click(); g.wait_for_timeout(3000); f(); ov()
    g.locator('[data-qnew]').click(); g.wait_for_timeout(500); k=g.locator('#qsE').get_attribute('data-k'); N=[n.split(',')[0] for n,v in J['qs'].items() if v==k]; O=g.locator('.qs-b b').all_text_contents(); i=[q for q,o in enumerate(O) if o not in N][0]; g.locator('.qs-b').nth(i).click(); g.wait_for_timeout(1800); f()
    abre('sopa'); f(); ov()
    def busca():
        T=g.locator('.so-c').all_text_contents(); n=int(len(T)**.5); out=[]
        for s in g.locator('.so-w span:not(.on)').all_text_contents():
            for a in range(n*n):
                hit=False
                for dy,dx in ((0,1),(1,0),(1,1)):
                    y,x=divmod(a,n); L=len(s)-1
                    if y+dy*L<n and x+dx*L<n and all(T[(y+dy*q)*n+x+dx*q]==s[q] for q in range(L+1)): out.append((a,(y+dy*L)*n+x+dx*L)); hit=True; break
                if hit: break
        return n,out
    n,L=busca(); r=g.locator('#soG').bounding_box(); z=r['width']/n
    xy=lambda k:(r['x']+(k%n+.5)*z,r['y']+(k//n+.5)*z)
    for q,(a,e) in enumerate(L):
        g.evaluate("document.getElementById('main').scrollTop=0"); g.wait_for_timeout(120); r=g.locator('#soG').bounding_box()
        if q==1: g.mouse.click(*xy(a)); g.wait_for_timeout(100); g.mouse.click(*xy(e))
        else:
            g.mouse.move(*xy(a)); g.mouse.down(); g.mouse.move(*xy((a+e)//2 if False else e),steps=6)
            if q==3: g.wait_for_timeout(200); f()
            g.mouse.up()
        g.wait_for_timeout(350); on=g.locator('.so-w .on').count()
        if on!=q+1 and not globals().get('av'): av=1; print('falla',q,a,e,on,g.evaluate("([x,y])=>{const t=document.elementFromPoint(x,y);return t.className+' '+(t.closest('[class]')||{}).className}",list(xy(a)))); g.screenshot(path='/tmp/pv/falla.png')
        if q==1: g.locator('[data-sopis]').click(); g.wait_for_timeout(300)
    g.wait_for_timeout(1800); f(); ov(); print('encontradas',g.locator('.so-w .on').count(),len(L))
    if g.locator('[data-snew]').count(): g.locator('[data-snew]').click()
    g.wait_for_timeout(400); g.locator('[data-sotema]').click(); g.wait_for_timeout(600); f()
    b.close()
H=[Image.open(q).convert('RGB').resize((W*4//5,688)) for q in sh]; w=W*4//5+6; im=Image.new('RGB',(5*w,((len(H)+4)//5)*694),'#888')
for i,h in enumerate(H): im.paste(h,(i%5*w,i//5*694))
im.save(f'/tmp/pv/jn_{modo}.jpg',quality=88)
