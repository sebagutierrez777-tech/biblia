  /*DUO*/
  /* Dos en un solo teléfono: Tira de la red, Recoge el maná, Corre en el estadio y El primero que toca */
  var DOS_G = [
    ["red", "Tira de la red", "Dos barcas y una sola red. Tiren al compás: el apuro la hace resbalar.", "pesca3", "Lucas 5:6"],
    ["mana", "Recoge el maná", "Mueve tu canasto y llénalo antes que el otro. Ojo con el que crió gusanos.", "exodo16v13c", "Éxodo 16:4"],
    ["estadio", "Corre en el estadio", "Salta a tiempo los obstáculos. Gana quien llega primero a la meta.", "carrera3", "1 Corintios 9:24"],
    ["primero", "El primero que toca", "La misma pregunta para los dos. Suma quien responde bien antes.", "juan20v1c", ""]
  ];
  function djCard(at, id, t, d, im, ref, tag){ return '<button type="button" class="dj" ' + at + '="' + id + '"' + (im ? ' style="background-image:url(' + escB() + im + '-d.webp)"' : "") + '><span><b>' + t + '</b><small>' + d + '</small>' + (ref ? '<em>' + ref + '</em>' : "") + '</span>' + (tag ? '<i>' + tag + '</i>' : "") + '</button>'; }
  function dosHd(){ return jHead("Dos en un solo teléfono", "juegos"); }
  function dosSalir(){ clearInterval(DOS.tm); clearTimeout(DOS.to); if (DOS.raf) cancelAnimationFrame(DOS.raf); DOS = { f: "menu" }; }
  function renderDos(){
    var el = $("vMore"); el.dataset.sec = "juego"; el.style.setProperty("--sc", "#0f766e");
    if (DOS.f !== "rf"){ dosSalir(); dosMenu(); return; }
    dosPaint();
  }
  function dosMenu(){
    var N = dosNom();
    $("vMore").innerHTML = dosHd() + '<p class="sv-in">Pongan el teléfono en la mesa, uno a cada lado. No necesitan internet ni códigos.</p>'
      + '<div class="du-box dj-nm"><div><label for="dosN1">Jugador 1</label><input id="dosN1" maxlength="12" autocomplete="off" value="' + esc(N[0]) + '"></div><div><label for="dosN2">Jugador 2</label><input id="dosN2" maxlength="12" autocomplete="off" value="' + esc(N[1]) + '"></div></div>'
      + '<div class="dj-l">' + DOS_G.map(function(g){ return djCard("data-dosg", g[0], g[1], g[2], g[3], g[4]); }).join("") + '</div>';
  }
  function dosGana(){ prStat("dos", 1); try{ colGanar(1, "Competencia en pareja"); }catch(e){} setTimeout(function(){ try{ prRevisar(); }catch(e){} }, 800); }
  function dosPaint(){
    if (DOS.f !== "rf") return;
    $("vMore").innerHTML = dosHd() + '<div class="du-res ' + (DOS.emp ? "emp" : "win") + '"><div class="du-big" aria-hidden="true">' + (DOS.emp ? "🤝" : "🏆") + '</div><h3>' + esc(DOS.rt) + '</h3><p>' + esc(DOS.rp) + '</p></div><button type="button" class="btn du-share" data-dosg="' + DOS.g + '">Revancha</button><button type="button" class="btn du-share alt" data-dosmenu>Elegir otro juego</button>';
  }
  function dosFin(w, pp){ clearInterval(DOS.tm); clearTimeout(DOS.to); if (DOS.raf) cancelAnimationFrame(DOS.raf); DOS.raf = 0; var N = DOS.n; DOS.emp = w < 0; DOS.rt = w < 0 ? "¡Empate!" : "¡Ganó " + N[w] + "!"; DOS.rp = pp; DOS.f = "rf"; sfx(w < 0 ? "turno" : "win"); if (w >= 0) buzz(80); dosGana(); dosPaint(); if (w >= 0) try{ jxConfeti($("vMore")); }catch(e){} }
  function dosIniciar(g){
    DOS.n = dosLeer(); DOS.g = g; clearInterval(DOS.tm); clearTimeout(DOS.to); var el = $("vMore");
    if (!GZ) gzAbre(el, "gz-v", function(){ if (masSub === "dos"){ dosSalir(); dosMenu(); } });
    if (g === "primero") ptIni(); else d2Ini(g);
  }

  /* Lienzo con dos mitades: la de arriba está girada para que cada uno vea la suya derecha */
  function d2Ini(g){
    var el = $("vMore"); DOS.f = "d2"; el.innerHTML = '<canvas id="d2C" class="d2-c" role="img" aria-label="Juego para dos personas, una a cada lado"></canvas>';
    var cv = $("d2C"), cx = cv.getContext("2d"), G = { W: 0, H: 0, h: 0, u: 1, B: 40, t: -3.4, f: [], P: [], n: DOS.n, cx: cx, fin: 0, col: ["#2f5f9a", "#b0382a"], rm: matchMedia("(prefers-reduced-motion: reduce)").matches }, run = DOS.run = (DOS.run || 0) + 1, last = 0, cnt = 4;
    function med(){ var r = Math.min(2, window.devicePixelRatio || 1), w = el.clientWidth || innerWidth, h = el.clientHeight || innerHeight; if (w === G.W && h === G.H) return; G.W = w; G.H = h; cv.width = w * r; cv.height = h * r; cx.setTransform(r, 0, 0, r, 0, 0); G.r = r; G.h = (h - G.B) / 2; G.u = Math.max(.75, Math.min(1.7, Math.min(w / 390, G.h / 400))); }
    med(); var J = (g === "red" ? d2Red : g === "mana" ? d2Mana : d2Est)(G);
    function loc(e){ var q = cv.getBoundingClientRect(), x = e.clientX - q.left, y = e.clientY - q.top, k = y > G.H / 2 ? 0 : 1; return k ? { k: 1, x: G.W - x, y: G.h - y } : { k: 0, x: x, y: y - G.h - G.B }; }
    var dn = {};
    cv.addEventListener("pointerdown", function(e){ e.preventDefault(); try{ cv.setPointerCapture(e.pointerId); }catch(x){} var p = loc(e); dn[e.pointerId] = p.k; if (!G.fin) J.toca(p.k, p.x, p.y, 1); });
    cv.addEventListener("pointermove", function(e){ if (dn[e.pointerId] == null) return; var p = loc(e), k = dn[e.pointerId]; if (p.k !== k) p.x = G.W - p.x; if (!G.fin && J.mueve) J.mueve(k, p.x); });
    ["pointerup", "pointercancel"].forEach(function(n){ cv.addEventListener(n, function(e){ delete dn[e.pointerId]; }); });
    G.mitad = function(k, f){ cx.save(); if (k){ cx.translate(G.W, G.h); cx.rotate(Math.PI); } else cx.translate(0, G.h + G.B); f(cx); cx.restore(); };
    G.clip = function(k, f){ G.mitad(k, function(c){ c.beginPath(); c.rect(0, 0, G.W, G.h); c.clip(); f(c); }); };
    G.dice = function(k, s, x, y, c, z){ G.f.push({ k: k, s: s, x: x, y: y, c: c || "#fff", l: 1, z: z || 20 }); };
    G.ficha = function(k, s, c2){ G.mitad(k, function(c){ var u = G.u, t = G.n[k]; c.font = "700 " + 15 * u + "px Figtree,system-ui,sans-serif"; var w1 = c.measureText(t).width, w2 = c.measureText(s).width + 10 * u, w = w1 + w2 + 26 * u, x = 12, y = G.h - 46 * u; rr(c, x, y, w, 34 * u, 12 * u); c.fillStyle = "rgba(255,255,255,.95)"; c.fill(); c.textBaseline = "middle"; c.textAlign = "left"; c.fillStyle = "#1b2130"; c.fillText(t, x + 13 * u, y + 18 * u); c.fillStyle = c2 || G.col[k]; c.fillText(s, x + 23 * u + w1, y + 18 * u); }); };
    G.franja = function(s, a){ cx.fillStyle = "#141927"; cx.fillRect(0, G.h, G.W, G.B); cx.font = "700 16px Figtree,system-ui,sans-serif"; cx.textAlign = "center"; cx.textBaseline = "middle"; cx.fillStyle = a ? "#ffd873" : "#fff"; cx.fillText(s, G.W / 2, G.h + G.B / 2 + 1); };
    G.gana = function(w, txt){ if (G.fin) return; G.fin = 1.5; G.w = w; G.txt = txt; if (w >= 0){ sfx("star"); G.dice(w, "¡Ganaste!", G.W / 2, G.h * .42, "#ffe08a", 40); } buzz(60); };
    G.muestra = function(x){ window.__d2 = x; };
    function frame(now){
      if (masSub !== "dos" || DOS.run !== run || DOS.f !== "d2") return; var dt = last ? Math.min(.04, (now - last) / 1000) : 0; last = now; med();
      G.t += dt; if (G.t < 0){ var c = Math.ceil(-G.t - .2); if (c !== cnt && c >= 0 && c < 4){ cnt = c; sfx(c ? "turno" : "go"); } }
      if (G.fin){ G.fin -= dt; if (G.fin <= 0){ dosFin(G.w, G.txt); return; } }
      J.paso(G.t > 0 && !G.fin ? dt : 0, dt); cx.clearRect(0, 0, G.W, G.H); J.pinta(dt);
      for (var i = G.f.length - 1; i >= 0; i--){ var q = G.f[i]; q.l -= dt * (q.z > 30 ? .6 : 1.1); q.y -= 26 * dt; if (q.l <= 0){ G.f.splice(i, 1); continue; } G.mitad(q.k, function(c){ gmTx(c, q.s, Math.max(60, Math.min(G.W - 60, q.x)), q.y, q.z * G.u, q.c, Math.min(1, q.l * 2)); }); }
      if (G.t < 0) [0, 1].forEach(function(k){ G.mitad(k, function(c){ c.fillStyle = "rgba(12,17,30,.62)"; c.fillRect(0, 0, G.W, G.h); c.textAlign = "center"; c.textBaseline = "middle"; c.fillStyle = "#ffd873"; c.font = "800 " + 84 * G.u + "px Figtree,system-ui,sans-serif"; c.fillText(cnt > 3 ? "3" : cnt || "¡Ya!", G.W / 2, G.h * .40); c.fillStyle = "#fff"; c.font = "600 " + 17 * G.u + "px Figtree,system-ui,sans-serif"; J.ayuda.forEach(function(s, i){ c.fillText(s, G.W / 2, G.h * .62 + i * 25 * G.u); }); }); });
      DOS.raf = requestAnimationFrame(frame);
    }
    DOS.raf = requestAnimationFrame(frame);
  }
  function rr(c, x, y, w, h, r){ c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
  function cubre(c, im, x, y, w, h, fx, fy, z){ if (!im) return; var iw = im.naturalWidth, ih = im.naturalHeight, e = Math.max(w / iw, h / ih) * (z || 1), sw = w / e, sh = h / e; c.drawImage(im, (iw - sw) * fx, (ih - sh) * fy, sw, sh, x, y, w, h); }
  function escIm(k){ var id = "esc:" + k; if (!GIM[id]){ var i = new Image(); i.src = escB() + k + "-d.webp"; GIM[id] = i; } var m = GIM[id]; return m.complete && m.naturalWidth ? m : null; }

  /* 1. Tira de la red (Lucas 5:4-7) */
  function d2Red(G){
    var I = gmImgs(["f_mar", "barcaf0", "barcaf1", "redp"]), p = 0, vp = 0, T = .95, fase = 0, S = [0, 1].map(function(){ return { ult: 9, usado: 0, r: 0, tir: 0, br: 0, res: 0 }; }), dur = 60, ol = 0; G.B = 0; G.W = 0;
    function pad(){ return { x: G.W - 62 * G.u, y: G.h - 62 * G.u, r: 40 * G.u }; }
    return { ayuda: ["Toca tu círculo justo cuando", "el aro se cierra. Si te apuras, resbala."],
      toca: function(k){ if (G.t <= 0) return; var s = S[k], d = Math.min(fase, 1 - fase) * T, b = pad(); s.br = 1;
        if (s.usado){ s.res = .35; vp += (k ? 1 : -1) * .10; if (s.res > .3) sfx("flip"); return; } s.usado = 1;
        var f = G.t > dur - 20 ? 1.5 : 1;
        if (d < .085){ vp += (k ? -1 : 1) * .52 * f; s.r++; s.tir = 1; G.dice(k, s.r > 2 ? "¡Al compás! x" + s.r : "¡Fuerte!", G.W / 2, G.h * .56, "#ffe08a", 23); gmFx("agua"); buzz(18); }
        else if (d < .17){ vp += (k ? -1 : 1) * .30 * f; s.r = 0; s.tir = .7; G.dice(k, "Bien", G.W / 2, G.h * .56, "#fff"); gmFx("agua"); }
        else { vp += (k ? 1 : -1) * .16; s.r = 0; s.res = .35; G.dice(k, "Resbaló", G.W / 2, G.h * .56, "#ffb4a4"); sfx("flip"); } },
      paso: function(dt, real){ ol += real; S.forEach(function(s){ s.tir = Math.max(0, s.tir - real * 3); s.br = Math.max(0, s.br - real * 5); s.res = Math.max(0, s.res - real); });
        if (!dt) return; T = Math.max(.62, .95 - G.t * .006); var a = fase; fase += dt / T;
        if (a < .5 && fase >= .5) S.forEach(function(s){ s.usado = 0; });
        if (fase >= 1){ fase -= 1; try{ jTamS(); }catch(e){} }
        p += vp * dt; vp *= Math.pow(.02, dt); G.muestra({ p: p, fase: fase, T: T });
        if (Math.abs(p) >= 1){ var w = p > 0 ? 0 : 1; G.gana(w, "Subió a su barca la red llena de peces."); }
        else if (G.t > dur){ if (Math.abs(p) < .06) G.gana(-1, "La red quedó justo en medio."); else G.gana(p > 0 ? 0 : 1, "Se acabó el tiempo y la red estaba más cerca de su barca."); } },
      pinta: function(){ var c = G.cx, W = G.W, H = G.H, u = G.u; if (I("f_mar")){ cubre(c, I("f_mar"), 0, 0, W, H, .5, .2, 1.05 + (G.rm ? 0 : .02 * Math.sin(ol * .5))); } else { c.fillStyle = "#2f7f98"; c.fillRect(0, 0, W, H); }
        c.strokeStyle = "rgba(255,255,255,.45)"; c.setLineDash([10, 10]); c.lineWidth = 2; c.beginPath(); c.moveTo(0, H / 2); c.lineTo(W, H / 2); c.stroke(); c.setLineDash([]);
        var bw = Math.min(W * .86, 430 * u), bh = bw * 200 / 480, im0 = I("barcaf0"); if (im0) bh = bw * im0.naturalHeight / im0.naturalWidth; var by = H - 92 * u - bh * .5, rec = by - bh * .42 - H / 2, ny = H / 2 + Math.max(-1, Math.min(1, p)) * rec, nw = Math.min(W * .52, 230 * u), rn = I("redp"), nh = rn ? nw * rn.naturalHeight / rn.naturalWidth : nw * .6;
        [0, 1].forEach(function(k){ c.save(); if (k){ c.translate(W, H); c.rotate(Math.PI); } var y0 = (k ? H - ny : ny), ten = S[k].tir; c.strokeStyle = "#e6cf9a"; c.lineWidth = 3.2 * u; [-1, 1].forEach(function(q){ c.beginPath(); c.moveTo(W / 2 + q * nw * .36, y0 + nh * .2); c.quadraticCurveTo(W / 2 + q * nw * (.30 + .16 * (1 - ten)), (y0 + by) / 2, W / 2 + q * bw * .16, by - bh * .10); c.stroke(); });
          var im = I("barcaf" + k), bal = G.rm ? 0 : Math.sin(ol * 1.6 + k * 2) * .012 - ten * .02; if (im){ c.save(); c.translate(W / 2, by + ten * 7 * u); c.rotate(bal); c.fillStyle = "rgba(10,40,60,.28)"; c.beginPath(); c.ellipse(0, bh * .44, bw * .47, bh * .12, 0, 0, 6.3); c.fill(); c.drawImage(im, -bw / 2, -bh / 2, bw, bh); c.restore(); } c.restore(); });
        if (rn){ c.save(); c.translate(W / 2, ny); if (!G.rm) c.rotate(Math.sin(ol * 2.1) * .04); c.fillStyle = "rgba(8,36,56,.30)"; c.beginPath(); c.ellipse(0, nh * .22, nw * .52, nh * .40, 0, 0, 6.3); c.fill(); c.drawImage(rn, -nw / 2, -nh / 2, nw, nh); c.strokeStyle = "rgba(255,255,255,.7)"; c.lineWidth = 2; for (var i = 0; i < 2; i++){ var q = (ol * .5 + i * .5) % 1; c.globalAlpha = (1 - q) * .6; c.beginPath(); c.ellipse(0, nh * .16, nw * (.52 + q * .14), nh * (.42 + q * .14), 0, 0, 6.3); c.stroke(); } c.restore(); }
        [0, 1].forEach(function(k){ G.mitad(k, function(c){ var b = pad(), s = S[k], cer = 1 - fase, ok = Math.min(fase, 1 - fase) * T < .085; c.lineWidth = 5 * u; c.strokeStyle = "rgba(255,255,255,.9)"; if (G.t > 0){ c.beginPath(); c.arc(b.x, b.y, b.r * (1 + cer * .95 * (fase < .02 ? 0 : 1)), 0, 6.3); c.globalAlpha = .35 + fase * .65; c.stroke(); c.globalAlpha = 1; }
          c.beginPath(); c.arc(b.x, b.y, b.r * (1 - s.br * .08), 0, 6.3); c.fillStyle = s.res > 0 ? "#8a8f9c" : ok && G.t > 0 ? "#f0b323" : G.col[k]; c.fill(); c.lineWidth = 3 * u; c.strokeStyle = "#fff"; c.stroke(); c.fillStyle = ok && G.t > 0 && s.res <= 0 ? "#3a2700" : "#fff"; c.font = "800 " + 17 * u + "px Figtree,system-ui,sans-serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("¡Tira!", b.x, b.y + 1); });
          G.ficha(k, Math.max(0, Math.ceil(dur - Math.max(0, G.t))) + " s"); }); }
    };
  }
  function jTamS(){ if (!store.get("sonidoJ", true)) return; JAC && jTam(0, .22); }

  /* 2. Recoge el maná (Éxodo 16). El mismo mundo sirve para el teléfono compartido y para el duelo en vivo */
  function mnLista(rnd, dur, cada){ var L = [], t = .3, i = 0, ux = .5; while (t < dur - 1.6){ var r = rnd(), x = .1 + .8 * rnd(); if (Math.abs(x - ux) > .55) x = ux + (x > ux ? .5 : -.5); ux = x; L.push({ t: t, x: x, k: r < .10 ? "c" : r < .28 ? "m" : "n", v: .85 + rnd() * .3, g: (rnd() - .5) * .8 }); i++; t += cada * (1 - .38 * t / dur) * (.7 + rnd() * .6); } return L; }
  function mnMundo(L){
    var I = gmImgs(["mana", "manam", "codorniz", "canasto0", "canasto1", "canasto2"]), O = L.map(function(o){ return { t: o.t, x: o.x, k: o.k, v: o.v, g: o.g, y: -1, z: 0 }; });
    var M = { x: .5, tx: .5, pts: 0, n: 0, sal: 0, mal: 0, P: [], O: O,
      paso: function(t, dt, W, H, u, cae, ev){ M.x += (M.tx - M.x) * Math.min(1, dt * 16); M.sal = Math.max(0, M.sal - dt * 4); M.mal = Math.max(0, M.mal - dt * 2); var by = H - 92 * u, bw = 50 * u;
        O.forEach(function(o){ if (o.z || t < o.t) return; o.b = 1; var y0 = o.y; o.y = (t - o.t) * cae * o.v * H - 20 * u; var bx = M.x * W; if (y0 < by && o.y >= by && Math.abs(o.x * W - bx) < bw){ o.z = 1; M.sal = 1; if (o.k === "m"){ M.mal = 1; ev("m", bx, by); gmPolvo(M.P, bx, by, 10, "150,146,90", 90, 4); } else { M.n += o.k === "c" ? 3 : 1; ev(o.k, bx, by); gmPolvo(M.P, bx, by, 9, o.k === "c" ? "214,170,110" : "255,248,226", 110, 4); } } else if (o.y > H + 40) o.z = 2; }); },
      pinta: function(c, W, H, u, dt){ var by = H - 60 * u, bx = M.x * W;
        O.forEach(function(o){ if (o.z || !o.b) return; var im = I(o.k === "m" ? "manam" : o.k === "c" ? "codorniz" : "mana"), h = (o.k === "c" ? 34 : o.k === "m" ? 32 : 34) * u; c.save(); if (o.k === "n"){ c.shadowColor = "rgba(255,244,200,.95)"; c.shadowBlur = 14; } gmDib(c, im, o.x * W, o.y + h / 2, h * (o.k === "c" ? 1 + .12 * Math.sin(o.y * .12) : 1), o.k === "c" ? 0 : o.g * Math.sin(o.y * .02)); c.restore(); });
        gmSom(c, bx, by + 34 * u, 60 * u, .45); gmDib(c, I(M.n > 15 ? "canasto2" : M.n > 5 ? "canasto1" : "canasto0"), bx + (M.mal ? Math.sin(M.mal * 40) * 4 : 0), by + 40 * u, (92 + M.sal * 7) * u, (M.tx - M.x) * .5); gmPolvoD(c, M.P, dt); }
    }; return M;
  }
  function mnFondo(c, im, W, H, fx){ if (im) cubre(c, im, 0, 0, W, H, fx, .4); else { c.fillStyle = "#cdb58a"; c.fillRect(0, 0, W, H); } var g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "rgba(34,24,8,.46)"); g.addColorStop(.6, "rgba(34,24,8,.24)"); g.addColorStop(1, "rgba(34,24,8,.10)"); c.fillStyle = g; c.fillRect(0, 0, W, H); }
  function d2Mana(G){
    var D = 40, L = mnLista(Math.random, D, .62), M = [mnMundo(L), mnMundo(L)], pt = [0, 0], av = 0; escIm("exodo16v13c");
    return { ayuda: ["Desliza tu canasto con el dedo.", "Codorniz +3 · maná con gusanos −2"],
      toca: function(k, x){ M[k].tx = Math.max(.08, Math.min(.92, x / G.W)); }, mueve: function(k, x){ M[k].tx = Math.max(.08, Math.min(.92, x / G.W)); },
      paso: function(dt, real){ if (!dt){ return; } M.forEach(function(m, k){ m.paso(G.t, dt, G.W, G.h, G.u, .40 + G.t * .0042, function(q, x, y){ var v = q === "m" ? -2 : q === "c" ? 3 : 1; pt[k] = Math.max(0, pt[k] + v); G.dice(k, (v > 0 ? "+" : "−") + Math.abs(v), x, y - 26 * G.u, v < 0 ? "#ffb4a4" : v > 1 ? "#ffe08a" : "#fff", v > 1 ? 26 : 20); sfx(v < 0 ? "no" : v > 1 ? "star" : "suave"); if (v < 0) buzz(40); }); });
        G.muestra({ M: M, pt: pt }); var r = Math.ceil(D - G.t); if (r <= 5 && r !== av && r > 0){ av = r; sfx("tick"); } if (G.t >= D) G.gana(pt[0] === pt[1] ? -1 : pt[0] > pt[1] ? 0 : 1, G.n[0] + ": " + pt[0] + " · " + G.n[1] + ": " + pt[1]); },
      pinta: function(dt){ [0, 1].forEach(function(k){ G.clip(k, function(c){ mnFondo(c, escIm("exodo16v13c"), G.W, G.h, k ? .96 : .06); M[k].pinta(c, G.W, G.h, G.u, dt); }); G.ficha(k, String(pt[k])); }); G.franja("Quedan " + Math.max(0, Math.ceil(D - Math.max(0, G.t))) + " segundos", D - G.t <= 5); }
    };
  }

  /* 3. Corre en el estadio (1 Corintios 9:24) */
  function d2Est(G){
    var I = gmImgs(["f_estadio", "corre_a", "corre_b", "roca", "tronco"]), META = 300, O = [], x = 26; while (x < META - 16){ O.push({ x: x, k: Math.random() < .5 ? "roca" : "tronco" }); x += 15 + Math.random() * 13; if (Math.random() < .18 && x < META - 30){ O.push({ x: x, k: "tronco" }); x += 13; } }
    var C = [0, 1].map(function(){ return { x: 0, v: 0, y: 0, vy: 0, c: 0, tr: 0, h: {}, P: [], ll: 0 }; });
    return { ayuda: ["Corres solo. Toca tu lado para", "saltar las piedras y los troncos."],
      toca: function(k){ var a = C[k]; if (G.t <= 0) return; if (a.y <= 0 && a.tr < .5){ a.vy = 3.75; a.y = .01; sfx("pop"); gmPolvo(a.P, G.W * .24, G.h * .9, 6, "220,196,150", 70, 5); } },
      paso: function(dt){ if (!dt) return; C.forEach(function(a, k){ var mx = 7.6 + Math.min(2.4, a.x / META * 2.4); a.tr = Math.max(0, a.tr - dt); a.v += (mx * (a.tr > 0 ? .30 : 1) - a.v) * Math.min(1, dt * 3.4); a.x += a.v * dt; a.c += a.v * dt * 1.05;
          if (a.y > 0){ a.y += a.vy * dt; a.vy -= 11.2 * dt; if (a.y <= 0){ a.y = 0; a.vy = 0; gmPolvo(a.P, G.W * .24, G.h * .9, 5, "220,196,150", 60, 5); } }
          O.forEach(function(o, i){ if (a.h[i]) return; var d = o.x - a.x; if (d < .75 && d > -.55 && a.y < .34){ a.h[i] = 1; a.tr = 1.05; a.v *= .45; G.dice(k, "¡Tropezó!", G.W * .38, G.h * .42, "#ffb4a4"); gmFx("golpe"); buzz(45); gmPolvo(a.P, G.W * .26, G.h * .88, 14, "214,190,140", 120, 6); } else if (d <= -.55){ a.h[i] = 2; if (a.y > 0 && a.y < .72) { a.v += .9; G.dice(k, "¡Justo!", G.W * .38, G.h * .42, "#ffe08a"); sfx("suave"); } } });
          if (a.x >= META && !a.ll) a.ll = G.t; });
        G.muestra({ C: C, O: O }); var g = C[0].x >= META && C[1].x >= META ? (C[0].x === C[1].x ? -1 : C[0].x > C[1].x ? 0 : 1) : C[0].x >= META ? 0 : C[1].x >= META ? 1 : null; if (g != null) G.gana(g, g < 0 ? "Llegaron juntos a la meta." : "Llegó a la meta " + Math.max(1, Math.round(META - C[1 - g].x)) + " metros antes."); },
      pinta: function(dt){ [0, 1].forEach(function(k){ var a = C[k]; G.clip(k, function(c){ var W = G.W, H = G.h, u = G.u, E = H * .118, f = I("f_estadio"), gy = H * .90;
          if (f){ var fw = H * f.naturalWidth / f.naturalHeight, o = (a.x * E * .62) % (fw * 2); for (var i = 0; i < 4; i++){ var px = i * fw - o; if (px > W || px + fw < 0) continue; c.save(); if (i % 2){ c.translate(px + fw + .5, 0); c.scale(-1, 1); c.drawImage(f, 0, 0, fw + 1, H); } else c.drawImage(f, px, 0, fw + 1, H); c.restore(); } } else { c.fillStyle = "#cdb48a"; c.fillRect(0, 0, W, H); }
          c.fillStyle = "rgba(120,92,50,.16)"; for (i = 0; i < 12; i++){ var gx = ((i * W / 9 - a.x * E) % (W * 1.33) + W * 1.33) % (W * 1.33) - W * .16; c.fillRect(gx, gy + (i % 3) * H * .03, 26 * u, 2.5 * u); }
          var X = function(m){ return W * .24 + (m - a.x) * E; }, mx = X(META);
          if (mx < W + 80){ c.fillStyle = "#f2ecdc"; c.fillRect(mx - 3 * u, gy - H * .02, 6 * u, H * .14); [gy - H * .03].forEach(function(y){ c.fillStyle = "#efe6d0"; c.fillRect(mx - 5 * u, y - H * .52, 10 * u, H * .52); }); c.fillStyle = "#b0382a"; rr(c, mx - 44 * u, gy - H * .62, 88 * u, 30 * u, 8 * u); c.fill(); c.fillStyle = "#fff"; c.font = "800 " + 17 * u + "px Figtree,system-ui,sans-serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("META", mx, gy - H * .62 + 16 * u); }
          O.forEach(function(o){ var x = X(o.x); if (x < -60 || x > W + 60) return; gmSom(c, x, gy + 3, 32 * u, .4); gmDib(c, I(o.k), x, gy + 6 * u, H * (o.k === "roca" ? .13 : .115)); });
          var im = I(k ? "corre_b" : "corre_a"), RH = H * .47, y = gy - a.y * H * .30, q = a.y > 0 ? 4 : Math.floor(a.c * 1.35) % 4; if (G.t <= 0) q = 1; if (G.fin && a.x < META) q = 1;
          gmSom(c, W * .24, gy + 2, (44 - a.y * 18) * u, .5); if (im){ var fw2 = im.naturalWidth / 5, fh = im.naturalHeight, rw = RH * fw2 / fh, bob = a.y > 0 ? 0 : Math.abs(Math.sin(a.c * 1.35 * Math.PI)) * 4 * u; c.save(); c.translate(W * .24, y + RH * .13 - bob); c.rotate(a.tr > .5 ? .22 * Math.sin((a.tr - .5) * 6) : 0); if (a.tr > 0 && Math.floor(a.tr * 12) % 2) c.globalAlpha = .55; c.drawImage(im, q * fw2, 0, fw2, fh, -rw / 2, -RH, rw, RH); c.restore(); }
          gmPolvoD(c, a.P, dt); }); G.ficha(k, Math.min(META, Math.floor(a.x)) + " m"); });
        var c = G.cx, W = G.W, y = G.h + G.B / 2; G.franja("", 0); c.strokeStyle = "rgba(255,255,255,.35)"; c.lineWidth = 4; c.lineCap = "round"; c.beginPath(); c.moveTo(24, y); c.lineTo(W - 74, y); c.stroke(); c.fillStyle = "#ffd873"; c.fillRect(W - 76, y - 11, 4, 22); C.forEach(function(a, k){ var x = 24 + (W - 100) * Math.min(1, a.x / META); c.fillStyle = k ? "#e2604f" : "#5f9be0"; c.beginPath(); c.arc(x, y + (k ? -6 : 6), 7, 0, 6.3); c.fill(); c.strokeStyle = "#fff"; c.lineWidth = 2; c.stroke(); }); }
    };
  }

  /* 4. El primero que toca: la misma pregunta en las dos mitades */
  function ptIni(){
    if (!JUEGOS){ $("vMore").innerHTML = '<p class="note" style="padding:40vh 20px 0;text-align:center">Cargando…</p>'; loadJuegos().then(function(){ if (masSub === "dos" && GZ) ptIni(); }); return; }
    var T = JUEGOS.trivia.filter(function(q){ return q.q.length < 74 && !q.o.some(function(o){ return o.length > 34; }); }), f = [], d = []; T.forEach(function(q){ (q.e ? d : f).push(q); });
    DOS.f = "pt"; DOS.Q = shuffle(f).slice(0, 5).concat(shuffle(d).slice(0, 4)).map(function(q){ return { q: q.q, o: shuffle(q.o.slice()), a: q.o[0], r: q.r }; }); DOS.i = 0; DOS.s = [0, 0]; ptPon();
  }
  function ptPon(){
    var q = DOS.Q[DOS.i], N = DOS.n, L = function(k){ return '<div class="pt-h ' + (k ? "top" : "bot") + '" data-pk="' + k + '"><p class="pt-q">' + esc(q.q) + '</p><div class="pt-o">' + q.o.map(function(o, i){ return '<button type="button" data-pt="' + i + '" disabled>' + esc(o) + '</button>'; }).join("") + '</div><p class="pt-m" aria-live="polite"></p><span class="pt-n">' + esc(N[k]) + ' <b>' + DOS.s[k] + '</b></span></div>'; };
    DOS.m = [null, null]; DOS.cer = 1; $("vMore").innerHTML = '<div class="pt">' + L(1) + '<div class="pt-b"><i id="ptB"></i><b>Pregunta ' + (DOS.i + 1) + ' de ' + DOS.Q.length + '</b></div>' + L(0) + '</div>'; sfx("next"); clearTimeout(DOS.to); clearInterval(DOS.tm);
    DOS.to = setTimeout(function(){ if (DOS.f !== "pt") return; DOS.cer = 0; $("vMore").querySelectorAll("[data-pt]").forEach(function(b){ b.disabled = false; }); sfx("turno"); var t0 = Date.now(); DOS.tm = setInterval(function(){ if (masSub !== "dos" || DOS.f !== "pt"){ clearInterval(DOS.tm); return; } var p = 1 - (Date.now() - t0) / 14000, b = $("ptB"); if (b) b.style.width = Math.max(0, p * 100) + "%"; if (p <= 0) ptCierra(-1); }, 100); }, Math.min(2600, 900 + q.q.length * 22));
  }
  function ptMsg(k, t){ var m = $("vMore").querySelector('[data-pk="' + k + '"] .pt-m'); if (m) m.textContent = t; }
  function ptToca(k, i){
    if (DOS.cer || DOS.m[k] != null) return; var q = DOS.Q[DOS.i], ok = q.o[i] === q.a, B = $("vMore").querySelectorAll('[data-pk="' + k + '"] [data-pt]'); DOS.m[k] = i;
    if (ok){ DOS.s[k]++; ptCierra(k); return; }
    B[i].classList.add("bad"); B.forEach(function(b){ b.disabled = true; }); sfx("no"); buzz(50); ptMsg(k, "No era esa."); if (DOS.m[1 - k] != null) ptCierra(-1);
  }
  function ptCierra(w){
    DOS.cer = 1; clearInterval(DOS.tm); var q = DOS.Q[DOS.i], ref = q.r ? " (" + refText(q.r[0], q.r[1] - 1, q.r[2] - 1) + ")" : ""; [0, 1].forEach(function(k){ var h = $("vMore").querySelector('[data-pk="' + k + '"]'); if (!h) return; h.querySelectorAll("[data-pt]").forEach(function(b, i){ b.disabled = true; if (q.o[i] === q.a) b.classList.add("good"); }); h.querySelector(".pt-n b").textContent = DOS.s[k]; if (w === k) h.classList.add("gana"); ptMsg(k, (w === k ? "¡Punto para ti!" : w >= 0 ? DOS.n[w] + " tocó antes." : "Nadie acertó.") + ref); });
    if (w >= 0){ sfx("ok"); buzz(25); } else sfx("flip"); clearTimeout(DOS.to); DOS.to = setTimeout(function(){ if (masSub !== "dos" || DOS.f !== "pt") return; DOS.i++; if (DOS.i >= DOS.Q.length){ var a = DOS.s[0], b = DOS.s[1]; dosFin(a === b ? -1 : a > b ? 0 : 1, DOS.n[0] + ": " + a + " · " + DOS.n[1] + ": " + b); } else ptPon(); }, 2600);
  }
  $("vMore").addEventListener("pointerdown", function(e){ if (masSub !== "dos" || DOS.f !== "pt") return; var b = e.target.closest("[data-pt]"); if (!b || b.disabled) return; e.preventDefault(); ptToca(+b.closest("[data-pk]").dataset.pk, +b.dataset.pt); });
  $("vMore").addEventListener("click", function(e){
    if (masSub !== "dos") return; var b;
    if ((b = e.target.closest("[data-dosg]"))){ e.stopPropagation(); dosIniciar(b.dataset.dosg); return; }
    if (e.target.closest("[data-dosmenu]")){ e.stopPropagation(); dosSalir(); if (!gzCierra()) dosMenu(); return; }
  }, true);
  /*DUOFIN*/
