from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':393,'height':850},has_touch=True,is_mobile=True,service_workers='block')
    c.add_init_script("""localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.modoV1','true');localStorage.setItem('biblia.modo','"noche"');localStorage.setItem('biblia.modoHora','false');localStorage.setItem('biblia.modoAuto','false');localStorage.setItem('biblia.toneNoche','"grafito"')""")
    g=c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(6000)
    g.add_style_tag(content='.reg,.pr-cel,.ini,#iniSplash{display:none!important}')
    IR="k=>{document.querySelector('nav [data-tab=vFavs]').click();const x=document.createElement('button');x.dataset.mas=k;document.getElementById('vFavs').appendChild(x);x.click();x.remove()}"
    px="()=>{const c=document.getElementById('dvCv'),x=c.getContext('2d').getImageData(0,Math.floor(c.height*.95),c.width,20).data;let n=0;for(let i=0;i<x.length;i+=4)n+=x[i]+x[i+1]+x[i+2];return n}"
    g.evaluate(IR,'devoimg'); g.wait_for_timeout(2500); print('con',g.evaluate(px)); g.screenshot(path='/tmp/mk1.png')
    g.click('#dvMk'); g.wait_for_timeout(900); print('sin',g.evaluate(px)); g.screenshot(path='/tmp/mk2.png')
    g.evaluate(IR,'devoimg'); g.wait_for_timeout(1500); print('recordado', g.evaluate("[document.getElementById('dvMk').checked,localStorage.getItem('biblia.dvMarca')]"))
