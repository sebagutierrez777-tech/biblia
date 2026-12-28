# timagen.py: imágenes y video con versículo. Hojas /tmp/v1/dv_*.jpg e im_*.jpg
import sys,base64,io,json; from playwright.sync_api import sync_playwright; from PIL import Image,ImageDraw
QUE=sys.argv[1] if len(sys.argv)>1 else 'div'; O='/tmp/v1/'
def hoja(L,n,w=300):
    T=[]
    for t,im in L: im=im.convert('RGB'); im=im.resize((w,round(im.height*w/im.width))); c=Image.new('RGB',(w,im.height+16),'white'); ImageDraw.Draw(c).text((3,2),t,fill='red'); c.paste(im,(0,16)); T.append(c)
    f=6; h=max(t.height for t in T); S=Image.new('RGB',(f*(w+6),-(-len(T)//f)*(h+6)),'gray')
    for i,t in enumerate(T): S.paste(t,(i%f*(w+6),i//f*(h+6)))
    S.save(O+n,quality=82)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def abre(w=390,h=844,tema='light',t=True):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t,service_workers='block',color_scheme=tema,accept_downloads=True); c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'); return g
    def cv(g,s): return Image.open(io.BytesIO(base64.b64decode(g.evaluate("s=>document.querySelector(s).toDataURL('image/png').split(',')[1]",s))))
    def dv(g):
        g.evaluate("()=>{document.querySelector('nav [data-tab=vMore]').click();var x=document.createElement('button');x.dataset.mas='devoimg';document.querySelector('#vMore').appendChild(x);x.click()}"); g.wait_for_timeout(1500)
    J=lambda g,s:g.evaluate("s=>document.querySelector(s).click()",s)
    if 'd' in QUE:
        g=abre(); dv(g); g.screenshot(path=O+'dv_ui.png')
        B=json.load(open('/home/claude/site/data/rvr1960.json')); corto=B[42][10][34]; lar=B[16][7][8]; muy=' '.join(B[44][7][27:39]); com='Dios no nos deja solos en la prueba. '*11
        for fmt in('sq','st'):
            L=[]; J(g,f'#dvFmt [data-f={fmt}]')
            for e in(1,2,3,4):
                J(g,f'#dvEst [data-e="{e}"]')
                for n,t,m,f,lg in(('corto',corto,'','','b'),('largo',lar,'','Pastor Jorge Pacheco · IDP Schilling','n'),('com',corto,com,'Pastor Jorge Pacheco · IDP Schilling','r')):
                    g.fill('#dvT',t); g.fill('#dvM',m); (g.fill('#dvF',f) if g.locator('#dvF').count() else print('sin firma')); J(g,f'#dvLg [data-l={lg}]'); g.wait_for_timeout(350); L.append((f'e{e} {n}',cv(g,'#dvCv')))
                g.fill('#dvT',muy); g.fill('#dvM',com); g.wait_for_timeout(200); L.append((f'e{e} MUY',cv(g,'#dvCv')))
            hoja(L,f'dv_{fmt}.jpg')
        L=[]; J(g,'#dvFmt [data-f=sq]'); J(g,'#dvEst [data-e="1"]'); g.fill('#dvT',corto); g.fill('#dvM','')
        n=g.locator('#dvAmb button').count(); J(g,'#dvFo [data-fo=amb]')
        for a in range(n): J(g,f'#dvAmb [data-a="{a}"]'); g.wait_for_timeout(200); L.append((f'amb{a}',cv(g,'#dvCv')))
        for k in('liso','tex'):
            J(g,f'#dvFo [data-fo={k}]')
            for a in range(3): J(g,f'#dvCols [data-c="{a*2}"]'); (J(g,f'#dvTx [data-t="{a}"]') if k=='tex' else 0); g.wait_for_timeout(150); L.append((f'{k}{a}',cv(g,'#dvCv')))
        hoja(L,'dv_fondos.jpg')
        with g.expect_download() as d: J(g,'#dvGuard')
        d.value.save_as(O+'baja.png'); print('descarga',d.value.suggested_filename,Image.open(O+'baja.png').size)
        for w,h,t,n in((820,1180,'dark','tab'),(1366,768,'light','pc')):
            g=abre(w,h,t,n=='tab'); dv(g); g.screenshot(path=O+f'dv_{n}.png'); print(n,'ancho',g.evaluate('document.documentElement.scrollWidth'),w)
    if 'v' in QUE:
        g=abre(); dv(g); J(g,'#dvFo [data-fo=amb]'); print('nota',g.inner_text('#dvVidN')); J(g,'#dvVid'); g.wait_for_timeout(12000); print('video:',g.inner_text('#dvVid'))
        with g.expect_download() as d: J(g,'#dvVidG')
        d.value.save_as(O+'v_'+d.value.suggested_filename.split('.')[-1]); print(d.value.suggested_filename)
    if 'i' in QUE:
        L=[]
        for tema in('light','dark'):
            g=abre(tema=tema)
            for nom,h,sel in(('corto','#/42/11/35',[34]),('largo','#/16/8/9',[8]),('rango','#/44/8/28',list(range(27,39)))):
                pass
            (g.evaluate("()=>document.querySelector('nav [data-tab=vRead]').click()") if not g.evaluate("document.querySelector('#vRead').classList.contains('on')") else 0); g.wait_for_timeout(800)
            V=g.locator('#vRead p.v'); print('versos',V.count(),V.first.evaluate('e=>e.outerHTML.slice(0,160)') if V.count() else '')
            for nom,ii in(('uno',[15]),('siete',list(range(2,9))),('veinte',list(range(0,21)))):
                for z,i in enumerate(ii): V.nth(i).evaluate('e=>e.click()'); g.wait_for_timeout(60)
                g.wait_for_timeout(400); J(g,'#actImg'); g.wait_for_timeout(900)
                for f in g.evaluate("[...document.querySelectorAll('#imgFmt button')].map(x=>x.dataset.f)"): J(g,f'#imgFmt [data-f={f}]'); g.wait_for_timeout(200); L.append((f'{tema} {nom} {f}',cv(g,'#imgCanvas')))
                if nom=='uno': g.screenshot(path=O+f'im_ui_{tema}.png')
                g.keyboard.press('Escape'); g.wait_for_timeout(400); 
                if g.locator('#shImg').evaluate("e=>getComputedStyle(e).display!='none'&&!e.hidden"): g.evaluate("()=>history.back()"); g.wait_for_timeout(500)
        hoja(L,'im.jpg')
