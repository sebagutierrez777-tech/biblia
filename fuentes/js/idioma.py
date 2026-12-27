# pone el motor de idioma en index.html (se puede repetir)
import re
f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read(); j='<script>/*IDIJS*/\n'+open('/home/claude/b3/js/idioma.js',encoding='utf-8').read()+'/*IDIFIN*/</script>\n'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
if '/*IDIFIN*/' in s: s=re.sub(r'<script>/\*IDIJS\*/\n.*?/\*IDIFIN\*/</script>\n',lambda m:j,s,flags=re.S)
else:
    r('\n<body','\n'+'<!--IDI-->'+'<body') if False else None
    s=s.replace('</head>\n',j+'</head>\n',1)
    SEG='<div class="seg idi-seg" role="group" aria-label="Idioma" data-notr><button type="button" data-idi="es">Español</button><button type="button" data-idi="en">English</button></div>'
    r('<h2 id="iniBienT">¡Bienvenido!</h2>\n',SEG+'\n<h2 id="iniBienT">¡Bienvenido!</h2>\n')
    r('      <h3 class="cfg-g">Lectura</h3>\n','      <h3 class="cfg-g">Idioma</h3>\n      '+SEG+'\n      <p class="note" id="idiNota" hidden>Los menús y la Biblia (King James) están en inglés. Los estudios, devocionales, sermones y preguntas de los juegos siguen en español mientras los traducimos.</p>\n      <h3 class="cfg-g">Lectura</h3>\n')
    r('.mo-seg{margin-top:6px}','.mo-seg{margin-top:6px}.idi-seg button{min-height:44px}.ini-card .idi-seg{width:100%;margin:0 0 14px}.ini-card .idi-seg{background:#e4e1f5}.ini-card .idi-seg button{flex:1;color:#4a4870}.ini-card .idi-seg button[aria-pressed="true"]{background:#fff;color:#3a2fb0}')
    r('  function applyFs(){','''  /* ---------- Idioma ---------- */
  function idiPinta(){ document.querySelectorAll("[data-idi]").forEach(function(b){ var on = b.dataset.idi === IDI.l; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); var n = $("idiNota"); if (n) n.hidden = IDI.l === "es"; }
  document.addEventListener("click", function(e){
    var b = e.target.closest("[data-idi]"); if (!b || b.dataset.idi === IDI.l) return; var l = b.dataset.idi, v = { es: "rvr1960", en: "kjv" }[l];
    if (v && ver(v) && (ver(cur.v).lang || "es") !== l){ cur.v = v; savePos(); }
    IDI.pon(l).then(function(){ idiPinta(); if (l !== "es"){ leoQ = cur.b + "." + cur.c; renderRead(); } }, function(){ IDI.l = "es"; toast("No se pudo cargar el idioma. Revisa tu conexión."); });
  });
  idiPinta();

  function applyFs(){''')
    r('  function parseRef(q){\n','  function parseRef(q){\n    if (IDI.l !== "es"){ var qi = IDI.cita(q); if (qi !== q){ var pi = parseRef0(qi); if (pi) return pi; } } return parseRef0(q);\n  }\n  function parseRef0(q){\n')
open(f,'w',encoding='utf-8').write(s)
