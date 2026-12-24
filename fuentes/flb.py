# flb.py: buscador flotante para PC (se puede correr de nuevo: reemplaza su bloque)
import re
p='/home/claude/site/index.html'; s=open(p,encoding='utf8').read()
CSS=r'''/*FLB*/
#flP,#flV{display:none}
@media (min-width:700px){
html:not(.fl-on) #flP,html:not(.fl-on) #flV{display:none!important}
#flP{position:fixed;right:28px;bottom:92px;z-index:39;display:flex;align-items:center;gap:12px;height:58px;padding:0 10px 0 22px;border-radius:29px;background:#10182b;color:#f4f6fb;box-shadow:0 0 0 1px rgba(143,176,242,.45),0 12px 30px rgba(16,24,43,.32),0 0 34px rgba(79,120,207,.28);transition:transform .18s,opacity .18s}#flP:hover{transform:translateY(-2px)}#flP[hidden]{display:none}
#flP .a{display:flex;align-items:center;gap:12px;height:58px;padding:0;border:0;background:none;color:inherit;font-size:17px;font-weight:700}#flP kbd,.fl-esc{font:inherit;font-size:13.5px;font-weight:700;color:#d5ddf0;background:#26345a;border:0;border-radius:9px;padding:6px 10px}#flP svg.l{color:#8fb0f2}.fl-m{flex:none;width:40px;height:40px;border:0;border-radius:50%;background:#2e4d8c;color:#fff;display:grid;place-items:center}.fl-m:hover{background:#3b60ad}
body:has(.sheet.on) #flP,body:has(#actions.on) #flP,body:has(#vSearch.on) #flP,body:has(#vConc.on) #flP,body:has(#vMore.on[data-sec="juego"]) #flP,body.pred-on #flP,body.map-fs-on #flP,body:has(#player:not([hidden])) #flP,body:has(#pulpit:not([hidden])) #flP{display:none}body:has(#vRead.on) #flP{right:76px}
#flV:not([hidden]){position:fixed;inset:0;z-index:900;display:grid;justify-items:center;align-items:start;padding:min(11vh,96px) 24px 24px;background:rgba(20,26,42,.46);-webkit-backdrop-filter:blur(7px);backdrop-filter:blur(7px);animation:flA .16s ease-out}@keyframes flA{from{opacity:0}}
.fl-c{width:min(1000px,100%);height:min(590px,calc(100vh - 130px));max-height:calc(100dvh - 48px);display:flex;flex-direction:column;overflow:hidden;border-radius:28px;background:#10182b;color:#f4f6fb;box-shadow:0 0 0 1px rgba(143,176,242,.45),0 30px 80px rgba(8,12,26,.6),0 0 90px rgba(79,120,207,.35);animation:flB .2s cubic-bezier(.2,.8,.3,1)}@keyframes flB{from{transform:translateY(-14px) scale(.985)}}
.fl-h{flex:none;height:88px;display:flex;align-items:center;gap:18px;padding:0 22px 0 28px;border-bottom:1px solid #2c395a}.fl-h>svg{flex:none;color:#8fb0f2}.fl-h input{flex:1;min-width:0;border:0;outline:0;background:none;color:#f4f6fb;font:inherit;font-size:27px;font-weight:600}.fl-h input::placeholder{color:#8794b5}.fl-h .fl-m{width:50px;height:50px}.fl-esc{padding:10px 13px;font-size:14px}.fl-esc:hover{background:#33457a}
.fl-g{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 420px}@media (max-width:959px){.fl-g{grid-template-columns:minmax(0,1fr) min(300px,40%)}.fl-p img{height:150px}.fl-p h3{font-size:22px}.fl-p>div{padding:16px 18px 18px}.fl-l{padding:16px 10px}.fl-r{gap:12px;padding:8px 12px}.fl-h{height:76px}.fl-h input{font-size:23px}}@media (hover:none){#flP kbd{display:none}#flP .a{padding-right:6px}}.fl-g:has(.fl-p:empty){grid-template-columns:1fr}.fl-p:empty{display:none}.fl-c:has(.fl-p:empty){height:auto}.fl-l{overflow-y:auto;padding:18px 16px;scrollbar-width:thin;scrollbar-color:#3b4a73 transparent}.fl-l h2{margin:14px 0 8px 16px;font-family:var(--ui);font-size:15px;font-weight:700;color:#8fb0f2}.fl-l h2:first-child{margin-top:0}
.fl-r{width:100%;min-height:72px;margin-bottom:5px;padding:8px 16px;border:0;border-radius:16px;background:none;color:#f4f6fb;display:flex;align-items:center;gap:16px;text-align:left}.fl-r[aria-selected=true]{background:#26345a;box-shadow:inset 0 0 0 1.5px #8fb0f2}.fl-r i{flex:none;width:44px;height:44px;border-radius:14px;background:#2e4d8c;display:grid;place-items:center;font-style:normal;font-size:21px}.fl-r span{flex:1;min-width:0}.fl-r b{display:block;font-size:18.5px;font-weight:700;line-height:1.25}.fl-r small{display:block;margin-top:2px;font-size:15px;line-height:1.35;color:#b9c4de;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.fl-r em{flex:none;font-style:normal;font-size:14px;font-weight:600;color:#c7d1e8}.fl-r mark{background:none;color:#ffd98a}
.fl-n{margin:6px 16px;font-size:15.5px;line-height:1.5;color:#b9c4de}.fl-x{display:flex;flex-wrap:wrap;gap:8px;margin:4px 16px 14px}.fl-x button{min-height:42px;padding:0 16px;border:1px solid #3b4a73;border-radius:21px;background:none;color:#f4f6fb;font-size:15.5px;font-weight:600}.fl-x button:hover{background:#26345a}
.fl-p{border-left:1px solid #2c395a;min-height:0;display:flex;flex-direction:column}.fl-p img{flex:none;width:100%;height:190px;object-fit:cover;background:#1a2540}.fl-p>div{flex:1;min-height:0;padding:20px 24px 22px;display:flex;flex-direction:column;gap:9px}.fl-p h3{margin:0;font-family:var(--read);font-weight:600;font-size:25px;line-height:1.2;color:#f4f6fb}.fl-p p{margin:0;overflow-y:auto;font-size:17px;line-height:1.5;color:#dfe5f3;scrollbar-width:thin;scrollbar-color:#3b4a73 transparent}.fl-p small{font-size:15px;font-weight:700;color:#ffc53d}.fl-p .go{flex:none;min-height:54px;margin-top:auto;border:0;border-radius:16px;background:#ffc53d;color:#10182b;font-size:18px;font-weight:800}.fl-p .go:hover{background:#ffd062}
#flP button:focus-visible,#flV button:focus-visible{outline:3px solid #ffc53d;outline-offset:2px}
}
@media (prefers-reduced-motion:reduce){#flV,.fl-c{animation:none!important}#flP{transition:none}}
/*FLBFIN*/
'''
JS=r'''  /*FLB*/
  /* ---------- Buscador flotante (PC y tablet): Ctrl K ---------- */
  (function(){
    function sv(d, n){ return '<svg viewBox="0 0 24 24" width="' + n + '" height="' + n + '" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + d + '</svg>'; }
    var LUPA = '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>', MIC = '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/>';
    var IC = { Diccionario: '<path d="M4 19V5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h7M8 11h5"/>', Biblia: '<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M8 7h6M8 11h6M8 15h3"/>', Personaje: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.400 3.600-7 8-7s8 2.600 8 7"/>', Lugar: '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/>', Todos: LUPA };
    var P = document.createElement("div"), V = document.createElement("div"), R = [], sel = 0, tm = 0, listo = null, antes = null, mac = /Mac/.test(navigator.platform || ""), dedo = matchMedia("(hover:none)").matches, pq = { matches: false };
    function mide(){ pq.matches = innerWidth >= 700 && Math.min(screen.width, screen.height) >= 600; document.documentElement.classList.toggle("fl-on", pq.matches); } mide(); addEventListener("resize", mide);
    P.id = "flP"; P.innerHTML = '<button type="button" class="a" aria-haspopup="dialog">' + sv(LUPA, 22).replace("<svg", '<svg class="l"') + 'Buscar <kbd>' + (mac ? "⌘ K" : "Ctrl K") + '</kbd></button>' + (SR ? '<button type="button" class="fl-m" aria-label="Buscar con la voz">' + sv(MIC, 20) + '</button>' : ''); document.body.appendChild(P);
    V.id = "flV"; V.hidden = true; V.innerHTML = '<div class="fl-c" role="dialog" aria-modal="true" aria-label="Buscar en toda la app"><div class="fl-h">' + sv(LUPA, 28) + '<input type="text" id="flQ" autocomplete="off" spellcheck="false" placeholder="Busca lo que quieras" aria-label="Buscar en toda la app" role="combobox" aria-expanded="true" aria-controls="flL">' + (SR ? '<button type="button" class="fl-m" aria-label="Buscar con la voz">' + sv(MIC, 24) + '</button>' : '') + '<button type="button" class="fl-esc" aria-label="Cerrar">' + (dedo ? "Cerrar" : "Esc") + '</button></div><div class="fl-g"><div class="fl-l" id="flL" role="listbox" aria-label="Resultados"></div><div class="fl-p" id="flD" aria-live="polite"></div></div></div>'; document.body.appendChild(V);
    var Q = $("flQ"), L = $("flL"), D = $("flD");
    function carga(){ return listo || (listo = Promise.all([load(cur.v), loadPas(), loadFichas().catch(function(){}), loadTemas().catch(function(){}), loadNec().catch(function(){}), DIC ? 0 : getJSON("diccionario.json").then(function(j){ DIC = j.terminos; }, function(){})]).then(function(){ bqIndice(); }, function(e){ listo = null; throw e; })); }
    function pas(b, c, v){ if (!PAS) return null; var k = c * 1000 + (v == null ? 0 : v), m = null; PAS.p.forEach(function(p){ if (p[0] === b && k >= (v == null ? p[1] * 1000 : p[1] * 1000 + p[2]) && k <= p[3] * 1000 + p[4] && (!m || (p[3] - p[1]) < (m[3] - m[1]))) m = p; }); return m; }
    function corta(t, n){ t = (t || "").replace(/\s+/g, " ").trim(); return t.length > n ? t.slice(0, n - 1).replace(/[\s,;:.]+\S*$/, "") + "…" : t; }
    function rango(p){ return refText(p[0], p[1] - 1) + (p[1] === p[3] ? ":" + p[2] + "-" + p[4] : "–" + p[3]); }
    function xFicha(f, i, nota){ var r = f.r[0], p = pas(r[0], r[1], r[2]), lu = f.t === "l"; return { k: "f" + i, c: lu ? "Lugar" : "Personaje", t: f.n, s: nota || corta(f.d, 90), d: f.d, r: refText(r[0], r[1] - 1, r[2] - 1), e: p && p[7], b: lu ? "Ver el lugar" : "Ver a " + f.n.split(",")[0], f: function(){ openFicha(i); } }; }
    function busca(q){
      var O = [], core = norm(q).replace(/["«»]/g, "").replace(/[^a-z0-9ñ ]/g, " ").replace(/\s+/g, " ").trim(), ya = {}, r = parseRef(q); if (!core) return O;
      function pon(x){ if (ya[x.k]) return; ya[x.k] = 1; O.push(x); }
      if (r){ var p = pas(r.b, r.c + 1, r.v == null ? null : r.v + 1), t = vtxt(r.b, r.c + 1, (r.v || 0) + 1); pon({ k: "ref", c: "Biblia", t: refText(r.b, r.c, r.v), s: p ? p[5] : corta(t, 90), d: t, r: ver(cur.v).code, e: p && p[7], b: r.v == null ? "Leer el capítulo" : "Leer el versículo", f: function(){ go(r.b, r.c, r.v); } }); if (p) pon({ k: "p" + PAS.p.indexOf(p), c: "Biblia", t: p[5], s: rango(p), d: p[6], r: rango(p), e: p[7], b: "Leer el pasaje", f: function(){ go(p[0], p[1] - 1, p[2] - 1); } }); return O; }
      if (core.length < 2) return O;
      var qs = core.replace(/^(el|la|los|las|un|una) /, ""), F1 = [], F2 = [];
      (FICHAS || []).forEach(function(f, i){ var N = [f.n.split(",")[0]].concat(f.a || []).map(norm); if (N.indexOf(qs) >= 0) F1.push([f, i]); else if (qs.length >= 3 && N.some(function(n){ return n.indexOf(qs) === 0; })) F2.push([f, i]); });
      F1.slice(0, 3).forEach(function(x){ pon(xFicha(x[0], x[1])); });
      var A = [], B = []; (DIC || []).forEach(function(d){ var N = d.t.split(/ o |\/|,/).map(function(n){ return norm(n).trim(); }); if (N.some(function(n){ return n === qs || n + "s" === qs || n + "es" === qs || n === qs + "s" || n === qs + "es"; })) A.push(d); else if (qs.length >= 3 && N.some(function(n){ return n.indexOf(qs) === 0; })) B.push(d); });
      (A.length ? A.slice(0, 2) : B.slice(0, 2)).forEach(function(d){ var r0 = (d.r || [])[0], p = r0 && pas(r0[0], r0[1], r0[2]); pon({ k: "d" + d.t, c: "Diccionario", t: d.t, s: "Ve directo a la definición", d: d.d, r: r0 ? refText(r0[0], r0[1] - 1, r0[2] - 1) : "", e: p && p[7], b: "Abrir en el diccionario", f: function(){ tab("vMore"); renderMore("dic", d.t); } }); });
      if (!F1.length) F2.slice(0, 2).forEach(function(x){ pon(xFicha(x[0], x[1])); });
      var H = buscaHistorias(q, 6, 1), uno = bqUtiles(q).length < 2; if (uno) H = H.filter(function(h){ return h.n; }); H = H.slice(0, F1.length || A.length ? 3 : 4);
      if (!H.length && A.length) (A[0].r || []).slice(0, 4).forEach(function(r0){ var p = pas(r0[0], r0[1], r0[2]), i = p ? PAS.p.indexOf(p) : -1; if (p && H.length < 2 && !H.some(function(h){ return h.d.p === i; })) H.push({ d: { b: p[0], c: p[1], v: p[2], p: i, t: p[5], s: 0 }, n: 1 }); });
      H.forEach(function(h){ var x = h.d, p = x.p != null ? PAS.p[x.p] : null, t = x.s ? vtxt(x.b, x.c, x.v) || (p ? p[6] : "") : p[6]; pon({ k: x.s ? "s" + x.b + "." + x.c + "." + x.v : "p" + x.p, c: "Biblia", t: x.t, s: x.s ? bqRef(x) : rango(p), d: t, r: x.s ? bqRef(x) : rango(p), e: p && p[7], b: x.s ? "Leer el versículo" : "Leer el pasaje", f: function(){ go(x.b, x.c - 1, x.v - 1); } }); });
      if (H.length && H[0].d.p != null && O.length < 6 && !F1.length){ var z = PAS.p[H[0].d.p], g = { p: 0, l: 0 }; (FICHAS || []).forEach(function(f, i){ var tt = f.t === "l" ? "l" : "p"; if (g[tt] > (tt === "p" ? 1 : 0) || norm(f.n) === "jesus" || !f.r.some(function(r){ var k = r[1] * 1000 + r[2]; return r[0] === z[0] && k >= z[1] * 1000 + z[2] && k <= z[3] * 1000 + z[4]; })) return; g[tt]++; pon(xFicha(f, i, f.t === "l" ? "Donde ocurre este pasaje" : "Aparece en este pasaje")); }); }
      if (qs.length >= 3) MAS.filter(function(m){ return m[0] !== "cmp"; }).concat(GAMES).filter(function(m){ return (" " + norm(m[1])).indexOf(" " + qs) >= 0; }).slice(0, 2).forEach(function(m){ var jg = GAMES.indexOf(m) >= 0; pon({ k: "a" + m[0], c: jg ? "Juego" : "Sección", v: m[3], t: m[1], s: jg ? "Juega en la app" : m[2], d: m[2] || "", r: "", b: jg ? "Jugar" : "Abrir", f: function(){ tab("vMore"); renderMore(m[0]); } }); });
      if (typeof INT !== "undefined" && INT && INT.a){ var nq = " " + core + " ", qt = iToks(q); INT.a.map(function(a){ return { a: a, s: iScore(nq, qt, a.k) }; }).filter(function(x){ return x.s >= 2; }).sort(function(x, y){ return y.s - x.s; }).slice(0, 2).forEach(function(x){ var m = MAS.filter(function(k){ return k[0] === x.a.s; })[0]; pon({ k: "a" + x.a.s, c: "Sección", i: x.a.i, t: x.a.t, s: m ? m[2] : "Abrir esta parte de la app", d: m ? m[2] : "", r: "", b: "Abrir", f: function(){ tab("vMore"); renderMore(x.a.s); } }); }); }
      var T = core.split(" ").filter(Boolean), X = [], n = 0, RX = T.map(function(t){ return new RegExp("(^|[^a-z0-9])" + t); }), all = core.length > 2 ? getNorm(cur.v) : []; for (var i = 0; i < all.length; i++){ var a = all[i], ok = 1; for (var j = 0; j < RX.length; j++) if (!RX[j].test(a[3])){ ok = 0; break; } if (ok){ n++; if (X.length < 400) X.push(a); } }
      X.sort(function(x, y){ var e = new RegExp("(^|[^a-z0-9])" + T.join("[^a-z0-9]+") + "([^a-z0-9]|$)"); return (e.test(y[3]) ? 1 : 0) - (e.test(x[3]) ? 1 : 0); });
      X.slice(0, 5).forEach(function(a){ var p = pas(a[0], a[1] + 1, a[2] + 1), t = DATA[cur.v][a[0]][a[1]][a[2]]; pon({ k: "v" + a.slice(0, 3).join("."), g: 1, c: "Versículo", t: refText(a[0], a[1], a[2]), h: hl(t, T), d: t, r: ver(cur.v).code + (p ? " · " + p[5] : ""), e: p && p[7], b: "Leer el versículo", f: function(){ go(a[0], a[1], a[2]); } }); });
      if (n > 5) pon({ k: "todos", g: 1, c: "Todos", t: "Ver los " + n.toLocaleString("es-CL") + " versículos", s: "Con «" + q + "» en " + ver(cur.v).code, d: "Se abre el buscador completo, con filtros por testamento o por libro.", r: "", b: "Ver todos", f: function(){ todo(q); } });
      return O;
    }
    function todo(q){ $("q").value = q; tab("vSearch"); doSearch(); }
    function detalle(){
      [].forEach.call(L.querySelectorAll(".fl-r"), function(e, i){ e.setAttribute("aria-selected", i === sel ? "true" : "false"); if (i === sel){ Q.setAttribute("aria-activedescendant", e.id); var a = e.offsetTop - L.offsetTop, b = a + e.offsetHeight; if (a < L.scrollTop) L.scrollTop = sel ? a - 12 : 0; else if (b > L.scrollTop + L.clientHeight) L.scrollTop = b - L.clientHeight + 12; } });
      var x = R[sel]; if (!x){ D.innerHTML = ""; return; }
      var m = document.documentElement.getAttribute("data-modo") === "noche" ? "-n" : "-d", k = x.e || "", im = D.querySelector("img");
      var tx = '<h3>' + esc(x.t) + '</h3>' + (x.d ? '<p>' + esc(x.d) + '</p>' : '') + (x.r ? '<small>' + esc(x.r) + '</small>' : '') + '<button type="button" class="go">' + esc(x.b) + '</button>';
      if (im && im.dataset.k === k && k) D.querySelector("div").innerHTML = tx; else { D.innerHTML = (k ? '<img data-k="' + k + '" src="' + escB() + k + m + '.webp" alt="">' : '') + '<div>' + tx + '</div>'; im = D.querySelector("img"); if (im) im.onerror = function(){ im.remove(); }; }
    }
    function pinta(){
      var q = Q.value.trim(); sel = 0;
      if (!q){ R = []; var rec = store.get("flRec", []); L.innerHTML = (rec.length ? '<h2>Lo último que buscaste</h2><div class="fl-x">' + rec.map(function(t){ return '<button type="button" data-flq="' + esc(t) + '">' + esc(t) + '</button>'; }).join("") + '</div>' : '') + '<h2>Prueba con</h2><div class="fl-x">' + ["lavatorio de pies", "mujer del pozo", "no temas", "Jn 3 16", "David", "gracia"].filter(function(t){ return rec.indexOf(t) < 0; }).map(function(t){ return '<button type="button" data-flq="' + t + '">' + t + '</button>'; }).join("") + '</div><p class="fl-n">Busca pasajes, historias, personajes, lugares, palabras del diccionario o secciones de la app. ' + (dedo ? "Toca un resultado para abrirlo." : "Muévete con las flechas y abre con Enter.") + '</p>'; D.innerHTML = ""; return; }
      if (!listo || !PAS || !DATA[cur.v]){ L.innerHTML = '<p class="fl-n">Cargando…</p>'; carga().then(function(){ if (!V.hidden) pinta(); }, function(){ L.innerHTML = '<p class="fl-n">No se pudo cargar. Revisa tu conexión.</p>'; }); return; }
      R = busca(q); var g = 0, h = R.length && !R[0].g ? '<h2>Ir directo</h2>' : '';
      R.forEach(function(x, i){ if (x.g && !g){ g = 1; h += '<h2>Versículos</h2>'; } h += '<button type="button" class="fl-r" role="option" id="flr' + i + '" data-fli="' + i + '"><i>' + (x.v ? (x.v.indexOf("<svg") >= 0 ? x.v : sv(x.v, 23)) : x.i ? esc(x.i) : sv(IC[x.c] || IC.Biblia, 23)) + '</i><span><b>' + esc(x.t) + '</b><small>' + (x.h || esc(x.s || "")) + '</small></span>' + (x.g ? '' : '<em>' + x.c + '</em>') + '</button>'; });
      L.innerHTML = h || '<p class="fl-n">No encontré nada con «' + esc(q) + '». Prueba con otra palabra.</p><div class="fl-x"><button type="button" data-flt="1">Buscar parecidos</button></div>'; L.scrollTop = 0; detalle();
    }
    function abre(){ if (!pq.matches || !V.hidden) return; antes = document.activeElement; V.hidden = false; Q.value = ""; pinta(); Q.focus(); carga().catch(function(){}); }
    function cierra(){ if (V.hidden) return; V.hidden = true; if (antes && antes.focus && antes.isConnected) antes.focus({ preventScroll: true }); }
    window.flCierra = function(){ if (V.hidden) return false; cierra(); return true; };
    window.flEscribe = function(t){ if (V.hidden) abre(); Q.value = t; pinta(); Q.focus(); };
    function ir(){ var x = R[sel], q = Q.value.trim(); if (!x){ if (q){ cierra(); todo(q); } return; } var rec = store.get("flRec", []).filter(function(t){ return norm(t) !== norm(q); }); rec.unshift(q.slice(0, 40)); store.set("flRec", rec.slice(0, 5)); antes = null; cierra(); if (document.querySelector(".sheet.on")) closeSheets(); x.f(); }
    P.addEventListener("click", function(e){ if (e.target.closest(".fl-m")){ abre(); micStart("fl"); } else abre(); });
    Q.addEventListener("input", function(){ clearTimeout(tm); tm = setTimeout(pinta, 110); });
    V.addEventListener("click", function(e){ var b; if (e.target === V || e.target.closest(".fl-esc")) return cierra(); if (e.target.closest(".fl-m")) return micStart("fl"); if ((b = e.target.closest("[data-flq]"))){ Q.value = b.dataset.flq; pinta(); Q.focus(); return; } if (e.target.closest("[data-flt]")){ b = Q.value.trim(); cierra(); return todo(b); } if ((b = e.target.closest("[data-fli]"))){ sel = +b.dataset.fli; return ir(); } if (e.target.closest(".go")) ir(); });
    L.addEventListener("mousemove", function(e){ var b = e.target.closest("[data-fli]"); if (b && +b.dataset.fli !== sel){ sel = +b.dataset.fli; detalle(); } });
    V.addEventListener("keydown", function(e){
      if (e.key === "Escape"){ e.preventDefault(); e.stopPropagation(); cierra(); }
      else if (e.key === "ArrowDown" || e.key === "ArrowUp"){ if (!R.length) return; e.preventDefault(); sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + R.length) % R.length; detalle(); }
      else if (e.key === "Enter" && e.target === Q){ e.preventDefault(); clearTimeout(tm); if (tm) { var s0 = sel, n0 = R[sel] && R[sel].k; pinta(); if (R[s0] && R[s0].k === n0) sel = s0; tm = 0; } if (listo && PAS) ir(); }
      else if (e.key === "Tab"){ var F = [].filter.call(V.querySelectorAll("input,button"), function(x){ return x.offsetWidth; }), i = F.indexOf(document.activeElement); if (e.shiftKey && i <= 0){ e.preventDefault(); F[F.length - 1].focus(); } else if (!e.shiftKey && i === F.length - 1){ e.preventDefault(); F[0].focus(); } }
      e.stopPropagation();
    });
    document.addEventListener("keydown", function(e){ if ((e.ctrlKey || e.metaKey) && !e.shiftKey && !e.altKey && String(e.key).toLowerCase() === "k" && pq.matches){ e.preventDefault(); if (V.hidden) abre(); else cierra(); } });
  })();
  /*FLBFIN*/
'''.replace('4.400 3.600','4.4 3.6').replace('2.600 8 7','2.6 8 7')
s=re.sub(r'/\*FLB\*/\n#flP.*?/\*FLBFIN\*/\n','',s,flags=re.S); s=re.sub(r'  /\*FLB\*/\n  /\* -.*?/\*FLBFIN\*/\n','',s,flags=re.S)
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r('/*PLANOR*/\n.op-t','/*FLB*/\n'.join(['',''])[:0]+CSS+'/*PLANOR*/\n.op-t')
a='  window.__spokenRef = function(t){'; r(a,JS+a)
if 'micMode === "fl"' not in s:
    r('    if (micMode === "conc"){\n','    if (micMode === "fl"){ window.flEscribe(text.replace(/[.?!]+$/, "")); return; }\n    if (micMode === "conc"){\n')
if 'window.flCierra &&' not in s:
    r('      if ($("vnSh")){ window.vnCerrar(); arm(); return; }','      if (window.flCierra && window.flCierra()){ arm(); return; }\n      if ($("vnSh")){ window.vnCerrar(); arm(); return; }')
if 'BK_AB' not in s:
    r("""  function parseRef(q){
    var m = /""","""  /* Abreviaturas de siempre: Jn 3 16, 1 Co 13, Sal. 23.4 */
  var BK_AB = {}; "gn ge|ex|lv lev|nm num|dt|jos|jue jc|rt|1s 1sa 1sm|2s 2sa 2sm|1r 1re|2r 2re|1cr|2cr|esd|neh ne|est|jb|sal sl|pr prov|ec ecl|cnt cant ct|is|jr jer|lm lam|ez|dn dan|os|jl|am|abd ab|jon|mi miq|nah na|hab|sof|hag|zac|mal ml|mt mat|mr mc|lc luc|jn|hch hech hc|ro rom rm|1co|2co|ga gal|ef|fil flp|col|1ts 1tes|2ts 2tes|1ti 1tim|2ti 2tim|tit|flm|he heb|stg sant st|1p 1pe 1pd|2p 2pe 2pd|1jn|2jn|3jn|jud jd|ap apoc".split("|").forEach(function(a, i){ a.split(" ").forEach(function(k){ BK_AB[k] = i; }); });
  function parseRef(q){
    q = q.replace(/^\\s*([1-3])\\s+(?=[^\\d\\s])/, "$1 ").replace(/([^\\d\\s.])\\.\\s*(?=\\d)/, "$1 ").replace(/(\\D\\s+\\d{1,3})\\s+(\\d{1,3})\\s*$/, "$1:$2");
    var ab = /^\\s*([1-3]?\\s*[^\\d\\s]+)\\s+(\\d.*)$/.exec(q); if (ab){ var ai = BK_AB[norm(ab[1]).replace(/[\\s.]+/g, "")]; if (ai != null) q = bname(ai) + " " + ab[2]; }
    var m = /""".replace('\\\\','\\'))
open(p,'w',encoding='utf8').write(s); print('ok')
