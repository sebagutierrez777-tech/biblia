# orar.py: pone el grupo de oración privado (js/orar.js, js/orar.css) en index.html; se puede repetir
import re
D='/home/claude/b3/js/'; f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read()
c='/*ORARCSS*/\n'+open(D+'orar.css',encoding='utf-8').read().strip()+'\n/*ORARCSSFIN*/\n'; j='  /*ORARJS*/\n'+open(D+'orar.js',encoding='utf-8').read()+'  /*ORARJSFIN*/\n'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
if '/*ORARJSFIN*/' in s:
    s=re.sub(r'/\*ORARCSS\*/\n.*?/\*ORARCSSFIN\*/\n',lambda m:c,s,flags=re.S); s=re.sub(r'  /\*ORARJS\*/\n.*?/\*ORARJSFIN\*/\n',lambda m:j,s,flags=re.S)
else:
    r('/*VIVOCSS*/\n',c+'/*VIVOCSS*/\n'); r('  /*VIVOJS*/\n',j+'  /*VIVOJS*/\n')
    r('  function renderGrupos(cod){\n    if (cod) return grVer(cod);','  var GR_OP = "";\n  function renderGrupos(cod){\n    GR_OP = cod || ""; if (GR_OP.indexOf("ot|") === 0) return renderOtro(GR_OP.slice(3)); OT = null;\n    if (cod) return grVer(cod);')
    r("""    if (!RKP) { el.innerHTML = h + cmNecesitaPerfil(); return; }
    var G = grMios();""","""    if (!RKP) { el.innerHTML = h + cmNecesitaPerfil() + otSeccion(); return; }
    var G = grMios(); h += otSeccion();""")
    r('"nubeHash", "nubeUlt"];','"nubeHash", "nubeUlt", "gruposOr"];')
    r('if (c.length !== 6){ toast("El código tiene 6 letras o números"); return; }','if (c.length === 14){ OT_PEND = c; renderMore("grupos", "ot|nuevo"); return; } if (c.length !== 6){ toast("El código tiene 6 letras o números"); return; }')
    r('var f = fsOut(d.fields); return grUnirse','var f = fsOut(d.fields); if (f.nm === OT_NM){ toast("Ese es un grupo de oración privado. Usa el código completo, de 14 letras."); return; } return grUnirse')
    r('<input id="grC" maxlength="6"','<input id="grC" maxlength="18"')
    # el código de la Sala y de la Carrera (6 letras) también sirve en la casilla de Duelo en vivo
    r('<input id="duCod" maxlength="4"','<input id="duCod" maxlength="6"')
    r('if (c.length !== 4){ duMsg("El código tiene 4 letras o números."); return; }','if (c.length === 6){ if (!n){ duMsg("Escribe tu nombre primero."); return; } VV_PEND = c; renderMore("sala"); return; } if (c.length !== 4){ duMsg("El código tiene 4 letras o números, o 6 si es de una sala o una carrera."); return; }')
open(f,'w',encoding='utf-8').write(s)
