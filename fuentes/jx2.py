# jx2.py: segunda mano a los juegos: pizza 3D, autos 3D, carretera, persecución, ruta, mapa, puzzle, dos jugadores y duelo en vivo
F='/home/claude/site/index.html'; s=open(F,encoding='utf-8').read(); assert 'jg/pizza.webp' not in s
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
# Pizza (también ruleta y arma la pizza)
r('''<circle cx="150" cy="150" r="136" fill="#8a5a36"/>';''','''<image href="img/jg/pizza.webp" x="12" y="12" width="276" height="276"/>';''')
r('''d = pzPol(48, i * 45), fill = s === "ok" ? "#e0a02a" : s === "bad" ? "#5a3a2b" : "#f2c14e";''','''fill = s === "ok" ? "rgba(255,206,64,.30)" : s === "bad" ? "rgba(26,12,6,.74)" : "rgba(0,0,0,0)";''')
r('''fill="' + fill + '" stroke="#c8321f" stroke-width="3"/>' +''','''fill="' + fill + '"' + (s === "ok" ? ' stroke="#fff0b0" stroke-width="3.5"' : '') + ' class="pz-por"/>' +''')
r('''        '<circle cx="' + d[0] + '" cy="' + d[1] + '" r="7" fill="' + (s === "bad" ? "#3a241a" : "#c8321f") + '" opacity=".85"/>' +\n''','')
r('''font-size="' + (num ? 15 : 10) + '" font-weight="800" fill="' + (s === "bad" ? "#f4e3d6" : "#2a2000") + '">\'''','''font-size="' + (num ? 22 : 12) + '" font-weight="800" fill="' + (s === "bad" ? "#e8c9b0" : "#fff") + '" stroke="#3a1206" stroke-width="' + (num ? 5 : 3.6) + '" stroke-linejoin="round" paint-order="stroke">\'''')
r('''esc(q.a)) + '</p>' + refChips([q.r]) + '<button type="button" class="btn mp-ok" data-pzn>''','''esc(q.a)) + '</p>' + jxVelo(q.r, 1, "pz" + G.cur + q.q) + refChips([q.r]) + '<button type="button" class="btn mp-ok" data-pzn>''')
# Carretera
r('''%">🚔</div></div><div class="ca-ctl">''','''%"><span class="ca-au"><img src="img/jg/patrullaa.webp" alt=""><i></i></span></div></div><div class="ca-ctl">''')
r('''C.y += C.speed * dt; $("caG").style.top = C.y + "px";''','''C.y += C.speed * dt; C.sc = (C.sc || 0) + C.speed * dt * 1.0; $("caG").style.top = C.y + "px"; $("caRoad").style.backgroundPositionY = C.sc + "px";''')
r('''if (ok){ C.ok++; try{ sfx("ok"); buzz(20); }catch(e){} $("caM")''','''if (ok){ C.ok++; try{ sfx("ok"); buzz(20); }catch(e){} burst($("caRoad"), (C.lane + .5) * $("caRoad").clientWidth / 3, $("caRoad").clientHeight - 90, 14, "#ffe08a"); $("caM")''')
r('''try{ sfx("no"); buzz([30, 40, 30]); }catch(e){} $("caM").textContent = "Chocaste''','''try{ gmFx("golpe"); buzz([30, 40, 30]); }catch(e){} burst($("caRoad"), (C.lane + .5) * $("caRoad").clientWidth / 3, $("caRoad").clientHeight - 90, 14, "#e2622a"); $("caM").textContent = "Chocaste''')
r('''CA.lane = Math.max(0, Math.min(2, CA.lane + d)); var c = $("caC"); if (c) c.style.left = (CA.lane * 33.333) + "%"; }''','''var la = CA.lane; CA.lane = Math.max(0, Math.min(2, CA.lane + d)); var c = $("caC"); if (c){ c.style.left = (CA.lane * 33.333) + "%"; if (la !== CA.lane){ c.classList.remove("gl", "gr"); void c.offsetWidth; c.classList.add(d < 0 ? "gl" : "gr"); try{ sfx("tick"); }catch(e){} } } }''')
# Persecución
r('''%">🚓</span><span id="peR"''','''%"><img class="pe-sir" src="img/jg/patrullal.webp" alt=""></span><span id="peR"''')
r('''%">🚗</span></div>';''','''%"><img src="img/jg/fugal.webp" alt=""></span></div>';''')
r('''"Fallaste. Era: " + esc(q.a)) + '</p>' + refChips([q.r]) : '');''','''"Fallaste. Era: " + esc(q.a)) + '</p>' + jxVelo(q.r, 1, "pe" + P.i + q.q) + refChips([q.r]) : '');''')
# Ruta
r("'<em>🚓</em>'","'<em><img src=\"img/jg/patrullal.webp\" alt=\"\"></em>'",2)
r('''<p class="tv-f">¡Correcto! El auto avanza.</p>' + refChips''','''<p class="tv-f">¡Correcto! El auto avanza.</p>' + jxVelo(q.r, 1, "ru" + U.i + q.q) + refChips''')
# Mapa
r('''<p class="dn-pista">' + esc(x[3]) + '</p>' + refChips([x[4]])''','''<p class="dn-pista">' + esc(x[3]) + '</p>' + jxVelo(x[4], 1, "dn" + DN.i + x[0]) + refChips([x[4]])''')
# Puzzle
r('''h += '<div class="g-win"><b>¡Muy bien!</b><p>' + esc(PZ.w.join(" ")) + '</p>''','''h += '<div class="g-win"><b>¡Muy bien!</b><p>' + esc(PZ.w.join(" ")) + '</p>' + jxVelo(PZ.r, 1, "pu" + PZ.w.join("")) + \'''')
# Dos jugadores: trivia
r('''de 5</span></div><p class="tv-q">' + esc(q2.q)''','''de 5</span></div>' + jxVelo(q2.r, sel != null, "do" + DOS.i + q2.q) + '<p class="tv-q">' + esc(q2.q)''')
# Duelo en vivo
r('''if (DU.j !== "quien") h += '<p class="tv-q">' + esc(q.q) + '</p>';''','''if (DU.j !== "quien") h += jxVelo(q.r, DU.sel != null, "du" + idx + q.q) + '<p class="tv-q">' + esc(q.q) + '</p>';''')
r('''genea: 1 }, prev =''','''genea: 1, duelo: 1 }, prev =''')
r('''w: m.querySelectorAll(".g-win").length,''','''w: m.querySelectorAll(".g-win, #vMore .du-res.win").length,''')
r('''if (!VIEJOS[masSub]) { sub = null; return; }''','''if (!VIEJOS[masSub] || (masSub === "duelo" && DU && DU_ACC[DU.j] && DU.fase === "juego")) { sub = null; return; }''')
r('''var w = m.querySelector(".g-win"); if (w && w !== win''','''var w = m.querySelector(".g-win, .du-res.win"); if (w && w !== win''')
r('''if (f && m.dataset.jxf !== k){''','''if (!f && masSub === "duelo"){ f = m.querySelector(".du-fb"); k = f && m.querySelector(".jx-v.on") ? f.textContent + (m.querySelector(".tv-q") || {}).textContent : ""; if (!k) f = null; } if (f && m.dataset.jxf !== k){''')
CSS='''.pz-svg{filter:drop-shadow(0 12px 18px rgba(40,16,4,.4))}.pz-por{transition:fill .5s}
.ca-road{height:340px;background:#4a4743 url(img/jg/camino.webp) center 0/119% auto;box-shadow:inset 0 0 0 1.5px rgba(243,200,75,.35),0 8px 22px rgba(30,18,6,.3)}
.ca-road::before{content:"";position:absolute;inset:0;background:linear-gradient(rgba(16,12,8,.5),transparent 34%);pointer-events:none}
.ca-gates{z-index:2}.ca-gate{margin:0 5px;border-radius:9px;background:linear-gradient(#1f7a4c,#155c38);color:#fff;border:2px solid #f4f7f2;box-shadow:0 7px 12px rgba(0,0,0,.45);text-shadow:0 1px 2px rgba(0,0,0,.4)}
.ca-gate.ok{background:linear-gradient(#ffd968,#e5a21e);color:#3a2400;text-shadow:none;animation:gPop .45s}.ca-gate.no{background:linear-gradient(#d8432c,#a3200f);animation:gShake .4s}
.ca-car{height:104px;line-height:0;bottom:8px;transition:left .22s cubic-bezier(.3,.9,.4,1)}.ca-au{position:relative;display:inline-block;width:70px;filter:drop-shadow(0 9px 7px rgba(0,0,0,.5));animation:caVib .22s linear infinite}.ca-au img{width:100%;display:block}
.ca-au i,.pe-sir{animation:none}.ca-au i{position:absolute;left:4%;right:4%;top:2%;height:34%;border-radius:50%;mix-blend-mode:screen;background:radial-gradient(circle at 24% 50%,rgba(255,50,40,.95),transparent 46%);animation:caSir .7s steps(1) infinite}
@keyframes caSir{50%{background:radial-gradient(circle at 76% 50%,rgba(50,110,255,.95),transparent 46%)}}@keyframes caVib{50%{transform:translateY(-1px)}}
.ca-car.gl .ca-au{animation:caGl .28s ease-out}.ca-car.gr .ca-au{animation:caGr .28s ease-out}@keyframes caGl{40%{transform:rotate(-13deg)}}@keyframes caGr{40%{transform:rotate(13deg)}}
.pe-track{height:96px;background:linear-gradient(#f0b878 0,#f7dcae 34%,#c99455 35%,#b57f45 46%,#4a4743 47%,#3a3835);box-shadow:0 6px 16px rgba(40,24,8,.25)}
.pe-track::before{content:"";position:absolute;left:0;right:0;top:15px;height:22px;background:radial-gradient(60px 20px at 40px 100%,#b98a58 98%,transparent),radial-gradient(90px 26px at 150px 100%,#a97b4c 98%,transparent);background-size:220px 22px;animation:peD 9s linear infinite}
.pe-track:after{top:auto;bottom:21px;border-top:0;height:4px;background:repeating-linear-gradient(90deg,#f2efe4 0 26px,transparent 26px 52px);animation:peR .5s linear infinite}@keyframes peR{to{background-position-x:-52px}}@keyframes peD{to{background-position-x:-220px}}
.pe-track span{top:auto;bottom:12px;line-height:0;filter:drop-shadow(0 5px 4px rgba(0,0,0,.45));animation:caVib .2s linear infinite}.pe-track span img{width:88px;display:block}#peP{margin-left:-4px}#peP::before{content:"";position:absolute;left:28px;top:-6px;width:36px;height:18px;border-radius:50%;mix-blend-mode:screen;background:radial-gradient(circle at 25% 50%,rgba(255,50,40,.95),transparent 55%);animation:caSir .6s steps(1) infinite}
.ru-l li em{animation:gPop .5s}.ru-l li em img{width:58px;display:block;filter:drop-shadow(0 3px 3px rgba(0,0,0,.35))}
.du-res{position:relative;overflow:hidden}.du-res.win .du-big{animation:jxT 1s cubic-bezier(.2,1.5,.4,1)}@keyframes jxT{0%{transform:scale(.2) rotate(-25deg)}60%{transform:scale(1.18) rotate(6deg)}}
.g-win .jx-v{margin:10px 0}
@media (prefers-reduced-motion:reduce){.ca-au,.ca-au i,.pe-track::before,.pe-track:after,.pe-track span,#peP::before{animation:none}}
'''
i=s.index('.jx-m{flex:none'); i=s.rindex('\n',0,i)+1; s=s[:i]+CSS+s[i:]
open(F,'w',encoding='utf-8').write(s); print('ok')
