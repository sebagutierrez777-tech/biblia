# hojas de contacto en tablet: carga, bienvenida y pantallas principales
from playwright.sync_api import sync_playwright
from PIL import Image
T={'v':(800,1280),'h':(1280,800),'c':(600,960)}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,(w,h) in T.items():
        c=b.new_context(viewport={'width':w,'height':h},is_mobile=True,has_touch=True,locale='es-CL'); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:100])); F=[]
        def s(k): f=f'/tmp/v1/tb_{n}_{k}.jpg'; g.screenshot(path=f,type='jpeg',quality=80); F.append(f)
        g.goto('http://localhost:8861/',wait_until='commit'); g.wait_for_timeout(2300); s('carga'); g.wait_for_timeout(1700); s('bien')
        g.evaluate("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','\"Marta\"')"); g.goto('http://localhost:8861/'); g.wait_for_timeout(4500)
        lim="document.querySelectorAll('.reg,.pr-cel,.inst,#instBar').forEach(e=>e.remove())"
        g.evaluate(lim); s('libros')
        g.evaluate("(document.querySelector('.sheet.on [data-close]')||document.querySelector('[data-close]')).click()"); g.wait_for_timeout(700); s('leer')
        for t in('vFavs','vMore'):
            g.evaluate("t=>{const x=[...document.querySelectorAll('[data-tab='+t+']')].find(e=>e.offsetParent);x&&x.click()}",t); g.wait_for_timeout(1500); g.evaluate(lim); s(t)
        for k in('juegos','grupos','mapas'):
            ok=g.evaluate("k=>{const x=document.querySelector('[data-more=\"'+k+'\"],[data-m=\"'+k+'\"],[data-sub=\"'+k+'\"]');if(x){x.click();return 1}return 0}",k); g.wait_for_timeout(1500); g.evaluate(lim); s(k); print(n,k,ok,end=' ')
        print(g.evaluate("[document.documentElement.scrollWidth,innerWidth]"),er)
        k=300 if h>w else 480; I=[Image.open(f) for f in F]; I=[i.resize((k,int(i.height*k/i.width))) for i in I]; cols=5 if h>w else 3; H=I[0].height; W=Image.new('RGB',(cols*(k+8),((len(I)-1)//cols+1)*(H+8)),'#888')
        for j,i in enumerate(I): W.paste(i,((j%cols)*(k+8),(j//cols)*(H+8)))
        W.save(f'/tmp/v1/tablet_{n}.jpg',quality=88)
