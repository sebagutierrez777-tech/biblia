# prueba de Atrás: guarda la altura, entra y vuelve (flecha y botón del teléfono)
import re
from playwright.sync_api import sync_playwright
src=open('/home/claude/b3/tplan.py').read(); ini=src[src.index('    c.add_init_script("""'):src.index('    g=c.new_page()')].replace('"%s"','"dia"').replace('%modo','')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':800},service_workers='block',is_mobile=True,has_touch=True)
    exec(ini.replace('    c.add','c.add',1).strip())
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.reg,.reg,.pr-cel{display:none!important}';document.head.append(s)})")
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(3500)
    st=lambda: g.evaluate("()=>[document.querySelector('.view.on').id,(document.querySelector('.view.on h2')||{}).textContent,Math.round(document.getElementById('main').scrollTop),document.getElementById('exitAsk').hidden?'':'SALIR']")
    baja=lambda y: (g.evaluate(f"document.getElementById('main').scrollTop={y}"),g.wait_for_timeout(120))
    nav=lambda t: (g.locator(f'nav button:has-text("{t}")').tap(),g.wait_for_timeout(500))
    def tap(s): g.locator('.view.on '+s).first.tap(); g.wait_for_timeout(900)
    def tapjs(s): g.evaluate("s=>{const e=[...document.querySelectorAll('.view.on '+s)].find(x=>{const r=x.getBoundingClientRect();return r.top>90&&r.bottom<700})||document.querySelector('.view.on '+s);e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));e.click()}",s); g.wait_for_timeout(900)
    def atras(): g.evaluate("history.back()"); g.wait_for_timeout(1300)
    def flecha(): g.evaluate("document.querySelector('#vMore .mas-h .icon').click()"); g.wait_for_timeout(1300)
    nav('Más'); baja(500); a=st()
    ids=g.evaluate("()=>[...document.querySelectorAll('#vMore [data-mas]')].map(x=>x.dataset.mas)"); mal=0
    for k,i in enumerate(ids):
        g.evaluate("i=>{const e=document.querySelector('#vMore [data-mas=\"'+i+'\"]');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));e.click()}",i); g.wait_for_timeout(700); m=st()
        (atras if k%2 or i=='cmp' else flecha)(); f=st()
        if f[:3]!=a[:3]: mal+=1; print('MAL',i,m,f)
    print('secciones',len(ids),'mal',mal)
    # juegos: bajar, entrar y volver
    g.evaluate("document.querySelector('#vMore [data-mas=\"juegos\"]').click()"); g.wait_for_timeout(700); baja(400); a=st()
    for i in g.evaluate("()=>[...document.querySelectorAll('#vMore .g-it[data-mas],#vMore button[data-mas]:not(.icon)')].map(x=>x.dataset.mas)")[:40]:
        g.evaluate("i=>{const e=document.querySelector('#vMore button[data-mas=\"'+i+'\"]:not(.icon)');e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));e.click()}",i); g.wait_for_timeout(500); m=st(); atras(); f=st()
        if f[:3]!=a[:3]: print('MAL juego',i,m,f)
    atras(); print('juegos->Más',st())
    # diccionario -> versículo -> volver
    for sec,sel in (('dic','.chip[data-b]'),('nec','.chip[data-b]'),('resumen','[data-rs]:not(.icon)'),('historia','.chip[data-b]')):
        g.evaluate("i=>document.querySelector('#vMore [data-mas=\"'+i+'\"]').click()",sec); g.wait_for_timeout(1200)
        g.evaluate("()=>{const d=[...document.querySelectorAll('#vMore details')];if(d[6]){d[6].open=true}}"); g.wait_for_timeout(300); baja(420); a=st(); 
        if g.locator('#vMore '+sel).count(): tapjs(sel); m=st(); atras(); print(sec,a,'->',m,'->',st())
        else: print(sec,'sin',sel)
        atras(); print('   y a',st())
    # buscar -> resultado -> volver
    nav('Buscar'); g.fill('#q','amor'); g.keyboard.press('Enter'); g.wait_for_timeout(2500); baja(900); a=st(); g.evaluate("()=>{const e=[...document.querySelectorAll('#vSearch .hit, #vSearch [data-hb], #vSearch [data-i], #vSearch [data-b]')].find(x=>{const r=x.getBoundingClientRect();return r.top>150&&r.bottom<700});e&&(e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})),e.click())}"); g.wait_for_timeout(1200); m=st(); atras(); print('buscar',a,m,st())
    # inicio -> algo -> volver
    nav('Inicio'); baja(700); a=st(); tapjs('[data-b]'); m=st(); atras(); print('inicio',a,m,st())
    nav('Leer'); atras(); print('leer',st())
    b.close()
