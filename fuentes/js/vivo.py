import re
D='/home/claude/b3/js/'; f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read()
c='/*VIVOCSS*/\n'+open(D+'vivo.css',encoding='utf-8').read().strip()+'\n/*VIVOCSSFIN*/\n'; j='  /*VIVOJS*/\n'+open(D+'vivo.js',encoding='utf-8').read()+'  /*VIVOJSFIN*/\n'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
if '/*VIVOJSFIN*/' in s:
    s=re.sub(r'/\*VIVOCSS\*/\n.*?/\*VIVOCSSFIN\*/\n',lambda m:c,s,flags=re.S); s=re.sub(r'  /\*VIVOJS\*/\n.*?/\*VIVOJSFIN\*/\n',lambda m:j,s,flags=re.S)
else:
    r('.lj{border:1.5px solid',c+'.lj{border:1.5px solid')
    a='  (function(){ try{ var q = new URLSearchParams(location.search).get("duelo")'; r(a,j+a)
    r('    if (sub === "escena") return renderEscena();','    if (sub === "escena") return renderEscena();\n    if (sub === "carrera" || sub === "sala") return renderVivo();')
    b='<button type="button" class="du-card" data-mas="duelo">'; assert s.count(b)==1
    s=s.replace(b,'<button type="button" class="du-card" data-mas="carrera"><span class="rt-fire" aria-hidden="true">🏃</span><span><b>Carrera al templo</b><small>De 2 a 4 personas. Contesta y tu personaje camina a Jerusalén.</small></span><i aria-hidden="true">›</i></button><button type="button" class="du-card" data-mas="sala"><span class="rt-fire" aria-hidden="true">🙌</span><span><b>Sala de la iglesia</b><small>La pregunta en la pantalla y hasta 30 contestando con su teléfono.</small></span><i aria-hidden="true">›</i></button>\' + \''+b)
    for k in ('trivia','hecho','trio','crono'):
        s,n=re.subn(r"      h \+= '<button type=\"button\" class=\"du-j\" data-ducrear=\""+k+r"\">.*?</button>(</div>)?';\n",lambda m:("      h += '</div>';\n" if m[1] else ''),s); assert n==1,k
    r('''h += '<h3 class="pv-h">Crear un duelo</h3><div class="du-jg">';''','''h += '<button type="button" class="btn vv-b" data-mas="carrera">Ir a la Carrera al templo</button><h3 class="pv-h">Crear un duelo</h3><div class="du-jg">';''')
    r('''      h += '<h3 class="pv-h">Más juegos de duelo</h3><div class="du-jg">';\n      h += '</div>';\n''','')
open(f,'w',encoding='utf-8').write(s)
