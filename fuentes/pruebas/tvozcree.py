# tvozcree.py: aviso de voz visible sobre el buscador y doctrina en diccionario/buscadores
from playwright.sync_api import sync_playwright
import os
O='/tmp/vc/'; os.makedirs(O,exist_ok=True)
FAKE="""window.SpeechRecognition=window.webkitSpeechRecognition=function(){var t=this;t.start=function(){window.__r=t};t.abort=function(){};};localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.nombre','"Ana"');"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); E=[]
    ck=lambda n,v:print('OK ' if v else 'MAL',n)
    def abre(w,h,m=True):
        c=b.new_context(viewport={'width':w,'height':h},screen={'width':w,'height':h},has_touch=m,is_mobile=m,service_workers='block'); c.add_init_script(FAKE); g=c.new_page(); g.on('pageerror',lambda e:E.append(str(e)[:200])); g.goto('http://localhost:8861/index.html#/42/3/1'); g.wait_for_timeout(5500); g.add_style_tag(content='.alb-toast,.reg,.pr-cel{display:none!important}'); return g
    arriba="()=>{var e=document.elementFromPoint(innerWidth/2,innerHeight/2);return !!e.closest('#micVeil')}"
    def di(g,t): g.evaluate("t=>{__r.onresult({results:[Object.assign([{transcript:t}],{isFinal:true})]});__r.onend()}",t); g.wait_for_timeout(2500)
    for n,w,h,m in(('tabh',1180,820,True),('pc',1440,900,False)):
        g=abre(w,h,m); g.locator('#flP .fl-m').click(); g.wait_for_timeout(500); g.screenshot(path=O+n+'_oye.png'); ck(n+' escucha visible',g.evaluate(arriba)); di(g,'lavatorio de pies'); g.screenshot(path=O+n+'_res.png'); ck(n+' resultado con doctrina',g.locator('#flV .cree-c').count()==1)
        g.locator('#flV .fl-m').click(); g.wait_for_timeout(500); g.screenshot(path=O+n+'_oye2.png'); ck(n+' escucha visible dentro del buscador',g.evaluate(arriba)); di(g,'Génesis capítulo tres versículo dieciséis'); print(g.input_value('#flQ'))
        g.keyboard.press('Escape'); g.evaluate("window.flCierra()"); g.evaluate("document.querySelector('[data-tab=vMore]').click()"); g.wait_for_timeout(500); g.evaluate("document.querySelector('#vMore [data-mas=dic]').click()"); g.wait_for_timeout(1500)
        for q in('lavatorio','matrimonio','licor'): g.fill('#dicQ',q); g.wait_for_timeout(500); ck(n+' '+q,g.locator('.cree-c').count()>=1); g.screenshot(path=O+f'{n}_{q}.png')
    g=abre(390,780); g.evaluate("document.querySelector('#btnMic').click()"); g.wait_for_timeout(400); g.screenshot(path=O+'cel.png'); ck('cel',g.evaluate("()=>!!document.elementFromPoint(195,700).closest('#micVeil')")); di(g,'santa cena'); g.wait_for_timeout(1500); g.screenshot(path=O+'cel2.png'); print(g.locator('.sdef .cree-c').count(),E)
