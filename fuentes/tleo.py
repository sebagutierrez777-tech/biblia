from playwright.sync_api import sync_playwright
src=open('/home/claude/b3/tplan.py').read(); ini=src[src.index('    c.add_init_script("""'):src.index('    g=c.new_page()')].replace('"%s"','"dia"').replace('%modo','')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':800},service_workers='block',is_mobile=True,has_touch=True)
    exec(ini.replace('    c.add','c.add',1).strip())
    def abre():
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.pr-cel,.intro-bg,.reg-bg,.reg{display:none!important}';document.head.append(s)});if(!localStorage.getItem('biblia.pos'))localStorage.setItem('biblia.pos',JSON.stringify({v:'rvr1960',b:41,c:22}))")
        g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500); return g
    st=lambda g: g.evaluate("()=>[document.querySelector('.view.on').id,document.getElementById('refLabel').textContent,Math.round(document.getElementById('main').scrollTop),localStorage.getItem('biblia.leo')]")
    nav=lambda t: (g.locator(f'nav button:has-text("{t}")').tap(),g.wait_for_timeout(1900))
    g=abre(); print('inicio',st(g)); nav('Leer'); 
    g.evaluate("()=>{const n=document.querySelector('.v[data-i=\"27\"]'),m=document.getElementById('main');m.scrollTop+=n.getBoundingClientRect().top-m.getBoundingClientRect().top-5}"); g.wait_for_timeout(1200); print('leo v28',st(g))
    for i in range(3): nav('Inicio'); print('  tarjeta',g.locator('.cont .nm').inner_text()); nav('Leer'); print('  vuelve',st(g))
    g.close(); g=abre(); nav('Leer') if st(g)[0]!='vRead' else 0; print('reabre',st(g)); g.screenshot(path='/tmp/pv/leo1.png')
    g.evaluate("document.getElementById('refLabel').closest('button').click()"); g.wait_for_timeout(600); print('hoja',g.locator('.bk-seguir b').inner_text()); g.screenshot(path='/tmp/pv/leo2.png'); g.locator('.bk-seguir').tap(); g.wait_for_timeout(500); print('cierra',st(g))
    g.evaluate("document.getElementById('fabNext').click()"); g.wait_for_timeout(1500); print('sig cap',st(g)); g.evaluate("document.getElementById('main').scrollTop=900"); g.wait_for_timeout(1200)
    nav('Inicio'); print('chips',g.locator('.rec').inner_text().replace('\n',' ')); g.locator('.rec .chip').first.tap(); g.wait_for_timeout(2000); print('chip',st(g))
    g.evaluate("document.getElementById('btnVer').click()"); g.wait_for_timeout(500); g.locator('#vrBody button[data-v]').nth(1).tap(); g.wait_for_timeout(3000); print('otra versión',st(g))
