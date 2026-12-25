# plan.py: pone el Plan de oración y ayuno en index.html (reemplaza el bloque si ya existe)
p='/home/claude/site/index.html'; s=open(p,encoding='utf8').read()
JS=r'''  /*PLANOR*/
  /* ---------- Plan de oración y ayuno ---------- */
  /* Cada día de oración enciende una lámpara y la escena va amaneciendo. La petición respondida queda como piedra en el memorial. Todo se guarda en el teléfono; lo que se comparte usa las peticiones y los retos de grupo que ya existen. */
  var OP_V = [[18,130,5],[39,6,6],[49,4,6],[18,34,4],[23,33,3],[41,18,1],[18,40,1],[39,7,7],[61,5,14],[18,55,17],[22,40,31],[57,4,16],[18,27,14],[44,12,12],[18,130,6],[50,4,2],[40,11,24],[18,62,8],[58,5,16],[18,145,18],[18,30,5],[34,2,3],[59,5,7],[18,5,3],[42,15,7],[48,3,20],[18,37,5],[44,8,26],[24,3,25],[22,41,10],[18,66,19],[57,10,23],[18,121,2],[8,1,27],[13,7,14],[26,10,12],[18,116,1],[22,65,24],[33,1,7],[18,138,3]];
  var OP_A = [["Una comida", "La dejas y oras en ese rato", "Hoy dejas una comida"], ["De Daniel", "Verduras, frutas y agua", "Hoy: ayuno de Daniel"], ["De pantallas", "Sin redes ni series", "Hoy ayunas de pantallas"], ["Solo oración", "Sin ayuno", ""]], OP_D = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"];
  var opF = null, opSel = null, opCad = null, OP_ATR = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>', OP_GEN = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.500 2.400 6.500 6M16 4.800a3.500 3.500 0 0 1 0 6.400M18 14.500c2.200.8 3.500 2.800 3.500 5.500"/></svg>';
  function opTodo(){ var o = store.get("planes", null); return o && o.act ? o : { act: [], hist: [] }; }
  function opGuarda(o){ store.set("planes", o); }
  function opPlan(id){ return opTodo().act.filter(function(p){ return p.id === id; })[0]; }
  function opCambia(id, fn){ var o = opTodo(); o.act.forEach(function(p){ if (p.id === id) fn(p); }); opGuarda(o); return opPlan(id); }
  function opDias(p){ return Object.keys(p.d || {}).sort(); }
  function opFecha(d, corto){ return new Date(d + "T12:00:00").toLocaleDateString("es-CL", corto ? { day: "numeric", month: "short" } : { month: "long", year: "numeric" }); }
  function opVerso(i){ var r = OP_V[i % OP_V.length], q = [cur.v, "rvr1960"], t = ""; q.forEach(function(v){ var D = DATA[v]; if (!t && D && D[r[0]] && D[r[0]][r[1] - 1]) t = D[r[0]][r[1] - 1][r[2] - 1] || ""; }); return { r: r, t: t.replace(/\s+/g, " ").trim().replace(/[,;:]$/, "…") }; }
  function opEsc(p, n){ return Math.min(1, n / Math.max(1, p.n)).toFixed(3); }
  function opEscena(alba, extra, cls){ return '<div class="op-e ' + (cls || "") + '"><img src="' + escB() + 'redentor3-n.webp" alt=""><img class="op-al" src="' + escB() + 'redentor3-d.webp" alt="" style="opacity:' + alba + '">' + (extra || "") + '</div>'; }
  /* Tarjeta que se ve arriba en Comunidad › Oración */
  function opTarjeta(){
    opBusca(); var o = opTodo(), p = o.act[0], g = opGr()[0], n = p ? opDias(p).length : 0;
    return '<button type="button" class="op-t" data-mas="plan" id="opTar"><img src="' + escB() + 'redentor3-' + (p && n / p.n > .5 ? "d" : "n") + '.webp" alt=""><span><b>' + (p || g ? esc((p || g).t) : "Plan de oración y ayuno") + '</b><small>' + (p ? (p.esp ? "En espera" : n + " de " + p.n + " días de oración") + (o.act.length + opGr().length > 1 ? " · " + (o.act.length + opGr().length) + " planes" : "") : g ? "Plan de " + esc(g.g) : "Ora por algo durante 3, 7, 21 o 40 días") + '</small></span>' + OP_ATR + '</button>';
  }
  function renderPlan(opt){
    var o = opTodo(), v = opt ? opt.split("|") : null;
    var gr = opGr(); if (!v) v = o.act.length + gr.length > 1 ? ["lista"] : o.act.length ? ["hoy", o.act[0].id] : gr.length ? ["grupo", gr[0].c, gr[0].id] : o.hist.length ? ["memorial"] : ["crear"];
    if (!DATA["rvr1960"] && !DATA[cur.v]){ $("vMore").innerHTML = masHead("Plan de oración y ayuno", "oracion") + '<p class="note">Cargando…</p>'; load("rvr1960").then(function(){ if (masSub === "plan") renderPlan(opt); }, function(){ if (masSub === "plan") $("vMore").innerHTML = masHead("Plan de oración y ayuno", "oracion") + '<p class="note">No se pudo cargar. Revisa tu conexión.</p>'; }); return; }
    masOpt = v.join("|");
    if (/^(hoy|cumplida|espera|juntos)$/.test(v[0]) && !opPlan(v[1])){ v = ["lista"]; masOpt = "lista"; }
    ({ lista: opLista, crear: opCrear, hoy: opHoy, cumplida: opCumplida, memorial: opMemorial, piedra: opPiedra, grupo: opGrupo, espera: opEspera, juntos: opJuntos, cadena: opCadena })[v[0]](v[1], v[2]);
  }
  function opVe(x, cambia){ navSin(cambia ? "cambia" : navModo, function(){ renderMore("plan", x); }); $("main").scrollTop = 0; }
  function opOlvida(){ NAV = NAV.filter(function(e){ return e.s !== "plan"; }); }
  function opCab(t, atras){ return '<div class="mas-h"><button type="button" class="icon" ' + (atras ? 'data-op="' + atras + '"' : 'data-mas="oracion"') + ' aria-label="Volver">‹</button><h2>' + esc(t) + '</h2></div>'; }
  function opLista(){
    var o = opTodo(), h = opCab("Mis planes de oración");
    o.act.forEach(function(p){ var n = opDias(p).length; h += '<button type="button" class="op-t" data-op="hoy|' + p.id + '"><img src="' + escB() + 'redentor3-' + (n / p.n > .5 ? "d" : "n") + '.webp" alt=""><span><b>' + esc(p.t) + '</b><small>' + (p.esp ? "En espera desde hace un tiempo" : n + " de " + p.n + " días de oración") + '</small></span>' + OP_ATR + '</button>'; });
    var G = opGr(); G.forEach(function(g){ h += '<button type="button" class="op-t" data-op="grupo|' + g.c + '|' + g.id + '"><img src="' + escB() + 'epafras3-d.webp" alt=""><span><b>' + esc(g.t) + '</b><small>Con ' + esc(g.g) + '</small></span>' + OP_ATR + '</button>'; });
    if (!o.act.length && !G.length) h += '<p class="note">No tienes planes activos.</p>';
    h += '<div class="op-b2">' + (o.act.length < 3 ? '<button type="button" class="op-am" data-op="crear">Empezar ' + (o.act.length + G.length ? "otro" : "un") + ' plan</button>' : '') + (o.hist.length ? '<button type="button" class="op-li" data-op="memorial">Mi memorial</button>' : '') + '</div>';
    $("vMore").innerHTML = h;
  }
  function opCrear(){
    opF = opF || { t: "", n: 21, a: 3, w: [1, 4], g: "" }; var f = opF, o = opTodo();
    var h = opCab("Orar por algo", o.act.length || o.hist.length ? "lista" : "") + opQuien(f) + '<label class="op-l" for="opT">' + (f.g ? "¿Por qué van a orar juntos?" : "¿Qué le estás pidiendo a Dios?") + '</label><textarea id="opT" class="op-tx" rows="2" maxlength="' + (f.g ? 100 : 120) + '" placeholder="Por la salud de mi mamá">' + esc(f.t) + '</textarea><h3 class="op-l">¿Por cuántos días?</h3><div class="op-n">';
    (f.g ? [7, 14, 21, 30] : [3, 7, 21, 40]).forEach(function(n){ h += '<button type="button" data-opn="' + n + '" aria-pressed="' + (n === f.n) + '">' + n + '</button>'; });
    h += '</div><h3 class="op-l">¿Quieres acompañarlo con ayuno?</h3><div class="op-a">';
    OP_A.forEach(function(a, i){ h += '<button type="button" data-opa="' + i + '" aria-pressed="' + (i === f.a) + '"><b>' + a[0] + '</b><small>' + a[1] + '</small></button>'; });
    h += '</div>';
    if (f.a < 3){ h += '<h3 class="op-l">' + (f.g ? "¿Qué días ayunan?" : "¿Qué días ayunas?") + '</h3><div class="op-w">'; [1, 2, 3, 4, 5, 6, 0].forEach(function(d){ h += '<button type="button" data-opw="' + d + '" aria-label="' + OP_D[d] + '" aria-pressed="' + (f.w.indexOf(d) >= 0) + '">' + (d === 3 ? "X" : OP_D[d][0]) + '</button>'; });
      h += '</div><p class="op-no">Si estás embarazada, tomas medicamentos, tienes una condición de salud o eres menor de edad, elige el de pantallas. Tu oración vale lo mismo.' + (f.g ? " En el grupo, quien no pueda ayunar ora igual." : "") + '</p>'; }
    $("vMore").innerHTML = h + '<button type="button" class="op-am op-gr" id="opEmp">' + (f.g ? "Empezar el plan del grupo" : "Empezar mi plan") + '</button>';
  }
  function opHoy(id, dia){
    var p = opPlan(id), D = opDias(p), hoy = grHoy(), ya = !!p.d[hoy], n = D.length; if (dia == null && !ya && n >= p.n) return opVe("espera|" + id, 1);
    var act = ya ? n : n + 1, sel = dia ? Math.max(1, Math.min(p.n, +dia)) : Math.min(p.n, act), on = sel <= n, V = opVerso(sel - 1), wd = new Date().getDay(), ay = p.a < 3 && p.w.indexOf(wd) >= 0, of = p.y && p.y[hoy];
    function esAy(i){ if (p.a > 2) return false; if (i <= n) return p.w.indexOf(new Date(D[i - 1] + "T12:00:00").getDay()) >= 0; var q = new Date(); q.setDate(q.getDate() + i - act); return p.w.indexOf(q.getDay()) >= 0; }
    var h = opCab("Mi plan de oración", opTodo().act.length + opGr().length > 1 ? "lista" : "") + opEscena(opEsc(p, sel > n ? (sel === act ? n : sel) : sel), '<i class="op-so"></i><div class="op-tt"><div class="op-fi"><small>Día ' + sel + ' de ' + p.n + '</small><button type="button" class="op-pi" data-op="juntos|' + id + '">' + OP_GEN + '<span id="opNo">' + (p.or || p.gx ? "Oran contigo" : "Pedir oración") + '</span></button></div><b' + (p.t.length > 34 ? ' class="la"' : '') + '>' + esc(p.t) + '</b></div>');
    h += '<div class="op-la' + (p.n < 7 ? " tres" : "") + '" role="group" aria-label="Días de tu plan">';
    for (var i = 1; i <= p.n; i++){ var li = i <= n; h += '<button type="button" data-opd="' + i + '" class="' + (li ? "on" : "") + (i === sel ? " se" : "") + (ya && i === n && !dia ? " nu" : "") + '" aria-label="Día ' + i + (li ? ", ya oraste" : "") + '"><i></i><img src="img/op/lam_' + (li ? "on" : "off") + '.webp" alt="" width="44" height="26"><u class="' + (esAy(i) ? "ay" : "") + '"></u></button>'; }
    h += '</div><p class="op-ley">' + (p.a < 3 ? '<span><u></u>Día de ayuno</span>' : '') + '<span>Cada día que oras queda encendido. Tócalo para verlo.</span></p>';
    h += '<div class="op-ve"><p>' + esc(V.t) + '</p><button type="button" data-opr="' + V.r.join(",") + '">' + esc(refText(V.r[0], V.r[1] - 1, V.r[2] - 1)) + '</button></div>';
    if (sel !== Math.min(p.n, act)) h += '<p class="op-no">' + (on ? "Oraste el " + new Date(D[sel - 1] + "T12:00:00").toLocaleDateString("es-CL", { weekday: "long", day: "numeric", month: "long" }) + "." : "Este día todavía no llega.") + '</p><button type="button" class="op-li op-gr" data-op="hoy|' + id + '">Volver a hoy</button>';
    else {
      if (ay) h += '<button type="button" class="op-ay" data-opy="' + id + '" aria-pressed="' + !!of + '"><i></i>' + (of ? "Ofreciste tu ayuno de hoy" : OP_A[p.a][2]) + '</button>';
      h += '<button type="button" class="op-am op-gr' + (ya ? " li" : "") + '" data-opo="' + id + '"' + (ya ? ' aria-pressed="true"' : '') + '>' + (ya ? "Hoy ya oraste" : "Ya oré hoy") + '</button><button type="button" class="op-li op-gr" data-op="cumplida|' + id + '">Dios respondió mi petición</button>' + (ya && n >= p.n ? '<button type="button" class="op-li op-gr" data-op="espera|' + id + '">Todavía espero la respuesta</button>' : '');
      h += '<div class="op-mi">' + (opTodo().act.length < 3 ? '<button type="button" data-op="crear">Empezar otro plan</button>' : '') + (opTodo().hist.length ? '<button type="button" data-op="memorial">Mi memorial</button>' : '') + '<button type="button" data-opx="' + id + '">Dejar este plan</button></div>';
    }
    $("vMore").innerHTML = h; opMueve($("vMore").querySelector(".op-e"), opEsc(p, n) > .5 ? "d" : "n"); opCuenta(p);
  }
  /* La escena cobra movimiento: el video va entre la noche y el amanecer */
  function opMueve(e, m, k){ if (!e || jxQuieto() || (navigator.connection && navigator.connection.saveData)) return; setTimeout(function(){ if (!e.isConnected) return; var v = document.createElement("video"); v.muted = v.loop = v.playsInline = true; v.setAttribute("aria-hidden", "true"); v.addEventListener("playing", function(){ v.classList.add("on"); }); v.addEventListener("error", function(){ v.remove(); }); v.src = escB() + (k || "redentor3") + "-" + m + ".mp4"; var al = e.querySelector(".op-al"); if (al && m === "n") e.insertBefore(v, al); else if (al){ v.style.setProperty("--op", al.style.opacity); al.after(v); } else e.querySelector("img").after(v); var q = v.play(); if (q && q.catch) q.catch(function(){}); }, 700); }
  function opCuenta(p){
    if (!p.or || !navigator.onLine) return;
    rkToken().then(function(){ return fsReq("GET", "/oracion/" + p.or); }).then(function(d){ var c = d && d.fields ? (fsOut(d.fields).pr || []).length : 0, e = $("opNo"); opCambia(p.id, function(q){ q.co = Math.max(q.co || 0, c); }); if (e) e.textContent = c ? c + (c === 1 ? " ora contigo" : " oran contigo") : "Compartida"; }).catch(function(){});
  }
  function opOrar(id){
    var hoy = grHoy(), p = opPlan(id); if (p.d[hoy]){ opCambia(id, function(q){ delete q.d[hoy]; }); renderMore("plan", "hoy|" + id); return; }
    p = opCambia(id, function(q){ q.d[hoy] = 1; delete q.esp; }); try{ sfx("suave"); buzz(25); }catch(e){} try{ prActividad(); }catch(e){}
    var y = $("main").scrollTop; renderMore("plan", "hoy|" + id); $("main").scrollTop = y; var L = $("vMore").querySelector(".op-la .nu"); if (L){ var g = L.parentNode; burst(g, L.offsetLeft + 12, L.offsetTop + 12, 12, "#ffc53d"); }
    var n = opDias(p).length; if (n >= p.n) setTimeout(function(){ if (masSub === "plan") toast("Completaste tus " + p.n + " días de oración"); }, 600);
  }
  function opEspera(id){
    var p = opPlan(id), n = opDias(p).length, V = opVerso(0);
    $("vMore").innerHTML = opCab("Mi plan de oración", opTodo().act.length + opGr().length > 1 ? "lista" : "") + '<div class="op-e"><img src="' + escB() + 'salmo130c-n.webp" alt=""><i class="op-so"></i><div class="op-tt"><small>' + esc(p.t) + '</small><b>Oraste ' + n + ' días. Dios te escuchó cada uno.</b></div></div><div class="op-ve"><p>' + esc(V.t) + '</p><button type="button" data-opr="18,130,5">' + esc(refText(18, 129, 4)) + '</button></div><div class="op-op"><button type="button" data-opm="' + id + '"><span><b>Seguir 7 días más</b><small>Conservas los días que ya oraste</small></span>' + OP_ATR + '</button><button type="button" data-op="juntos|' + id + '"><span><b>Pedir que oren conmigo</b><small>Tu grupo o toda la comunidad</small></span>' + OP_ATR + '</button><button type="button" data-ope="' + id + '"><span><b>' + (p.esp ? "Está en espera" : "Dejarla en espera") + '</b><small>' + (p.esp ? "Vuelve cuando quieras. Sigue aquí guardada." : "Queda guardada aquí hasta que Dios responda") + '</small></span>' + OP_ATR + '</button></div><button type="button" class="op-li op-gr" data-op="cumplida|' + id + '">Dios respondió mi petición</button><div class="op-mi">' + (opTodo().act.length < 3 ? '<button type="button" data-op="crear">Empezar otro plan</button>' : '') + (opTodo().hist.length ? '<button type="button" data-op="memorial">Mi memorial</button>' : '') + '</div>';
    opMueve($("vMore").querySelector(".op-e"), "n", "salmo130c");
  }
  function opCumplida(id){
    var p = opPlan(id), n = opDias(p).length, c = p.co || 0, h = opCab("Petición cumplida", "hoy|" + id) + '<div class="op-c"><div class="op-ce"><img src="' + escB() + 'redentor3-d.webp" alt=""><i class="op-lz"></i>';
    [[10, 58, 5], [18, 34, 4], [25, 70, 6], [31, 22, 4], [77, 56, 5], [85, 32, 4], [71, 72, 6], [90, 64, 4], [67, 26, 3], [80, 44, 5], [6, 74, 4], [38, 78, 3]].forEach(function(q, i){ h += '<u style="left:' + q[0] + '%;top:' + q[1] + '%;width:' + q[2] + 'px;height:' + q[2] + 'px;animation-delay:-' + (i * .7).toFixed(1) + 's"></u>'; });
    h += '</div><h3>¡Dios respondió!</h3><p class="op-pe">' + esc(p.t) + '</p><p class="op-pf">' + (n ? "Oraste " + n + (n === 1 ? " día" : " días") : "Dios respondió antes de tu primer día") + (c ? " y " + c + (c === 1 ? " persona oró contigo" : " personas oraron contigo") : "") + '.</p><label class="op-l" for="opTe">Cuenta lo que Dios hizo</label><textarea id="opTe" class="op-tx" rows="3" maxlength="220" placeholder="Los exámenes salieron bien y hoy volvió a la casa.">' + esc(p.te || "") + '</textarea>';
    h += RKP ? '<label class="op-sw"><input type="checkbox" id="opCo"><i></i>Compartir mi testimonio en Comunidad</label>' : '';
    $("vMore").innerHTML = h + '<button type="button" class="op-am op-gr" data-opk="' + id + '">Poner mi piedra de memoria</button></div>';
    try{ sfx("win"); }catch(e){} jxConfeti($("vMore").querySelector(".op-ce"));
  }
  function opPonPiedra(id, bt){
    var p = opPlan(id), te = rkLimpio($("opTe").value), co = $("opCo") && $("opCo").checked, h0 = store.get("orHoy", { d: "", n: 0 }), d0 = new Date().toISOString().slice(0, 10);
    if (co && te.length < 5){ toast("Escribe tu testimonio para compartirlo"); return; } if (co && rkMala(te)){ toast("Por favor cuida las palabras"); return; }
    function fin(){ var o = opTodo(); o.act = o.act.filter(function(x){ return x.id !== id; }); o.hist = o.hist.filter(function(x){ return x.id !== id; }); o.hist.unshift({ id: id, t: p.t, f: grHoy(), n: opDias(p).length, te: te, c: p.co || 0 }); opGuarda(o); if (p.or) fsSet("/oracion/" + p.or, { ok: 1 }, false).then(function(){ OR.L = null; }, function(){}); opOlvida(); opVe("memorial|nueva", 1); }
    if (!co) return fin();
    if (h0.d !== d0) h0 = { d: d0, n: 0 }; bt.disabled = true; bt.textContent = "Compartiendo…";
    rkToken().then(function(a){ var i = a.uid + "_" + Date.now().toString(36); return fsSet("/oracion/" + i, { n: RKP.n, l: RKP.l || "", t: "Testimonio: " + te, c: Date.now(), x: 0, u: a.uid, pr: [], am: [], gl: [], rep: [], ok: 0 }, true).then(function(){ return fsSet("/oracion/" + i, { ok: 1 }, false).catch(function(){}); }); }).then(function(){ h0.n++; store.set("orHoy", h0); OR.L = null; toast("Tu testimonio ya está en Comunidad"); fin(); }, function(er){ bt.disabled = false; bt.textContent = "Poner mi piedra de memoria"; pfError(er); });
  }
  function opMemorial(nueva){
    var o = opTodo(), H = o.hist, h = opCab("Mi memorial", o.act.length ? (o.act.length === 1 ? "hoy|" + o.act[0].id : "lista") : "") + '<div class="op-e"><img src="' + escB() + '1samu7c-d.webp" alt=""><i class="op-so"></i><div class="op-tt"><b>Hasta aquí nos ayudó Jehová</b><small>Eben-ezer · ' + esc(refText(8, 6, 11)) + '</small></div></div>';
    h += '<h3 class="op-l">' + (H.length === 1 ? "Una petición que Dios respondió" : H.length + " peticiones que Dios respondió") + '</h3><div class="op-ps">';
    H.forEach(function(x, i){ h += '<button type="button" data-op="piedra|' + x.id + '" class="' + (nueva && !i ? "nu" : "") + '"><i><img src="img/op/pie' + (H.length - 1 - i) % 4 + '.webp" alt=""></i><span><b>' + esc(x.t) + '</b><small>' + opFecha(x.f).replace(/^./, function(c){ return c.toUpperCase(); }) + (x.n ? " · " + x.n + (x.n === 1 ? " día" : " días") : "") + '</small></span></button>'; });
    $("vMore").innerHTML = h + '</div>' + (o.act.length < 3 ? '<button type="button" class="op-am op-gr" data-op="crear">Empezar otro plan</button>' : ''); opMueve($("vMore").querySelector(".op-e"), "d", "1samu7c");
    if (nueva){ try{ gmFx("piedra"); buzz([30, 40, 60]); }catch(e){} }
  }
  function opPiedra(id){
    var H = opTodo().hist, i = H.map(function(x){ return x.id; }).indexOf(id), x = H[i]; if (!x) return opMemorial();
    $("vMore").innerHTML = opCab("Piedra de memoria", "memorial") + '<div class="op-pd"><img src="img/op/pie' + (H.length - 1 - i) % 4 + '.webp" alt=""><h3>' + esc(x.t) + '</h3><small>Dios respondió el ' + new Date(x.f + "T12:00:00").toLocaleDateString("es-CL", { day: "numeric", month: "long", year: "numeric" }) + (x.n ? ", después de " + x.n + (x.n === 1 ? " día" : " días") + " de oración" : "") + '</small>' + (x.te ? '<p>' + esc(x.te) + '</p>' : '') + '</div><div class="op-b2"><button type="button" class="op-am" data-ops="' + id + '">Compartir</button><button type="button" class="op-li" data-opq="' + id + '">Quitar</button></div>';
  }
  /* ---- Plan compartido: vive como reto del grupo; cada persona guarda sus días en su propia ficha ---- */
  var OP_GP = "Plan del grupo.", OPG = null, OPO = {}, opBt = 0;
  function opGr(){ return (opTodo().gr || []).filter(function(g){ return grMios().some(function(m){ return m.c === g.c; }); }); }
  function opLee(x){
    var d = x.d || "", r = { p: "", a: 3, w: [] }; if (d.indexOf(OP_GP) !== 0) return null; d = d.slice(OP_GP.length).trim();
    var i = d.lastIndexOf(" · Ayuno: "); if (i >= 0){ var y = d.slice(i + 10); d = d.slice(0, i); OP_A.forEach(function(a, k){ if (k < 3 && y.indexOf(a[0]) === 0) r.a = k; }); r.w = y.indexOf("todos los días") >= 0 ? [0, 1, 2, 3, 4, 5, 6] : [0, 1, 2, 3, 4, 5, 6].filter(function(k){ return y.indexOf(OP_D[k].toLowerCase()) >= 0; }); }
    r.p = d; return r;
  }
  function opQ(c, col, n){ return fsReq("POST", "/grupos/" + c + ":runQuery", { structuredQuery: { from: [{ collectionId: col }], limit: n } }).then(function(r){ return (r || []).filter(function(x){ return x.document; }).map(function(x){ var d = fsOut(x.document.fields); d.id = x.document.name.split("/").pop(); return d; }); }); }
  /* Busca planes nuevos en mis grupos (cada diez minutos como mucho) */
  function opBusca(){
    if (!RKP || !navigator.onLine || Date.now() - opBt < 6e5) return; var G = grMios().slice(0, 6); if (!G.length) return; opBt = Date.now();
    Promise.all(G.map(function(g){ return opQ(g.c, "x", 30).then(function(X){ return X.filter(function(x){ return opLee(x) && Date.now() - x.c < (x.n + 14) * 864e5; }).map(function(x){ return { c: g.c, g: g.n, id: x.id, t: opLee(x).p, n: x.n, i: x.c }; }); }, function(){ return opGr().filter(function(q){ return q.c === g.c; }); }); })).then(function(R){
      var o = opTodo(), a = JSON.stringify(o.gr || []), L = [].concat.apply([], R).filter(function(g){ return !o.hist.some(function(h){ return h.id === g.id; }); }).sort(function(x, y){ return y.i - x.i; }); if (JSON.stringify(L) === a) return;
      o.gr = L; opGuarda(o); var e = $("opTar"); if (e && masSub === "oracion"){ var d = document.createElement("div"); d.innerHTML = opTarjeta(); e.replaceWith(d.firstChild); }
    }).catch(function(){});
  }
  function opQuien(f){
    if (!RKP) return ""; var G = grMios(), h = '<h3 class="op-l">¿Quién va a orar?</h3>'; if (!G.length) return h + '<p class="op-no">Por ahora, solo tú. Para orar con otros, primero <button type="button" class="op-en" data-mas="grupos">crea un grupo</button>.</p>';
    var falta = G.filter(function(g){ return OPO[g.c] == null; }), M = G.filter(function(g){ return OPO[g.c]; });
    if (falta.length && navigator.onLine && !opQuien.b){ opQuien.b = 1; rkToken().then(function(a){ return Promise.all(falta.map(function(g){ return fsReq("GET", "/grupos/" + g.c).then(function(d){ OPO[g.c] = !!d && fsOut(d.fields).o === a.uid; }, function(){ OPO[g.c] = false; }); })); }).then(function(){ opQuien.b = 0; if (masSub === "plan" && opF && $("opEmp")){ var foco = document.activeElement === $("opT"); opF.t = $("opT").value; opCrear(); if (foco){ $("opT").focus(); $("opT").setSelectionRange(999, 999); } } }, function(){ opQuien.b = 0; }); }
    h += '<div class="op-q"><button type="button" data-opg="" aria-pressed="' + !f.g + '">Solo yo</button>'; M.forEach(function(g){ h += '<button type="button" data-opg="' + esc(g.c) + '" aria-pressed="' + (f.g === g.c) + '">' + esc(g.n) + '</button>'; });
    return h + '</div>' + (!M.length && !falta.length ? '<p class="op-no">El plan de un grupo lo empieza su encargado.</p>' : '');
  }
  function opCreaGr(f, tx, bt){
    if (rkMala(tx)){ toast("Por favor cuida las palabras"); return; } var i = Date.now().toString(36), W = [1, 2, 3, 4, 5, 6, 0].filter(function(d){ return f.w.indexOf(d) >= 0; }), ay = f.a < 3 && W.length, g = grMios().filter(function(q){ return q.c === f.g; })[0]; bt.disabled = true; bt.textContent = "Creando el plan…";
    rkToken().then(function(a){ return fsSet("/grupos/" + f.g + "/x/" + i, { ty: "reto", t: ("Plan: " + tx).slice(0, 50), d: OP_GP + " " + tx + (ay ? " · Ayuno: " + OP_A[f.a][0] + ", " + (W.length === 7 ? "todos los días" : W.map(function(d){ return OP_D[d].toLowerCase(); }).join(", ")) : ""), c: Date.now(), u: a.uid, k: ay ? "ayuno" : "orar", n: f.n }, true); }).then(function(){
      var o = opTodo(); o.gr = [{ c: f.g, g: g.n, id: i, t: tx, n: f.n, i: Date.now() }].concat(o.gr || []); opGuarda(o); opF = null; toast("Plan abierto en " + g.n); if (masSub === "plan") opVe("grupo|" + f.g + "|" + i, 1);
    }, function(er){ bt.disabled = false; bt.textContent = "Empezar el plan del grupo"; pfError(er); });
  }
  function opGrupo(c, id){
    var g = grMios().filter(function(q){ return q.c === c; })[0], el = $("vMore"), cab = opCab("Plan del grupo", opTodo().act.length + opGr().length > 1 ? "lista" : ""); if (!g) return opVe("lista", 1); el.innerHTML = cab + '<p class="note">Cargando…</p>';
    rkToken().then(function(a){ return Promise.all([fsReq("GET", "/grupos/" + c), opQ(c, "m", 100), opQ(c, "x", 30), a]); }).then(function(r){
      if (masSub !== "plan") return; var x = r[2].filter(function(q){ return q.id === id; })[0], pl = x && opLee(x);
      if (!r[0] || !pl){ var o = opTodo(); o.gr = (o.gr || []).filter(function(q){ return q.id !== id; }); opGuarda(o); el.innerHTML = cab + '<p class="note">Este plan ya no está en el grupo.</p><button type="button" class="op-am op-gr" data-op="crear">Empezar un plan</button>'; return; }
      OPG = { c: c, id: id, x: x, pl: pl, M: r[1], uid: r[3].uid, own: x.u === r[3].uid, g: g, cab: cab, ids: r[2].map(function(q){ return q.id; }), ver: "" }; opGrPinta();
    }).catch(function(){ if (masSub === "plan") el.innerHTML = cab + '<p class="note">No se pudo cargar. Revisa tu conexión.</p><button type="button" class="op-li op-gr" data-op="grupo|' + c + '|' + id + '">Intentar otra vez</button>'; });
  }
  function opGrYo(){ var K = OPG, y = K.M.filter(function(m){ return m.id === K.uid; })[0]; if (!y){ y = { id: K.uid, n: RKP.n }; K.M.push(y); } return y; }
  function opGrDia(){ return grDias(grHoy(new Date(OPG.x.c)), grHoy()) + 1; }
  function opGrGuarda(upd, listo){
    var K = OPG, yo = opGrYo(), A = grA(yo); Object.keys(A).forEach(function(k){ if (K.ids.indexOf(k) < 0) delete A[k]; }); A[K.id] = Object.assign({}, A[K.id] || {}, upd);
    return fsUp("/grupos/" + K.c + "/m/" + K.uid, { n: RKP.n, l: RKP.l || "", u: Date.now(), a: JSON.stringify(A) }).then(function(){ yo.a = JSON.stringify(A); if (masSub === "plan" && OPG === K) listo(); }, function(er){ if (masSub === "plan" && OPG === K) opGrPinta(); pfError(er); });
  }
  function opGrPinta(dia){
    var K = OPG, x = K.x, pl = K.pl, el = $("vMore"), hd = Math.max(1, opGrDia()), fin = hd > x.n, hoy = Math.min(hd, x.n), sel = dia ? Math.max(1, Math.min(x.n, dia)) : hoy, T = {}, tot = 0, y0 = $("main").scrollTop, res = null;
    K.M.forEach(function(m){ var a = grA(m)[K.id]; if (!a) return; if (m.id === x.u && a.ok) res = a; (a.q || []).forEach(function(d){ (T[d] = T[d] || []).push(m); tot++; }); });
    var yo = grA(opGrYo())[K.id] || {}, Q = yo.q || [], ya = Q.indexOf(hoy) >= 0 && !fin, ini = new Date(grHoy(new Date(x.c)) + "T12:00:00"), nM = K.M.length;
    function wd(i){ var q = new Date(ini); q.setDate(q.getDate() + i - 1); return q.getDay(); }
    function esAy(i){ return pl.a < 3 && pl.w.indexOf(wd(i)) >= 0; }
    if (res || K.ver === "resp"){ opGrFin(res, tot); return; }
    var lleva = Object.keys(T).length, S = T[sel] || [], V = opVerso(sel - 1), h = K.cab + opEscena(Math.min(1, lleva / x.n).toFixed(3), '<i class="op-so"></i><div class="op-tt"><div class="op-fi"><small>' + (fin ? "Terminaron los " + x.n + " días" : "Día " + sel + " de " + x.n) + '</small><button type="button" class="op-pi" data-mas="grupos">' + OP_GEN + '<span>' + esc(K.g.n) + '</span></button></div><b' + (pl.p.length > 34 ? ' class="la"' : '') + '>' + esc(pl.p) + '</b></div>');
    h += '<div class="op-la" role="group" aria-label="Días del plan del grupo">'; for (var i = 1; i <= x.n; i++){ var c = (T[i] || []).length; h += '<button type="button" data-opgd="' + i + '" class="gr' + (c ? " on" : "") + (i === sel ? " se" : "") + '" aria-label="Día ' + i + ', ' + c + (c === 1 ? " persona oró" : " personas oraron") + '"><i style="' + (c ? "opacity:" + (.35 + .65 * c / nM).toFixed(2) : "") + '"></i><img src="img/op/lam_' + (c ? "on" : "off") + '.webp" alt="" width="44" height="26"><em>' + (c || "") + '</em><u class="' + (esAy(i) ? "ay" : "") + '"></u></button>'; }
    h += '</div><p class="op-ley">' + (pl.a < 3 && pl.w.length ? '<span><u></u>Día de ayuno</span>' : '') + '<span>El número es cuántos oraron ese día</span></p>';
    h += '<div class="op-hoy"><b>' + (sel === hoy && !fin ? (S.length ? "Hoy " + (S.length === 1 ? "ha orado 1" : "han orado " + S.length) + " de " + nM : "Hoy nadie ha orado todavía") : "El día " + sel + (S.length ? (S.length === 1 ? " oró 1" : " oraron " + S.length) + " de " + nM : sel > hoy ? " todavía no llega" : " no hay registros")) + '</b>'; if (S.length){ h += '<div>'; S.slice(0, 24).forEach(function(m, k){ h += '<span><i style="background:' + ["#ffc53d", "#a9c4f5", "#a8dcb9", "#f3b7a0"][k % 4] + '">' + esc((m.n || "?").charAt(0).toUpperCase()) + '</i>' + esc(m.id === K.uid ? "Tú" : m.n) + '</span>'; }); h += '</div>'; } h += '</div>';
    if (sel !== hoy) h += '<button type="button" class="op-li op-gr" data-opgd="' + hoy + '">Volver a hoy</button>';
    else {
      h += '<div class="op-ve"><p>' + esc(V.t) + '</p><button type="button" data-opr="' + V.r.join(",") + '">' + esc(refText(V.r[0], V.r[1] - 1, V.r[2] - 1)) + '</button></div>';
      if (!fin){ if (esAy(hoy)){ var of = (yo.y || []).indexOf(hoy) >= 0; h += '<button type="button" class="op-ay" data-opgy="1" aria-pressed="' + of + '"><i></i>' + (of ? "Ofreciste tu ayuno de hoy" : ["Hoy el grupo deja una comida", "Hoy: ayuno de Daniel en grupo", "Hoy el grupo ayuna de pantallas"][pl.a]) + '</button>' + (pl.a < 2 ? '<p class="op-no">Si por salud, edad o embarazo no puedes ayunar, ora igual con tu grupo.</p>' : ''); }
        h += '<button type="button" class="op-am op-gr' + (ya ? " li" : "") + '" data-opgo="1"' + (ya ? ' aria-pressed="true"' : '') + '>' + (ya ? "Hoy ya oraste" : "Ya oré hoy") + '</button>'; }
      else h += '<p class="op-no">Entre todos oraron ' + tot + (tot === 1 ? " vez" : " veces") + ' por esta petición. ' + (K.own ? "Si Dios ya respondió, cuéntaselo al grupo." : "Dios los escuchó cada día.") + '</p>';
      if (K.own) h += '<button type="button" class="op-li op-gr" data-opgr="resp">Dios respondió la petición</button>';
      h += '<div class="op-mi"><button type="button" data-opgw="1">Avisar por WhatsApp</button><button type="button" data-op="cadena|' + K.c + '">Cadena de 24 horas</button>' + (opTodo().act.length < 3 ? '<button type="button" data-op="crear">Empezar otro plan</button>' : '') + (opTodo().hist.length ? '<button type="button" data-op="memorial">Mi memorial</button>' : '') + '</div>';
    }
    el.innerHTML = h; $("main").scrollTop = y0; if (!dia) opMueve(el.querySelector(".op-e"), lleva / x.n > .5 ? "d" : "n");
  }
  function opGrOrar(bt){
    var K = OPG, d = Math.min(opGrDia(), K.x.n), a = grA(opGrYo())[K.id] || {}, q = (a.q || []).slice(), i = q.indexOf(d); bt.disabled = true; if (i >= 0) q.splice(i, 1); else q.push(d); q.sort(function(x, y){ return x - y; });
    var s = 0, u = q.length ? q[q.length - 1] : 0; for (var k = u; q.indexOf(k) >= 0; k--) s++; var l = ""; if (u){ var D = new Date(grHoy(new Date(K.x.c)) + "T12:00:00"); D.setDate(D.getDate() + u - 1); l = grHoy(D); }
    opGrGuarda({ q: q, n: q.length, l: l, s: s, m: Math.max(a.m || 0, s) }, function(){ opGrPinta(); if (i < 0){ try{ sfx("suave"); buzz(25); prActividad(); }catch(e){} var L = $("vMore").querySelector(".op-la .se"); if (L) burst(L.parentNode, L.offsetLeft + 16, L.offsetTop + 14, 12, "#ffc53d"); } });
  }
  function opGrAyuno(bt){ var K = OPG, d = Math.min(opGrDia(), K.x.n), y = ((grA(opGrYo())[K.id] || {}).y || []).slice(), i = y.indexOf(d); bt.disabled = true; if (i >= 0) y.splice(i, 1); else y.push(d); opGrGuarda({ y: y }, function(){ opGrPinta(); try{ sfx("pop"); }catch(e){} }); }
  function opGrFin(res, tot){
    var K = OPG, el = $("vMore"), pu = opTodo().hist.some(function(h){ return h.id === K.id; }), h = K.cab + '<div class="op-c"><div class="op-ce"><img src="' + escB() + 'redentor3-d.webp" alt=""><i class="op-lz"></i></div><h3>¡Dios respondió!</h3><p class="op-pe">' + esc(K.pl.p) + '</p><p class="op-pf">' + esc(K.g.n) + ' oró ' + tot + (tot === 1 ? " vez" : " veces") + ' por esta petición.</p>';
    if (!res) h += '<label class="op-l" for="opTe">Cuéntale al grupo lo que Dios hizo</label><textarea id="opTe" class="op-tx" rows="3" maxlength="140" placeholder="Los exámenes salieron bien y hoy volvió a la casa."></textarea><button type="button" class="op-am op-gr" data-opgk="1">Contárselo al grupo</button></div><button type="button" class="op-li op-gr" data-opgr="">Volver al plan</button>';
    else h += (res.te ? '<p class="op-tes">' + esc(res.te) + '</p>' : '') + (pu ? '<button type="button" class="op-am op-gr" data-op="memorial">Ver mi memorial</button>' : '<button type="button" class="op-am op-gr" data-opgp="1">Poner mi piedra de memoria</button>') + '</div>';
    el.innerHTML = h; if (res && !K.fel){ K.fel = 1; try{ sfx("win"); }catch(e){} jxConfeti(el.querySelector(".op-ce")); }
  }
  function opGrResp(bt){ var te = rkLimpio($("opTe").value); if (rkMala(te)){ toast("Por favor cuida las palabras"); return; } bt.disabled = true; opGrGuarda({ ok: 1, te: te }, function(){ OPG.ver = ""; opGrPinta(); $("main").scrollTop = 0; }); }
  function opGrPiedra(){ var K = OPG, o = opTodo(), a = grA(opGrYo())[K.id] || {}, L = grA(K.M.filter(function(m){ return m.id === K.x.u; })[0] || {})[K.id] || {}; o.hist.unshift({ id: K.id, t: K.pl.p, f: grHoy(), n: (a.q || []).length, te: L.te || "", c: Math.max(0, K.M.length - 1) }); o.gr = (o.gr || []).filter(function(g){ return g.id !== K.id; }); opGuarda(o); opOlvida(); opVe("memorial|nueva", 1); }
  function opGrTarj(x, G, ya){ var K = opLee(x), d = grDias(grHoy(new Date(x.c)), grHoy()) + 1, n = G.M.filter(function(m){ var a = grA(m)[x.id]; return a && (a.q || []).indexOf(d) >= 0; }).length; return '🙏 ' + esc(K.p) + '</b><small>Plan de oración del grupo · ' + (d > x.n ? "Terminaron los " + x.n + " días" : "Día " + Math.max(1, d) + " de " + x.n) + '</small>' + (d <= x.n ? '<small>' + (n ? "Hoy " + (n === 1 ? "ha orado 1" : "han orado " + n) + " de " + G.M.length : "Hoy nadie ha orado todavía") + '</small>' : '') + '<button type="button" class="btn" data-opgv="' + esc(G.c) + '|' + esc(x.id) + '">Abrir el plan</button>'; }
  /* Orar acompañado: petición en Comunidad, cadena de 24 horas del grupo o un mensaje */
  function opJuntos(id){
    var p = opPlan(id), G = grMios(), h = opCab("Oren conmigo", "hoy|" + id) + '<div class="op-e"><img src="' + escB() + 'epafras3-d.webp" alt=""><i class="op-so"></i><div class="op-tt"><b>' + esc(p.t) + '</b></div></div><div class="op-op">';
    h += p.or ? '<div><span><b>Ya está en Comunidad</b><small>' + (p.co ? p.co + (p.co === 1 ? " persona ora" : " personas oran") + " contigo" : "Las personas pueden tocar «Estoy orando»") + '</small></span></div>' : RKP ? '<button type="button" data-opc="' + id + '"><span><b>Compartir en Comunidad</b><small>Todos la ven y pueden orar por ti</small></span>' + OP_ATR + '</button><label class="op-sw"><input type="checkbox" id="opX"><i></i>Publicar sin mi nombre</label>' : '<button type="button" data-mas="ranking"><span><b>Crear mi perfil</b><small>Para compartirla en Comunidad o con tu grupo</small></span>' + OP_ATR + '</button>';
    if (RKP) G.forEach(function(g){ h += '<button type="button" data-op="cadena|' + g.c + '|' + id + '"><span><b>Cadena de oración con ' + esc(g.n) + '</b><small>Cada persona toma una hora del día</small></span>' + OP_ATR + '</button>'; });
    if (RKP && !G.length) h += '<button type="button" data-mas="grupos"><span><b>Crear o unirme a un grupo</b><small>Para armar una cadena de 24 horas</small></span>' + OP_ATR + '</button>';
    h += '<button type="button" data-opi="' + id + '"><span><b>Invitar por WhatsApp</b><small>Envía tu petición a quien tú quieras</small></span>' + OP_ATR + '</button></div>';
    $("vMore").innerHTML = h;
  }
  function opCompartir(id, bt){
    var p = opPlan(id), x = $("opX") && $("opX").checked ? 1 : 0, d0 = new Date().toISOString().slice(0, 10), h0 = store.get("orHoy", { d: "", n: 0 }); if (h0.d !== d0) h0 = { d: d0, n: 0 };
    if (rkMala(p.t)){ toast("Por favor cuida las palabras"); return; } if (h0.n >= 3){ toast("Ya compartiste tres peticiones hoy. Mañana puedes seguir."); return; } bt.disabled = true;
    rkToken().then(function(a){ var i = a.uid + "_" + Date.now().toString(36); return fsSet("/oracion/" + i, { n: RKP.n, l: RKP.l || "", t: p.t, c: Date.now(), x: x, u: a.uid, pr: [], am: [], gl: [], rep: [], ok: 0 }, true).then(function(){ return i; }); }).then(function(i){ h0.n++; store.set("orHoy", h0); OR.L = null; opCambia(id, function(q){ q.or = i; }); toast("Petición publicada. La comunidad orará contigo."); if (masSub === "plan") renderMore("plan", "juntos|" + id); }, function(er){ bt.disabled = false; pfError(er); });
  }
  var OP_CAD = "Cadena de oración de 24 horas";
  function opHoras(x, M){ var T = {}; M.forEach(function(m){ var a = grA(m)[x.id]; if (a && a.h != null) T[a.h] = 1; }); return Object.keys(T).length; }
  function opCadena(c, id){
    var g = grMios().filter(function(q){ return q.c === c; })[0], el = $("vMore"), cab = opCab("Cadena de oración", id && opPlan(id) ? "juntos|" + id : "lista"); el.innerHTML = cab + '<p class="note">Cargando…</p>'; if (!g) return opVe("lista");
    function q(col, n){ return fsReq("POST", "/grupos/" + c + ":runQuery", { structuredQuery: { from: [{ collectionId: col }], limit: n } }).then(function(r){ return (r || []).filter(function(x){ return x.document; }).map(function(x){ var d = fsOut(x.document.fields); d.id = x.document.name.split("/").pop(); return d; }); }); }
    rkToken().then(function(a){ return Promise.all([fsReq("GET", "/grupos/" + c), q("m", 100), q("x", 30), a]); }).then(function(r){
      if (masSub !== "plan") return; if (!r[0]){ el.innerHTML = cab + '<p class="note">Este grupo ya no existe.</p>'; return; }
      var X = r[2].filter(function(x){ return (x.d || "").indexOf(OP_CAD) === 0; }).sort(function(a, b){ return (b.c || 0) - (a.c || 0); }), p = id && opPlan(id), x = (p && X.filter(function(y){ return y.id === p.gx; })[0]) || X[0], own = fsOut(r[0].fields).o === r[3].uid;
      opCad = { c: c, id: id, x: x, X: X, M: r[1], uid: r[3].uid, own: own, g: g, ids: r[2].map(function(x){ return x.id; }), sel: null }; opCadPinta(cab);
    }).catch(function(){ if (masSub === "plan") el.innerHTML = cab + '<p class="note">No se pudo cargar. Revisa tu conexión.</p>'; });
  }
  function opCadPinta(cab){
    var K = opCad, el = $("vMore"), p = K.id && opPlan(K.id); if (cab) K.cab = cab; var h = K.cab;
    var nueva = p && !p.gx ? (K.own ? '<button type="button" class="op-li op-gr" data-opz="1">Abrir una cadena por «' + esc(p.t) + '»</button>' : '') : '';
    if (!K.x){ el.innerHTML = h + '<p class="op-no">' + esc(K.g.n) + ' todavía no tiene una cadena de oración.' + (K.own ? ' Ábrela y cada persona del grupo elige una hora.' : ' La abre la persona encargada del grupo. Compártele tu petición.') + '</p>' + (nueva || '<button type="button" class="op-li op-gr" data-opi="' + (K.id || "") + '">Enviar mi petición por WhatsApp</button>'); return; }
    var T = {}, mio = null; K.M.forEach(function(m){ var a = grA(m)[K.x.id]; if (a && a.h != null){ (T[a.h] = T[a.h] || []).push(m); if (m.id === K.uid) mio = a.h; } }); var n = Object.keys(T).length, ah = new Date().getHours();
    if (K.sel == null || T[K.sel]){ K.sel = null; for (var i = 1; i <= 24; i++) if (!T[(ah + i) % 24]){ K.sel = (ah + i) % 24; break; } }
    function pt(r, g){ var t = (g - 90) * Math.PI / 180; return (r * Math.cos(t)).toFixed(2) + " " + (r * Math.sin(t)).toFixed(2); }
    h += '<div class="op-k"><h3>' + esc(K.x.t.replace(/^Cadena:\s*/, "")) + '</h3><small>' + esc(K.g.n) + '</small><div class="op-an"><svg viewBox="-165 -165 330 330" role="group" aria-label="' + n + ' de 24 horas cubiertas">';
    for (var k = 0; k < 24; k++){ var ll = !!T[k], mi = mio === k, se = K.sel === k && mio == null; h += '<path d="M' + pt(130, k * 15 - 6.2) + ' A130 130 0 0 1 ' + pt(130, k * 15 + 6.2) + '" class="' + (mi ? "mi" : ll ? "ll" : se ? "se" : "") + '" data-oph="' + k + '"' + (ll ? '' : ' tabindex="0" role="button" aria-label="Las ' + k + ':00, libre"') + '></path>'; }
    h += '<text y="-92">0 h</text><text x="96" y="5">6 h</text><text y="102">12 h</text><text x="-94" y="5">18 h</text></svg><div><b>' + n + '</b>de 24 horas<br>cubiertas</div></div><p>' + (mio != null ? "Tu hora es a las " + mio + ":00. Tu grupo cuenta contigo." : K.sel == null ? "Las 24 horas están cubiertas. ¡Gloria a Dios!" : "Toca una hora libre y quédate con ella.") + '</p><div class="op-tu">';
    var c = 0; for (var j = 0; j < 24 && c < 4; j++){ var hh = (ah + j) % 24; if (T[hh]) T[hh].slice(0, 1).forEach(function(m){ c++; h += '<div><i style="background:' + ["#ffc53d", "#a9c4f5", "#a8dcb9", "#f3b7a0"][c % 4] + '">' + esc((m.n || "?").charAt(0).toUpperCase()) + '</i><b>' + esc(m.n) + (T[hh].length > 1 ? " y " + (T[hh].length - 1) + " más" : "") + '</b><small>' + (j ? "A las " + hh + ":00" : "Ora ahora") + '</small></div>'; }); }
    h += '</div>' + (mio != null ? '<button type="button" class="op-li op-gr" data-opt="-1">Dejar mi hora</button>' : K.sel != null ? '<button type="button" class="op-am op-gr" data-opt="' + K.sel + '">Tomar las ' + K.sel + ':00</button>' : '') + '</div>' + nueva;
    if (K.X.length > 1){ h += '<h3 class="op-l">Otras cadenas del grupo</h3><div class="op-op">'; K.X.forEach(function(x){ if (x !== K.x) h += '<button type="button" data-opv="' + x.id + '"><span><b>' + esc(x.t.replace(/^Cadena:\s*/, "")) + '</b></span>' + OP_ATR + '</button>'; }); h += '</div>'; }
    el.innerHTML = h;
  }
  function opTurno(h, bt){
    var K = opCad, yo = K.M.filter(function(m){ return m.id === K.uid; })[0]; bt.disabled = true; if (!yo){ yo = { id: K.uid, n: RKP.n }; K.M.push(yo); } var A = grA(yo); Object.keys(A).forEach(function(k){ if (K.ids.indexOf(k) < 0) delete A[k]; }); var a = Object.assign({}, A[K.x.id] || {}); if (h < 0) delete a.h; else a.h = h; A[K.x.id] = a;
    fsUp("/grupos/" + K.c + "/m/" + K.uid, { n: RKP.n, l: RKP.l || "", u: Date.now(), a: JSON.stringify(A) }).then(function(){ yo.a = JSON.stringify(A); try{ sfx("suave"); }catch(e){} toast(h < 0 ? "Dejaste tu hora libre" : "Las " + h + ":00 son tuyas"); if (masSub === "plan") opCadPinta(); }, function(er){ bt.disabled = false; pfError(er); });
  }
  function opAbreCad(bt){
    var K = opCad, p = opPlan(K.id), x = { ty: "reto", t: ("Cadena: " + rkLimpio(p.t)).slice(0, 50), d: OP_CAD + ". Cada persona toma una hora.", c: Date.now(), u: K.uid, k: "orar", n: Math.max(7, Math.min(30, p.n)) }, i = Date.now().toString(36); if (rkMala(x.t)){ toast("Por favor cuida las palabras"); return; } bt.disabled = true;
    fsSet("/grupos/" + K.c + "/x/" + i, x, true).then(function(){ opCambia(K.id, function(q){ q.gx = i; q.g = K.c; }); x.id = i; K.ids.push(i); K.X.unshift(x); K.x = x; K.sel = null; toast("Cadena abierta en " + K.g.n); if (masSub === "plan") opCadPinta(); }, function(er){ bt.disabled = false; pfError(er); });
  }
  function opEnvia(t){ if (navigator.share) navigator.share({ text: t }).catch(function(){}); else try{ navigator.clipboard.writeText(t).then(function(){ toast("Copiado para compartir"); }); }catch(e){} }
  $("vMore").addEventListener("click", function(e){
    if (masSub !== "plan") return; var b, f = opF, t = e.target;
    if ((b = t.closest("[data-op]"))){ if (b.dataset.op === "crear") opF = null; opVe(b.dataset.op || undefined); return; }
    if (f && $("opT")) f.t = $("opT").value;
    if ((b = t.closest("[data-opn]"))){ f.n = +b.dataset.opn; opCrear(); }
    else if ((b = t.closest("[data-opa]"))){ f.a = +b.dataset.opa; if (f.a === 0 && f.w.length > 3) f.w = f.w.slice(0, 3); opCrear(); }
    else if ((b = t.closest("[data-opw]"))){ var d = +b.dataset.opw, i = f.w.indexOf(d); if (i >= 0) f.w.splice(i, 1); else if (f.a === 0 && f.w.length >= 3){ toast("Con tres días a la semana basta"); return; } else f.w.push(d); opCrear(); }
    else if ((b = t.closest("[data-opg]"))){ f.g = b.dataset.opg; if (f.g ? [7, 14, 21, 30].indexOf(f.n) < 0 : [3, 7, 21, 40].indexOf(f.n) < 0) f.n = 21; f.t = f.t.slice(0, f.g ? 100 : 120); opCrear(); }
    else if (t.closest("#opEmp")){ var tx = rkLimpio(f.t); if (tx.length < 3){ toast(f.g ? "Escribe la petición del grupo" : "Escribe tu petición"); $("opT").focus(); return; } if (f.g){ opCreaGr(f, tx, t.closest("#opEmp")); return; } var o = opTodo(), id = Date.now().toString(36); o.act.unshift({ id: id, t: tx, n: f.n, a: f.a < 3 && !f.w.length ? 3 : f.a, w: f.w, c: grHoy(), d: {}, y: {} }); opGuarda(o); opF = null; opVe("hoy|" + id, 1); }
    else if ((b = t.closest("[data-opd]"))){ var P = $("vMore").querySelector("[data-opo],[data-op^='hoy|']"), pid = P ? (P.dataset.opo || P.dataset.op.slice(4)) : opTodo().act[0].id, y = $("main").scrollTop; opHoy(pid, b.dataset.opd); $("main").scrollTop = y; }
    else if ((b = t.closest("[data-opr]"))){ var r = b.dataset.opr.split(","); go(+r[0], r[1] - 1, r[2] - 1); }
    else if ((b = t.closest("[data-opy]"))){ var h0 = grHoy(); opCambia(b.dataset.opy, function(q){ q.y = q.y || {}; if (q.y[h0]) delete q.y[h0]; else q.y[h0] = 1; }); try{ sfx("pop"); }catch(x){} var y2 = $("main").scrollTop; renderMore("plan", "hoy|" + b.dataset.opy); $("main").scrollTop = y2; }
    else if ((b = t.closest("[data-opo]"))) opOrar(b.dataset.opo);
    else if ((b = t.closest("[data-opm]"))){ opCambia(b.dataset.opm, function(q){ q.n = opDias(q).length + 7; delete q.esp; }); opVe("hoy|" + b.dataset.opm, 1); }
    else if ((b = t.closest("[data-ope]"))){ opCambia(b.dataset.ope, function(q){ q.esp = grHoy(); }); toast("Quedó en espera. Dios sigue obrando."); opEspera(b.dataset.ope); }
    else if ((b = t.closest("[data-opk]"))) opPonPiedra(b.dataset.opk, b);
    else if ((b = t.closest("[data-opc]"))) opCompartir(b.dataset.opc, b);
    else if ((b = t.closest("[data-opi]"))){ var pi = opPlan(b.dataset.opi); opEnvia("🙏 ¿Oras conmigo?\n\n" + (pi ? "Estoy orando " + pi.n + " días: " + pi.t + "." : "Estamos en una cadena de oración.") + "\n\nBiblia Multiversión · IDP Chile\n" + APP_URL); }
    else if ((b = t.closest("[data-ops]"))){ var hx = opTodo().hist.filter(function(q){ return q.id === b.dataset.ops; })[0]; opEnvia("🪨 Hasta aquí nos ayudó Jehová\n\nOré: " + hx.t + (hx.te ? "\n" + hx.te : "\nDios respondió.") + "\n\nBiblia Multiversión · IDP Chile"); }
    else if ((b = t.closest("[data-opq]"))){ if (b.dataset.ok){ var oq = opTodo(); oq.hist = oq.hist.filter(function(q){ return q.id !== b.dataset.opq; }); opGuarda(oq); NAV = NAV.filter(function(q){ return q.o !== "piedra|" + b.dataset.opq; }); opVe(oq.hist.length ? "memorial" : undefined, 1); } else { b.dataset.ok = 1; b.textContent = "Toca otra vez para quitarla"; } }
    else if ((b = t.closest("[data-opx]"))){ if (b.dataset.ok){ var ox = opTodo(); ox.act = ox.act.filter(function(q){ return q.id !== b.dataset.opx; }); opGuarda(ox); opOlvida(); opVe(undefined, 1); } else { b.dataset.ok = 1; b.textContent = "Toca otra vez para dejarlo"; } }
    else if ((b = t.closest("[data-oph]"))){ var hr = +b.dataset.oph; if (!b.classList.contains("ll") && !b.classList.contains("mi")){ opCad.sel = hr; opCadPinta(); } }
    else if ((b = t.closest("[data-opt]"))) opTurno(+b.dataset.opt, b);
    else if ((b = t.closest("[data-opgd]"))) opGrPinta(+b.dataset.opgd);
    else if ((b = t.closest("[data-opgo]"))) opGrOrar(b);
    else if ((b = t.closest("[data-opgy]"))) opGrAyuno(b);
    else if ((b = t.closest("[data-opgr]"))){ OPG.ver = b.dataset.opgr; opGrPinta(); $("main").scrollTop = 0; }
    else if ((b = t.closest("[data-opgk]"))) opGrResp(b);
    else if ((b = t.closest("[data-opgp]"))) opGrPiedra();
    else if (t.closest("[data-opgw]")) opEnvia("🙏 " + OPG.g.n + " está orando " + OPG.x.n + " días: " + OPG.pl.p + ".\n\nEntra a la app › Más › Comunidad y marca tu día. Si aún no estás en el grupo, únete con el código " + OPG.c + ".\n\n" + APP_URL);
    else if (t.closest("[data-opz]")) opAbreCad(t.closest("[data-opz]"));
    else if ((b = t.closest("[data-opv]"))){ opCad.x = opCad.X.filter(function(q){ return q.id === b.dataset.opv; })[0]; opCad.sel = null; opCadPinta(); $("main").scrollTop = 0; }
  });
  /*PLANORFIN*/
'''
CSS=r'''/*PLANOR*/
.op-t{position:relative;display:flex;align-items:flex-end;gap:10px;width:100%;min-height:112px;margin:0 0 16px;padding:14px 16px;border:0;border-radius:20px;overflow:hidden;background:#0d2a5c;color:#fff;text-align:left}.op-t img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.op-t::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(10,18,40,.82),rgba(10,18,40,.12))}.op-t span{position:relative;z-index:2;flex:1}.op-t svg{position:relative;z-index:2;flex:none}.op-t b{display:block;font-family:var(--read);font-size:20px;line-height:1.2}.op-t small{display:block;margin-top:4px;font-size:14.5px;color:#e6ecfa}
.op-e{position:relative;height:clamp(230px,58vw,340px);margin:0 0 14px;border-radius:22px;overflow:hidden;background:#0d2a5c;color:#fff}.op-e>img,.op-e>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.op-al{transition:opacity 1.4s ease}.op-e>video{opacity:0;transition:opacity .9s}.op-e>video.on{opacity:var(--op,1)}.op-so{position:absolute;inset:auto 0 0;height:70%;background:linear-gradient(rgba(12,18,36,0),rgba(12,18,36,.88) 82%)}
.op-tt{position:absolute;left:18px;right:18px;bottom:16px}.op-tt b{display:block;font-family:var(--read);font-weight:600;font-size:25px;line-height:1.22;overflow-wrap:anywhere}.op-tt b.la{font-size:20px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.op-tt small{display:block;margin:4px 0;font-size:15px;font-weight:700;color:#ffd98a}.op-fi{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:4px}.op-pi{min-height:44px;display:flex;align-items:center;gap:8px;padding:0 15px;border:0;border-radius:22px;background:rgba(12,18,36,.62);color:#fff;font-size:15px;font-weight:700}
.op-la{position:relative;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:2px;padding:8px;border-radius:20px;background:#141c33}.op-la.tres{grid-template-columns:repeat(3,minmax(0,1fr))}.op-la button{position:relative;height:50px;padding:0;border:0;border-radius:14px;background:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px}.op-la .se{background:#2f3f6b}.op-la img{position:relative;width:min(44px,96%);height:auto;opacity:.42}.op-la .se img{opacity:.85}.op-la .on img{opacity:1}.op-la i{position:absolute;left:calc(50% - 34px);top:-7px;width:42px;height:42px;border-radius:50%;opacity:0;background:radial-gradient(closest-side,rgba(255,176,58,.6),rgba(255,160,40,0))}.op-la .on i{opacity:1;animation:opAr 1.8s ease-in-out infinite alternate}.op-la button:nth-child(3n) i{animation-delay:-.7s}.op-la button:nth-child(4n) i{animation-delay:-1.3s}.op-la .nu img{animation:gPop .6s}.op-la u,.op-ley u{width:16px;height:3px;border-radius:2px}.op-la u.ay{background:#8fb0f2}@keyframes opAr{to{transform:scale(1.2)}}
.op-ley{display:flex;flex-wrap:wrap;gap:6px 18px;margin:9px 4px 14px;font-size:13px;color:var(--muted)}.op-ley span{display:flex;align-items:center;gap:7px}.op-ley u{background:#4f78cf}
.op-ve{margin:0 0 14px;padding:15px 18px;border-radius:18px;background:var(--surface);border:1px solid var(--line)}.op-ve p{margin:0;font-family:var(--read);font-size:19px;line-height:1.45}.op-ve button{min-height:40px;padding:0;border:0;background:none;color:var(--rubric);font-size:15px;font-weight:700}
.op-ay{width:100%;min-height:52px;margin:0 0 14px;padding:0 16px;border:0;border-radius:16px;background:color-mix(in srgb,#4f78cf 20%,var(--surface));color:var(--ink);display:flex;align-items:center;gap:12px;font-size:16px;font-weight:700;text-align:left}.op-ay i{flex:none;width:24px;height:24px;border-radius:50%;border:2px solid #4f78cf;display:grid;place-items:center}.op-ay[aria-pressed=true] i{background:#4f78cf}.op-ay[aria-pressed=true] i::after{content:"";width:6px;height:11px;margin-top:-3px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg)}
.op-am,.op-li{min-height:56px;padding:10px 18px;border-radius:18px;font-size:18px;font-weight:800;line-height:1.2}.op-am{border:0;background:#ffc53d;color:#10182b}.op-am.li{background:#16663f;color:#fff}.op-li{border:1.5px solid var(--line);background:var(--surface);color:var(--ink);font-weight:700;font-size:17px}.op-gr{display:block;width:100%;margin:0 0 12px}.op-am:active,.op-li:active{transform:scale(.98)}.op-b2{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:6px}
.op-mi{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 20px}.op-mi button{min-height:44px;padding:0 4px;border:0;background:none;color:var(--muted);font-size:15px;font-weight:600;text-decoration:underline;text-underline-offset:3px}.op-no{margin:4px 2px 14px;font-size:15px;line-height:1.5;color:var(--muted)}
.op-l{display:block;margin:18px 2px 10px;font-size:17px;font-weight:700;color:var(--ink)}.op-tx{box-sizing:border-box;width:100%;padding:14px 16px;border:1.5px solid var(--line);border-radius:16px;background:var(--surface);color:var(--ink);font:inherit;font-size:18px;line-height:1.4;resize:none}.op-n{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.op-n button{height:64px;border-radius:16px;border:2px solid var(--line);background:var(--surface);color:var(--ink);font-size:24px;font-weight:800}.op-n [aria-pressed=true],.op-w [aria-pressed=true],.op-q [aria-pressed=true]{background:#2e4d8c;border-color:#2e4d8c;color:#fff}
.op-a{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.op-a button{min-height:76px;padding:10px 14px;border-radius:16px;border:2px solid var(--line);background:var(--surface);color:var(--ink);text-align:left}.op-a b{display:block;font-size:17px}.op-a small{display:block;margin-top:3px;font-size:14px;color:var(--muted)}.op-a [aria-pressed=true]{border-color:#4f78cf;background:color-mix(in srgb,#4f78cf 18%,var(--surface))}.op-w{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-bottom:12px}.op-w button{height:46px;padding:0;border-radius:23px;border:2px solid var(--line);background:var(--surface);color:var(--ink);font-size:16px;font-weight:700}#opEmp{margin-top:22px}
.op-q{display:flex;flex-wrap:wrap;gap:8px}.op-q button{min-height:48px;padding:8px 18px;border-radius:24px;border:2px solid var(--line);background:var(--surface);color:var(--ink);font-size:16px;font-weight:700;overflow-wrap:anywhere}.op-en{padding:0;border:0;background:none;color:var(--rubric);font:inherit;font-weight:700;text-decoration:underline;text-underline-offset:3px}.op-la .gr{height:62px}.op-la .gr em{position:absolute;right:4px;top:2px;font-style:normal;font-size:12px;font-weight:800;color:#ffd98a}.op-hoy{margin:0 0 14px;padding:14px 16px;border-radius:18px;background:var(--surface);border:1px solid var(--line)}.op-hoy>b{font-size:17px}.op-hoy>div{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:10px}.op-hoy span{display:flex;align-items:center;gap:7px;font-size:15px}.op-hoy i{width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-weight:800;font-size:14px;color:#10182b}.op-c .op-tes{margin:16px 0 0;padding:14px 16px;border-radius:16px;background:#3a2118;font-family:var(--read);font-size:18px;line-height:1.45}.op-pi span{max-width:150px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.op-op{margin:0 0 14px;padding:2px 16px;border-radius:20px;background:var(--surface);border:1px solid var(--line)}.op-op>button,.op-op>div{width:100%;min-height:74px;padding:10px 0;border:0;border-top:1px solid var(--line);background:none;color:var(--ink);display:flex;align-items:center;gap:12px;text-align:left}.op-op>:first-child{border-top:0}.op-op span{flex:1}.op-op b{display:block;font-size:17.5px}.op-op small{display:block;margin-top:3px;font-size:14.5px;color:var(--muted)}.op-op svg{flex:none;color:var(--rubric)}
.op-sw{display:flex;align-items:center;gap:12px;min-height:50px;font-size:16px;font-weight:600}.op-sw input{position:absolute;opacity:0}.op-sw i{flex:none;position:relative;width:50px;height:30px;border-radius:15px;background:var(--muted);transition:background .2s}.op-sw i::after{content:"";position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:left .2s}.op-sw input:checked+i{background:#e59a1c}.op-sw input:checked+i::after{left:23px}.op-sw input:focus-visible+i{outline:3px solid #ffc53d;outline-offset:2px}
.op-c{margin-bottom:14px;padding:0 18px 18px;border-radius:22px;overflow:hidden;background:#2b1610;color:#fff6e6}.op-ce{position:relative;height:clamp(250px,68vw,380px);margin:0 -18px;overflow:hidden}.op-ce img{width:100%;height:100%;object-fit:cover}.op-ce::after{content:"";position:absolute;inset:auto 0 0;height:55%;background:linear-gradient(rgba(43,22,16,0),#2b1610)}.op-lz{position:absolute;left:-15%;right:-15%;top:-70%;height:125%;border-radius:50%;background:radial-gradient(closest-side,rgba(255,240,196,.95),rgba(255,214,130,.4) 50%,rgba(255,190,90,0));animation:opAr 4s ease-in-out infinite alternate}.op-ce u{position:absolute;z-index:1;border-radius:50%;background:#ffe6a3;opacity:.8;animation:opSu 5s ease-in-out infinite alternate}@keyframes opSu{to{transform:translateY(-46px)}}.op-c h3{position:relative;z-index:2;margin:-34px 0 0;font-family:var(--read);font-size:clamp(33px,10.4vw,46px);line-height:1.1;font-weight:600;color:#fff6e6}.op-c .op-pe{margin:10px 0 0;font-size:19px;font-weight:600;line-height:1.35}.op-c .op-pf{margin:4px 0 0;font-size:16px;color:#efd5bb}.op-c .op-l{color:#fff6e6}.op-c .op-tx{background:#3a2118;border-color:#8a5d45;color:#fff6e6}.op-c .op-tx::placeholder{color:#c9a58d}.op-c .op-sw{margin:12px 0}.op-c .op-sw i{background:#6b4636}.op-c .op-gr{margin:16px 0 0}
.op-ps{margin-bottom:16px}.op-ps button{width:100%;min-height:92px;padding:6px 4px;border:0;border-top:1px solid var(--line);background:none;color:var(--ink);display:flex;align-items:center;gap:16px;text-align:left}.op-ps button:first-child{border-top:0}.op-ps i{flex:none;width:84px;height:68px;display:grid;place-items:center}.op-ps img,.op-pd img{max-width:100%;max-height:100%;filter:drop-shadow(0 6px 5px rgba(20,24,40,.3))}.op-ps b{display:block;font-size:18px;line-height:1.3}.op-ps small{display:block;margin-top:4px;font-size:15px;color:var(--muted)}.op-ps .nu img{animation:opCa .7s cubic-bezier(.5,0,.8,.4)}@keyframes opCa{0%{transform:translateY(-150px) rotate(-14deg);opacity:0}70%{transform:none;opacity:1}82%{transform:translateY(-7px)}}
.op-pd{margin:6px 0 18px;padding:26px 20px;border-radius:22px;background:var(--surface);border:1px solid var(--line);text-align:center}.op-pd img{width:170px;max-height:150px;object-fit:contain}.op-pd h3{margin:18px 0 6px;font-family:var(--read);font-size:24px;line-height:1.25}.op-pd small{font-size:15px;color:var(--muted)}.op-pd p{margin:16px 0 0;font-size:18px;line-height:1.5}
.op-k{margin-bottom:14px;padding:18px 16px;border-radius:22px;background:#10182b;color:#f4f6fb;text-align:center}.op-k h3{margin:0;font-family:var(--read);font-size:22px;line-height:1.25;color:#f4f6fb}.op-k small{font-size:15px;color:#b9c4de}.op-an{position:relative;max-width:340px;margin:10px auto 0;display:grid;place-items:center}.op-an svg{width:100%}.op-an path{fill:none;stroke:#33405f;stroke-width:32;cursor:pointer}.op-an .ll{stroke:#ffc53d}.op-an .se{stroke:#fff;stroke-width:42}.op-an .mi{stroke:#7fd6a0;stroke-width:42}.op-an text{fill:#b9c4de;font-size:14px;font-weight:700;text-anchor:middle}.op-an>div{position:absolute;font-size:15px;line-height:1.3;color:#d5ddf0;pointer-events:none}.op-an div b{display:block;margin-bottom:4px;font-size:50px;line-height:1;font-weight:800;color:#ffc53d}.op-k>p{margin:10px 0 14px;font-size:17px;line-height:1.4}.op-tu{margin-bottom:14px;padding:2px 14px;border-radius:18px;background:#1a2540}.op-tu:empty{display:none}.op-tu div{display:flex;align-items:center;gap:12px;min-height:58px;border-top:1px solid #2c395a;text-align:left}.op-tu div:first-child{border-top:0}.op-tu i{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-weight:800;color:#10182b}.op-tu b{flex:1;font-size:17px;font-weight:600}.op-k .op-gr{margin:0}
.op-t:focus-visible,.op-la button:focus-visible,.op-an path:focus-visible,.op-am:focus-visible,.op-li:focus-visible{outline:3px solid #ffc53d;outline-offset:2px}
@media (prefers-reduced-motion:reduce){.op-la i,.op-lz,.op-ce u,.op-ps .nu img{animation:none!important}.op-al{transition:none}}
/*PLANORFIN*/
'''.replace
CSS=CSS('\r','')
import re
JS=JS.replace('6.500 2.400 6.500 6M16 4.800a3.500 3.500 0 0 1 0 6.400M18 14.500c2.200.8 3.500 2.800 3.500 5.500','6.5 2.4 6.5 6M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.5c2.2.8 3.5 2.8 3.5 5.5')
s=re.sub(r'/\*PLANOR\*/\n\.op-t.*?/\*PLANORFIN\*/\n','',s,flags=re.S); s=re.sub(r'  /\*PLANOR\*/\n  /\* -.*?/\*PLANORFIN\*/\n','',s,flags=re.S)
a='/* Garaje, carretera, ¿Quién soy? y sopa: diseño nuevo */\n'; assert s.count(a)==1; s=s.replace(a,CSS+a)
a='  /* Retos de lectura en grupo */\n  var GR_ABC'; assert s.count(a)==1; s=s.replace(a,JS+a)
if 'sub === "plan"' not in s: s=s.replace('    if (sub === "grupos") return renderGrupos(opt);\n','    if (sub === "grupos") return renderGrupos(opt);\n    if (sub === "plan") return renderPlan(opt);\n',1)
if '+ opTarjeta();' not in s:
    a='''comTabs("oracion") + (RKP ? '<div id="cmHis"></div>' : "");'''; assert s.count(a)==1; s=s.replace(a,'''comTabs("oracion") + (RKP ? '<div id="cmHis"></div>' : "") + opTarjeta();''')
s=re.sub(r"    if \(\(x\.d \|\| \"\"\)\.indexOf\(OP_CAD\) === 0\) h \+= '<button[^\n]*\n",'',s)
if 'opHoras(x, G.M)' not in s:
    a='    if (x.ty === "reto"){\n      var k = GR_K[x.k]'; assert s.count(a)==1
    s=s.replace(a,"""    if ((x.d || "").indexOf(OP_CAD) === 0){ var hc = opHoras(x, G.M), mh = ya.h; return h + '🙏 ' + esc(x.t) + '</b><small>' + hc + ' de 24 horas cubiertas</small>' + (mh != null ? '<div class="gr-ok">Tu hora es a las ' + mh + ':00</div>' : '') + '<button type="button" class="btn" data-opcad="' + esc(G.c) + '">' + (mh != null ? "Ver la cadena" : "Ver la cadena y tomar mi hora") + '</button>' + (G.own ? '<button type="button" class="gr-del" data-grdx="' + esc(x.id) + '">Quitar esta actividad</button>' : '') + '</div>'; }\n"""+a)
    a='    G.X.forEach(function(x){\n      G.M.forEach(function(m){'; assert s.count(a)==1; s=s.replace(a,'    G.X.forEach(function(x){\n      if ((x.d || "").indexOf(OP_CAD) === 0) return;\n      G.M.forEach(function(m){')
if 'opGrTarj(x, G' not in s.split('/*PLANORFIN*/')[-1]:
    a='    if (x.ty === "reto"){\n      var k = GR_K[x.k]'; assert s.count(a)==1
    s=s.replace(a,"""    if (opLee(x)) return h + opGrTarj(x, G, ya) + (G.own ? '<button type="button" class="gr-del" data-grdx="' + esc(x.id) + '">Quitar esta actividad</button>' : '') + '</div>';\n"""+a)
s=s.replace('if ((x.d || "").indexOf(OP_CAD) === 0) return;','if ((x.d || "").indexOf(OP_CAD) === 0 || opLee(x)) return;')
if '[data-opgv]"))' not in s:
    a='    if ((b = e.target.closest("[data-grvt]")))'; assert s.count(a)==1; s=s.replace(a,'    if ((b = e.target.closest("[data-opgv]"))){ renderMore("plan", "grupo|" + b.dataset.opgv); return true; }\n'+a)
if '[data-opcad]"))' not in s:
    a='    if ((b = e.target.closest("[data-grvt]")))'; assert s.count(a)==1; s=s.replace(a,'    if ((b = e.target.closest("[data-opcad]"))){ renderMore("plan", "cadena|" + b.dataset.opcad); return true; }\n'+a)
if 'k === "planes"' not in s:
    a='''        else if (mine != null && k === "juegos"){'''; assert s.count(a)==1
    s=s.replace(a,'''        else if (mine != null && k === "planes"){ var p1 = JSON.parse(mine) || {}, p2 = JSON.parse(v) || {}, hs = {}, pr = { act: [], hist: [] }; [p1, p2].forEach(function(q){ (q.hist || []).forEach(function(x){ if (!hs[x.id]){ hs[x.id] = 1; pr.hist.push(x); } }); }); [p1, p2].forEach(function(q){ (q.act || []).forEach(function(x){ if (hs[x.id]) return; var y = pr.act.filter(function(z){ return z.id === x.id; })[0]; if (y) y.d = Object.assign({}, x.d, y.d); else pr.act.push(x); }); }); pr.hist.sort(function(a, b){ return a.f < b.f ? 1 : -1; }); v = JSON.stringify(pr); }\n'''+a)
open(p,'w',encoding='utf8').write(s); print('ok',len(JS),len(CSS))
