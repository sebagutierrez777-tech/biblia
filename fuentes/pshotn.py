from playwright.sync_api import sync_playwright
src=open('/home/claude/b3/tplan.py').read(); ini=src[src.index('    c.add_init_script("""'):src.index('    g=c.new_page()')].replace('"%s"','"noche"').replace('%modo','')
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':800},service_workers='block',is_mobile=True,has_touch=True)
    exec(ini.replace('    c.add','c.add',1).strip())
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.reg,.pr-cel{display:none!important}';document.head.appendChild(s)})")
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3000); L=[]
    def f(n): g.wait_for_timeout(900); g.screenshot(path=f'/tmp/v1/p_{n}.png'); L.append(n)
    print(g.evaluate("()=>[...document.querySelectorAll('nav button')].map(x=>x.textContent.trim())"))
    ir=lambda i:(g.evaluate("i=>{const e=document.querySelector('#vMore [data-mas=\"'+i+'\"]');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));e.click()}",i),g.wait_for_timeout(700))
    g.locator('nav button:has-text("Más")').tap(); g.wait_for_timeout(600); print(g.evaluate("()=>[...document.querySelectorAll('#vMore [data-mas]')].map(x=>x.dataset.mas+':'+x.textContent.trim().slice(0,28))"))
    ir('juegos'); ir('duelo'); print('DUELO',g.evaluate("()=>document.querySelector('#vMore').innerText").replace(chr(10),' | ')[:1800]); g.evaluate("document.getElementById('main').scrollTop=420"); f('d2'); g.evaluate("history.back()"); g.wait_for_timeout(700); g.evaluate("history.back()"); g.wait_for_timeout(700); ir('oracion'); f('o1'); print('ORA',g.evaluate("()=>document.querySelector('#vMore').innerText").replace(chr(10),' | ')[:2600]); g.evaluate("document.getElementById('main').scrollTop=700"); f('o2'); g.evaluate("document.getElementById('main').scrollTop=1400"); f('o3')
    W=Image.new('RGB',(400*len(L),800))
    for i,n in enumerate(L): W.paste(Image.open(f'/tmp/v1/p_{n}.png').convert('RGB'),(400*i,0))
    W.save('/tmp/v1/hoy.png')
