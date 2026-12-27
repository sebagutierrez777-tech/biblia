/* Idioma de la interfaz: cambia los textos en pantalla usando un diccionario (i18n/xx.json). El español es el original. */
(function(){
  var L = ""; try{ L = localStorage.getItem("biblia.ui") || ""; }catch(e){}
  var D = null, G = null, B = null, puesto = new WeakMap(), ATR = ["placeholder", "aria-label", "title", "alt"], NO = "script,style,noscript,textarea,[data-notr]", obs = null;
  function limpia(s){ return s.replace(/\s+/g, " ").trim(); }
  /* "Juan 3:16", "1 Corintios 9" → con el nombre del libro en el otro idioma */
  function cita(s){
    var m = /^([‹+] ?)?((?:[1-3] )?[A-ZÁÉÍÓÚ][a-záéíóúñ]+)( \d[\d:.,;\-– ]*(?: (?:y|al) \d+)?)?( ›)?$/.exec(s); if (!m || !B[m[2]]) return null;
    return (m[1] || "") + B[m[2]] + (m[3] || "").replace(" y ", " and ").replace(" al ", " to ") + (m[4] || "");
  }
  function una(s){
    if (!s || !/[a-záéíóúñ]/i.test(s)) return null;
    if (Object.prototype.hasOwnProperty.call(D, s)) return D[s];
    var c = cita(s); if (c) return c;
    if (/\d/.test(s)){ var n = s.match(/\d+/g), g = G[s.replace(/\d+/g, "#")]; if (g){ var i = 0; return g.replace(/#/g, function(){ return n[i++]; }); } }
    for (var k = 0; k < R.length; k++){ var m = R[k][0].exec(s); if (m) return R[k][1](m); }
    return null;
  }
  var R = [];
  function tr(s0){
    var s = limpia(s0); if (!s || s.length > 900) return null;
    var t = una(s);
    if (t == null && s.indexOf(" · ") > 0){ var hay = 0, p = s.split(" · ").map(function(x){ var y = una(x); if (y != null) hay = 1; return y == null ? x : y; }); if (hay) t = p.join(" · "); }
    if (t == null || t === s) return null;
    return (/^\s/.test(s0) ? " " : "") + t + (/\s$/.test(s0) ? " " : "");
  }
  function texto(n){ if (puesto.get(n) === n.data) return; var p = n.parentElement; if (!p || p.closest(NO)) return; var t = tr(n.data); if (t != null){ puesto.set(n, t); n.data = t; } }
  function atrib(e){ for (var i = 0; i < 4; i++){ var v = e.getAttribute(ATR[i]); if (v){ var t = tr(v); if (t != null) e.setAttribute(ATR[i], t); } } }
  function arbol(e){
    if (e.nodeType === 3) return texto(e); if (e.nodeType !== 1) return;
    var w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), n, T = []; while ((n = w.nextNode())) T.push(n); T.forEach(texto);
    atrib(e); e.querySelectorAll("[placeholder],[aria-label],[title],[alt]").forEach(atrib);
  }
  function mira(){
    if (obs) return; obs = new MutationObserver(function(M){ M.forEach(function(m){ if (m.type === "characterData") texto(m.target); else if (m.type === "attributes") atrib(m.target); else m.addedNodes.forEach(arbol); }); });
    obs.observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATR });
  }
  function carga(){
    return fetch("i18n/" + L + ".json").then(function(r){ if (!r.ok) throw 0; return r.json(); }).then(function(j){
      D = j.d; G = j.g; B = j.b; R = (j.r || []).map(function(x){ return [new RegExp(x[0]), function(m){ return x[1].replace(/\$(\d)(!?)/g, function(_, k, z){ var v = m[+k] || ""; return z ? (una(v) || v) : v; }); }]; });
      document.documentElement.lang = L; arbol(document.body || document.documentElement); mira();
    });
  }
  window.IDI = {
    l: L || "es",
    /* una cita escrita en el otro idioma, pasada al español para que la app la entienda */
    cita: function(q){ if (!B) return q; var m = /^\s*((?:[1-3]\s*)?[^\d]+?)\s*(\d.*)?$/.exec(q); if (!m) return q; var n = m[1].toLowerCase().replace(/\.$/, "").replace(/^psalm$/, "psalms").replace(/^song of songs$/, "song of solomon"), k, x = ""; for (k in B){ var y = B[k].toLowerCase(); if (y === n) return k + (m[2] ? " " + m[2] : ""); if (!x && n.length > 2 && y.indexOf(n) === 0) x = k; } return x && m[2] ? x + " " + m[2] : q; },
    pon: function(l){ try{ localStorage.setItem("biblia.ui", l); }catch(e){} if (l === (L || "es")) return Promise.resolve(); L = l; IDI.l = l; if (l === "es"){ location.reload(); return Promise.resolve(); } return carga(); }
  };
  if (L && L !== "es") carga().catch(function(){});
})();
