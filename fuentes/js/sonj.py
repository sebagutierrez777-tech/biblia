import re
f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read(); J=open('/home/claude/b3/js/sonj.js',encoding='utf-8').read().rstrip('\n')
if '/*SONJ*/' in s:
    i=s.index('  /*SONJ*/'); j=s.index('/*SONJFIN*/')+11; s=s[:i]+J+s[j:]
else:
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
    i=s.index('  function sfx(n){'); j=s.index('  document.addEventListener("pointerdown", function(e){ var b = e.target.closest && e.target.closest(".tv-b:not')
    s=s[:i]+J+'\n'+s[j:]
    i=s.index('  function muIni('); j=s.index('  function gmShell(id){'); s=s[:i]+s[i:j].replace('AC.destination','jBus().mu')+s[j:]
    i=s.index('  function gmFx(n){'); j=s.index('  function gmDib('); s=s[:i]+s[i:j].replace('AC.destination','jBus().fg')+s[j:]
    i=s.index('  function arpaMus('); j=s.index('var LEER = '); s=s[:i]+s[i:j].replace('AC.destination','jBus().mu')+s[j:]
    r('genea: 1, duelo: 1 }','genea: 1, duelo: 1, reto: 1 }')
    r('.tv-b:not([disabled]), .du-j, .gm-et, .pz-c, .mm-c"); if (b) sfx("tap");','.tv-b:not([disabled]), .du-j, .gm-et, .pz-c, .mm-c, .jg, .jg-mini, .du-card, .rt-card, .cs-b button, [data-ej], [data-rnext]"); if (b) sfx("tap"); else if (e.target.closest && e.target.closest("[data-gmgo]")) sfx("go");')
open(f,'w',encoding='utf-8').write(s); print('destination', s.count('AC.destination'))
