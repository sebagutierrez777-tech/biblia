import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.5,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3000); n=0
        async def abre(j):
            await g.evaluate("()=>document.querySelectorAll('.pr-cel').forEach(x=>x.remove())"); await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(500); await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(600)
            q=g.locator(f'[data-mas="{j}"]').first
            if not await q.is_visible(): await g.locator('[data-jn="a"]').first.click(); await g.wait_for_timeout(400)
            if not await q.is_visible(): await g.locator('[data-jn="e"]').first.click(); await g.wait_for_timeout(400)
            await q.click(); await g.wait_for_timeout(1500)
        async def f(x): await g.screenshot(path=f'/tmp/pv/j_{x}.png')
        await abre('trivia'); await f(0)
        for i in range(3):
            a=await g.evaluate("()=>[...document.querySelectorAll('[data-to]')].map(x=>x.innerText)"); await g.locator('[data-to]').first.click(); await g.wait_for_timeout(1300)
            if i==0: await f(1)
            await g.locator('[data-tnext]').click(); await g.wait_for_timeout(500)
        await abre('parejas'); await f(2)
        T=await g.evaluate("()=>document.querySelectorAll('[data-mj]').length")
        import json; J=json.load(open('/home/claude/site/juegos.json')); D={a:b for a,b in J['parejas']}; D.update({v:k for k,v in D.items()}); L={}
        for i in range(T): L[i]=(await g.locator(f'[data-mj="{i}"] .mj-b').text_content()).strip()
        done=set()
        for i in range(T):
            if i in done: continue
            j=[q for q in L if L[q]==D.get(L[i])][0]; await g.locator(f'[data-mj="{i}"]').click(); await g.wait_for_timeout(250); await g.locator(f'[data-mj="{j}"]').click(); done|={i,j}; await g.wait_for_timeout(700)
            if len(done)==6: await g.wait_for_timeout(500); await f(3)
        await g.wait_for_timeout(1300); await f(4)
        await abre('hecho'); H={a:b for a,b,_ in J['hechos']}
        for q in range(3):
            t=(await g.locator('[data-hl]').nth(q).text_content()).strip(); await g.locator('[data-hl]').nth(q).click(); await g.locator(f'[data-hr="{q}"]').click(); await g.wait_for_timeout(200)
        await g.wait_for_timeout(700); await f(5)
        await abre('trio'); await g.locator('[data-tr]').first.click(); await g.wait_for_timeout(200); await g.locator('[data-tr]').first.click(); await g.wait_for_timeout(1200); await f(6)
        await abre('crono'); C=[x[0] for x in J['crono']]; I=sorted([C.index((await g.locator('[data-cr]').nth(i).text_content()).strip()) for i in range(5)])
        for q in I[:3]: await g.locator(f'[data-cr="{q}"]').click(); await g.wait_for_timeout(250)
        await g.wait_for_timeout(700); await f(7); await b.close()
    from PIL import Image
    W=Image.new('RGB',(4*404,2*868))
    for i in range(8): W.paste(Image.open(f'/tmp/pv/j_{i}.png').convert('RGB').resize((400,860)),(i%4*404,i//4*868))
    W.save('/tmp/pv/jp.jpg',quality=88)
asyncio.run(main())
