import asyncio,sys
from playwright.async_api import async_playwright
T=[('Daniel','2',1,'nab0'),('Daniel','2',28,'nab1')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        ctx=await b.new_context(viewport={'width':430,'height':900},device_scale_factor=2,service_workers='block',is_mobile=True)
        await ctx.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        sem=asyncio.Semaphore(4)
        async def una(n,bk,ch,v,tag):
          async with sem:
              pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
              await pg.goto('http://localhost:8861/index.html'); await pg.wait_for_timeout(5000)
              await pg.evaluate("m=>document.documentElement.setAttribute('data-modo',m)", 'noche' if n%2 else 'dia'); await pg.screenshot(path=f'/tmp/nav{n}.png')
              try:
                  await pg.add_style_tag(content='.pr-cel{display:none!important}'); await pg.evaluate("document.querySelector('#btnRef').click()"); await pg.wait_for_timeout(400)
                  await pg.fill('#bkQ',bk); await pg.wait_for_timeout(300)
                  await pg.evaluate("n=>[...document.querySelectorAll('#shBooks button')].find(b=>b.innerText.split('\\n')[0].trim()===n).click()",bk); await pg.wait_for_timeout(400)
                  L=pg.locator(f'#shBooks button:text-is("{ch}")'); (await L.first.click() if await L.count() and await L.first.is_visible() else None); await pg.wait_for_timeout(1000)
                  await pg.locator(f'#vRead .v[data-i="{v-1}"]').first.click(); await pg.wait_for_timeout(400)
                  await pg.locator('#actEst').click(); await pg.wait_for_timeout(2000)
                  im=pg.locator('.es-img:has(.es-3d)').first
                  await im.scroll_into_view_if_needed(); await pg.wait_for_timeout(2500)
                  st=await pg.evaluate("(()=>{var v=document.querySelector('.es-3d .e3-v');return v?[v.getAttribute('src'),v.readyState,v.paused,+v.currentTime.toFixed(2),v.className]:null})()")
                  txt=await pg.evaluate("[...document.querySelectorAll('.es-gl')].map(g=>g.innerText.replace(/\\n/,': ').slice(0,60))")
                  print(await pg.evaluate("[...document.querySelectorAll('.es-lab')].map(x=>x.innerText).filter(x=>/Lugar|escena/.test(x)).join('+')+' fotos:'+document.querySelectorAll('.es-foto').length+' escenas:'+[...document.querySelectorAll('.es-3d')].map(x=>x.dataset.k)")); print('OK' if st and st[1]==4 and not st[2] and not errs else 'REVISAR',tag,st and st[0],[t[:34] for t in txt],errs[:2],flush=True); await im.screenshot(path=f'/tmp/dl_{tag}.png')
              except Exception as e: print(tag,'ERR',str(e)[:900],flush=True)
              await pg.close()

        await asyncio.gather(*[una(n,*t) for n,t in enumerate(T)])
        await b.close()
asyncio.run(main())
