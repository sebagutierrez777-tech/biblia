# ranking reiniciado: los récords viejos no cuentan; un juego nuevo sí
import sys,json; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
f=FS(); f.pon('/jugadores/viejo',dict(n='Rosa',l='Osorno',t=900,rep=[])); f.pon('/semanas/T2027/jugadores/otra',dict(n='Benja',l='Temuco',s=40,rep=[]))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':390,'height':844},service_workers='block'); f.en(c)
    S=lambda k,v:f"localStorage.getItem('biblia.{k}')||localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+S('rkPerfil',dict(n='Sebas',l='Schilling'))+S('juegos',{'trivia':500,'memoria':200}))
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    def abre():
        g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500); g.evaluate("()=>{document.querySelector('nav [data-tab=vMore]').click();const b=document.createElement('button');b.dataset.mas='ranking';document.getElementById('vMore').appendChild(b);b.click()}"); g.wait_for_timeout(1200); g.click('[data-rk=tot]'); g.wait_for_timeout(1500)
        print(g.inner_text('#rkYo'),'|',g.inner_text('#rkList').replace('\n',' / ')[:200])
    abre(); g.evaluate("localStorage.setItem('biblia.jTemp',JSON.stringify({w:'T2027',b:{trivia:70}}))"); abre(); g.screenshot(path='/tmp/v1/rk.png')
    g.locator('.rk-l li').nth(1).click(); g.wait_for_timeout(1200); print('perfil:',g.inner_text('#pfBg').replace('\n',' / ')[:200]); print({k:v for k,v in f.D.items() if 'yo' in k}); print('récord propio intacto:',g.evaluate("localStorage.getItem('biblia.juegos')"))
