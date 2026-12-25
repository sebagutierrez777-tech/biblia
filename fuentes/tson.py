# tson.py: cada sonido arranca sin errores y se mide (rms, brillo)
from playwright.sync_api import sync_playwright
import numpy as np
s=open('/home/claude/b3/son.js').read(); js=s.replace('window.AudioContext || window.webkitAudioContext','window.__AC')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for L,k in [(x,'esc'+x) for x in __import__('sys').argv[1].split(',')]:
        g=b.new_page(); g.on('pageerror',lambda e:print('ERR',L,e)); g.goto('http://localhost:8861/meta.json'); g.set_content(f'<body><div class="es-img"><div class="es-3d" data-k="{k}" style="height:300px">x</div></div></body>')
        g.evaluate("()=>{localStorage.setItem('biblia.escSonido','true');window.__AC=class extends AudioContext{constructor(){super();const an=this.createScriptProcessor(4096,1,1);window.__buf=[];an.onaudioprocess=e=>{window.__buf.push(Array.from(e.inputBuffer.getChannelData(0)))};const c=this.createGain.bind(this);let f=0;this.createGain=()=>{const n=c();if(!f){f=1;n.connect(an);an.connect(super.destination)}return n}}}}")
        g.add_script_tag(content=js.replace('__MAPA__','{"%s|%s":"%s"}'%(L,L,k))); g.click('.es-3d'); g.wait_for_timeout(5500)
        a=np.array(g.evaluate("()=>__buf.flat()")); sp=np.abs(np.fft.rfft(a))**2; fr=np.fft.rfftfreq(len(a),1/44100); print(L,k,'max %.3f rms %.4f centro %d Hz'%(abs(a).max(),(a**2).mean()**.5,(sp*fr).sum()/sp.sum())); g.close()
