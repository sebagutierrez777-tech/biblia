# mide cada sonido de juego en un contexto sin parlante: volumen maximo, medio y duracion
from playwright.sync_api import sync_playwright
import re,wave,struct
J=open('/home/claude/b3/js/sonj.js').read(); s=open('/home/claude/site/index.html').read()
G=s[s.index('  function gmFx(n){'):s.index('  function gmDib(')]
H='''<script>var JAC,gmNB,store={get:(k,d)=>d};%s
%s
window.mide=async(n,g)=>{JAC=new OfflineAudioContext(1,44100*2.6,44100);JB=null;JNB=null;gmNB=null;SJ={r:+(g||0)-1,t:Date.now()};(g==='g'?gmFx:sfx)(n);var b=await JAC.startRendering(),d=b.getChannelData(0),p=0,e=0,l=0;for(var i=0;i<d.length;i++){var a=Math.abs(d[i]);if(a>p)p=a;if(a>.004)l=i;}for(i=0;i<l;i++)e+=d[i]*d[i];return [p.toFixed(2),Math.sqrt(e/Math.max(1,l)).toFixed(3),(l/44100).toFixed(2)]}</script>'''%(J,G)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.set_content(H)
    for n in 'tap tick flip pop ok no star turno next suave go p0 p3 n0 n7 n14 win'.split(): print(n,g.evaluate('n=>mide(n)',n))
    for n in re.findall(r'n === "(\w+)"',G): print('juego',n,g.evaluate('n=>mide(n,"g")',n))
