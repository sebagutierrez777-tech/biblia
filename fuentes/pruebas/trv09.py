# trv09.py: Reina-Valera 1909 (leer, comparar, buscar, guardar sin internet) e Inicio de tablet vertical
from playwright.sync_api import sync_playwright
import os
O='/tmp/rv/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); E=[]
    ck=lambda n,v:print('OK ' if v else 'MAL',n)
    def abre(w,h,ini='',sw='block'):
        c=b.new_context(viewport={'width':w,'height':h},screen={'width':w,'height':h},has_touch=True,is_mobile=True,service_workers=sw); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','\"Ana\"');"+ini); g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e)[:200])); g.goto('http://localhost:8861/index.html#/42/3/16'); g.wait_for_timeout(5500); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}'); return c,g
    c,g=abre(390,780); g.click('#btnVer'); g.wait_for_timeout(700); g.screenshot(path=O+'vers.png'); g.get_by_text('RV1909',exact=True).first.click(); g.wait_for_timeout(2500); ck('lee 1909','á su Hijo unigénito' in g.inner_text('#vRead')); g.screenshot(path=O+'leer.png')
    g.evaluate("document.querySelector('[data-tab=vSearch]').click()"); g.fill('#q','de tal manera amo Dios'); g.evaluate("document.querySelector('#q').form?document.querySelector('#q').form.requestSubmit():0"); g.keyboard.press('Enter'); g.wait_for_timeout(2500); ck('busca en 1909','Juan 3:16' in g.inner_text('#vSearch'))
    g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.evaluate("document.querySelector('#vMore [data-mas=cmp]').click()"); g.wait_for_timeout(2500); g.screenshot(path=O+'cmp.png'); ck('comparar',g.get_by_text('RV1909',exact=True).count()>0)
    c,g=abre(390,780,sw='allow'); g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.evaluate("document.querySelector('#vMore [data-mas=sinred]').click()"); g.wait_for_timeout(1500); print(g.inner_text('.sr-top')[:60]); g.click('#srAll'); g.wait_for_function("()=>/13 de 13/.test(document.querySelector('.sr-top').innerText)",timeout=90000); g.screenshot(path=O+'sinred.png'); ck('guardada en el teléfono',g.evaluate("caches.open('biblia-data-v1').then(c=>c.match('data/rv1909.json',{ignoreSearch:true})).then(r=>r.text()).then(t=>t.length)")>3500000)
    D="localStorage.setItem('biblia.favs',JSON.stringify(['18.22.0','42.2.15','44.7.27']));localStorage.setItem('biblia.hl',JSON.stringify({'42.2.15':'y'}));"
    for n,ini in(('vac',''),('lleno',D)):
        c,g=abre(742,1168,ini); g.evaluate("document.querySelector('[data-tab=vFavs]').click()"); g.wait_for_timeout(1500); g.evaluate("document.querySelector('.fv-2').scrollIntoView({block:'end'})"); g.wait_for_timeout(300); g.screenshot(path=O+f'vert_{n}.png'); ck(n+' dos columnas',g.evaluate("()=>{var a=[...document.querySelectorAll('.fv-b')].map(x=>x.getBoundingClientRect());return a[1].left>a[0].right-2&&document.documentElement.scrollWidth<=742}"))
    c,g=abre(390,780,D); g.evaluate("document.querySelector('[data-tab=vFavs]').click()"); g.wait_for_timeout(900); ck('celular en una',g.evaluate("()=>{var a=[...document.querySelectorAll('.fv-b')].map(x=>x.getBoundingClientRect());return a[1].top>=a[0].bottom-2}")); print(E)
