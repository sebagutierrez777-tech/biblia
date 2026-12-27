  /* Leamos juntos: un libro por días, cada uno a su paso y una pregunta por lectura */
  var LJ_P = "Leamos juntos.", LJF = null, LJ_M = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
  function ljLee(x){ var m = (x.d || "").indexOf(LJ_P) === 0 && /(\d{4}-\d\d-\d\d) \((\d+)\.(\d+)\)$/.exec(x.d); if (!m) return null; var b = +m[2], p = +m[3], nc = META.books[b] && META.books[b][1].length; return nc && p ? { i: m[1], b: b, p: p, nc: nc, n: Math.ceil(nc / p) } : null; }
  function ljSale(i, n){ var d = new Date(i + "T12:00:00"); d.setDate(d.getDate() + n - 1); return d.getDate() + " de " + LJ_M[d.getMonth()]; }
  function ljRef(K, d){ var a = (d - 1) * K.p + 1, z = Math.min(K.nc, d * K.p); return META.books[K.b][0] + " " + a + (z > a ? (z === a + 1 ? " y " : " al ") + z : ""); }
  function ljNueva(){
    var f = LJF, nc = META.books[f.b][1].length, n = Math.ceil(nc / f.p), i = grHoy(new Date(Date.now() + f.m * 864e5)), h = '<div class="lj-f"><label for="ljB">¿Qué libro van a leer?</label><select id="ljB">';
    META.books.forEach(function(b, k){ h += '<option value="' + k + '"' + (k === f.b ? " selected" : "") + '>' + esc(b[0]) + ' (' + b[1].length + ' cap.)</option>'; });
    h += '</select><b>¿Cuánto por día?</b><div class="lj-r" role="group" aria-label="Capítulos por día">'; [1, 2, 3, 5].forEach(function(p){ h += '<button type="button" data-ljp="' + p + '" aria-pressed="' + (p === f.p) + '"' + (p > nc ? " disabled" : "") + '>' + p + (p === 1 ? " capítulo" : " capítulos") + '</button>'; });
    h += '</div><b>¿Cuándo parten?</b><div class="lj-r" role="group" aria-label="Día de inicio"><button type="button" data-ljm="0" aria-pressed="' + !f.m + '">Hoy</button><button type="button" data-ljm="1" aria-pressed="' + !!f.m + '">Mañana</button></div><p class="lj-q">' + esc(META.books[f.b][0]) + (n === 1 ? " en un día" : " en " + n + " días. Terminan el " + ljSale(i, n)) + '.</p><button type="button" class="btn" id="ljOk">Empezar a leer juntos</button><button type="button" class="btn ghost" id="ljNo">Ahora no</button></div>';
    return h;
  }
  function ljPlan(G){ return G.X.filter(ljLee)[0] || null; }
  function ljYo(G){ return G.M.filter(function(m){ return m.uid === G.uid; })[0] || {}; }
  function ljHtml(G){
    var x = ljPlan(G); if (!x) return G.own ? '<div class="lj" id="ljC">' + (LJF && LJF.c === G.c ? ljNueva() : '<div class="lj-v"><img src="' + escB() + 'orando-d.webp" alt=""><div><b>Leamos juntos</b><p>Elige un libro y repártanlo por días. Todos ven cómo va cada uno, sin competir.</p><button type="button" class="btn" data-ljc="' + G.bk + '">Elegir el libro</button></div></div>') + '</div>' : '';
    var K = ljLee(x), L = META.books[K.b][0], dia = grDias(K.i, grHoy()) + 1, yo = grA(ljYo(G))[x.id] || {}, n = Math.min(yo.n || 0, K.n), D = Math.max(0, Math.min(dia, K.n)), at = Math.max(0, D - n), sg = n + 1;
    var h = '<div class="lj" id="ljC"><div class="lj-e"><img src="' + escB() + 'orando-d.webp" alt=""><div><small>' + (dia < 1 ? "Parten mañana" : dia > K.n ? "Terminaron los " + K.n + " días" : "Día " + dia + " de " + K.n) + '</small><b>' + esc(L) + (K.n > 1 ? " en " + K.n + " días" : " en un día") + '</b></div></div>';
    if (n >= K.n) h += '<p class="lj-t"><b>Terminaste ' + esc(L) + '</b>Acompaña a los que todavía van leyendo.</p>';
    else {
      h += '<p class="lj-t"><b>' + (at > 1 ? "Te toca " : dia < 1 ? "La primera lectura es " : at ? "Hoy toca " : "La próxima lectura es ") + esc(ljRef(K, sg)) + '</b>' + (at > 1 ? "El grupo va " + (at - 1) + (at === 2 ? " lectura" : " lecturas") + " más adelante. Sigue a tu paso." : !at && dia >= 1 ? "Ya leíste lo de hoy." + ((yo.s || 0) > 1 ? " Llevas " + yo.s + " días seguidos." : "") : "") + '</p>';
      h += '<div class="lj-b"><button type="button" class="btn' + (at ? "" : " ghost") + '" data-ljl="' + K.b + ',' + (n * K.p) + '">' + (at ? "Leer ahora" : "Adelantar") + '</button><button type="button" class="btn ghost" data-ljy="' + sg + '">Ya lo leí</button></div>';
    }
    if (n) h += '<div class="lj-p" id="ljP" data-d="' + n + '"></div>';
    h += '<div class="lj-l"><small>Cómo va cada uno' + (D ? ". La marca muestra la lectura de hoy." : "") + '</small>';
    G.M.slice().sort(function(a, b){ return (b.uid === G.uid) - (a.uid === G.uid) || String(a.n).localeCompare(String(b.n), "es"); }).forEach(function(m){ var q = Math.min((grA(m)[x.id] || {}).n || 0, K.n); h += '<div><span>' + (m.uid === G.uid ? "Tú" : esc(m.n)) + '</span><i role="img" aria-label="' + q + ' de ' + K.n + ' lecturas"><u style="width:' + (q * 100 / K.n) + '%"></u>' + (D ? '<s style="left:' + (D * 100 / K.n) + '%"></s>' : '') + '</i><em>' + (q >= K.n ? "Terminó" : q ? "Cap. " + Math.min(K.nc, q * K.p) : "Por partir") + '</em></div>'; });
    h += '</div><div class="lj-b"><button type="button" class="btn ghost" data-ljw="1">Avisar al grupo</button>' + (n ? '<button type="button" class="btn ghost" data-ljz="' + n + '">Desmarcar</button>' : '') + '</div>' + (G.own ? '<button type="button" class="gr-del" data-grdx="' + esc(x.id) + '">Terminar este plan de lectura</button>' : '');
    return h + '</div>';
  }
  /* La pregunta sale del estudio del pasaje que se acaba de leer */
  function ljPreg(){
    var e = $("ljP"), G = GRX, x = G && ljPlan(G); if (!e || !x) return; var K = ljLee(x), d = +e.dataset.d, c1 = (d - 1) * K.p + 1, c2 = Math.min(K.nc, d * K.p);
    estCargar(K.b, c1 - 1).then(function(){ return EST.D[K.b]; }, function(){ return null; }).then(function(D){
      if ($("ljP") !== e) return; var P = ((D && D.per) || []).filter(function(p){ return p.d[0] >= c1 && p.d[0] <= c2 && /\?/.test(p.m || ""); }), p = P[P.length - 1] || (D && estPer(D, c2 - 1, 0)), t = p && /\?/.test(p.m || "") ? p.m : "¿Qué te llamó la atención de esta lectura?", mia = ((grA(ljYo(G))[x.id] || {}).p || {})[d];
      var h = '<small>Para conversar sobre ' + esc(ljRef(K, d)) + '</small><p>' + esc(t) + '</p>';
      G.M.forEach(function(m){ var q = ((grA(m)[x.id] || {}).p || {})[d]; if (q && !rkMala(q)) h += '<div class="lj-a"><b>' + (m.uid === G.uid ? "Tú" : esc(m.n)) + '</b>' + esc(q) + '</div>'; });
      e.innerHTML = h + '<textarea id="ljT"' + (mia ? " hidden" : "") + ' maxlength="140" rows="2" aria-label="Tu respuesta" placeholder="Escribe tu respuesta para el grupo">' + esc(mia || "") + '</textarea><button type="button" class="btn ghost" data-ljr="' + d + '">' + (mia ? "Cambiar mi respuesta" : "Responder al grupo") + '</button>';
    });
  }
  function ljGuarda(upd, msg, d){
    var G = GRX, x = ljPlan(G), K = ljLee(x), yo = ljYo(G), A, ids = {}, o = {}; if (!yo.uid){ yo = { uid: G.uid, n: RKP.n, d: 0 }; G.M.push(yo); }
    A = grA(yo); G.X.forEach(function(q){ ids[q.id] = 1; }); Object.keys(A).forEach(function(k){ if (ids[k] || k === "rt" || k === "cad") o[k] = A[k]; });
    var a = o[x.id] = Object.assign({}, o[x.id] || {}, upd); if (a.p){ var L = Object.keys(a.p).map(Number).sort(function(q, w){ return q - w; }); while (L.length > 1 && (L.length > 6 || JSON.stringify(o).length > 1500)) delete a.p[L.shift()]; }
    var doc = { n: RKP.n, l: RKP.l || "", u: Date.now(), a: JSON.stringify(o) }; if (d != null && G.bk === K.b) doc.d = d;
    return rkToken().then(function(t){ return fsUp("/grupos/" + G.c + "/m/" + t.uid, doc); }).then(function(){ yo.a = doc.a; if (doc.d != null) yo.d = d; if (msg) toast(msg); if (GRX === G) ljPinta(); });
  }
  function ljPinta(){ var e = $("ljC"); if (!e || !GRX) return; var t = document.createElement("div"); t.innerHTML = ljHtml(GRX); if (t.firstChild) e.replaceWith(t.firstChild); ljPreg(); }
  $("vMore").addEventListener("change", function(e){ if (e.target.id === "ljB"){ LJF.b = +e.target.value; if (LJF.p > META.books[LJF.b][1].length) LJF.p = 1; ljPinta(); } });
  $("vMore").addEventListener("click", function(e){
    if (masSub !== "grupos" || !GRX || !e.target.closest("#ljC")) return; var b, G = GRX, x = ljPlan(G), K = x && ljLee(x), yo = x && grA(ljYo(G))[x.id] || {}, mal = function(er){ if (b) b.disabled = false; pfError(er); };
    if ((b = e.target.closest("[data-ljc]"))){ LJF = { c: G.c, b: +b.dataset.ljc, p: 1, m: 0 }; ljPinta(); }
    else if ((b = e.target.closest("[data-ljp]"))){ LJF.p = +b.dataset.ljp; ljPinta(); }
    else if ((b = e.target.closest("[data-ljm]"))){ LJF.m = +b.dataset.ljm; ljPinta(); }
    else if (e.target.closest("#ljNo")){ LJF = null; ljPinta(); }
    else if ((b = e.target.closest("#ljOk"))){
      var f = LJF, n = Math.ceil(META.books[f.b][1].length / f.p), id = Date.now().toString(36), i = grHoy(new Date(Date.now() + f.m * 864e5)), dat = { ty: "reto", t: ("Leamos juntos: " + META.books[f.b][0]).slice(0, 50), d: LJ_P + " " + f.p + (f.p === 1 ? " capítulo" : " capítulos") + " al día desde el " + i + " (" + f.b + "." + f.p + ")", c: Date.now(), k: "otro", n: Math.max(7, Math.min(30, n)) }; b.disabled = true;
      rkToken().then(function(a){ dat.u = a.uid; return fsSet("/grupos/" + G.c + "/x/" + id, dat, true); }).then(function(){ LJF = null; toast("Plan de lectura listo"); if (masSub === "grupos") grVer(G.c); }, mal);
    }
    else if ((b = e.target.closest("[data-ljl]"))){ var q = b.dataset.ljl.split(","); go(+q[0], +q[1], 0); }
    else if ((b = e.target.closest("[data-ljy]"))){
      var d = +b.dataset.ljy, hoy = grHoy(), s = yo.l === hoy ? yo.s || 1 : yo.l === grHoy(new Date(Date.now() - 864e5)) ? (yo.s || 0) + 1 : 1; b.disabled = true;
      ljGuarda({ n: d, l: hoy, s: s }, d >= K.n ? "Terminaste " + META.books[K.b][0] : "Lectura marcada", Math.min(K.nc, d * K.p)).then(function(){ try{ sfx(d >= K.n ? "win" : "suave"); buzz(25); prActividad(); if (d >= K.n) jxConfeti($("ljC")); }catch(z){} }, mal);
    }
    else if ((b = e.target.closest("[data-ljz]"))){ var dz = +b.dataset.ljz - 1; b.disabled = true; ljGuarda({ n: dz }, "Lectura desmarcada", Math.min(K.nc, dz * K.p)).catch(mal); }
    else if ((b = e.target.closest("[data-ljr]"))){ if ($("ljT").hidden){ $("ljT").hidden = false; b.textContent = "Guardar el cambio"; $("ljT").focus(); return; } var t = rkLimpio($("ljT").value), P = Object.assign({}, yo.p || {}); if (t.length < 2){ toast("Escribe tu respuesta"); return; } if (rkMala(t)){ toast("Por favor cuida las palabras"); return; } P[b.dataset.ljr] = t; b.disabled = true; ljGuarda({ p: P }, "Tu grupo ya puede leerla").catch(mal); }
    else if (e.target.closest("[data-ljw]")){ var dd = Math.max(1, Math.min(K.n, grDias(K.i, grHoy()) + 1)); opEnvia("📖 " + G.nm + " está leyendo " + META.books[K.b][0] + (K.n > 1 ? " en " + K.n + " días" : "") + ".\n\n" + (grDias(K.i, grHoy()) < 0 ? "Partimos mañana con " : "Hoy toca ") + ljRef(K, dd) + ". Entra a la app › Más › Comunidad › Grupos y marca tu lectura. Si aún no estás en el grupo, únete con el código " + G.c + ".\n\n" + APP_URL); }
  });
