from playwright.sync_api import sync_playwright
out='/tmp/v1/'
VOZ="""window.__h=[];class U{constructor(t){this.text=t}};window.SpeechSynthesisUtterance=U;Object.defineProperty(window,'speechSynthesis',{value:{getVoices:()=>[{lang:'es-US',voiceURI:'x',name:'Voz',localService:true}],speak(u){__h.push(u.text);this.t=setTimeout(()=>u.onend&&u.onend(),window.__ms||1500)},cancel(){clearTimeout(this.t)}}});"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    def ctx(w,h,touch=True,modo='',voz=True):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=1.5 if touch else 1,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','true');"+(VOZ if voz else ''))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500)
        g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'); return c,g
    def cap(g,q):
        g.evaluate("(q)=>{document.querySelector('nav button[data-tab=vRead]').click()}",q); g.wait_for_timeout(700)
    for n,(w,h,t) in {'v':(400,860,True),'h':(860,400,True),'t':(1024,768,True),'pc':(1440,860,False)}.items():
        c,g=ctx(w,h,t); cap(g,''); g.wait_for_timeout(500)
        g.evaluate("document.querySelector('#btnCine').click()"); g.wait_for_timeout(1300); g.screenshot(path=out+f'c_{n}1.png')
        g.wait_for_timeout(4200); g.screenshot(path=out+f'c_{n}2.png'); print(n,g.inner_text('.cn-s small'),'|',g.evaluate("CI=document.querySelectorAll('.cn-e').length"), g.evaluate("__h.length"))
        if n=='v':
            g.evaluate("window.__ms=60"); g.wait_for_timeout(9000); print('pasó de capítulo:',g.inner_text('.cn-s small'))
            g.evaluate("window.__ms=9000"); g.click('[data-cn="0"]'); g.wait_for_timeout(300); print('pausa:',g.get_attribute('.cn-p','aria-label')); g.click('[data-cn="1"]'); g.wait_for_timeout(300); print('sig:',g.inner_text('.cn-s small'))
            g.go_back(); g.wait_for_timeout(600); print('atrás → cine abierto:',g.locator('.gz').count(),'| leer:',g.evaluate("document.querySelector('.view.on').id"), g.evaluate("document.querySelector('#player').hidden")); g.screenshot(path=out+'c_v3.png')
        c.close()
    c,g=ctx(400,860); 
    c.close(); b.close()
