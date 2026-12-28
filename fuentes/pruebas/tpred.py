from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/home/claude/b3/letra.ttf',30); N=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for modo in ('dia','noche'):
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,service_workers='block',color_scheme='dark')
        c.add_init_script(f"localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','true');localStorage.setItem('biblia.modo','\"{modo}\"');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.pos','{{\"b\":0,\"c\":28}}')")
        g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}')
        print(g.inner_text('header .pill >> nth=0'))
        g.locator('#vRead .v[data-i="2"]').first.click(); g.click('#actEst'); g.wait_for_timeout(2500)
        if modo=='dia':
            g.wait_for_timeout(1500); H=g.evaluate("(()=>{var b=document.querySelector('#shEst .sheet-body');return [b.scrollHeight,b.clientHeight]})()"); print('estudio alto',H)
            for j in range(4): g.evaluate("j=>{var b=document.querySelector('#shEst .sheet-body');b.scrollTop=j*(b.clientHeight-60)}",j); g.wait_for_timeout(700); g.screenshot(path=f'/tmp/v1/es{j}.png')
        g.evaluate("document.querySelector('[data-pred]').click()"); g.wait_for_timeout(1500); print(g.inner_text('#predRef'))
        T=g.locator('.pred-tabs button')
        for i in range(3):
            T.nth(i).click(); g.wait_for_timeout(900); g.evaluate("document.querySelector('.pred-b').scrollTop=0"); g.wait_for_timeout(200)
            f=f'/tmp/v1/s_{modo}{i}.png'; g.screenshot(path=f); N.append(f)
        T.nth(0).click(); g.wait_for_timeout(900)
        g.evaluate("(()=>{var x=[...document.querySelectorAll('.pred-b .bxs')].pop();x.scrollIntoView({block:'start'})})()"); g.wait_for_timeout(400); f=f'/tmp/v1/s_{modo}3.png'; g.screenshot(path=f); N.append(f)
W=Image.new('RGB',(4*640+16,2*1410),'white'); d=ImageDraw.Draw(W)
for i,f in enumerate(N):
    x,y=16+640*(i%4),1410*(i//4); W.paste(Image.open(f).convert('RGB'),(x,y+50)); d.text((x+4,y+8),['Sermón','Enseñanza','Exégesis','Sermón, conclusión y referencias'][i%4]+(' (día)' if i<4 else ' (noche)'),font=F,fill='#1d2230')
W.save('/tmp/v1/sermones-dia-y-noche.png')

W=Image.new('RGB',(4*640+16,1410),'white'); d=ImageDraw.Draw(W)
for j in range(4): W.paste(Image.open(f'/tmp/v1/es{j}.png').convert('RGB'),(16+640*j,50)); d.text((20+640*j,8),'Estudio, parte '+str(j+1),font=F,fill='#1d2230')
W.save('/tmp/v1/estudio-genesis-29.png')
