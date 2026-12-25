# OJO: la Memoria volvio a su diseno original a pedido de Sebastian (23 dic): no cambiar cartas, solo efectos
# jx.py: mejora trivia, reto, trio, hecho, crono y memoria con escenas 3D, revelado, racha y confeti (se aplica una vez)
F='/home/claude/site/index.html'; s=open(F,encoding='utf-8').read(); assert 'function jxVelo' not in s
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
JS=r'''
  /* ---------- Escenas, racha y celebración en los juegos de preguntas y cartas ---------- */
  var JXR = 0;
  function jxK(ref){ var m = JUEGOS && JUEGOS.esc; return (ref && m && m[ref.join(".")]) || ""; }
  function jxSrc(k){ return "img/esc/" + k + (document.documentElement.getAttribute("data-modo") === "noche" ? "-n" : "-d") + ".webp"; }
  function jxVelo(ref, on, id){ var k = jxK(ref); if (!k) return ""; return '<div class="jx-v' + (on ? " on" : "") + '" data-jx="' + esc(String(id)) + '" aria-hidden="true"><img src="' + jxSrc(k) + '" alt="" onerror="this.parentNode.remove()"><i>?</i></div>'; }
  function jxMini(ref){ var k = jxK(ref); return k ? '<img class="jx-m" src="' + jxSrc(k) + '" alt="" loading="lazy" onerror="this.remove()">' : ""; }
  function jxHecho(n){ var H = (JUEGOS && JUEGOS.hechos) || [], P = (JUEGOS && JUEGOS.parRef) || {}; if (P[n]) return P[n]; for (var i = 0; i < H.length; i++) if (H[i][0] === n) return H[i][2]; return null; }
  function jxQuieto(){ return matchMedia("(prefers-reduced-motion: reduce)").matches; }
  function jxConfeti(el){
    if (!el || jxQuieto()) return; var c = document.createElement("canvas"), W = el.clientWidth, H = el.clientHeight, d = Math.min(2, window.devicePixelRatio || 1), x = c.getContext("2d"), t0 = 0, L = [], col = ["#f3c84b", "#ffe9a8", "#c8662a", "#4aa3c7", "#7fb069", "#fff"];
    c.className = "jx-c"; c.width = W * d; c.height = H * d; x.scale(d, d); el.appendChild(c);
    for (var i = 0; i < 90; i++) L.push({ x: W * (.5 + (Math.random() - .5) * .5), y: H * .55, vx: (Math.random() - .5) * 460, vy: -170 - Math.random() * 330, a: Math.random() * 6.3, w: (Math.random() - .5) * 12, s: 3 + Math.random() * 5, c: col[i % 6], f: Math.random() * 6 });
    (function f(t){ if (!t0) t0 = t; var e = (t - t0) / 1000; if (!c.isConnected) return; if (e > 2.6){ c.remove(); return; }
      x.clearRect(0, 0, W, H); L.forEach(function(p){ p.vy += 9.5; p.vx *= .985; p.x += p.vx / 60; p.y += p.vy / 60; p.a += p.w / 60; x.save(); x.globalAlpha = Math.min(1, (2.6 - e) * 1.6); x.translate(p.x, p.y); x.rotate(p.a); x.scale(1, Math.cos(e * 7 + p.f)); x.fillStyle = p.c; x.fillRect(-p.s / 2, -p.s * .35, p.s, p.s * .7); x.restore(); }); requestAnimationFrame(f); })(performance.now());
  }
  function jxRacha(ok, m){ JXR = ok ? JXR + 1 : 0; if (!ok || JXR < 3) return; var b = document.createElement("div"); b.className = "jx-r"; b.textContent = "🔥 " + JXR + " seguidas"; b.setAttribute("role", "status"); m.appendChild(b); try{ sfx("star"); }catch(e){} setTimeout(function(){ b.remove(); }, 1500); }
  (function(){
    var tm = 0, vis = "", win = null, sub = "", pend = {};
    function rev(){ tm = 0; var m = $("vMore"); if (m.dataset.sec !== "juego"){ JXR = 0; return; }
      if (sub !== masSub){ sub = masSub; JXR = 0; win = null; }
      var v = m.querySelector(".jx-v.on"); if (v && vis !== v.dataset.jx && pend[v.dataset.jx]){ v.classList.remove("on"); void v.offsetWidth; v.classList.add("on"); }
      m.querySelectorAll(".jx-v").forEach(function(q){ if (!q.classList.contains("on")) pend[q.dataset.jx] = 1; else { vis = q.dataset.jx; delete pend[q.dataset.jx]; } });
      var f = m.querySelector(".tv-f"), k = f ? f.textContent + (m.querySelector(".tv-q") || {}).textContent : ""; if (f && m.dataset.jxf !== k){ m.dataset.jxf = k; jxRacha(!m.querySelector(".tv-b.bad,.tr-p.bad"), m); }
      var w = m.querySelector(".g-win"); if (w && w !== win && !w.querySelector(".jx-c")){ win = w; jxConfeti(w); } if (!w) win = null; }
    new MutationObserver(function(){ if (!tm) tm = setTimeout(rev, 40); }).observe($("vMore"), { childList: true });
  })();

  /* Sopa de letras */
'''
r("\n  /* Sopa de letras */\n",JS)
# Trivia
r('''<div class="mp-bar"><i style="width:' + (TV.i * 10) + '%"></i></div><p class="tv-q">\'''','''<div class="mp-bar"><i style="width:' + (TV.i * 10) + '%"></i></div>' + jxVelo(q.r, TV.res, "tv" + TV.i + q.q) + '<p class="tv-q">\'''')
# Reto del día
r('''<div class="mp-bar"><i style="width:' + (i * 20) + '%"></i></div><p class="tv-q">\'''','''<div class="mp-bar"><i style="width:' + (i * 20) + '%"></i></div>' + jxVelo(q.r, sel != null, "rt" + i + q.q) + '<p class="tv-q">\'''')
# Trío
r('''<i style="width:' + (TR.i / 8 * 100) + '%"></i></div>';''','''<i style="width:' + (TR.i / 8 * 100) + '%"></i></div>' + jxVelo(x[3], TR.step > 1, "tr" + TR.i + x[0]);''')
# Hecho: miniatura al acertar
r('''(HC.done[i] ? " disabled" : "") + '>' + esc(HC.P[i][1]) + '</button>';''','''(HC.done[i] ? " disabled" : "") + '>' + (HC.done[i] ? jxMini(HC.P[i][2]) : "") + '<span>' + esc(HC.P[i][1]) + '</span></button>';''')
# Cronología
r('''<b>' + esc(L[i][0]) + '</b>' + refChips([L[i][1]]) + '</li>';''','''<b>' + esc(L[i][0]) + '</b>' + jxMini(L[i][1]) + refChips([L[i][1]]) + '</li>';''',2)
# Memoria
r('''cards.push({ p: i, t: p[1], k: "h" });''','''cards.push({ p: i, t: p[1], k: "h", e: jxK(jxHecho(p[0])) });''')
r('''<span class="mj-f" aria-hidden="true"><i>✦</i></span><span class="mj-b"><span>' + esc(c.t)''','''<span class="mj-f" aria-hidden="true"></span><span class="mj-b' + (c.e ? ' im" style="background-image:url(' + jxSrc(c.e) + ')' : '') + '"><span>' + esc(c.t)''',2)
r('''if (e) e.classList.add("ok"); }); MJ.lock = false;''','''if (e){ e.classList.add("ok"); burst(e, e.clientWidth / 2, e.clientHeight / 2, 12, "#f3c84b"); } }); try{ sfx("star"); }catch(x){} MJ.lock = false;''')
CSS='''.jx-v{position:relative;height:clamp(112px,31vw,190px);margin:2px 0 12px;border-radius:16px;overflow:hidden;background:#2b2118;box-shadow:0 6px 18px rgba(40,24,8,.22)}
.jx-v img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(16px) saturate(.7) brightness(.62);transform:scale(1.22)}
.jx-v i{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:600 46px/1 var(--read);color:#ffe9b0;text-shadow:0 2px 14px rgba(0,0,0,.5);animation:jxP 2.4s ease-in-out infinite}
.jx-v::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1.5px rgba(243,200,75,.55)}
.jx-v.on img{animation:jxR .8s cubic-bezier(.2,.8,.2,1) both,jxZ 9s ease-out .8s both}.jx-v.on i{animation:jxO .4s both}
@keyframes jxR{to{filter:none;transform:scale(1.03)}}@keyframes jxZ{from{filter:none;transform:scale(1.03)}to{filter:none;transform:scale(1.12)}}@keyframes jxP{50%{transform:scale(1.1);opacity:.8}}@keyframes jxO{to{opacity:0;transform:scale(1.8)}}
.jx-m{flex:none;width:74px;height:46px;border-radius:9px;object-fit:cover;animation:gPop .45s}.cr-t .jx-m{display:block;width:min(100%,230px);height:92px;margin:2px 0 6px;border-radius:12px}
.hc-b.ok:not(.nm){display:flex;align-items:center;gap:9px}
.jx-v.on~.tv-o .tv-b:not(.good):not(.bad){display:none!important}
.jx-c{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}
.jx-r{position:fixed;left:50%;top:22%;transform:translateX(-50%);z-index:60;padding:10px 20px;border-radius:999px;background:linear-gradient(135deg,#7c2d12,#c2410c);color:#fff;font-weight:800;font-size:19px;box-shadow:0 10px 30px rgba(124,45,18,.45);pointer-events:none;animation:jxB 1.5s both}
@keyframes jxB{0%{opacity:0;transform:translate(-50%,20px) scale(.6)}18%{opacity:1;transform:translate(-50%,0) scale(1.08)}28%{transform:translate(-50%,0) scale(1)}75%{opacity:1}100%{opacity:0;transform:translate(-50%,-26px)}}
.mj-c .mj-f{background:#123a63 url(img/jg/carta.webp) center/100% 100%;box-shadow:0 5px 12px rgba(8,30,55,.38)}
.mj-c .mj-f::before{display:none}
.mj-c .mj-in{transition:transform .7s cubic-bezier(.3,1.35,.45,1)}.mj-c:not(.up):active .mj-in{transform:translateY(-3px) rotateX(7deg)}
.mj-c .mj-b.im{align-items:flex-end;padding:0;background-size:cover;background-position:50% 40%;border-color:#c9962f}
.mj-c .mj-b.im>span{width:100%;padding:16px 4px 5px;color:#fff;font-weight:700;font-size:12px;line-height:1.2;text-shadow:0 1px 3px #000;background:linear-gradient(transparent,rgba(20,12,4,.88) 45%)}
.mj-c.nm .mj-b{background:radial-gradient(circle at 50% 35%,#fffaf0,#f1dfb9);border-color:#c9962f;color:#4a2c10}
.mj-c.ok .mj-b.im{box-shadow:0 0 0 3px #f3c84b,0 0 18px rgba(250,204,21,.6)}.mj-c.ok .mj-b.im::after{z-index:2;color:#ffe9a8}
@media (prefers-reduced-motion:reduce){.jx-v i,.jx-v.on img,.jx-r,.jx-m{animation:none}.jx-v.on img{filter:none;transform:none}.jx-v.on i{display:none}}
'''
i=s.index('.mj-g{display:grid'); j=s.index('</style>',i); s=s[:j]+CSS+s[j:]
s=s.replace("background-image:url(' + jxSrc(c.e) + ')'","background-image:url(' + jxSrc(c.e) + ')'")
open(F,'w',encoding='utf-8').write(s); print('ok')
