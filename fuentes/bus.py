import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.25,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        g=await c.new_page(); R=[]; g.on('requestfailed',lambda r:R.append(r.url[:70])); await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3500); await g.add_style_tag(content='.pr-cel,#toast{display:none!important}'); await g.evaluate("document.querySelectorAll('nav button')[2].click()"); await g.wait_for_timeout(500)
        I=g.locator('#vSearch input[type=search],#vSearch input').first; await I.fill('Cabaallo'); await g.locator('#vSearch button:has-text("Buscar")').last.click(); await g.wait_for_timeout(3000); await g.screenshot(path='/tmp/pv/bus.png'); print((await g.locator('#vSearch').inner_text())[:500]); print([x for x in R if 'google' in x])
        print(await g.evaluate("()=>[getComputedStyle(document.querySelector('nav button')).fontFamily,[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight+' '+f.style)]"))
        await b.close()
asyncio.run(main())
