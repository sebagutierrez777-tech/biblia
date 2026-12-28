from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
E={'pizza':'cenaiglesia3','pares':'escalera3','arca':'noe3','misiones':'marrojo3','torre':'babel3','jonas':'jonas3','muros':'jerico3','pesca':'pesca3','rebano':'pastoraguas3','cedro':'goliat3','arpa':'davidarpa3'}
import os,json
E={k:v for k,v in E.items() if os.path.exists(f'/home/claude/site/img/esc/{v}-d.webp')}; print(len(E),E)
SV="#vMore[data-sec=juego] .jg"
CSS={
'a':f"""{SV}{{border:0;min-height:112px;padding:14px 14px;border-radius:20px;color:#fff;background:#2a2620 var(--im) center/cover;box-shadow:0 5px 16px rgba(20,18,40,.18)}}{SV}:before{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(13,18,32,.93),rgba(13,18,32,.80) 52%,rgba(13,18,32,.14))}}.jg>*{{position:relative}}.jg-i{{background:rgba(255,255,255,.94)!important}}.jg-t small{{color:#eceff6;max-width:210px}}.jg-t em{{color:#ffd873!important}}.jg-a{{color:#fff}}""",
'b':f""".jg-l{{display:grid!important;grid-template-columns:1fr 1fr;gap:12px}}{SV}{{border:1px solid var(--line);flex-direction:column;align-items:stretch;padding:0 0 13px;gap:0;border-radius:20px;background:var(--surface)}}{SV}:before{{content:'';display:block;height:96px;background:var(--im) center/cover}}.jg-i{{margin:-26px 0 0 12px;border:3px solid var(--surface);background:color-mix(in srgb,var(--c) 16%,#fff)!important;box-sizing:content-box}}.jg-t{{padding:7px 12px 0}}.jg-t b{{font-size:16.5px;line-height:1.2}}.jg-t small{{font-size:13.5px;line-height:1.3}}.jg-a{{display:none}}""",
'c':f"""{SV}{{border:0;padding:13px 14px;border-radius:20px;color:#fff;background:linear-gradient(115deg,color-mix(in srgb,var(--c) 78%,#0d1220),color-mix(in srgb,var(--c) 92%,#fff));box-shadow:0 4px 12px color-mix(in srgb,var(--c) 30%,transparent)}}.jg-i{{background:rgba(255,255,255,.95)!important;width:54px;height:54px;border-radius:17px}}.jg-t small{{color:rgba(255,255,255,.92)}}.jg-t em{{color:#fff!important;background:rgba(0,0,0,.24);padding:3px 10px;border-radius:99px}}.jg-a{{color:#fff}}"""}
F=ImageFont.truetype('/home/claude/b3/letra.ttf',34)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for n,css in CSS.items():
        c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=1.6,service_workers='block'); c.add_init_script("""localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.jScore','{"pares":353,"arca":211,"misiones":230,"torre":260,"jonas":310}')"""); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500); g.add_style_tag(content='.reg,.pr-cel,.ini{display:none!important}'+css); g.click('nav [data-tab=vMore]'); g.wait_for_timeout(300); g.click('#vMore [data-mas=juegos]'); g.wait_for_timeout(700)
        g.evaluate("E=>{document.querySelectorAll('.jg').forEach(x=>{var k=E[x.dataset.mas];if(k)x.style.setProperty('--im','url(img/esc/'+k+'-d.webp)');var t=x.querySelector('em');if(t&&/Sin r/.test(t.textContent))t.textContent='Récord: '+(180+Math.floor(Math.random()*300))+' puntos'});document.querySelector('.jg[data-mas=pares]').scrollIntoView({block:'start'});document.querySelector('#main').scrollTop-=90}",E); g.wait_for_timeout(1500); g.screenshot(path=f'/tmp/v1/jm_{n}.png')
W=Image.new('RGB',(3*640+20,1420),'#ffffff'); d=ImageDraw.Draw(W)
for i,(n,t) in enumerate((('a','A. Con su escena'),('b','B. En cuadrícula'),('c','C. A todo color'))): d.text((20+640*i,14),t,font=F,fill='#1d2230'); W.paste(Image.open(f'/tmp/v1/jm_{n}.png').convert('RGB'),(16+640*i,66))
W.save('/tmp/pr/menu-juegos-opciones.png')
