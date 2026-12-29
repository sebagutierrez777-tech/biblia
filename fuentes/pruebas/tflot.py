# tflot.py: el buscador flotante se arrastra con dedo y mouse, recuerda el lugar, no abre al soltar y se esconde al escribir
from playwright.sync_api import sync_playwright
def r(g): return g.evaluate("(()=>{const e=document.querySelector('#flP'),b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),getComputedStyle(e).display]})()")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,w,h,t in(('tab_h',1238,742,1),('tab_v',800,1280,1),('pc',1440,900,0)):
        c=b.new_context(viewport={'width':w,'height':h},screen={'width':w,'height':h},is_mobile=bool(t),has_touch=bool(t),locale='es-CL',service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','true');localStorage.setItem('biblia.nombre','\"Marta\"')")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200]))
        def ini(): g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2600); g.add_style_tag(content='.reg,.pr-cel,.ini,#instBar,.alb-toast{display:none!important}'); g.evaluate("[...document.querySelectorAll('[data-tab=vFavs]')].find(e=>e.offsetParent).click()"); g.wait_for_timeout(500)
        ini(); a=r(g); g.screenshot(path=f'/tmp/fl_{n}_0.png')
        def arr(x,y,X,Y):
            if t:
                s=c.new_cdp_session(g); T=lambda k,x,y:s.send('Input.dispatchTouchEvent',dict(type=k,touchPoints=[] if k=='touchEnd' else [dict(x=x,y=y)])); T('touchStart',x,y); [T('touchMove',x+(X-x)*i/8,y+(Y-y)*i/8) for i in range(1,9)]; T('touchEnd',X,Y)
            else: g.mouse.move(x,y); g.mouse.down(); g.mouse.move(X,Y,steps=8); g.mouse.up()
            g.wait_for_timeout(500)
        ab=lambda:g.evaluate("!document.querySelector('#flV').hidden")
        arr(a[0]+60,a[1]+28,200,h//2); m=r(g); print(n,'inicio',a,'movido',m,'abrió',ab()); g.screenshot(path=f'/tmp/fl_{n}_1.png')
        ini(); print('   recuerda',r(g)); arr(r(g)[0]+60,r(g)[1]+28,w-5,h-3); z=r(g); print('   al borde',z,'menú en',g.evaluate("Math.round([...document.querySelectorAll('nav')].filter(e=>e.offsetWidth).pop()?.getBoundingClientRect().top)"))
        (g.touchscreen.tap if t else g.mouse.click)(z[0]+70,z[1]+29); g.wait_for_timeout(500); print('   tocar abre',ab(),'escribiendo',g.evaluate("document.documentElement.classList.contains('fl-w')")); g.evaluate("flCierra()"); g.wait_for_timeout(300)
        g.evaluate("(()=>{const x=document.createElement('textarea');x.id='zz';x.style.cssText='position:fixed;top:200px;left:20px;z-index:999';document.body.appendChild(x);x.focus()})()"); g.wait_for_timeout(150); print('   al escribir',r(g)[3],end=' '); g.evaluate("zz.blur()"); g.wait_for_timeout(200); print('después',r(g)[3])
        z=r(g); arr(z[0]+z[2]//2,z[1]+28,a[0]+a[2]//2,a[1]+a[2]*0+29); print('   de vuelta a casa',r(g),g.evaluate("localStorage.getItem('biblia.flSitio')")); c.close()
    b.close()
