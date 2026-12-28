# juega de verdad los cuatro juegos de un telefono y los dos nuevos en vivo; saca fotos en /tmp/v1/duo_*
import sys; from playwright.sync_api import sync_playwright
Q=sys.argv[1:] or ['red','mana','estadio','primero']
TOCA="""([k,fx,fy])=>{var c=document.querySelector('#d2C');if(!c)return;var r=c.getBoundingClientRect(),h=r.height/2,x=fx*r.width,y=k?h-fy*h:h+fy*h;if(k)x=r.width-x;['pointerdown','pointerup'].forEach(t=>c.dispatchEvent(new PointerEvent(t,{bubbles:true,clientX:r.x+x,clientY:r.y+y,pointerId:5+k,isPrimary:true,buttons:1})))}"""
AUTO="""(j)=>{window.__A=setInterval(()=>{var d=window.__d2,T=%s;if(!d)return;
 if(j=='red'&&d.T){var q=Math.min(d.fase,1-d.fase)*d.T;if(q<.05&&!window.__h){window.__h=1;T([0,.85,.85]);if(Math.random()<.45)T([1,.85,.85])}if(q>.2)window.__h=0}
 if(j=='mana'&&d.M)d.M.forEach((m,k)=>{var o=m.O.filter(o=>!o.z&&o.y>0&&o.k!='m').sort((a,b)=>b.y-a.y)[0];if(o&&Math.random()<(k?.05:.5))m.tx=o.x});
 if(j=='estadio'&&d.C)d.C.forEach((a,k)=>{var o=d.O.find((o,i)=>!a.h[i]);if(o&&a.y<=0&&o.x-a.x<a.v*.22+.35&&o.x>a.x&&Math.random()<(k?.35:.9))T([k,.5,.5])});
},16)}"""%TOCA
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=swiftshader','--autoplay-policy=no-user-gesture-required'])
    W,H=(820,1180) if 'tablet' in Q else (1366,768) if 'pc' in Q else (390,844); Q=[q for q in Q if q not in('tablet','pc')]
    c=b.new_context(viewport={'width':W,'height':H},has_touch=W<1000,is_mobile=W<1000,device_scale_factor=1.5,service_workers='block'); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.duNombre','\"Sebastián\"');localStorage.setItem('biblia.dosNom','[\"Sebastián\",\"Verena\"]')")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
    g.evaluate("()=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='dos';document.querySelector('#vMore').appendChild(x);x.click()}"); g.wait_for_timeout(1500); g.screenshot(path='/tmp/v1/duo_menu.png')
    for j in Q:
        g.evaluate("window.__d2=null;window.__h=0"); g.click(f'[data-dosg={j}]'); g.wait_for_timeout(1300); g.screenshot(path=f'/tmp/v1/duo_{j}0.png'); g.evaluate(AUTO,j) if j!='primero' else 0
        for i in range(90):
            g.wait_for_timeout(1000)
            if j=='primero':
                if i==4: g.screenshot(path='/tmp/v1/duo_primero1.png')
                g.evaluate("()=>{var k=Math.random()<.6?0:1,B=[...document.querySelectorAll('[data-pk=\"'+k+'\"] [data-pt]:not([disabled])')];B.length&&B[Math.floor(Math.random()*B.length)].dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}")
                if i in(5,6,7): g.wait_for_timeout(200); g.screenshot(path=f'/tmp/v1/duo_primero{i-3}.png')
            elif i in(5,14): g.screenshot(path=f'/tmp/v1/duo_{j}{1 if i==5 else 2}.png')
            if g.locator('.du-res').count(): break
        g.evaluate("clearInterval(window.__A)"); g.wait_for_timeout(300); print(j,i,'s',g.inner_text('.du-res').replace('\n',' ') if g.locator('.du-res').count() else 'NO TERMINA'); g.screenshot(path=f'/tmp/v1/duo_{j}f.png')
        if g.locator('[data-dosmenu]').count(): g.click('[data-dosmenu]'); g.wait_for_timeout(600); print('  vuelve',g.locator('[data-dosg]').count(),g.locator('#gzSh').count())
