# nav.py: Atrás vuelve a la pantalla anterior y a la misma altura (se corre una vez)
p='/home/claude/site/index.html'; s=open(p,encoding='utf8').read(); assert 'NAV = []' not in s
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r('  function tab(id){\n','''  /* ---------- Volver a la pantalla anterior, a la misma altura ---------- */
  /* Cada vez que cambia la pantalla se guarda la que se deja (vista, sección, altura y lo que estaba desplegado). La flecha ‹ y el botón Atrás del teléfono sacan la última. */
  var NAV = [], masOpt, navModo = "", navHecho = 0, navTm = 0;
  function navVista(){ var v = document.querySelector(".view.on"); return v ? v.id : ""; }
  function navClave(o){ return o == null || o === "" ? "" : typeof o === "object" ? JSON.stringify(o) : String(o); }
  function navEste(){ var v = navVista(), e = { v: v, top: $("main").scrollTop }; if (v === "vMore"){ e.s = masSub; e.o = masOpt; e.det = [].map.call($("vMore").querySelectorAll("details"), function(d){ return d.open ? 1 : 0; }); } if (v === "vRead"){ e.b = cur.b; e.c = cur.c; } return e; }
  function navPon(){ if (navModo || navHecho) return; navHecho = 1; setTimeout(function(){ navHecho = 0; }, 0); var e = navEste(); if (!e.v) return; NAV.push(e); if (NAV.length > 40) NAV.shift(); }
  function navSin(modo, fn){ var a = navModo; navModo = modo; try{ fn(); }finally{ navModo = a; } }
  function navAltura(t, det){
    clearInterval(navTm); var m = $("main"), n = 0; function pon(){ if (det) [].forEach.call($("vMore").querySelectorAll("details"), function(d, i){ if (det[i] != null && d.open !== !!det[i]) d.open = !!det[i]; }); m.scrollTop = t; return Math.abs(m.scrollTop - t) < 3; }
    pon(); if (!t) return; navTm = setInterval(function(){ if (pon() && n > 3 || ++n > 40) clearInterval(navTm); }, 60);
  }
  ["touchstart", "wheel", "pointerdown"].forEach(function(ev){ document.addEventListener(ev, function(){ clearInterval(navTm); }, { capture: true, passive: true }); });
  function navVuelve(){
    var e = NAV.pop(), aqui = navEste(); while (e && e.v === aqui.v && e.s === aqui.s && navClave(e.o) === navClave(aqui.o) && e.b === aqui.b && e.c === aqui.c) e = NAV.pop();
    if (!e) return false; volverA = null;
    navSin("atras", function(){ if (e.v === "vMore"){ if (navVista() !== "vMore") tab("vMore"); renderMore(e.s, e.o); } else if (e.v === "vRead" && (e.b !== cur.b || e.c !== cur.c)) go(e.b, e.c); else tab(e.v); });
    navAltura(e.top || 0, e.det); return true;
  }
  function tab(id){
    if (navVista() !== id) navPon();
''')
r('  document.querySelector("nav").addEventListener("click", function(e){ var b = e.target.closest("button"); if (!b) return; if (document.querySelector(".sheet.on")) closeSheets(); tab(b.dataset.tab); });','  document.querySelector("nav").addEventListener("click", function(e){ var b = e.target.closest("button"); if (!b) return; if (document.querySelector(".sheet.on")) closeSheets(); NAV = []; navSin("menu", function(){ tab(b.dataset.tab); }); });')
r('''    var el = $("vMore"); if ((sub || null) !== masSub) vt(el); masSub = sub || null;''','''    var el = $("vMore"), nv = (sub || null) !== masSub || navClave(opt) !== navClave(masOpt); if (nv && navVista() === "vMore") navPon(); if ((sub || null) !== masSub) vt(el); masSub = sub || null; masOpt = opt; if (nv && !navModo) $("main").scrollTop = 0;''')
# la flecha ‹ usa lo mismo; las pestañas no cuentan como pantalla nueva
r('''  $("vMore").addEventListener("click", function(e){
    if (!masSub) return;
''','''  $("vMore").addEventListener("click", function(e){
    if (e.target.closest(".cm-tabs, .op-q")){ navModo = "pestana"; setTimeout(function(){ navModo = ""; }, 0); }
    else if (e.target.closest(".mas-h .icon[data-mas], .mas-h .icon[data-op], .mas-h .icon[data-rs]") && NAV.length && navVuelve()){ e.stopImmediatePropagation(); return; }
    else if (e.target.closest(".mas-h .icon")){ navModo = "arriba"; setTimeout(function(){ navModo = ""; }, 0); }
    if (!masSub) return;
''')
r('function volver(){ var v = volverA;','function volver(){ if (volverA && NAV.length && NAV[NAV.length - 1].v === "vMore") return navVuelve(); var v = volverA;')
r('''      if (cur0 && cur0.id === "vRead" && volverA){ volver(); arm(); return; }
''','''      if (!(masSub === "resumen" && masOpt == null && document.querySelector(".rs-hero")) && NAV.length && navVuelve()){ arm(); return; }
      if (cur0 && cur0.id === "vRead" && volverA){ volver(); arm(); return; }
''')
r('leaving = false, depth = 0, MAXD = 8;','leaving = false, depth = 0, MAXD = 15;')
r('masSub = "resumen"; renderResumen(t.dataset.rs === "" ? null : +t.dataset.rs); return; }','renderMore("resumen", t.dataset.rs === "" ? null : +t.dataset.rs); return; }')
r('  $("vRead").addEventListener("click", function(e){ if (e.target.closest("[data-volver]"))','  $("vRead").addEventListener("click", function(e){ if (e.target.closest(".chip[data-b]")) navPon(); }, true);\n  $("vRead").addEventListener("click", function(e){ if (e.target.closest("[data-volver]"))')
open(p,'w',encoding='utf8').write(s); print('nav ok')
