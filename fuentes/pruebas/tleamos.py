import sys,json,datetime,time; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
from PIL import Image
f=FS(); T=int(time.time()*1000); C='ABC234'
f.pon(f'/grupos/{C}',dict(nm='Jóvenes Schilling',bk=40,o='yo',c=T))
for i,n in enumerate(('Camila','Benjamín Alarcón','Matías')): f.pon(f'/grupos/{C}/m/u{i}',dict(n=n,l='Osorno',d=0,u=T))
f.pon(f'/grupos/{C}/m/yo',dict(n='Sebastián',l='Schilling',d=0,u=T,a=json.dumps({'cad':{'d':'x','h':1}})))
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(w,uid='yo',n='Sebastián',modo=''):
        c=b.new_context(viewport={'width':w,'height':900},service_workers='block'); f.en(c)
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid=uid,id='t',rt='r',exp=9e15))+S('rkPerfil',dict(n=n,l='Schilling'))+S('grupos',[dict(c=C,n='Jóvenes Schilling',b=40)]))
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.on('dialog',lambda d:d.accept()); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}#main{overflow:visible!important}')
        if modo: g.evaluate("document.documentElement.dataset.modo='noche'")
        g.evaluate("document.querySelector('nav button[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.evaluate("(()=>{var x=document.createElement('button');x.dataset.mas='grupos';document.querySelector('#vMore').appendChild(x);x.click()})()"); g.wait_for_timeout(500); g.click('[data-grv]'); g.wait_for_timeout(900); return g
    def foto(g,n): g.set_viewport_size({'width':g.viewport_size['width'],'height':1750}); g.wait_for_timeout(500); g.screenshot(path=f'/tmp/v1/{n}.png')
    g=abre(390); foto(g,'l1'); g.click('[data-ljc]'); g.click('[data-ljp="2"]'); g.select_option('#ljB','40'); g.wait_for_timeout(200); foto(g,'l2'); g.click('[data-ljp="1"]'); g.click('#ljOk'); g.wait_for_timeout(700)
    k=[x for x in f.D if '/x/' in x][0]; print(f.D[k]); id=k.split('/')[-1]
    f.D[k]['d']['stringValue']=f.D[k]['d']['stringValue'].replace(datetime.date.today().isoformat(),(datetime.date.today()-datetime.timedelta(days=4)).isoformat())
    for u,n,t in (('u0',5,'Que uno puede estar ocupado con cosas de Dios y no estar con Él.'),('u1',2,''),('u2',4,'')): f.D[f'/grupos/{C}/m/{u}']['a']={'stringValue':json.dumps({id:dict(n=n,l='',s=1,p={'5':t} if t else {})})}
    g=abre(390); g.wait_for_timeout(500); foto(g,'l3'); print(g.inner_text('.lj-t'))
    for i in range(5): g.click('[data-ljy]'); g.wait_for_timeout(500)
    g.wait_for_timeout(900); g.fill('#ljT','Quiero partir el día orando antes de mirar el teléfono.'); g.click('[data-ljr]'); g.wait_for_timeout(900); foto(g,'l4'); print(f.D[f'/grupos/{C}/m/yo']); print(g.inner_text('.lj-t'))
    g.click('[data-ljz]'); g.wait_for_timeout(500); print('desmarca',g.inner_text('.lj-t')); g.click('[data-ljl]'); g.wait_for_timeout(900); print('leer →',g.evaluate("document.querySelector('.view.on').id+' '+document.querySelector('#vRead h1,#vRead h2').textContent"))
    g=abre(390,'u1','Benjamín Alarcón','noche'); foto(g,'l5'); print('miembro crea?',g.locator('[data-ljc]').count(),g.locator('.gr-del').count())
W=Image.new('RGB',(1960,1750)); [W.paste(Image.open(f'/tmp/v1/l{i}.png').convert('RGB'),(392*(i-1),0)) for i in range(1,6)]; W.save('/tmp/v1/l.png')
