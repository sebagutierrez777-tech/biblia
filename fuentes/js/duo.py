# mete los juegos de a dos rehechos: js/duo.js (un teléfono), js/duoa.js (en vivo) y js/duo.css
F='/home/claude/site/index.html'; s=open(F,encoding='utf-8').read(); R=lambda n:open('/home/claude/b3/js/'+n,encoding='utf-8').read().rstrip('\n')
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
def corte(a,b,x,inc=0):
    global s
    i=s.index(a); j=s.index(b,i)+(len(b) if inc else 0); s=s[:i]+x+s[j:]
if '/*DUO*/' in s:
    corte('  /*DUO*/','/*DUOFIN*/',R('duo.js'),1); corte('  /*DUOA*/','/*DUOAFIN*/',R('duoa.js'),1); corte('/*DUOCSS*/','/*DUOCSSFIN*/',R('duo.css'),1)
else:
    corte('  function renderDos(){','  /* ---- Duelos de acción para Principiantes',R('duo.js')+'\n')
    corte('  var DUE_R = [','  function duCrear(j, rvDe){',R('duoa.js')+'\n')
    i=s.index('/*SONJ*/'); k=s.rindex('</style>',0,i); s=s[:k]+R('duo.css')+'\n'+s[k:]
    r('/^(p|lp|cp)$/.test(DOS && DOS.f || "")','/^(d2|pt)$/.test(DOS && DOS.f || "")')
    r('estrellas: "Atrapa las estrellas", simon: "Repite la señal"','estrellas: "Recoge el maná", simon: "Trompetas de Jericó"')
    i=s.index("      h += '<p class=\"sv-in\">Juega con otros, cada uno desde su teléfono.</p>';"); j=s.index("      h += '<p class=\"du-msg\" id=\"duMsg\" hidden></p>",i)
    s=s[:i]+'''      h += '<p class="sv-in">Juega con otros, cada uno desde su teléfono.</p>';
      h += '<div class="du-box"><label for="duNom">Tu nombre en el duelo</label><input id="duNom" maxlength="16" autocomplete="off" value="' + esc(nm) + '" placeholder="María G."><label for="duCod" style="margin-top:12px">¿Te mandaron un código?</label><div class="du-row"><input id="duCod" maxlength="6" autocomplete="off" autocapitalize="characters" placeholder="Código"><button type="button" class="btn" data-duunir>Unirme</button></div></div>';
      h += '<h3 class="pv-h">Crear un duelo de a dos</h3><div class="dj-l">' + djCard("data-ducrear", "simon", "Trompetas de Jericó", "Repite el toque de las bocinas y derriba el muro.", "jerico3", "Josué 6:20") + djCard("data-ducrear", "estrellas", "Recoge el maná", "El mismo maná cae para los dos. Llena más tu canasto.", "exodo16v13c", "Éxodo 16:4") + '</div>';
      h += '<div class="dj-m">' + djCard("data-ducrear", "pista", "¿Qué soy?", "Uno elige un personaje en secreto y el otro lo adivina con pistas.", "nicodemo3") + djCard("data-ducrear", "libros", "Ordena los libros", "Tres rondas. Gana el más rápido y sin errores.", "pablocarta3") + djCard("data-ducrear", "memoria", "Memoria por turnos", "Ocho parejas en el mismo tablero.", "noe3") + '</div>';
      h += '<h3 class="pv-h">Para todo el grupo</h3><div class="dj-l">' + djCard("data-mas", "carrera", "Carrera al templo", "De 2 a 4 personas. Contesta y tu personaje camina a Jerusalén.", "subida3") + djCard("data-mas", "sala", "Sala de la iglesia", "La pregunta en la pantalla y hasta 30 contestando con su teléfono.", "alabanza3") + '</div>';
'''+s[j:]
open(F,'w',encoding='utf-8').write(s)
p='/home/claude/b3/js/sonj.js'; t=open(p,encoding='utf-8').read()
if 't0: function' not in t: t=t.replace('    win: function(){','    t0: function(){ jBro(55, 0, .46, .2); jBro(67, 0, .3, .05); }, t1: function(){ jBro(60, 0, .46, .2); jBro(72, 0, .3, .05); }, t2: function(){ jBro(64, 0, .46, .19); jBro(76, 0, .3, .05); }, t3: function(){ jBro(67, 0, .46, .18); jBro(79, 0, .3, .05); },\n    win: function(){',1); open(p,'w',encoding='utf-8').write(t)
