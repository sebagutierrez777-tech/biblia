import sys,json,re,time; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
f=FS(); S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
RAW=json.load(open('/home/claude/site/juegos.json')); FI=json.load(open('/home/claude/site/fichas.json'))
filas=[]
def rec(x):
    if isinstance(x,list):
        t=[y for y in x if isinstance(y,str)]
        if len(t)>1: filas.append(t)
        for y in x: rec(y)
    elif isinstance(x,dict):
        t=[y for y in x.values() if isinstance(y,str)]
        if len(t)>1: filas.append(t)
        for y in x.values(): rec(y)
rec(RAW); rec(FI)
MALA='mala' in sys.argv; QUE=[x for x in sys.argv[1:] if x!='mala'] or ['pista','libros','memoria','estrellas','simon','dos']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(uid,n,q='',w=390,h=844):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=1.5,service_workers='block'); (MALA and c.add_init_script("(()=>{var F=window.fetch;window.fetch=function(u,o){var x=String(u&&u.url||u);if(!/firestore/.test(x))return F.apply(this,arguments);var a=arguments,t=this;return new Promise((ok,no)=>setTimeout(()=>Math.random()<.2?no(new TypeError('red')):F.apply(t,a).then(ok,no),200+Math.random()*1300))}})()")); f.en(c); c.add_init_script("addEventListener('unhandledrejection',e=>console.log('RECHAZO',String(e.reason&&e.reason.stack||e.reason).slice(0,400)))")
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+S('duNombre',n))
        g=c.new_page(); g.on('console',lambda m:print(m.text) if 'RECHAZO' in m.text else None); g.on('pageerror',lambda e:print('ERR',n,str(e)[:300])); g.goto('http://localhost:8861/index.html'+q); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'); return g
    def ir(g,s): g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",s); g.wait_for_timeout(1200)
    for j in [x for x in QUE if x!='dos']:
        A=abre('a_'+j,'Sebastián'); ir(A,'duelo'); A.click(f'[data-ducrear={j}]'); A.wait_for_timeout(900); cod=re.sub(r'\s','',A.inner_text('.du-code')); B=abre('b_'+j,'Verena','?duelo='+cod); t0=time.time(); foto=0; ult=''
        while time.time()-t0<(300 if MALA else 130):
            for g in (A,B):
                if j=='libros' and g.locator('[data-dul]').count(): g.evaluate("()=>{var L=[...document.querySelectorAll('[data-dul]')].sort((a,b)=>a.dataset.dul-b.dataset.dul);if(L[0])L[0].click()}")
                if j=='pista':
                    for s in ('[data-pi=pick]:not([disabled])','[data-pi=dar]','[data-pi=adiv]'):
                        if g.locator(s).count(): g.evaluate("s=>document.querySelector(s).click()",s); break
                if j=='memoria':
                    C=g.evaluate("[...document.querySelectorAll('[data-dum]')].map(x=>[x.dataset.dum,x.querySelector('.mj-b').textContent,x.classList.contains('ok')||x.classList.contains('up'),x.disabled])")
                    L=[c for c in C if not c[2] and not c[3]]
                    import random; random.shuffle(L); listo=0
                    for x in L:
                        y=next((y for y in L if y[0]!=x[0] and any(x[1] in r and y[1] in r for r in filas)),None)
                        if y: g.evaluate("i=>document.querySelector('[data-dum=\"'+i+'\"]').click()",x[0]); g.wait_for_timeout(150); g.evaluate("i=>document.querySelector('[data-dum=\"'+i+'\"]').click()",y[0]); listo=1; break
                    if not listo and L:
                        for z in L[:2]: g.evaluate("i=>document.querySelector('[data-dum=\"'+i+'\"]').click()",z[0]); g.wait_for_timeout(150)
                if j=='estrellas': g.evaluate("()=>{if(!window.__aa)window.__aa=setInterval(()=>{var m=window.__mn;if(!m)return;var o=m.O.filter(o=>!o.z&&o.b&&o.k!='m').sort((a,b)=>b.y-a.y)[0];if(o)m.tx=o.x},60)}")
                if j=='simon' and g.locator('.dua-pad').count():
                    g.evaluate("""()=>{var s=document.querySelector('#duaSt');if(!s||s.__o)return;s.__o=1;var q=[];s.querySelectorAll('.dua-pad').forEach(b=>new MutationObserver(()=>{if(b.classList.contains('on')&&!s.__t)q.push(b.dataset.p)}).observe(b,{attributes:true}));var i=setInterval(()=>{if(/turno/.test((document.querySelector('#duaM')||{}).textContent||'')){clearInterval(i);s.__t=1;q.forEach((p,n)=>setTimeout(()=>{var x=s.querySelector('[data-p="'+p+'"]');x&&x.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300+n*450))}},100)}""")
            A.wait_for_timeout(300)
            if j=='simon' and A.locator('.tj-w i.cae').count()>4: A.screenshot(path='/tmp/v1/du_muro.png')
            if not foto and time.time()-t0>9: A.screenshot(path=f'/tmp/v1/du_{j}.png'); foto=1
            if A.locator('.du-res').count() and B.locator('.du-res').count(): break
        A.wait_for_timeout(500); A.screenshot(path=f'/tmp/v1/du_{j}f.png')
        f.D.get('/duelos/'+cod) and print('  servidor',{k:list(v.values())[0] for k,v in f.D['/duelos/'+cod].items() if k in ('tu','fl','ok','ph','pg','est','h','g')}); r=lambda g:re.sub(r'\s+',' ',g.inner_text('.du-res'))[:90] if g.locator('.du-res').count() else 'NO TERMINA: '+re.sub(r'\s+',' ',g.inner_text('#vMore'))[:160]
        print(j,round(time.time()-t0),'s | A:',r(A),'| B:',r(B)); 
        if A.locator('[data-durev]').count(): A.click('[data-durev]'); B.wait_for_timeout(5000); print('  revancha B ve:',re.sub(r'\s+',' ',B.inner_text('#vMore'))[-160:])
        A.context.close(); B.context.close()
    if 'dos' in QUE:
        g=abre('d','Sebastián'); ir(g,'dos'); g.screenshot(path='/tmp/v1/do_menu.png')
        for j in ():
            g.click(f'[data-dosg={j}]'); g.wait_for_timeout(3600)
            if j!='trivia': g.wait_for_timeout(900)
            g.screenshot(path=f'/tmp/v1/do_{j}.png')
            if j=='pulso':
                print('caja',g.evaluate("(()=>{var r=document.querySelector('#dosP').getBoundingClientRect(),m=document.querySelector('nav').getBoundingClientRect();return [r.top,r.bottom,m.top]})()"))
                for i in range(26): g.evaluate("document.querySelector('[data-dp=\"1\"]')&&document.querySelector('[data-dp=\"1\"]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
            if j=='lluvia':
                for i in range(70): g.evaluate("document.querySelectorAll('#dlH2 .dl-t').forEach(x=>+x.dataset.dl>0&&x.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})))"); g.wait_for_timeout(420); 
                g.wait_for_timeout(1500)
            if j=='culebra': print('culebra',g.evaluate("(()=>{var r=document.querySelector('.cs')&&document.querySelector('.cs').getBoundingClientRect(),m=document.querySelector('nav').getBoundingClientRect();return r&&[r.top,r.bottom,m.top]})()")); g.wait_for_timeout(5000)
            if j=='trivia':
                for i in range(10): g.click('[data-dosver]'); g.wait_for_timeout(200); g.screenshot(path='/tmp/v1/do_triviaq.png'); g.click('[data-dot="0"]'); g.wait_for_timeout(1800)
            print(j,re.sub(r'\s+',' ',g.inner_text('.du-res')) if g.locator('.du-res').count() else 'NO TERMINA'); 
            if g.locator('[data-dosmenu]').count(): g.click('[data-dosmenu]'); g.wait_for_timeout(400)
