D='/home/claude/b3/js/'; f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
r('  function grVer(c){\n',open(D+'leamos.js').read()+'  function grVer(c){\n')
r('own: f.o === r[2].uid, nm: f.nm };\n','own: f.o === r[2].uid, nm: f.nm, bk: f.bk }; if (LJF && LJF.c !== c) LJF = null;\n      h = ljPlan(GRX) ? masHead(f.nm, "grupos") + ljHtml(GRX) : h.replace(\'<div class="gr-yo">\', function(q){ return ljHtml(GRX) + q; });\n')
r('''>Salir del grupo</button>') + '</div>';
      el.innerHTML = h;''','''>Salir del grupo</button>') + '</div>';
      el.innerHTML = h; ljPreg();''')
r('indexOf(OP_CAD) === 0 || opLee(x)) return;','indexOf(OP_CAD) === 0 || opLee(x) || ljLee(x)) return;')
r('G.X.forEach(function(x){ h += grActividad(x, G, F); });','G.X.forEach(function(x){ if (!ljLee(x)) h += grActividad(x, G, F); });')
r("if (!G.X.length) h += '<p class=\"note\">'","if (G.X.every(ljLee)) h += '<p class=\"note\">'")
r('if (ids[k] || k === "rt") o[k]','if (ids[k] || k === "rt" || k === "cad") o[k]')
r('if (K.ids.indexOf(k) < 0 && k !== "rt") delete A[k]','if (K.ids.indexOf(k) < 0 && k !== "rt" && k !== "cad") delete A[k]',2)
r('.ej{display:grid;gap:12px}',open(D+'leamos.css').read().strip()+'\n.ej{display:grid;gap:12px}')
open(f,'w',encoding='utf-8').write(s)
