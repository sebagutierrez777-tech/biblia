# tes.py cap ver libroIdx [modo] : abre un estudio y saca foto
import sys
from playwright.sync_api import sync_playwright
b,cc,v=map(int,sys.argv[1:4]); modo=sys.argv[4] if len(sys.argv)>4 else 'dia'
with sync_playwright() as p:
    n=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=n.new_context(viewport={'width':390,'height':1500},is_mobile=True,has_touch=True,service_workers='block')
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','1');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.modo','\"%s\"');document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.reg,.reg,.pr-cel{display:none!important}';document.head.append(s)})"%modo)
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3000)
    g.fill('#q','x') if False else None
    B=g.evaluate("fetch('meta.json').then(r=>r.json()).then(m=>m.books.map(b=>b[0]))"); g.locator('nav button:has-text("Buscar")').tap(); g.fill('#q',f'{B[b]} {cc}:{v}'); g.keyboard.press('Enter'); g.wait_for_timeout(1500)
    g.locator(f'#vRead .v').nth(v-1).tap(); g.wait_for_timeout(500); g.locator('#actions button:has-text("Estudiar")').first.tap(); g.wait_for_timeout(2500); print(g.locator('.es-lab').all_inner_texts()[:4]); 
    if g.locator('.es-pan').count(): g.locator('.es-pan summary').tap(); g.wait_for_timeout(300)
    g.screenshot(path='/tmp/pv/es1.png')
    if g.locator('.es-pan').count(): g.locator('.es-pan button').nth(1).tap(); g.wait_for_timeout(1500); print(g.locator('#estRef').inner_text(),g.locator('.es-lab').all_inner_texts()[:3])
