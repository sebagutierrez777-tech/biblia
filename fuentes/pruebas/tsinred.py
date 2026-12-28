from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':393,'height':850},has_touch=True,is_mobile=True)
    c.add_init_script("""localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','true');localStorage.setItem('biblia.modo','"dia"');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false')""")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(9000); g.reload(); g.wait_for_timeout(6000)
    H="()=>document.head.insertAdjacentHTML('beforeend','<style>.reg,.pr-cel,.ini,#iniSplash{display:none!important}</style>')"; g.evaluate(H)
    IR="k=>{document.querySelector('nav [data-tab=vFavs]').click();const x=document.createElement('button');x.dataset.mas=k;document.getElementById('vFavs').appendChild(x);x.click();x.remove()}"
    g.evaluate(IR,'sinred'); g.wait_for_timeout(1500); g.evaluate("document.getElementById('srE').click()"); g.wait_for_timeout(9000)
    g.evaluate("document.getElementById('srO').click()"); g.wait_for_timeout(12000)
    g.evaluate("document.getElementById('main').scrollTop=9999"); g.wait_for_timeout(500); g.screenshot(path='/tmp/sr.png')
    print(g.evaluate("[...document.querySelectorAll('.sr-v')].slice(-4).map(x=>x.innerText.replace(/\\n/g,' '))"))
    c.set_offline(True); g.reload(); g.wait_for_timeout(5000)
    print('sin red', g.evaluate("""async()=>{const o={};for(const u of ['estudio/job.json','estudio/predica/job.json','estudio/predica/tito.json','data/kjv.json','data/blivre.json','data/biblla.json','data/rvr1960.json','estudio/gk/42/2.json']){try{const r=await fetch(u);o[u]=r.ok&&Object.keys(await r.json()).length}catch(e){o[u]='FALLA'}}return o}"""))
