# tinicio.py: Inicio nuevo, barra de avisos, botones de lectura, bienvenida sin edad, álbum hasta el 31 dic
from playwright.sync_api import sync_playwright
import json,datetime,os
O='/tmp/ini/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    E=[]
    def abre(w=390,h=780,nom='',tema='light',fecha=None,av=False,bien=False,m=True,idi=None):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=m,is_mobile=m,service_workers='block',timezone_id='America/Santiago',color_scheme=tema)
        if not bien: c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.remOff','1');"+(f"localStorage.getItem('biblia.nombre')||localStorage.setItem('biblia.nombre',JSON.stringify('{nom}'));" if nom else ''))
        g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e)[:200]))
        if fecha: g.clock.install(time=datetime.datetime.fromisoformat(fecha+'T15:00:00+00:00'))
        if av:
            d=json.load(open('/home/claude/site/avisos.json')); d['avisos'].insert(0,{'id':'prueba','fecha':'2026-12-27','titulo':'Culto unido este domingo a las 11:00','texto':'Texto de prueba del aviso.','enlace':'','texto_enlace':''})
            g.route('**/avisos.json*',lambda r:r.fulfill(json=d))
        g.goto('http://localhost:8861/index.html#/42/3/1')
        if fecha: g.clock.run_for(9000)
        g.wait_for_timeout(5200); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}'); return g
    fav=lambda g:(g.evaluate("document.querySelector('[data-tab=vFavs]').click()"),g.wait_for_timeout(900))
    sh=lambda g,n:g.screenshot(path=O+n+'.png')
    orden="()=>[...document.querySelectorAll('#vFavs>*')].filter(e=>e.offsetHeight).map(e=>(e.className||e.tagName).split(' ').slice(0,2).join('.')).slice(0,9).join(' ')"
    ck=lambda n,v:print('OK ' if v else 'MAL',n)
    g=abre(bien=True); sh(g,'bien'); ck('sin edad',not g.locator('#iniEdad').count()); g.fill('#iniNombre','Ana'); g.click('#iniIr'); g.wait_for_timeout(1500); ck('entra con nombre',g.evaluate("localStorage.getItem('biblia.nombre')")=='"Ana"')
    g=abre(); sh(g,'leer'); print('verso 1 en',g.evaluate("document.querySelector('.verses').getBoundingClientRect().top")); g.locator('.lee-ac .intro summary').first.click(); g.wait_for_timeout(400); sh(g,'leer_ab')
    ck('ancho',g.evaluate('document.documentElement.scrollWidth')<=390)
    fav(g); print(g.evaluate(orden)); sh(g,'ini'); ck('titulo',g.inner_text('#vFavs h2')=='Inicio'); ck('sin nuevo (avisos viejos)',not g.locator('.av-caja.nuevo').count())
    g.locator('.av-bar').click(); g.wait_for_timeout(400); ck('se abre',g.locator('.aviso').count()==5); g.locator('.av-bar').scroll_into_view_if_needed(); sh(g,'av_ab'); g.locator('.av-x').first.click(); g.wait_for_timeout(300); ck('archiva',g.locator('.aviso').count()==5 and g.locator('.av-ver').count()==1); g.locator('.av-bar').click(); ck('se cierra',not g.locator('.aviso').count())
    g=abre(av=True,nom='Sebastián'); fav(g); print(g.evaluate(orden)); sh(g,'nuevo'); ck('nuevo arriba',g.locator('.av-caja.nuevo').count()==1); g.locator('.av-bar').click(); g.wait_for_timeout(300); g.locator('.av-bar').click(); g.wait_for_timeout(300); ck('leido baja',not g.locator('.av-caja.nuevo').count()); print(g.evaluate(orden))
    g=abre(tema='dark',av=True); g.evaluate("document.querySelector('#btnModo').click()"); fav(g); sh(g,'noche')
    for f,q in(('2026-12-31',True),('2027-01-01',False)):
        g=abre(fecha=f,nom='Ana'); g.clock.run_for(3000); fav(g) if 0 else g.evaluate("document.querySelector('[data-tab=vFavs]').click()"); g.clock.run_for(1500); ck(f'album {f} visible={q}',(g.locator('[data-albopen]').count()>0)==q)
        if q: print(g.evaluate("localStorage.getItem('biblia.album')"))
    for n,w,h,m in(('tab',820,1180,True),('tabh',1180,820,True),('pc',1440,900,False)):
        g=abre(w,h,m=m); sh(g,n+'_leer'); fav(g); sh(g,n); print(n,g.evaluate(orden),g.evaluate('document.documentElement.scrollWidth')<=w)
    print('errores',E)
