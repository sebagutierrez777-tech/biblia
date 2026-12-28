import sys,json,datetime,time; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
hoy=datetime.date.today().isoformat(); f=FS(); T=int(time.time()*1000)
for i,(n,h) in enumerate((('Camila',6),('Matías',7),('Rosa Pérez',datetime.datetime.now().hour),('Benja',21))): f.pon(f'/grupos/HRSZ24/m/u{i}',dict(n=n,l='',d=0,u=T,a=json.dumps({'cad':{'d':hoy,'h':h}})))
f.pon('/oracion/a1',dict(n='Marcela',l='Osorno',t='Por la operación de mi papá este lunes.',c=T-9e7.__int__(),x=0,u='u9',pr=['u1'],am=[],gl=[],rep=[],ok=0)); f.pon('/oracion/a2',dict(n='Familia Soto',l='',t='Después de un año volvimos a sentarnos todos a la mesa.',c=T-int(2e8),x=0,u='u8',pr=['u1','u2'],am=[],gl=['u3'],rep=[],ok=1)); f.pon('/oracion/yo_1',dict(n='Sebastián',l='',t='Por mi examen de febrero.',c=T-1000,x=0,u='yo',pr=[],am=[],gl=[],rep=[],ok=0))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860},service_workers='block'); f.en(c)
    S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+S('rkPerfil',dict(n='Sebastián',l='Schilling')))
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('dialog',lambda d:d.accept()); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500); g.add_style_tag(content='.reg,.pr-cel{display:none!important}#main{overflow:visible!important}')
    g.evaluate("[...document.querySelectorAll('nav button')].find(b=>b.textContent.trim()==='Más').click()"); g.wait_for_timeout(700); g.locator('[data-mas=oracion]').first.click(); g.wait_for_timeout(1500); g.set_viewport_size({'width':400,'height':1650}); g.wait_for_timeout(300); g.screenshot(path='/tmp/v1/c1.png')
    g.click('[data-cih="15"]'); g.wait_for_timeout(900); g.click('[data-orv=r]'); g.wait_for_timeout(900); g.screenshot(path='/tmp/v1/c2.png'); print(f.D['/grupos/HRSZ24/m/yo']['a'], '/grupos/HRSZ24' in f.D)
    g.click('[data-orv=p]'); g.wait_for_timeout(500); g.click('[data-orok]'); g.wait_for_timeout(900); print('en respondió',g.locator('.cm-c').count()); g.click('[data-cih="15"]'); g.wait_for_timeout(900); print(f.D['/grupos/HRSZ24/m/yo']['a']); g.click('[data-cih="21"]'); g.wait_for_timeout(700); print(g.locator('#toast').inner_text(), f.D['/grupos/HRSZ24/m/yo']['a']); g.screenshot(path='/tmp/v1/c3.png')
from PIL import Image
o=Image.new('RGB',(1220,1650)); [o.paste(Image.open(f'/tmp/v1/c{i}.png').convert('RGB'),(410*(i-1),0)) for i in (1,2,3)]; o.save('/tmp/v1/c.png')
