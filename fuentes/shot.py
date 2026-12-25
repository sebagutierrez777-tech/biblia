import asyncio
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=await b.new_page(viewport={'width':1240,'height':900}); await g.goto('http://localhost:8862/index.html'); await g.wait_for_timeout(3000)
        E=await g.query_selector_all('.es-3d'); n=len(E); im=[]
        for i,e in enumerate(E):
            await e.scroll_into_view_if_needed(); await g.wait_for_timeout(500); await e.screenshot(path='/tmp/e.png'); im.append(Image.open('/tmp/e.png').convert('RGB').resize((800,320)))
        for k in range(0,n,12):
            q=im[k:k+12]; o=Image.new('RGB',(1600,320*((len(q)+1)//2))); [o.paste(x,((i%2)*800,(i//2)*320)) for i,x in enumerate(q)]; o.save(f'/home/claude/b3/w{k//12}.png')
        await b.close()
asyncio.run(main())
