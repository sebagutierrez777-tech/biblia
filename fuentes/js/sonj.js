  /*SONJ*/
  /* Sonidos de los juegos: un solo bus con volumen parejo y timbres propios (marimba, arpa, campana, bronces, aplausos) */
  var JB = null, SJ = { r: 0, t: 0 };
  function jBus(){
    if (JB && JB.c === JAC) return JB; var C = JAC.createDynamicsCompressor(), m = JAC.createGain(), f = JAC.createGain(), u = JAC.createGain();
    C.threshold.value = -14; C.knee.value = 12; C.ratio.value = 7; C.attack.value = .003; C.release.value = .16; m.gain.value = .92; f.gain.value = 1; u.gain.value = 1.7;
    f.connect(C); u.connect(C); C.connect(m); m.connect(JAC.destination); return JB = { c: JAC, fx: f, mu: u };
  }
  function jVoz(f, d, dur, v, w, f2, at){ var s = JAC.currentTime + (d || 0), o = JAC.createOscillator(), g = JAC.createGain(); o.type = w || "sine"; o.frequency.setValueAtTime(f, s); if (f2) o.frequency.exponentialRampToValueAtTime(f2, s + dur * .9);
    g.gain.setValueAtTime(.0001, s); g.gain.exponentialRampToValueAtTime(v, s + (at || .006)); g.gain.exponentialRampToValueAtTime(.0001, s + dur); o.connect(g); g.connect(jBus().fx); o.start(s); o.stop(s + dur + .03); }
  var JNB = null;
  function jSop(d, dur, v, tp, a, b, q){ if (!JNB || JNB.sampleRate !== JAC.sampleRate){ JNB = JAC.createBuffer(1, JAC.sampleRate, JAC.sampleRate); var x = JNB.getChannelData(0); for (var i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; }
    var s = JAC.currentTime + (d || 0), o = JAC.createBufferSource(), F = JAC.createBiquadFilter(), g = JAC.createGain(); o.buffer = JNB; o.loop = true; F.type = tp; F.Q.value = q || .8; F.frequency.setValueAtTime(a, s); if (b) F.frequency.exponentialRampToValueAtTime(b, s + dur);
    g.gain.setValueAtTime(.0001, s); g.gain.exponentialRampToValueAtTime(v, s + Math.min(.02, dur * .3)); g.gain.exponentialRampToValueAtTime(.0001, s + dur); o.connect(F); F.connect(g); g.connect(jBus().fx); o.start(s, Math.random() * .5); o.stop(s + dur + .03); }
  function jHz(m){ return 440 * Math.pow(2, (m - 69) / 12); }
  function jMar(m, d, v){ var f = jHz(m); v = v || .26; jVoz(f, d, .38, v); jVoz(f * 4, d, .09, v * .38); jVoz(f * 9.2, d, .035, v * .16); }
  function jArp(m, d, v){ var f = jHz(m); v = v || .24; jVoz(f, d, 1.1, v, "triangle", 0, .003); jVoz(f * 2, d, .6, v * .42, "sine", 0, .003); jVoz(f * 3, d, .3, v * .2, "sine", 0, .003); jSop(d, .02, v * .3, "bandpass", 3200, 0, 1); }
  function jCam(m, d, v){ var f = jHz(m); v = v || .13; jVoz(f, d, .85, v); jVoz(f * 2.76, d, .45, v * .4); jVoz(f * 5.4, d, .2, v * .18); }
  function jBro(m, d, dur, v){ var s = JAC.currentTime + (d || 0), F = JAC.createBiquadFilter(), g = JAC.createGain(); v = v || .1; F.type = "lowpass"; F.frequency.setValueAtTime(500, s); F.frequency.exponentialRampToValueAtTime(2600, s + .07); F.frequency.exponentialRampToValueAtTime(1100, s + dur);
    g.gain.setValueAtTime(.0001, s); g.gain.exponentialRampToValueAtTime(v, s + .03); g.gain.setValueAtTime(v, s + dur * .65); g.gain.exponentialRampToValueAtTime(.0001, s + dur); F.connect(g); g.connect(jBus().fx);
    [0, 5, -6].forEach(function(c){ var o = JAC.createOscillator(); o.type = "sawtooth"; o.frequency.value = jHz(m); o.detune.value = c; o.connect(F); o.start(s); o.stop(s + dur + .03); }); }
  function jTam(d, v){ jVoz(190, d, .2, v || .34, "sine", 62); jSop(d, .05, (v || .34) * .5, "lowpass", 1800, 500); }
  function jPal(d, n){ for (var i = 0; i < n; i++) jSop(d + i * .052 + Math.random() * .05, .045, .06 + Math.random() * .12, "bandpass", 1100 + Math.random() * 1500, 0, 1.4); }
  var SFXJ = {
    tap: function(){ jVoz(1150, 0, .07, .42, "triangle", 560); jSop(0, .02, .16, "bandpass", 2400); },
    tick: function(){ jVoz(1650, 0, .06, .34, "triangle", 1150); jSop(0, .02, .14, "highpass", 4000); },
    flip: function(){ jSop(0, .11, .2, "bandpass", 900, 3800, 1.1); jVoz(520, .07, .06, .15, "triangle", 780); },
    pop: function(){ jVoz(330, 0, .16, .62, "sine", 1050); jVoz(1500, .08, .08, .14); },
    ok: function(){ var n = Date.now(); SJ.r = n - SJ.t < 25000 ? Math.min(7, SJ.r + 1) : 0; SJ.t = n; var b = 72 + [0, 2, 4, 5, 7, 9, 11, 12][SJ.r]; jMar(b, 0); jMar(b + 4, .075); jMar(b + 7, .15, .3); jCam(b + 19, .17, .07); if (SJ.r > 2) jCam(b + 24, .25, .06); },
    no: function(){ SJ.r = 0; SJ.t = 0; jVoz(233, 0, .17, .24, "triangle", 196); jVoz(175, .17, .34, .26, "triangle", 98); jVoz(466, 0, .12, .05, "square", 392); },
    star: function(){ jCam(84, 0, .15); jCam(91, .07, .14); jSop(.02, .3, .035, "highpass", 6500, 9500); },
    turno: function(){ jMar(67, 0, .22); jMar(72, .11, .24); },
    next: function(){ jSop(0, .15, .12, "bandpass", 500, 2300, 1); jMar(72, .09, .16); },
    suave: function(){ jVoz(700, 0, .06, .2, "square", 1050); jMar(84, .05, .2); },
    go: function(){ jTam(0); jMar(67, 0, .2); jMar(72, .1, .22); jMar(79, .2, .26); jSop(.08, .28, .1, "bandpass", 700, 4200, 1); },
    p0: function(){ jArp(60, 0, .5); }, p1: function(){ jArp(64, 0, .5); }, p2: function(){ jArp(67, 0, .5); }, p3: function(){ jArp(72, 0, .5); },
    t0: function(){ jBro(55, 0, .46, .2); jBro(67, 0, .3, .05); }, t1: function(){ jBro(60, 0, .46, .2); jBro(72, 0, .3, .05); }, t2: function(){ jBro(64, 0, .46, .19); jBro(76, 0, .3, .05); }, t3: function(){ jBro(67, 0, .46, .18); jBro(79, 0, .3, .05); },
    win: function(){ jTam(0); jTam(.36, .3); [[67, 0, .13], [67, .14, .1], [67, .25, .1], [72, .36, .22], [76, .58, .16], [79, .74, .75]].forEach(function(x){ jBro(x[0], x[1], x[2], .13); if (x[1] > .3) jBro(x[0] - 5, x[1], x[2], .06); }); [84, 88, 91, 96].forEach(function(m, i){ jCam(m, .76 + i * .07, .08); }); jPal(.8, 26); }
  };
  function sfx(n){
    if (!store.get("sonidoJ", true)) return;
    try{
      JAC = JAC || new (window.AudioContext || window.webkitAudioContext)();
      if (JAC.state === "suspended") JAC.resume();
      if (SFXJ[n]) SFXJ[n]();
      else if (n.charAt(0) === "n"){ var k = +n.slice(1) || 0; jArp(60 + 12 * Math.floor(k / 5) + [0, 2, 4, 7, 9][k % 5], 0, .46); }
    }catch(e){}
  }
  /* Silencio a mano dentro de cada juego */
  function sjIc(){ var on = store.get("sonidoJ", true); return '<button type="button" class="icon sj-b" data-sj aria-pressed="' + on + '" aria-label="' + (on ? "Silenciar los juegos" : "Activar el sonido de los juegos") + '"><svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5v5h3.500L12 18.500v-13L7.500 9.500z"/>' + (on ? '<path d="M15.500 9a4.200 4.200 0 0 1 0 6M18.300 6.500a8 8 0 0 1 0 11"/>' : '<path d="M16 9.500l5 5M21 9.500l-5 5"/>') + '</svg></button>'; }
  document.addEventListener("click", function(e){ var b = e.target.closest && e.target.closest("[data-sj]"); if (!b) return; e.stopPropagation(); store.set("sonidoJ", !store.get("sonidoJ", true)); b.outerHTML = sjIc(); sfx("ok"); }, true);
  function jHead(t, b){ return masHead(t, b).replace(/<\/div>$/, sjIc() + "</div>"); }
  /*SONJFIN*/
