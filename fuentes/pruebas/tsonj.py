# abre cada juego, lo toca y cuenta cuantos sonidos salen de verdad; revisa boton de silencio
from playwright.sync_api import sync_playwright
IN="""localStorage.setItem('biblia.bienvenidaVista','1');window.__o=0;window.__E=[];['OscillatorNode','AudioBufferSourceNode'].forEach(k=>{var P=window[k].prototype,f=P.start;P.start=function(){window.__o++;return f.apply(this,arguments)}})"""
J=[('p',['pizza','pares','arca','misiones','torre','jonas','muros','pesca','rebano','cedro','arpa']),('a',['escena','trio','hecho','sopa','parejas','quien','puzzle','trivia','memo']),('e',['armapizza','carretera','persecucion','ruta','crono','donde','libros','genea']),('p',['reto','dos'])]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); c=b.new_context(viewport={'width':390,'height':844},has_touch=True,service_workers='block'); c.add_init_script(IN); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
    def menu():
        g.click('nav [data-tab=vMore]',force=True); g.wait_for_timeout(250)
        if g.query_selector('.gz-x'): pass
        g.evaluate("document.querySelector('#vMore [data-mas=juegos]')&&document.querySelector('#vMore [data-mas=juegos]').click()"); g.wait_for_timeout(500)
    for n,L in J:
        for k in L:
            menu(); g.evaluate("n=>{var b=document.querySelector('[data-jn='+n+']');b&&b.click()}",n); g.wait_for_timeout(300)
            if not g.query_selector(f'#vMore [data-mas={k}]'): print(k,'NO ESTA'); continue
            g.evaluate("window.__o=0"); g.evaluate("k=>document.querySelector('#vMore [data-mas='+k+']').click()",k); g.wait_for_timeout(1300); a=g.evaluate('__o')
            g.evaluate("""()=>{var b=document.querySelector('[data-gmgo],[data-dosg],[data-dos]')||[...document.querySelectorAll('#vMore button')].find(x=>/^(¡?Jugar|Empezar|Comenzar)/.test(x.textContent.trim()));b&&(b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})),b.click())}"""); g.wait_for_timeout(500)
            m=g.evaluate('__o')
            for i in range(5):
                g.evaluate("""i=>{var q=[...document.querySelectorAll('#vMore .tv-b:not([disabled]),#vMore .ej-o button,#vMore .mm-c,#vMore .mj-c,#vMore canvas,#vMore .pz-c')].filter(x=>x.offsetParent);var x=q[i%Math.max(1,q.length)];if(x){var r=x.getBoundingClientRect(),o={bubbles:true,clientX:r.x+r.width/2,clientY:r.y+r.height*.7,pointerId:1};x.dispatchEvent(new PointerEvent('pointerdown',o));x.dispatchEvent(new PointerEvent('pointerup',o));x.click&&x.click()}}""",i); g.wait_for_timeout(350)
            print(k,'sonidos:',g.evaluate('__o'),'| boton',bool(g.query_selector('[data-sj]')),'| ancho',g.evaluate("(()=>{var h=document.querySelector('#vMore .mas-h');return h?h.offsetHeight+'/'+(h.scrollWidth-h.clientWidth):''})()"))
            if k in('trio','jonas','reto'): g.screenshot(path=f'/tmp/v1/so_{k}.png')
    menu(); g.evaluate("document.querySelector('#vMore [data-mas=reto]').click()"); g.wait_for_timeout(500); g.evaluate("document.querySelector('[data-sj]').click()"); g.wait_for_timeout(300); g.evaluate('__o=0'); g.wait_for_timeout(1500); print('silencio:',g.evaluate('__o'))
