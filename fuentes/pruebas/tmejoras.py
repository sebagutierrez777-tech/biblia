import sys,json,time,hashlib,datetime; sys.path.insert(0,'/home/claude/b3/pruebas')
from fsfalso import FS; from playwright.sync_api import sync_playwright
T=int(time.time()*1000); H=hashlib.sha256(b'ABCDE12345').hexdigest(); hoy=datetime.date.today().isoformat()
S=lambda k,v:f"localStorage.setItem('biblia.{k}',{json.dumps(json.dumps(v))});"
def base(varias):
    f=FS(); f.pon('/pub/'+H,dict(n='Administrador',k='Administración',on=1,u=1))
    f.pon('/noticias/n1',dict(t='Convención',x='Nos reunimos en la Convención Nacional. Trae tu Biblia y prepara tu corazón.\n\nTe esperamos junto a tu familia.',n='Administrador',k='Administración',h=H,c=T-10*864*10**5,s='p1t0l1c0i1e0y0v1b2f0m0r3'))
    if varias:
        f.pon('/noticias/n2',dict(t='Matrículas abiertas en el IBDL',x='Ya puedes inscribirte.',n='Director',k='IBDL',h='x',c=T-12*864*10**5,s='p0t0l1c1i1e0y0v1b1f0m0r1')); f.pon('/noticias/n3',dict(t='Vigilia de fin de año',x='Nos vemos el 31.',n='Pastor',k='Schilling',h='x',c=T-13*864*10**5,s='p3t0l1c0i0e0y0v1b1f0m0r1'))
    f.pon('/grupos/HRSZ24',dict(nm='Cadena de oración',bk=18,o='z',c=T))
    if varias:
        for i,(n,h) in enumerate((('Camila Soto',7),('Benjamín A',12),('Génesis',15),('Patricia',19),('Erwin',20),('Marta',20))): f.pon(f'/grupos/HRSZ24/m/u{i}',dict(n=n,l='',d=0,u=T,a=json.dumps({'cad':{'d':hoy,'h':h}})))
    return f
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for pag in ('zz_antes','zz_prop'):
        for v in (0,1):
            f=base(v); c=b.new_context(viewport={'width':390,'height':1150},device_scale_factor=1.6,service_workers='block',color_scheme='dark'); f.en(c)
            c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');"+S('rkAuth',dict(uid='yo',id='t',rt='r',exp=9e15))+S('rkPerfil',dict(n='Sebastián',l='Schilling'))+S('ntCod','ABCDE12345'))
            g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto(f'http://localhost:8861/{pag}.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
            for sub in ('noticias','oracion'):
                g.evaluate("(s)=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas=s;document.querySelector('#vMore').appendChild(x);x.click()}",sub); g.wait_for_timeout(2300); g.screenshot(path=f'/tmp/v1/m_{pag}_{sub}{v}.png')
                if pag=='zz_prop' and sub=='oracion':
                    q=g.locator('.ci-n button'); 
                    if q.count(): q.click(); g.wait_for_timeout(1200); print('toma',g.inner_text('.ci-n'),'|',g.inner_text('.ci>p')); g.screenshot(path=f'/tmp/v1/m_toma.png')
                if pag=='zz_prop' and sub=='noticias' and v==0: g.click('[data-nt=irpub]'); g.wait_for_timeout(900); print('editor abierto',g.evaluate("document.querySelector('#ntEd').open"))
            c.close()
    b.close()
