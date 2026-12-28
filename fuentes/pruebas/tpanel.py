# tpanel.py: tablet horizontal, vertical y celular con el menú abajo (panel solo en computador)
from playwright.sync_api import sync_playwright
from PIL import Image
import os
O='/tmp/pn/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); E=[]
    lado="()=>{var n=document.querySelector('#app>nav').getBoundingClientRect();return n.width<400&&n.height>400}"
    for n,w,h,q in(('t1237',1237,672,False),('t1180',1180,820,False),('t1024',1024,768,False),('vert',820,1180,False),('ipadpro',1024,1366,False),('cel',844,390,False)):
        c=b.new_context(viewport={'width':w,'height':h},screen={'width':w,'height':h},has_touch=True,is_mobile=True,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','\"Ana\"')")
        g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e)[:150])); g.goto('http://localhost:8861/index.html#/51/1/1'); g.wait_for_timeout(5200); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}')
        print('OK ' if g.evaluate(lado)==q else 'MAL',n,'desborde',g.evaluate('document.documentElement.scrollWidth')>w)
        g.screenshot(path=O+n+'_leer.png')
        if q:
            ov=g.evaluate("()=>{var r=e=>document.querySelector(e).getBoundingClientRect(),a=r('#flP'),v=r('#btnVer'),m=r('#btnModo');return [v.right<=a.left,a.right<=m.left]}"); print('  buscador sin choque',ov)
            g.evaluate("document.querySelector('[data-tab=vFavs]').click()"); g.wait_for_timeout(700); g.screenshot(path=O+n+'_ini.png')
            g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(700); g.screenshot(path=O+n+'_mas.png')
            for k in('juegos','mapa'): g.evaluate("k=>document.querySelector(`[data-lat=${k}]`).click()",k); g.wait_for_timeout(1200); g.screenshot(path=O+f'{n}_{k}.png')
            g.evaluate("document.querySelector('[data-tab=vRead]').click()"); g.wait_for_timeout(500); g.evaluate("()=>document.querySelectorAll('#vRead p.v')[1].click()"); g.wait_for_timeout(700); g.screenshot(path=O+n+'_acc.png')
    print(E)
