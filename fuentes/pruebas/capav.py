# capav.py salida.jpg k k...: ve la escena con su capa de luces y llamas, dentro de los estilos de la app
import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image
ES=json.loads(open('/home/claude/b3/escenas.js',encoding='utf-8').read()[len('window.ESCENAS='):].rstrip().rstrip(';')); F=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for m in ('light','dark'):
        c=b.new_context(viewport={'width':760,'height':400},service_workers='block',color_scheme=m); g=c.new_page(); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(2500)
        for k in sys.argv[2:]:
            g.evaluate("h=>{let d=document.getElementById('zz');if(!d){d=document.createElement('div');d.id='zz';d.style.cssText='position:fixed;left:0;top:0;width:750px;z-index:99999;background:#fff';document.body.appendChild(d)}d.innerHTML='<div class=\"es-f\" style=\"position:relative;height:300px\">'+h+'</div>'}",ES[k]); g.wait_for_timeout(1600); f=f'/tmp/cv_{k}_{m}.png'; g.screenshot(path=f,clip=dict(x=0,y=0,width=750,height=300)); F.append(f)
    b.close()
W=Image.new('RGB',(750,300*len(F)))
for i,f in enumerate(F): W.paste(Image.open(f).convert('RGB'),(0,300*i))
W.save(sys.argv[1],quality=88)
