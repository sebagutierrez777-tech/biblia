# tpanel.py: panel al costado en tablet horizontal; vertical y celular sin panel
from playwright.sync_api import sync_playwright
from PIL import Image
import os
O='/tmp/pn/'; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); E=[]
    lado="()=>{var n=document.querySelector('#app>nav').getBoundingClientRect();return n.width<400&&n.height>400}"
    for n,w,h,q in(('t1237',1237,672,True),('t1180',1180,820,True),('t1024',1024,768,True),('vert',820,1180,False),('ipadpro',1024,1366,False),('cel',844,390,False)):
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
    S=Image.new('RGB',(1860,1420),'gray')
    for j,n in enumerate(('t1237','t1180','t1024')):
        for i,k in enumerate(('leer','ini','mas','juegos','mapa','acc')): im=Image.open(O+f'{n}_{k}.png').convert('RGB'); im.thumbnail((460,235 if j==0 else 235)); S.paste(im,((i%4)*465,(i//4)*240+j*475))
    S.save(O+'h.jpg',quality=88)
