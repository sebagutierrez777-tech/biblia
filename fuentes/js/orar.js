  /* ---------- Grupo de oración privado ---------- */
  /* Todo se cifra en el teléfono con una clave que va solo en el código (6 letras del grupo + 8 de la clave). El servidor guarda texto cifrado. */
  var OT = null, OT_PEND = null, OT_NM = "Grupo de oración privado", OT_KY = {}, OT_V = "p";
  function otMios(){ return store.get("gruposOr", []); }
  function otAzar(n){ var a = crypto.getRandomValues(new Uint8Array(n)), s = ""; for (var i = 0; i < n; i++) s += GR_ABC[a[i] % GR_ABC.length]; return s; }
  function otLimpia(c){ return String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, ""); }
  function otVe(c){ return c.slice(0, 6) + "-" + c.slice(6, 10) + "-" + c.slice(10); }
  function otUrl(c){ return APP_URL.replace(/\/?$/, "/") + "#orar=" + c; }
  function otClave(c){
    if (OT_KY[c]) return OT_KY[c]; var T = new TextEncoder();
    return OT_KY[c] = crypto.subtle.importKey("raw", T.encode(c.slice(6)), "PBKDF2", false, ["deriveKey"]).then(function(k){ return crypto.subtle.deriveKey({ name: "PBKDF2", salt: T.encode("biblia-orar-" + c.slice(0, 6)), iterations: 200000, hash: "SHA-256" }, k, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]); });
  }
  function otCierra(c, o){ var iv = crypto.getRandomValues(new Uint8Array(12)); return otClave(c).then(function(k){ return crypto.subtle.encrypt({ name: "AES-GCM", iv: iv }, k, new TextEncoder().encode(JSON.stringify(o))); }).then(function(b){ var u = new Uint8Array(b), s = ""; iv.forEach(function(x){ s += String.fromCharCode(x); }); u.forEach(function(x){ s += String.fromCharCode(x); }); return "z1." + btoa(s); }); }
  function otAbre(c, t){ if (String(t || "").indexOf("z1.") !== 0) return Promise.resolve(null); return otClave(c).then(function(k){ var s = atob(t.slice(3)), u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return crypto.subtle.decrypt({ name: "AES-GCM", iv: u.slice(0, 12) }, k, u.slice(12)); }).then(function(b){ return JSON.parse(new TextDecoder().decode(b)); }).catch(function(){ return null; }); }
  function otLee(c){
    var id = c.slice(0, 6);
    return rkToken().then(function(a){ return Promise.all([fsReq("GET", "/grupos/" + id), fsReq("POST", "/grupos/" + id + ":runQuery", { structuredQuery: { from: [{ collectionId: "m" }], limit: 60 } })]).then(function(r){
      if (!r[0]) return null; var f = fsOut(r[0].fields); if (f.nm !== OT_NM) return null;
      return Promise.all((r[1] || []).filter(function(x){ return x.document; }).map(function(x){ var d = fsOut(x.document.fields); return otAbre(c, d.a).then(function(o){ return o && { id: x.document.name.split("/").pop(), n: String(o.n || "Alguien"), p: Array.isArray(o.p) ? o.p : [], r: o.r || {}, g: o.g, x: o.x || [] }; }); })).then(function(M){
        M = M.filter(Boolean); var D = M.filter(function(m){ return m.id === f.o; })[0]; if (!D) return { mal: 1 };
        return { c: c, uid: a.uid, o: f.o, own: f.o === a.uid, g: D.g || "Grupo de oración", x: D.x, M: M.filter(function(m){ return D.x.indexOf(m.id) < 0; }), yo: M.filter(function(m){ return m.id === a.uid; })[0] || null };
      }); }); });
  }
  function otGuarda(c, yo){
    var o = { n: yo.n, p: yo.p || [], r: yo.r || {} }; if (yo.g) o.g = yo.g; if (yo.x && yo.x.length) o.x = yo.x;
    return otCierra(c, o).then(function(a){ if (a.length > 3900) throw { ot: "Tienes muchas peticiones guardadas. Borra una antigua y prueba de nuevo." }; return rkToken().then(function(t){ return fsUp("/grupos/" + c.slice(0, 6) + "/m/" + t.uid, { n: "Miembro", l: "", d: 0, u: Date.now(), a: a }); }); });
  }
  function otError(er){ if (er && er.ot) toast(er.ot); else pfError(er); }
  function otApunta(c, g){ var L = otMios().filter(function(x){ return x.c !== c; }); L.unshift({ c: c, n: g }); store.set("gruposOr", L); }
  function otBorraLocal(c){ store.set("gruposOr", otMios().filter(function(x){ return x.c !== c; })); }
  function otSeccion(){
    var h = '<h3 class="ms-h">Oración en privado</h3>'; otMios().forEach(function(g){ h += '<button type="button" class="ot-c" data-otv="' + esc(g.c) + '"><img src="' + escB() + 'orando-n.webp" alt=""><span><b>' + esc(g.n) + '</b><small>Entrar a orar con el grupo</small></span></button>'; });
    return h + '<button type="button" class="ot-c" data-otv="nuevo"><img src="' + escB() + 'epafras3-d.webp" alt=""><span><b>' + (otMios().length ? "Crear o entrar a otro" : "Grupo de oración privado") + '</b><small>Lo que escriban solo lo leen las personas que tú invites.</small></span></button>';
  }
  function otNombre(){ var i = $("otN"), n = i ? rkLimpio(i.value) : duNombre(); if (!rkValido(n, 16)){ toast("Escribe tu nombre, solo con letras"); if (i) i.focus(); return ""; } store.set("duNombre", n); return n; }
  function otNuevo(c){
    var el = $("vMore"), h = masHead("Oración en privado", "grupos") + '<div class="ot-e"><img src="' + escB() + 'epafras3-d.webp" alt=""><div><b>Un lugar para orar con los de confianza</b><p>Las peticiones no salen en la comunidad. Solo las abre quien tenga el código del grupo.</p></div></div>';
    h += '<div class="cm-f"><label for="otN">Tu nombre</label><input id="otN" maxlength="16" autocomplete="off" value="' + esc(duNombre()) + '" placeholder="María G."></div>';
    if (!c) h += '<h3 class="ms-h">Crear el grupo</h3><div class="cm-f"><input id="otG" maxlength="40" placeholder="Nombre (ej.: Hermanas de oración)" aria-label="Nombre del grupo"><button type="button" class="btn" id="otCrear">Crear el grupo</button></div>';
    h += '<h3 class="ms-h">' + (c ? "Te invitaron a un grupo" : "Entrar con un código") + '</h3><div class="cm-f"><input id="otC" maxlength="18" autocapitalize="characters" autocomplete="off" placeholder="Código de 14 letras" aria-label="Código del grupo" value="' + (c ? otVe(c) : "") + '"><button type="button" class="btn' + (c ? "" : " ghost") + '" id="otUnir">Entrar al grupo</button></div>';
    el.innerHTML = h;
  }
  function renderOtro(op){
    OT = null; if (!window.crypto || !crypto.subtle){ $("vMore").innerHTML = masHead("Oración en privado", "grupos") + '<p class="note">Este navegador no permite guardar texto cifrado. Abre la app en Chrome actualizado.</p>'; return; }
    if (op === "nuevo" || !op){ var c = OT_PEND; OT_PEND = null; return otNuevo(c); } otCarga(op);
  }
  function otCarga(c, calla){
    var el = $("vMore"), g = otMios().filter(function(x){ return x.c === c; })[0]; if (!calla) el.innerHTML = masHead(g ? g.n : "Oración en privado", "grupos") + '<p class="note">Cargando…</p>';
    return otLee(c).then(function(G){
      if (masSub !== "grupos" || GR_OP !== "ot|" + c) return;
      if (!G || G.mal || (!G.own && (G.x.indexOf(G.uid) >= 0 || !G.yo))){ el.innerHTML = masHead("Oración en privado", "grupos") + '<p class="note">' + (!G || G.mal ? "Este grupo ya no existe." : "Ya no estás en este grupo.") + '</p><button type="button" class="btn" data-otq="' + esc(c) + '">Quitarlo de mi lista</button>'; return; }
      OT = G; if (!g || g.n !== G.g) otApunta(c, G.g); var ta = $("otT"), tx = ta ? ta.value : "", fo = ta && document.activeElement === ta; if (calla && fo) return; otPinta(); if (tx && $("otT")) $("otT").value = tx;
    }, function(){ if (!calla && masSub === "grupos") el.innerHTML = masHead(g ? g.n : "Oración en privado", "grupos") + '<p class="note">No se pudo cargar. Revisa tu conexión.</p><button type="button" class="btn" data-otv="' + esc(c) + '">Reintentar</button>'; });
  }
  function otCuando(t){ var d = grDias(grHoy(new Date(t)), grHoy()); return d < 1 ? "hoy" : d === 1 ? "ayer" : "hace " + d + " días"; }
  function otPinta(){
    var G = OT, L = [], h; if (!G) return; G.M.forEach(function(m){ m.p.forEach(function(p){ L.push({ m: m, p: p, k: m.id.slice(0, 8) + p.i }); }); }); L.sort(function(a, b){ return b.p.i - a.p.i; });
    var resp = OT_V === "r", V = L.filter(function(x){ return resp ? x.p.k : !x.p.k; });
    h = masHead(G.g, "grupos") + '<div class="ot-e"><img src="' + escB() + 'orando-' + (new Date().getHours() > 19 || new Date().getHours() < 7 ? "n" : "d") + '.webp" alt=""><div><b>' + esc(G.g) + '</b><p>' + (G.M.length === 1 ? "Por ahora estás solo tú. Invita a los que van a orar contigo." : G.M.length + " personas oran aquí. Nadie de afuera puede leer lo que escriben.") + '</p></div></div>';
    if (!resp) h += '<div class="cm-f"><textarea id="otT" maxlength="240" rows="3" placeholder="¿Por qué quieres que oren?" aria-label="Tu petición"></textarea><button type="button" class="btn" id="otPub">Compartir con el grupo</button></div>';
    h += '<div class="seg cm-pd" role="group" aria-label="Qué ver"><button type="button" data-otw="p" aria-pressed="' + !resp + '">Peticiones</button><button type="button" data-otw="r" aria-pressed="' + resp + '">Dios respondió</button></div>';
    if (!V.length) h += '<p class="note">' + (resp ? "Cuando Dios conteste una petición, márcala y quedará aquí." : "Todavía no hay peticiones. Puedes escribir la primera.") + '</p>';
    V.forEach(function(x){
      var q = G.M.filter(function(m){ return m.r[x.k]; }), yo = G.yo && G.yo.r[x.k], mia = x.m.id === G.uid, n = q.filter(function(m){ return m.id !== G.uid; }).map(function(m){ return esc(m.n.split(" ")[0]); }); if (yo) n.unshift("tú");
      h += '<div class="ot-p"><h4>' + (mia ? "Tú" : esc(x.m.n)) + '<small>' + otCuando(x.p.i) + '</small></h4><p>' + esc(x.p.t) + '</p>' + (n.length ? '<p class="ot-q">' + (n.length > 1 ? "Han orado " + n.slice(0, -1).join(", ") + " y " + n[n.length - 1] : n[0] === "tú" ? "Ya oraste por esto" : "Oró " + n[0]) + '.</p>' : '');
      if (!resp && !mia) h += '<button type="button" class="btn' + (yo ? " ghost" : "") + '" data-oto="' + esc(x.k) + '">' + (yo ? "Ya oré" : "Oré por esto") + '</button>';
      if (mia) h += '<div class="ot-m">' + (resp ? "" : '<button type="button" data-otk="' + x.p.i + '">Dios respondió</button>') + '<button type="button" data-otd="' + x.p.i + '">Borrar</button></div>';
      h += '</div>';
    });
    h += '<h3 class="ms-h">Quiénes están</h3><div class="ot-g">' + G.M.map(function(m){ return '<div><span>' + (m.id === G.uid ? "Tú" : esc(m.n)) + (m.id === G.o ? ", encargado del grupo" : "") + '</span>' + (G.own && m.id !== G.uid ? '<button type="button" data-otx="' + esc(m.id) + '">Sacar</button>' : '') + '</div>'; }).join("") + '</div>';
    h += '<h3 class="ms-h">Invitar</h3><div class="ot-k">' + otVe(G.c) + '</div><p class="note">Mándalo solo a personas de confianza. Quien tenga este código puede leer las peticiones.</p><div class="cm-m"><button type="button" class="btn" id="otInv">Enviar la invitación</button><button type="button" class="btn ghost" id="otSal">' + (G.own ? "Eliminar este grupo" : "Salir del grupo") + '</button></div>';
    $("vMore").innerHTML = h;
  }
  /* Antes de guardar se vuelve a leer la ficha propia, por si se escribió desde otro aparato */
  function otCambia(f, msg){ var G = OT; return otLee(G.c).then(function(N){ if (!N || N.mal || !N.yo) throw { ot: "Este grupo ya no está disponible." }; var y = N.yo; f(y); return otGuarda(G.c, y).then(function(){ if (OT !== G) return; OT = N; N.M = N.M.filter(function(m){ return !y.x || y.x.indexOf(m.id) < 0; }); otPinta(); if (msg) toast(msg); }); }).catch(function(er){ otError(er); throw er; }); }
  function otEntra(b){
    var c = otLimpia($("otC").value), n = otNombre(); if (!n) return; if (c.length !== 14){ toast("El código tiene 14 letras y números"); return; } b.disabled = true;
    otLee(c).then(function(G){ if (!G) throw { ot: "No encontramos ese grupo. Revisa el código." }; if (G.mal) throw { ot: "El código no calza. Pide que te lo manden de nuevo." }; if (G.x.indexOf(G.uid) >= 0) throw { ot: "El encargado cerró tu entrada a este grupo." }; var y = G.yo || { p: [], r: {} }; y.n = n; return otGuarda(c, y).then(function(){ otApunta(c, G.g); renderMore("grupos", "ot|" + c); }); }).catch(function(er){ b.disabled = false; otError(er); });
  }
  function otCrea(b){
    var n = otNombre(), g = rkLimpio($("otG").value); if (!n) return; if (g.length < 3){ toast("Ponle un nombre al grupo"); return; } if (rkMala(g)){ toast("Elige otro nombre, por favor"); return; } b.disabled = true; var c = otAzar(14), id = c.slice(0, 6);
    rkToken().then(function(a){ return fsSet("/grupos/" + id, { nm: OT_NM, bk: 18, o: a.uid, c: Date.now() }, true); }).then(function(){ return otGuarda(c, { n: n, g: g, p: [], r: {} }); }).then(function(){ otApunta(c, g); toast("Grupo creado. Ahora invita a los tuyos."); renderMore("grupos", "ot|" + c); }).catch(function(er){ b.disabled = false; otError(er); });
  }
  function otSale(b){
    var G = OT, id = G.c.slice(0, 6); if (!confirm(G.own ? "¿Eliminar el grupo para todos? Se borran las peticiones y no se puede deshacer." : "¿Salir del grupo? Se borran tus peticiones de este grupo.")) return; b.disabled = true;
    var D = function(m){ return fsReq("DELETE", "/grupos/" + id + "/m/" + m); };
    (G.own ? fsReq("POST", "/grupos/" + id + ":runQuery", { structuredQuery: { from: [{ collectionId: "m" }], limit: 100 } }).then(function(r){ return Promise.all((r || []).filter(function(x){ return x.document; }).map(function(x){ return D(x.document.name.split("/").pop()); })); }).then(function(){ return fsReq("DELETE", "/grupos/" + id); }) : D(G.uid)).then(function(){ otBorraLocal(G.c); toast(G.own ? "Grupo eliminado" : "Saliste del grupo"); renderMore("grupos"); }, function(er){ b.disabled = false; pfError(er); });
  }
  $("vMore").addEventListener("click", function(e){
    if (masSub !== "grupos") return; var b, G = OT, hp = function(){ b.disabled = false; };
    if ((b = e.target.closest("[data-otv]"))){ OT_V = "p"; renderMore("grupos", "ot|" + b.dataset.otv); }
    else if ((b = e.target.closest("#otCrear"))) otCrea(b);
    else if ((b = e.target.closest("#otUnir"))) otEntra(b);
    else if ((b = e.target.closest("[data-otq]"))){ otBorraLocal(b.dataset.otq); renderMore("grupos"); }
    else if (!G) return;
    else if ((b = e.target.closest("[data-otw]"))){ OT_V = b.dataset.otw; otPinta(); }
    else if ((b = e.target.closest("#otPub"))){ var t = rkLimpio($("otT").value); if (t.length < 5){ toast("Escribe un poco más"); return; } if (rkMala(t)){ toast("Por favor cuida las palabras"); return; } if (G.yo.p.length > 5){ toast("Tienes seis peticiones. Borra una antigua para sumar otra."); return; } b.disabled = true; otCambia(function(y){ y.p.push({ i: Date.now(), t: t }); }, "Tu grupo ya puede orar por esto").catch(hp); }
    else if ((b = e.target.closest("[data-oto]"))){ var k = b.dataset.oto; b.disabled = true; otCambia(function(y){ if (y.r[k]) delete y.r[k]; else { y.r[k] = 1; var K = Object.keys(y.r); while (K.length > 40) delete y.r[K.shift()]; } }, G.yo.r[k] ? "" : "Gracias por orar").catch(hp); }
    else if ((b = e.target.closest("[data-otk]"))){ var i = +b.dataset.otk; b.disabled = true; otCambia(function(y){ y.p.forEach(function(p){ if (p.i === i) p.k = 1; }); OT_V = "r"; }, "¡Gloria a Dios!").catch(hp); }
    else if ((b = e.target.closest("[data-otd]"))){ var j = +b.dataset.otd; if (!confirm("¿Borrar esta petición?")) return; b.disabled = true; otCambia(function(y){ y.p = y.p.filter(function(p){ return p.i !== j; }); }, "Petición borrada").catch(hp); }
    else if ((b = e.target.closest("[data-otx]"))){ var id = b.dataset.otx; if (!confirm("¿Sacar a esta persona del grupo? Si tiene guardado el código, lo más seguro es crear un grupo nuevo.")) return; b.disabled = true; otCambia(function(y){ y.g = y.g || G.g; y.x = (y.x || []).concat([id]).slice(-30); }, "Ya no está en el grupo").then(function(){ fsReq("DELETE", "/grupos/" + G.c.slice(0, 6) + "/m/" + id).catch(function(){}); }, hp); }
    else if (e.target.closest("#otInv")) opEnvia("🙏 Te invito a orar con nosotros en «" + G.g + "», un grupo privado de Biblia Multiversión.\n\nEntra aquí:\n" + otUrl(G.c) + "\n\nSi te pide el código: " + otVe(G.c) + "\n\nPor favor no lo reenvíes.");
    else if ((b = e.target.closest("#otSal"))) otSale(b);
  });
  setInterval(function(){ if (OT && masSub === "grupos" && !document.hidden && $("vMore").classList.contains("on") && GR_OP === "ot|" + OT.c) otCarga(OT.c, 1); }, 60000);
  (function(){ var m = /[#&]orar=([A-Za-z0-9]{14})\b/.exec(location.hash); if (!m) return; OT_PEND = m[1].toUpperCase(); history.replaceState(null, "", location.pathname); setTimeout(function(){ try{ var ya = otMios().some(function(g){ return g.c === OT_PEND; }), c = OT_PEND; if (ya) OT_PEND = null; tab("vMore"); renderMore("grupos", "ot|" + (ya ? c : "nuevo")); }catch(e){} }, 3800); })();
