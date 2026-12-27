  /*DUOA*/
  /* Duelo en vivo: Recoge el maná. Los dos reciben el mismo maná, ronda por ronda */
  var DUE_R = [{ t: "La primera mañana", c: .60, v: .50 }, { t: "Todo el campamento", c: .50, v: .58 }, { t: "Doble porción", c: .40, v: .66 }];
  function duEstrellas(run){
    var st = $("duaSt"), A = DU.A, R = DUE_R[Math.min(2, A.r)], D = 14, M = mnMundo(mnLista(seedRnd("duman" + DU.c + A.r), D, R.c)), sc = 0, F = [], t = -1.1, last = 0; escIm("exodo16v13c");
    st.innerHTML = '<canvas id="mnC" aria-label="Mueve el canasto y recoge el maná"></canvas><b class="dua-tt">' + esc(R.t) + '</b><i class="dua-bar"><b id="duaB"></b></i>';
    var cv = $("mnC"), cx = cv.getContext("2d"), r = Math.min(2, window.devicePixelRatio || 1), W = st.clientWidth, H = st.clientHeight, u = Math.max(.85, Math.min(1.4, H / 400)); cv.width = W * r; cv.height = H * r; cx.scale(r, r);
    function mv(e){ var q = cv.getBoundingClientRect(); M.tx = Math.max(.08, Math.min(.92, (e.clientX - q.left) / q.width)); }
    cv.addEventListener("pointerdown", function(e){ e.preventDefault(); try{ cv.setPointerCapture(e.pointerId); }catch(x){} mv(e); }); cv.addEventListener("pointermove", function(e){ if (e.buttons || e.pointerType === "mouse") mv(e); });
    (function frame(now){
      if (!duAccVivo(run) || !cv.isConnected) return; now = now || performance.now(); var dt = last ? Math.min(.05, (now - last) / 1000) : 0; last = now; t += dt;
      if (t > 0 && t < D) M.paso(t, dt, W, H, u, R.v, function(q, x, y){ var v = q === "m" ? -20 : q === "c" ? 30 : 10; sc = Math.max(0, sc + v); F.push({ s: (v > 0 ? "+" : "−") + Math.abs(v), x: x, y: y - 26 * u, c: v < 0 ? "#ffb4a4" : v > 10 ? "#ffe08a" : "#fff", l: 1 }); sfx(v < 0 ? "no" : v > 10 ? "star" : "suave"); if (v < 0) buzz(40); var a = $("duAs"); if (a) a.textContent = sc + " pts"; });
      window.__mn = M; cx.clearRect(0, 0, W, H); mnFondo(cx, escIm("exodo16v13c"), W, H, .06); M.pinta(cx, W, H, u, dt);
      if (t < 1.4 && A.r === 0) gmTx(cx, "Desliza el canasto y junta el maná", W / 2, H * .45, 17, "#fff");
      for (var j = F.length - 1; j >= 0; j--){ var f = F[j]; f.l -= dt; f.y -= 30 * dt; if (f.l <= 0){ F.splice(j, 1); continue; } gmTx(cx, f.s, f.x, f.y, 21, f.c, f.l * 2); }
      var b = $("duaB"); if (b) b.style.width = Math.max(0, 100 - Math.max(0, t) / D * 100) + "%";
      if (t >= D){ duAccFin(run, sc); return; } requestAnimationFrame(frame);
    })();
    A.to = setTimeout(function(){ duAccFin(run, sc); }, 24000);
  }
  /* Duelo en vivo: Trompetas de Jericó (Josué 6). Repites el toque y el muro se va cayendo */
  function duSimon(run){
    var st = $("duaSt"), A = DU.A, r = seedRnd("dusim" + DU.c + A.r), n = 4 + A.r, seq = [], AN = ["Clara", "Miel", "Oscura", "Blanca"], pos = 0, sc = 0, ok = 0, C = 6, FI = 5, h = "";
    for (var i = 0; i < n; i++) seq.push(Math.floor(r() * 4));
    for (var f = 0; f < FI; f++) for (var c = 0; c < C + f % 2; c++){ var an = 100 / C, x = (c - (f % 2 ? .5 : 0)) * an; h += '<i style="left:' + x + '%;top:' + f * 20 + '%;width:' + (an + .4) + '%;height:20.4%;background-position:' + (c * 23 + f * 41) % 100 + '% 50%;background-image:url(img/jg/blo' + (c * 2 + f) % 3 + '.webp)"></i>'; }
    st.innerHTML = '<div class="tj-m" style="background-image:url(' + escB() + 'jerico3-d.webp)"><div class="tj-w">' + h + '</div><p class="dua-msg" id="duaM">Escucha las bocinas…</p></div><div class="dua-pads">' + AN.map(function(a, k){ return '<button type="button" class="dua-pad p' + k + '" data-p="' + k + '" aria-label="Bocina ' + a.toLowerCase() + '"><img src="img/jg/boc' + k + '.webp" alt=""></button>'; }).join("") + '</div>';
    var pads = st.querySelectorAll(".dua-pad"), M = $("duaM"), B = shuffle([].slice.call(st.querySelectorAll(".tj-w i"))).sort(function(a, b){ return parseInt(a.style.top) - parseInt(b.style.top); }), tot = B.length, w = st.querySelector(".tj-w");
    function luz(k){ pads[k].classList.add("on"); sfx("t" + k); setTimeout(function(){ pads[k].classList.remove("on"); }, 380); }
    function cae(m){ for (var i = 0; i < m && B.length; i++) (function(b, d){ b.style.setProperty("--r", (Math.random() * 120 - 60) + "deg"); b.style.setProperty("--x", (Math.random() * 90 - 45) + "px"); setTimeout(function(){ b.classList.add("cae"); }, d); })(B.shift(), i * 35); }
    seq.forEach(function(k, j){ setTimeout(function(){ if (duAccVivo(run)) luz(k); }, 900 + j * 720); });
    setTimeout(function(){ if (!duAccVivo(run)) return; ok = 1; if (M) M.textContent = "¡Tu turno! Repite el toque"; A.to = setTimeout(function(){ duAccFin(run, sc); }, 20000); }, 900 + n * 720 + 200);
    st.addEventListener("pointerdown", function(e){
      var b = e.target.closest(".dua-pad"); if (!b || !ok || !duAccVivo(run)) return; var k = +b.dataset.p; luz(k);
      if (k === seq[pos]){ pos++; sc += 10; var as = $("duAs"); if (as) as.textContent = sc + " pts";
        if (pos === n){ ok = 0; sc += 20; clearTimeout(A.to); if (M) M.textContent = "¡El muro cayó!"; cae(B.length); gmFx("caida"); buzz([30, 40, 80]); setTimeout(function(){ duAccFin(run, sc); }, 1300); }
        else { cae(Math.floor(tot * .5 / n)); gmFx("piedra"); w.classList.remove("tj-t"); void w.offsetWidth; w.classList.add("tj-t"); } }
      else { ok = 0; clearTimeout(A.to); if (M) M.textContent = "Ese no era el toque"; sfx("no"); buzz(60); setTimeout(function(){ duAccFin(run, sc); }, 900); }
    });
  }
  /*DUOAFIN*/
