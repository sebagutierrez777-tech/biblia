# gal.py : abre cada juego de los tres niveles, juega unos toques y guarda galería y errores
import asyncio,sys,glob
from playwright.async_api import async_playwright
P=dict(p=["ruleta","pares","arca","misiones","torre","jonas","muros","pesca","rebano","cedro","arpa"],a=["pizza","trio","hecho","sopa","parejas","quien","puzzle","trivia","memo"],e=["armapizza","carretera","persecucion","ruta","crono","donde","genea","libros"],x=["reto","dos","duelo","ranking","premios"])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        sem=asyncio.Semaphore(4); R={}
        async def una(n,j):
          async with sem:
            c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.25,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.jNivel','\"%s\"')"%(n if n!='x' else 'a'))
            g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)[:120]))
            try:
                await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3500); await g.add_style_tag(content='.pr-cel,#toast{display:none!important}')
                await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(500); await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(700)
                await g.locator(f'[data-mas="{j}"]').first.click(); await g.wait_for_timeout(2000); await g.screenshot(path=f'/tmp/pv/g_{j}_0.png')
                for s in ('[data-pzspin]','[data-pzs]','[data-gmgo]','[data-cago]','[data-pego]','[data-msgo]','[data-ms]','[data-rugo]','#vMore .btn:not([data-mas])'):
                    q=g.locator(s)
                    if await q.count() and await q.first.is_visible(): await q.first.click(); break
                await g.wait_for_timeout(3000); await g.screenshot(path=f'/tmp/pv/g_{j}_1.png'); print(n,j,'ok',E,flush=True)
            except Exception as e: print(n,j,'MAL',str(e)[:160].replace('\n',' '),E,flush=True)
            await c.close()
        await asyncio.gather(*[una(n,j) for n in P for j in P[n]]); await b.close()
asyncio.run(main())
from PIL import Image,ImageDraw
import os
J=[j for n in P for j in P[n]]; W=Image.new('RGB',(11*182,6*395)); d=ImageDraw.Draw(W); i=0
for j in J:
    for k in (0,1):
        f=f'/tmp/pv/g_{j}_{k}.png'
        if os.path.exists(f): W.paste(Image.open(f).convert('RGB').resize((180,387)),(i%11*182,i//11*395)); d.text((i%11*182+3,i//11*395+3),j,fill=(255,90,90))
        i+=1
W.save('/tmp/pv/gal.jpg',quality=88); print(len(J))
