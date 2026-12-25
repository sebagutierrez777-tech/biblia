# tson2.py "v,y,u,…": cuánto se oye cada sonido en el parlante de un celular (corta lo grave bajo ~350 Hz) y qué tanto sobresale del viento
from playwright.sync_api import sync_playwright
import numpy as np,sys
from scipy.signal import butter,sosfilt
s=open('/home/claude/b3/son.js').read(); js=s.replace('window.AudioContext || window.webkitAudioContext','window.__AC'); hp=butter(3,350,'hp',fs=44100,output='sos')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for L in sys.argv[1].split(','):
        k='esc'+L; g=b.new_page(); g.on('pageerror',lambda e:print('ERR',L,e)); g.goto('http://localhost:8861/meta.json'); g.set_content(f'<body><div class="es-img"><div class="es-3d" data-k="{k}" style="height:300px">x</div></div></body>')
        g.evaluate("()=>{localStorage.setItem('biblia.escSonido','true');window.__AC=class extends AudioContext{constructor(){super();const an=this.createScriptProcessor(4096,1,1);window.__buf=[];an.onaudioprocess=e=>{window.__buf.push(Array.from(e.inputBuffer.getChannelData(0)))};const c=this.createGain.bind(this);let f=0;this.createGain=()=>{const n=c();if(!f){f=1;n.connect(an);an.connect(super.destination)}return n}}}}")
        g.add_script_tag(content=js.replace('__MAPA__','{"%s|%s":"%s"}'%(L,L,k))); g.click('.es-3d'); g.wait_for_timeout(int(sys.argv[2]) if len(sys.argv)>2 else 12000)
        a=np.array(g.evaluate("()=>__buf.flat()")); c=sosfilt(hp,a); w=4410; e=np.sqrt((c[:len(c)//w*w].reshape(-1,w)**2).mean(1)); print(f'{L:6s} total {np.sqrt((a**2).mean()):.4f}  celular: medio {np.sqrt((c**2).mean()):.4f}  piso {np.percentile(e,20):.4f}  alto(p95) {np.percentile(e,95):.4f}',flush=True); g.close()
