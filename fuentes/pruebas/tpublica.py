# tpublica.py: publicar, editar y borrar una noticia deja antes la ficha /sesion
import sys,json,hashlib,time; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
K='ABCDEFGHJK'; h=hashlib.sha256(K.encode()).hexdigest(); f=FS(); f.pon('/pub/'+h,dict(n='Marta',k='Dircom',on=1,u=1))
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':400,'height':860},service_workers='block'); f.en(c)
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+S('ntCod',K)); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.on('dialog',lambda d:d.accept())
    g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4000)
    g.evaluate("()=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='noticias';document.querySelector('#vMore').appendChild(x);x.click()}"); g.wait_for_timeout(1500)
    J=lambda s:g.evaluate("s=>{var e=document.querySelector(s);if(!e)return 'NO';for(var d=e.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))d.open=true;e.click();return 1}",s)
    g.evaluate("()=>document.querySelectorAll('details').forEach(d=>d.open=true)"); g.evaluate("()=>{ntT.value='Culto de prueba';ntX.value='Mensaje de prueba';[ntT,ntX].forEach(e=>e.dispatchEvent(new Event('input',{bubbles:true})))}")
    n0=len(f.log); print('publicar',J('[data-nt=pub]')); g.wait_for_timeout(1500)
    L=[x for x in f.log[n0:] if x[0]!='GET' and ('sesion' in x[1] or 'noticias/' in x[1])]; print(L); print('sesión correcta',f.D.get('/sesion/yo',{}).get('h',{}).get('stringValue')==h, '| noticias',[k for k in f.D if k.startswith('/noticias')])
    print('borrar',J('[data-nt=del]')); g.wait_for_timeout(1200); print('quedan',[k for k in f.D if k.startswith('/noticias')]); print('salir',J('[data-nt=salir]')); g.wait_for_timeout(900); print('sesión borrada','/sesion/yo' not in f.D); print('errores',er)
