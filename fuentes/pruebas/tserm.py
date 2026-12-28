# abre el estudio de un versículo, mira el botón de prédica, lo abre, recorre siguiente/anterior y las tres pestañas. args: libro cap vers (desde 0)
from playwright.sync_api import sync_playwright
import sys
B,C,V=map(int,sys.argv[1:4])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport={'width':393,'height':850},is_mobile=True,has_touch=True,service_workers='block')
    c.add_init_script("localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.pos',JSON.stringify({b:%d,c:%d}))"%(B,C)); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(5000)
    g.evaluate("document.querySelector('nav [data-tab=vRead]').click()"); g.wait_for_timeout(1500)
    g.evaluate("i=>(document.querySelectorAll('#vRead .v')[i]).click()",V); g.wait_for_timeout(1000); g.evaluate("document.getElementById('actEst').click()"); g.wait_for_timeout(3500)
    print('boton:',g.evaluate("(document.querySelector('[data-pred]')||{}).innerText")); g.evaluate("document.querySelector('[data-pred]').click()"); g.wait_for_timeout(900)
    R=lambda:g.evaluate("[document.getElementById('predRef').textContent,document.getElementById('predBody').innerText.slice(0,160).replace(/\\n+/g,' / '),[].map.call(document.querySelectorAll('.pr-nav button'),x=>x.innerText.replace('\\n',' ')).join(' ## ')]")
    print(R()); g.screenshot(path='/tmp/serm.png')
    for t in ('ens','exe','ser'): g.evaluate("t=>document.querySelector('#predSh [data-ptab='+t+']').click()",t); g.wait_for_timeout(500); print(t,len(g.inner_text('#predBody')))
    g.evaluate("document.querySelector('[data-ppas=\"1\"]').click()"); g.wait_for_timeout(500); print(R()[0]); g.evaluate("document.querySelector('[data-ppas=\"-1\"]').click()"); g.wait_for_timeout(300); g.evaluate("document.querySelector('[data-ppas=\"-1\"]').click()"); g.wait_for_timeout(500); print(R()[0])
