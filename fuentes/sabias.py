import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.5,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.jNivel','\"a\"')")
        g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3500); await g.add_style_tag(content='.pr-cel,#toast{display:none!important}')
        n=[0]
        async def f(): await g.screenshot(path=f'/tmp/pv/s_{n[0]}.png'); n[0]+=1
        await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(700)
        await g.evaluate("()=>{var x=[...document.querySelectorAll('#vMore *')].find(e=>e.children.length==0&&e.textContent.trim()=='Jugar');x&&x.scrollIntoView({block:'center'})}"); await g.wait_for_timeout(300); await f()
        print('curiosidades en menú:',await g.locator('[data-mas="otros"]').count())
        await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(600); await g.locator('[data-mas="trivia"]').first.click(); await g.wait_for_timeout(1500)
        async def juega():
            for i in range(10): await g.locator('[data-to]').first.click(); await g.wait_for_timeout(300); await g.locator('[data-tnext]').click(); await g.wait_for_timeout(300)
            await g.wait_for_timeout(1500); print('datos:',await g.locator('.sq').count(), await g.locator('.sq b').all_text_contents())
        await juega(); await g.locator('.sq').first.scroll_into_view_if_needed(); await f()
        await g.locator('[data-tnew]').click(); await g.wait_for_timeout(500); print('al reiniciar:',await g.locator('.sq').count()); await g.wait_for_timeout(16000); await juega()
        await g.locator('.sq .chip').first.click(); await g.wait_for_timeout(1500); await f()
        await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(500); await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(500)
        q=g.locator('[data-mas="historia"]').first
        if await q.count(): await q.click(); await g.wait_for_timeout(900); await g.locator('[data-hs="hallazgos"]').click(); await g.wait_for_timeout(900); print('hallazgos',await g.locator('.hs-h').count()); await g.locator('#hz-52').scroll_into_view_if_needed(); await g.wait_for_timeout(900); await f()
        await b.close()
    from PIL import Image
    W=Image.new('RGB',(n[0]*404,860))
    for i in range(n[0]): W.paste(Image.open(f'/tmp/pv/s_{i}.png').convert('RGB').resize((400,860)),(i*404,0))
    W.save('/tmp/pv/sab.png')
asyncio.run(main())
