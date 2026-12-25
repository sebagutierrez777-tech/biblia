import sys
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for modo in ('dia','noche'):
        c=b.new_context(viewport={'width':1366,'height':768},service_workers='block')
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','1');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.modo','\"%s\"');document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.pr-cel{display:none!important}';document.head.append(s)})"%modo)
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500); sh=[]
        def f(): q=f'/tmp/pv/f{len(sh)}.png'; g.screenshot(path=q); sh.append(q)
        g.locator('nav button:has-text("Leer")').click(); g.wait_for_timeout(500); f(); g.keyboard.press('Control+k'); g.wait_for_timeout(1500); f()
        for q in ['lavatorio de pies','mujer del pozo','no temas','Jn 3 16','david','getsemani','gracia','trivia','xqzw','salmo 23','1 Co 13 4','Sal. 23.4','sopa','mapas','1 juan 4','romanos 8','el hijo prodigo'] if modo=='dia' else ['mujer del pozo']:
            g.fill('#flQ',q); g.wait_for_timeout(700); print(modo,q,'=>',[' / '.join(x.split('\n')[:3])[:70] for x in g.locator('.fl-r').all_inner_texts()]); 
            if q in('lavatorio de pies','mujer del pozo','david','no temas'): g.wait_for_timeout(500); f()
        if modo=='dia':
            g.fill('#flQ','mujer del pozo'); g.wait_for_timeout(500); g.keyboard.press('ArrowDown'); g.keyboard.press('ArrowUp'); g.keyboard.press('Enter'); g.wait_for_timeout(1000); print('enter',g.locator('header button').first.inner_text(),g.evaluate("document.getElementById('flV').hidden")); 
            g.keyboard.press('Control+k'); g.fill('#flQ','pentecostes'); g.wait_for_timeout(500); g.locator('.fl-r:has-text("Diccionario")').first.click(); g.wait_for_timeout(1200); print('dic',g.evaluate("document.querySelector('.view.on h2').textContent")); f(); g.keyboard.press('Control+k'); g.wait_for_timeout(300); f(); g.keyboard.press('Escape'); print('cerrado',g.evaluate("document.getElementById('flV').hidden"))
        I=[Image.open(q).convert('RGB').resize((910,512)) for q in sh]; o=Image.new('RGB',(1830,(len(I)+1)//2*520)); [o.paste(i,(k%2*920,k//2*520)) for k,i in enumerate(I)]; o.save(f'/tmp/pv/fl_{modo}.png'); c.close()
    c=b.new_context(viewport={'width':390,'height':800},is_mobile=True,has_touch=True,service_workers='block'); g=c.new_page(); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); print('telefono visible',g.locator('#flP').is_visible())
    for w,h in ((820,1180),(1180,820),(768,1024)):
        c=b.new_context(viewport={'width':w,'height':h},screen={'width':w,'height':h},is_mobile=True,has_touch=True,service_workers='block'); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.pr-cel{display:none!important}';document.head.append(s)})"); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3000); g.locator('nav button:has-text("Leer")').tap(); g.wait_for_timeout(400); print('tablet',w,g.locator('#flP').is_visible()); g.screenshot(path=f'/tmp/pv/ta{w}.png'); g.locator('#flP .a').tap(); g.fill('#flQ','mujer del pozo'); g.wait_for_timeout(2500); g.screenshot(path=f'/tmp/pv/tb{w}.png'); g.locator('.fl-r').nth(1).tap(); g.wait_for_timeout(1000); print(g.locator('header button').first.inner_text())
    c=b.new_context(viewport={'width':850,'height':390},screen={'width':850,'height':390},is_mobile=True,has_touch=True,service_workers='block'); g=c.new_page(); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); print('telefono acostado',g.locator('#flP').is_visible())
    I=[Image.open(f'/tmp/pv/{q}.png').convert('RGB') for q in ('ta820','tb820','ta1180','tb1180')]; o=Image.new('RGB',(4040,1190)); x=0
    for i in I: o.paste(i,(x,0)); x+=i.width+10
    o.resize((2020,595)).save('/tmp/pv/tab.png')
