# cuánto demora en abrirse un estudio en un teléfono lento: procesador 6 veces más lento, red 4G; argumentos: libro capítulo versículo (desde 0)
from playwright.sync_api import sync_playwright
import sys
B,C,V=[int(x) for x in sys.argv[1:4]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':393,'height':873},device_scale_factor=2.75,is_mobile=True,has_touch=True,service_workers='block')
    c.add_init_script("""localStorage.setItem('biblia.bienvenidaVista','1');localStorage.setItem('biblia.pos',JSON.stringify({b:%d,c:%d}));window.__lt=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push([e.startTime,e.duration]))).observe({entryTypes:['longtask']})"""%(B,C))
    g=c.new_page(); red=[]; g.on('request',lambda r:red.append(r.url.split('8861')[-1][-60:])); g.goto('http://localhost:8861/index.html'); g.wait_for_timeout(7000)
    g.evaluate("document.querySelector('nav [data-tab=vRead]').click()"); g.wait_for_timeout(3000)
    print(g.evaluate("document.querySelector('#vRead').innerText.slice(0,60)"))
    s=c.new_cdp_session(g); s.send('Emulation.setCPUThrottlingRate',{'rate':6}); s.send('Network.enable'); s.send('Network.emulateNetworkConditions',{'offline':False,'latency':120,'downloadThroughput':400000,'uploadThroughput':200000})
    for sel in (f'[data-v="{V}"]',f'[data-i="{V}"]'):
        if g.locator('#vRead '+sel+':not(.intro-k)').count(): g.locator('#vRead '+sel+':not(.intro-k)').first.evaluate('e=>e.click()'); break
    g.wait_for_timeout(1500); print('panel',g.evaluate("document.getElementById('actRef').textContent")); g.screenshot(path='/tmp/panel.png'); red.clear()
    s.send('Profiler.enable'); s.send('Profiler.start'); t=g.evaluate("performance.now()")
    r=g.evaluate("""()=>new Promise(ok=>{const a=performance.now(),E=document.getElementById('estBody');document.getElementById('actEst').click();let n=0;(function f(){if(E.querySelector('.es-v'))return requestAnimationFrame(()=>requestAnimationFrame(()=>ok(Math.round(performance.now()-a))));if(performance.now()-a>30000)return ok('no');requestAnimationFrame(f)})()})"""); print('ms hasta verse',r)
    g.wait_for_timeout(6000); P=s.send('Profiler.stop')['profile']
    print('tareas largas',[[round(a-t),round(d)] for a,d in g.evaluate("__lt") if a>t-5]); print(len(red),red[:30])
    S={}; n={x['id']:x for x in P['nodes']}
    for i,d in zip(P['samples'],P['timeDeltas']):
        f=n[i]['callFrame']; k=f['functionName']+':'+str(f['lineNumber']+1); S[k]=S.get(k,0)+d/1000
    print([(a,round(x)) for a,x in sorted(S.items(),key=lambda x:-x[1])[:16]]); print('nodos',g.evaluate("[document.querySelectorAll('*').length,document.querySelectorAll('#estBody *').length]"),'animaciones',g.evaluate("document.getAnimations().filter(a=>a.playState=='running').length")); g.screenshot(path='/tmp/perf.png')
