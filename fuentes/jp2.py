import asyncio,json
from playwright.async_api import async_playwright
from PIL import Image
J=json.load(open('/home/claude/site/juegos.json')); OK={}
for k in ('trivia','reto','pizza'):
    for q in J[k]: OK[q['q']]=q['o'][0]
for r in J['rutas']:
    for q in r['s']: OK[q['q']]=q['o'][0]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); N=0
        async def abre(n,j):
            c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.25,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.jNivel','\"%s\"')"%n)
            g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',j,str(e)[:140])); await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3000); await g.add_style_tag(content='.pr-cel,#toast{display:none!important}'); await g.evaluate("document.querySelectorAll('nav button')[3].click()"); await g.wait_for_timeout(400); await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(500); await g.locator(f'[data-mas="{j}"]').first.click(); await g.wait_for_timeout(1200); return g
        async def f(g):
            nonlocal N; await g.screenshot(path=f'/tmp/pv/k_{N}.png'); N+=1
        async def bien(g,sel,mal=False):
            q=(await g.locator('#vMore .tv-q').first.inner_text()).split('\n')[-1].strip(); B=g.locator(sel); n=await B.count()
            for i in range(n):
                t=(await B.nth(i).inner_text()).strip(); 
                if (t==OK.get(q))!=mal: await B.nth(i).click(); return
            await B.first.click()
        g=await abre('p','ruleta'); await f(g); await g.locator('[data-pzspin]').click(); await g.wait_for_timeout(3200); await bien(g,'[data-pzo]'); await g.wait_for_timeout(1300); await f(g); await g.locator('[data-pzn]').click(); await g.wait_for_timeout(500); await f(g); await g.context.close()
        g=await abre('a','pizza')
        for k in range(8):
            await g.locator(f'[data-pzs="{k}"]').click(); await g.wait_for_timeout(200); await bien(g,'[data-pzo]',k==2); await g.wait_for_timeout(200); await g.locator('[data-pzn]').click(); await g.wait_for_timeout(200)
        await f(g); await g.context.close()
        g=await abre('e','armapizza'); await f(g); await g.context.close()
        g=await abre('e','carretera'); await g.locator('[data-cago]').click(); await g.wait_for_timeout(2300); await g.locator('[data-car]').click(); await g.wait_for_timeout(120); await f(g); await g.wait_for_timeout(4200); await f(g); await g.context.close()
        g=await abre('e','persecucion'); await g.locator('[data-pego]').click(); await g.wait_for_timeout(500); await f(g); await bien(g,'[data-peo]'); await g.wait_for_timeout(1000); await f(g); await g.context.close()
        g=await abre('e','ruta'); await bien(g,'[data-ruo]'); await g.wait_for_timeout(1100); await f(g); await g.context.close()
        g=await abre('e','donde'); await g.locator('[data-dn]').first.click(); await g.wait_for_timeout(1300); await f(g); await g.context.close()
        g=await abre('a','puzzle'); V=await g.evaluate("()=>document.querySelector('#vMore .pz-top b').innerText"); 
        for _ in range(3000):
            if await g.locator('.g-win').count(): break
            n=await g.evaluate("""()=>{const b=[...document.querySelectorAll('[data-pp]')].filter(x=>!x.disabled).sort((a,b)=>+a.dataset.pp-+b.dataset.pp);if(b[0])b[0].click();return b.length}""")
            if not n: break
        await g.wait_for_timeout(1000); await f(g); await g.context.close()
        g=await abre('a','dos'); await g.locator('[data-dosg="trivia"]').click(); await g.wait_for_timeout(700); await g.locator('[data-dosver]').click(); await g.wait_for_timeout(400); await bien(g,'[data-dot]'); await g.wait_for_timeout(1000); await f(g); await g.context.close()
        await b.close()
    W=Image.new('RGB',(7*262,2*570))
    for i in range(N): W.paste(Image.open(f'/tmp/pv/k_{i}.png').convert('RGB').resize((260,559)),(i%7*262,i//7*570))
    W.save('/tmp/pv/k.jpg',quality=88); print(N)
asyncio.run(main())
