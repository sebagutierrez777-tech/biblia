# juego.py id segundos : abre un juego de Principiantes, mueve el dedo y guarda cuadros en /tmp/pv/ju_*.png
import asyncio,sys,math
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':400,'height':860},device_scale_factor=1.5,service_workers='block',is_mobile=True,has_touch=True); await c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1')")
        g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8861/index.html'); await g.wait_for_timeout(3000)
        await g.locator('nav button:has-text("Más")').first.click(); await g.wait_for_timeout(500); await g.locator('[data-mas="juegos"]').first.click(); await g.wait_for_timeout(700)
        await g.locator(f'[data-mas="{sys.argv[1]}"]').first.click(); await g.wait_for_timeout(400); await g.locator('[data-gmgo]').first.click(); await g.wait_for_timeout(500)
        cv=g.locator('#gmCv'); await cv.scroll_into_view_if_needed(); bb=await cv.bounding_box(); n=int(float(sys.argv[2])/.15); f=0; modo=sys.argv[3] if len(sys.argv)>3 else 'mueve'
        P=lambda i:(bb['x']+bb['width']*(.5+.38*math.sin(i*.31)),bb['y']+bb['height']*(.8 if modo=='mueve' else [.27,.52,.77][i%3]))
        await g.mouse.move(*P(0)); await g.mouse.down()
        for i in range(n):
            if modo!='mueve': await g.mouse.up(); await g.mouse.move(bb['x']+bb['width']*[.28,.72][i%2],P(i)[1]); await g.mouse.down()
            else: await g.mouse.move(*P(i))
            await g.wait_for_timeout(150)
            if i in (n//4,n//2,3*n//4,n-1) and await cv.count(): await cv.screenshot(path=f'/tmp/pv/ju_{f}.png'); f+=1
        print('hud',await g.evaluate("(document.querySelector('.ms-hud')||{}).innerText||(document.querySelector('.pg-win')||{}).innerText")); await b.close()
    from PIL import Image
    f=max(f,1); W=Image.new('RGB',(4*305,440)); [W.paste(Image.open(f'/tmp/pv/ju_{i}.png').convert('RGB').resize((300,434)),(i*305,0)) for i in range(f)]; W.save('/tmp/pv/ju.png')
asyncio.run(main())
