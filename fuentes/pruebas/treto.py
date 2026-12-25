import sys,json,datetime; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
hoy=datetime.date.today().isoformat(); f=FS(); f.pon('/grupos/ABCD',dict(nm='Jóvenes Schilling',bk=42,o='otro',c=1)); f.pon('/grupos/ABCD/m/otro',dict(n='Camila',l='',d=3,u=1,a=json.dumps({'rt':{'d':hoy,'r':'11101','s':8}}))); f.pon('/grupos/ABCD/m/yo',dict(n='Sebastián',l='',d=5,u=1,a=json.dumps({'x1':{'n':3}}))); f.pon('/grupos/ABCD/x/x1',dict(ty='reto',t='21 días de oración',d='',c=1766600000000,u='otro',k='orar',n=21))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860},service_workers='block',accept_downloads=True); f.en(c)
    S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
    c.add_init_script("if(!localStorage.getItem('biblia.reto')){localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+S('rkPerfil',dict(n='Sebastián',l='Schilling'))+S('grupos',[dict(c='ABCD',n='Jóvenes Schilling',b=42)])+S('reto',dict(d=hoy,res=[1,1,0,1,1],sel=None,fin=1))+"}")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500); g.add_style_tag(content='.reg,.pr-cel{display:none!important}')
    g.evaluate("[...document.querySelectorAll('nav button')].find(b=>b.textContent.trim()==='Más').click()"); g.wait_for_timeout(700)
    print(g.evaluate("Object.keys(localStorage).filter(k=>/rk|perfil/i.test(k)).map(k=>k+'='+localStorage[k].slice(0,80)).join(' | ')"))
    g.locator('[data-mas=juegos]').first.click(); g.wait_for_timeout(900); g.locator('[data-mas=reto]').first.click(); g.wait_for_timeout(1500); g.screenshot(path='/tmp/v1/rt1.png')
    r0=g.evaluate("localStorage['biblia.premios']||''")
    with g.expect_download(timeout=15000) as d: g.click('[data-rthi]')
    d.value.save_as('/tmp/v1/rt.jpg')
    if g.locator('[data-rtgr]').count(): g.click('[data-rtgr]'); g.wait_for_timeout(900); g.screenshot(path='/tmp/v1/rt2.png'); print(f.D['/grupos/ABCD/m/yo'])
    print('racha igual',r0==g.evaluate("localStorage['biblia.premios']||''"))
    g.evaluate("[...document.querySelectorAll('nav button')].find(b=>b.textContent.trim()==='Más').click()"); g.wait_for_timeout(500); g.locator('[data-mas=oracion]').first.click(); g.wait_for_timeout(900); g.screenshot(path='/tmp/v1/rt4.png'); g.locator('[data-mas=grupos]').first.click(); g.wait_for_timeout(800); g.locator('[data-grv]').first.click(); g.wait_for_timeout(1000); g.locator('[data-rtbien]').first.click(); g.wait_for_timeout(500); g.screenshot(path='/tmp/v1/rt3.png',full_page=True); print([k for k in f.D if '/f/' in k])
