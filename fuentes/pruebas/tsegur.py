# tsegur.py: base de datos hostil. Cada texto y cada número trae código; nada debe ejecutarse ni entrar como etiqueta.
import sys,json,time,datetime; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
sinCSP='--sincsp' in sys.argv
X='"\'><img src=zz onerror="window.__x=(window.__x||0)+1"><b class=zz>'; T=int(time.time()*1000); hoy=datetime.date.today(); H=hoy.isoformat()
iso=hoy.isocalendar(); S=f'{iso[0]}-S{iso[1]:02d}'
def base(tn):   # tn: valor hostil para los campos numericos
    f=FS(); N=tn
    pj=dict(n=X,l=X,b=X,f=X,pk='v',pr=X,pt=X,hc='11111',lk=[X],rep=[],t=N,s=N)
    for i in range(3):
        f.pon(f'/jugadores/u{i}',pj); f.pon(f'/semanas/{S}/jugadores/u{i}',pj); f.pon(f'/semanas/T2027/jugadores/u{i}',pj)
    for i,ok in enumerate((0,1)): f.pon(f'/oracion/o{i}',dict(n=X,l=X,t=X,c=T-1000,x=0,u=X,pr=[X],am=[],gl=[],rep=[],ok=ok))
    A={'x1':dict(n=N,s=X,l=X,m=X),'x2':dict(v=X),'x3':dict(ok=1,r=X),'x4':dict(h=X,n=X,l=X,s=X),'x5':dict(h=X,n=X,l=X,d=X,w=X),'x6':dict(n=X,l=X,s=X,p={'1':X}),'rt':dict(d=H,r='11111',s=X),'cad':dict(d=H,h=5)}
    for g,ow in (('GRUPO2','otro'),('GRUPO3','yo')):
        f.pon(f'/grupos/{g}',dict(nm=X,bk=42,o=ow,c=T-864e5.__int__()))
        for m in ('otro','u1','yo'): f.pon(f'/grupos/{g}/m/{m}',dict(n=X,l=X,d=N,u=T,a=json.dumps(A if m!='yo' else {})))
        c=T-5*86400000
        f.pon(f'/grupos/{g}/x/x1',dict(ty='reto',t=X,d=X,c=c,u=ow,k=X,n=N)); f.pon(f'/grupos/{g}/x/x2',dict(ty='enc',t=X,d=X,c=c,u=ow,o=json.dumps([X,X]))); f.pon(f'/grupos/{g}/x/x3',dict(ty='tarea',t=X,d=X,c=c,u=ow))
        f.pon(f'/grupos/{g}/x/x4',dict(ty='reto',t='Cadena: '+X,d='Cadena de oración de 24 horas'+X,c=c,u=ow,k='orar',n=N)); f.pon(f'/grupos/{g}/x/x5',dict(ty='reto',t='Plan: '+X,d='Plan del grupo. '+X,c=c,u=ow,k='orar',n=N))
        f.pon(f'/grupos/{g}/f/f1',dict(a='x1',at=X,to='yo',by=X,u='u1',ts=N))
    f.pon('/grupos/HRSZ24',dict(nm=X,bk=18,o='otro',c=T)); f.pon('/grupos/HRSZ24/m/u1',dict(n=X,l=X,d=0,u=T,a=json.dumps(A)))
    for i,(s,ev) in enumerate((('p4c1i1',X),('p1y3c0','2027-01-05|'+X+'|'+X),('p1y2',X),(X,X))): f.pon(f'/noticias/n{i}',dict(t=X,x=X,c=T-i*1000,ex=T+9e9.__int__(),n=X,k=X,h=X,s=s,im=X,ev=ev,vd=('https://x.cl/'+X)))
    f.pon('/nreac/n0_u1',dict(n='n0',r=1,c=T,nm=X))
    f.pon('/duelos/ABCD',dict(j='trivia',h='otro',hn=X,gn=X,est='espera',c=T,ph=N,pg=N,ih=N,ig=N,s=1))
    for c,nm in (('CARR22','Carrera al templo'),('SALA22','Sala de la iglesia')):
        f.pon(f'/grupos/{c}',dict(nm=nm,bk=0,o='otro',c=T)); f.pon(f'/grupos/{c}/m/otro',dict(n=X,l='',d=0,u=T,a=json.dumps(dict(e=X,v=X,i=X,c=X,s=X,p=X,g=X,b=X,t=X,q=X,m=X,x=X))))
    return f
JS="""()=>({x:window.__x||0,el:[...document.querySelectorAll('img[src="zz"],b.zz')].length,donde:[...document.querySelectorAll('img[src="zz"],b.zz')].slice(0,3).map(e=>{var o=[],p=e.parentElement;for(var i=0;i<3&&p;i++,p=p.parentElement)o.push(p.tagName+'.'+p.className);return o.join('<')})})"""
mal=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for nom,tn in (('textos',5),('textos y numeros',X)):
        f=base(tn); c=b.new_context(viewport={'width':400,'height':860},service_workers='block',bypass_csp=sinCSP); f.en(c)
        V=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
        c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+V('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+V('rkPerfil',dict(n='Prueba',l='Osorno'))+V('duNombre','Prueba')+V('grupos',[dict(c='GRUPO2',n=X,b=42),dict(c='GRUPO3',n=X,b=42)]))
        g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)[:160])); g.on('dialog',lambda d:d.dismiss()); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(4500)
        def ve(q):
            global mal
            g.wait_for_timeout(900); r=g.evaluate(JS); print(('MAL ' if r['x'] or r['el'] else 'ok  ')+nom+' / '+q,r if r['x'] or r['el'] else ''); mal+=bool(r['x'] or r['el']); g.evaluate("window.__x=0")
        ve('inicio'); g.evaluate("[...document.querySelectorAll('nav button')].find(b=>b.textContent.trim()==='Más').click()"); g.wait_for_timeout(500)
        def mas(m): g.evaluate("m=>{var b=document.createElement('button');b.dataset.mas=m;document.getElementById('vMore').appendChild(b);b.click()}",m); g.wait_for_timeout(1100)
        def clic(s,i=0):
            n=g.locator(s).count()
            if n>i: g.locator(s).nth(i).evaluate('e=>e.click()'); g.wait_for_timeout(700)
            else: print('     (no aparece '+s+')')
        mas('ranking'); ve('ranking'); clic('.rk-l li[data-rki]'); ve('perfil'); clic('#pfHisO'); ve('historia')
        for _ in range(3): g.mouse.click(350,400); g.wait_for_timeout(300)
        ve('historia, avance'); g.keyboard.press('Escape'); g.evaluate("document.querySelectorAll('#hiBg,#pfBg').forEach(e=>e.remove())")
        mas('oracion'); ve('oración'); clic('[data-orv=r]'); ve('respondidas'); mas('grupos'); ve('lista de grupos')
        for q in ('GRUPO2','GRUPO3'):
            mas('grupos'); clic(f'[data-grv="{q}"],[data-gr="{q}"],[data-grc="{q}"]'); ve('grupo '+q); clic('[data-opcad]'); ve('cadena '+q); mas('grupos'); clic(f'[data-grv="{q}"],[data-gr="{q}"],[data-grc="{q}"]'); clic('[data-opgv]'); ve('plan '+q)
        mas('noticias'); ve('noticias'); clic('.nt-cd'); ve('noticia abierta')
        mas('duelo'); 
        if g.locator('#duCod').count(): g.fill('#duCod','ABCD'); clic('[data-duunir]'); ve('duelo'); g.wait_for_timeout(4500); ve('duelo en juego')
        for t,cod in (('carrera','CARR22'),('sala','SALA22')):
            mas(t)
            if g.locator('#vvCod').count(): g.fill('#vvCod',cod); g.keyboard.press('Enter'); g.wait_for_timeout(2500); ve(t)
            else: print('     (sin casilla en '+t+')')
        print('errores',sorted(set(errs))[:6]); c.close()
    b.close()
print('TOTAL MAL',mal)
