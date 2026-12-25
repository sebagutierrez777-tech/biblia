import re
F='/home/claude/site/index.html'; s=open(F,encoding='utf-8').read()
def fn(n): a=s.index('  function '+n+'(){'); b=s.index('\n  }\n',a)+5; return a,b
def cam(n,L):
    global s; a,b=fn(n); t=s[a:b]
    for x,y in L:
        assert t.count(x)>=1,(n,x[:70]); t=t.replace(x,y,1)
    s=s[:a]+t+s[b:]
def corte(n,x,z,y):
    global s; a,b=fn(n); t=s[a:b]; i=t.index(x); j=t.index(z,i); s=s[:a]+t[:i]+y+t[j:]+s[b:]
if 'f_babel' in s: raise SystemExit('ya')
# ---- Torre
cam('gmTorre',[('hue = 44, last','hue = 44, I = gmImgs(["f_babel", "blo0", "blo1", "blo2"]), last')])
corte('gmTorre','      cx.fillStyle = g; cx.fillRect(0, 0, W, H);','      if (alt > .25)','''      cx.fillStyle = g; cx.fillRect(0, 0, W, H); var fo = I("f_babel"); if (fo){ cx.globalAlpha = Math.max(0, 1 - alt * 1.5); cx.drawImage(fo, 0, cam * .45 - 4, W, H + 8); cx.globalAlpha = 1; }
''')
corte('gmTorre','      cx.fillStyle = "#7fbf63"','      gmDrawParts(cx, P, dt);','''      function bloque(b, i, y, r){ var im = I("blo" + (i % 3)); cx.save(); if (r){ cx.translate(b.x + b.w / 2, y + BH / 2); cx.rotate(r); cx.translate(-b.x - b.w / 2, -y - BH / 2); } if (im){ var sw = Math.min(im.naturalWidth, im.naturalWidth * b.w / 150); cx.drawImage(im, ((i * 37) % 30) / 30 * (im.naturalWidth - sw), 0, sw, im.naturalHeight, b.x, y, b.w, BH - 1); } else { cx.fillStyle = "#c99b6a"; cx.fillRect(b.x, y, b.w, BH - 1); }
        var q = cx.createLinearGradient(b.x, 0, b.x + b.w, 0); q.addColorStop(0, "rgba(255,240,210,.18)"); q.addColorStop(.55, "rgba(0,0,0,0)"); q.addColorStop(1, "rgba(50,26,8,.38)"); cx.fillStyle = q; cx.fillRect(b.x, y, b.w, BH - 1); cx.fillStyle = "rgba(255,246,224,.35)"; cx.fillRect(b.x, y, b.w, 2); cx.restore(); }
      var b0 = blocks[0]; if (yOf(0) < H + 40) gmSom(cx, b0.x + b0.w / 2, yOf(0) + BH + 2, b0.w * .75, .55);
      blocks.forEach(function(b, i){ var y = yOf(i); if (y > H + 30) return; bloque(b, i, y); });
      if (!over){ var yy = yOf(blocks.length); cx.fillStyle = "rgba(20,14,4,.18)"; cx.fillRect(cur.x, yy + BH, cur.w, 5); bloque(cur, blocks.length, yy - 3); }
      for (var i = deb.length - 1; i >= 0; i--){ var d = deb[i]; d.vy += 900 * dt; d.y += d.vy * dt; d.a = (d.a || 0) + dt * 2.6; if (d.y > H + 60){ deb.splice(i, 1); continue; } bloque(d, i, d.y, d.a); }
''')
cam('gmTorre',[('sfx("pop"); buzz(12);','gmFx("piedra"); gmPolvo2(cur.x + (d > 0 ? cur.w : 0), yOf(n) + 20); buzz(12);'),('gmDrawParts(cx, P, dt);','gmDrawParts(cx, P, dt); gmPolvoD(cx, PO, dt);'),('P = [], flash = 0','P = [], PO = [], flash = 0'),('    function yOf(i)','    function gmPolvo2(x, y){ gmPolvo(PO, x, y, 12, "222,196,156", 80, 5); }\n    function yOf(i)'),('sfx("n" + Math.min(combo + 2, 14)); buzz(20);','sfx("n" + Math.min(combo + 2, 14)); gmFx("golpe"); buzz(20);')])
# ---- Muros
cam('gmMuros',[('over = false, glow = 0;','over = false, glow = 0, PO = [], I = gmImgs(["f_jerico", "blo0", "blo1", "blo2"]);'),
 ('sfx("n" + (b.r % 8 + 2)); buzz(8);','sfx("n" + (b.r % 8 + 2)); gmFx("piedra"); gmPolvo(PO, b.x + BW / 2, b.y + BH / 2, 9, "222,190,146", 90, 5); buzz(8);'),
 ('shake = .4; sfx("win");','shake = .9; sfx("win"); gmFx("caida"); gmPolvo(PO, W / 2, 130, 50, "222,190,146", 200, 9);'),('gmDrawParts(cx, P, dt);','gmDrawParts(cx, P, dt); gmPolvoD(cx, PO, dt);')])
corte('gmMuros','      var g = cx.createLinearGradient(0, 0, 0, H);','      trail.forEach','''      var fo = I("f_jerico"); if (fo) cx.drawImage(fo, -10, -10, W + 20, H + 20); else { cx.fillStyle = "#e3c08a"; cx.fillRect(-10, -10, W + 20, H + 20); }
      B.forEach(function(b){ if (!b.vivo) return; var c = Math.round((b.x - 12) / BW), im = I("blo" + ((b.r + c) % 3)); cx.fillStyle = "rgba(30,18,6,.28)"; cx.fillRect(b.x + 2, b.y + 3, BW - 2, BH); if (im) cx.drawImage(im, im.naturalWidth * .33 * ((c + b.r) % 2) + im.naturalWidth * .085, im.naturalHeight * .05, im.naturalWidth * .325, im.naturalHeight * .44, b.x, b.y, BW - 2, BH); else { cx.fillStyle = TONES[b.r % 5]; cx.fillRect(b.x, b.y, BW - 2, BH); }
        cx.fillStyle = "rgba(255,248,226,.32)"; cx.fillRect(b.x, b.y, BW - 2, 2.5); cx.fillStyle = "rgba(60,30,8,.3)"; cx.fillRect(b.x, b.y + BH - 3, BW - 2, 3); });
      gmSom(cx, px + pw / 2, py + ph + 8, pw * .7, .45); var mg = cx.createLinearGradient(0, py, 0, py + ph); mg.addColorStop(0, "#c58a4e"); mg.addColorStop(.45, "#8a5526"); mg.addColorStop(1, "#54300f"); cx.fillStyle = mg; cx.beginPath(); cx.roundRect ? cx.roundRect(px, py, pw, ph, 5) : cx.rect(px, py, pw, ph); cx.fill(); cx.fillStyle = "#d9a83e"; cx.fillRect(px + 5, py, 5, ph); cx.fillRect(px + pw - 10, py, 5, ph); if (glow > 0){ cx.fillStyle = "rgba(255,230,130," + glow * .5 + ")"; cx.fillRect(px - 4, py - 4, pw + 8, ph + 8); }
''')
corte('gmMuros','      cx.fillStyle = "#6b5a48"; cx.beginPath(); cx.arc(ball.x','      gmDrawParts','''      var bq = cx.createRadialGradient(ball.x - 2.5, ball.y - 2.5, 1, ball.x, ball.y, ball.r + 1); bq.addColorStop(0, "#efe8da"); bq.addColorStop(1, "#5e5648"); cx.fillStyle = bq; cx.beginPath(); cx.arc(ball.x, ball.y, ball.r + .5, 0, 6.3); cx.fill();
''')
# ---- Pesca
cam('gmPesca',[('over = false, msg = 0;','over = false, msg = 0, FX = [], AN = [], I = gmImgs(["f_mar", "barcap", "pez", "pezoro", "tronco"]);'),
 ('sfx("no"); buzz(50);','sfx("no"); gmFx("golpe"); buzz(50);'),
 ('buzz(10); gmParts(P, bx, H - 84,','gmFx("agua"); FX.push({ x: o.x, y: H - 96, s: o.k === "g" ? "+30" : "+10", c: o.k === "g" ? "#ffe08a" : "#fff", l: .8 }); buzz(10); AN.push({ x: bx, y: H - 62, r: 12, l: 1 }); gmParts(P, bx, H - 84,')])
corte('gmPesca','      var g = cx.createLinearGradient(0, 0, 0, H);','      gmDrawParts','''      var fo = I("f_mar"), of = (now * .022) % (2 * H); if (fo){ for (var w = -2; w < 2; w++){ cx.save(); cx.translate(0, of + w * H); if (((w % 2) + 2) % 2){ cx.translate(0, H); cx.scale(1, -1); } cx.drawImage(fo, 0, 0, W, H + 1); cx.restore(); } } else { cx.fillStyle = "#4aa3c9"; cx.fillRect(0, 0, W, H); }
      obj.forEach(function(o){ var k = o.k === "b" ? "tronco" : o.k === "g" ? "pezoro" : "pez", im = I(k), z = o.k === "g" ? 32 : o.k === "b" ? 24 : 27; cx.fillStyle = "rgba(6,40,60,.22)"; cx.beginPath(); cx.ellipse(o.x + 5, o.y + 15, 22, 7, 0, 0, 6.3); cx.fill(); gmDib(cx, im, o.x, o.y + z / 2, z, Math.sin(o.r * 2.2) * .22 + (o.k === "b" ? 0 : -.5), 1, o.k !== "b" && (o.x | 0) % 2); if (o.k === "g"){ cx.fillStyle = "rgba(255,240,180," + (.4 + .4 * Math.sin(now * .012)) + ")"; cx.beginPath(); cx.arc(o.x - 10, o.y - 12, 2.2, 0, 6.3); cx.fill(); } });
      for (var q = AN.length - 1; q >= 0; q--){ var a = AN[q]; a.l -= dt * 1.6; a.r += dt * 70; if (a.l <= 0){ AN.splice(q, 1); continue; } cx.strokeStyle = "rgba(255,255,255," + a.l * .7 + ")"; cx.lineWidth = 2; cx.beginPath(); cx.ellipse(a.x, a.y, a.r, a.r * .3, 0, 0, 6.3); cx.stroke(); }
      cx.fillStyle = "rgba(4,34,52,.3)"; cx.beginPath(); cx.ellipse(bx, H - 40, 52, 10, 0, 0, 6.3); cx.fill(); cx.fillStyle = "rgba(255,255,255,.5)"; cx.beginPath(); cx.ellipse(bx, H - 42, 47 + Math.sin(now * .006) * 3, 5, 0, 0, 6.3); cx.fill(); gmDib(cx, I("barcap"), bx, H - 34 + Math.sin(now * .004) * 2, 92, Math.max(-.14, Math.min(.14, (tx - bx) * .004)) + Math.sin(now * .003) * .02);
      for (var u2 = FX.length - 1; u2 >= 0; u2--){ var fx = FX[u2]; fx.l -= dt; fx.y -= 40 * dt; if (fx.l <= 0){ FX.splice(u2, 1); continue; } gmTx(cx, fx.s, fx.x, fx.y, 19, fx.c, fx.l * 2); }
''')
s=s.replace('esquiva las botas. Tienes 45 segundos.','esquiva los troncos. Tienes 45 segundos.').replace('Mueve la barca y atrapa peces sin pescar botas','Mueve la barca y atrapa peces sin chocar con troncos')
# ---- Jonás
cam('gmJonas',[('over = false, flash = 0;','over = false, flash = 0, ray = 0, rayT = 4 + Math.random() * 4, LL = [], I = gmImgs(["f_tormar", "barcaj", "pezoro", "ola", "roca"]); for (var q0 = 0; q0 < 70; q0++) LL.push([Math.random() * W, Math.random() * H, .6 + Math.random() * .8]);'),
 ('sfx("no"); buzz(60); gmParts(P, px, py, 12, "#ffffff", 120);','sfx("no"); gmFx(o.k === "roca" ? "caida" : "agua"); buzz(60); gmParts(P, px, py, 12, "#ffffff", 120);'),
 ('sfx("n" + Math.min(10, peces % 11));','sfx("n" + Math.min(10, peces % 11)); gmFx("agua");')])
corte('gmJonas','      var g = cx.createLinearGradient(0, 0, 0, H);','      obj.forEach','''      var fo = I("f_tormar"), of = (dist * .9) % (2 * H); if (fo){ for (var w = -2; w < 2; w++){ cx.save(); cx.translate(0, of + w * H); if (((w % 2) + 2) % 2){ cx.translate(0, H); cx.scale(1, -1); } cx.drawImage(fo, -10, 0, W + 20, H + 1); cx.restore(); } } else { cx.fillStyle = "#24505e"; cx.fillRect(-10, 0, W + 20, H); }
      cx.strokeStyle = "rgba(235,248,250,.16)"; cx.lineWidth = 2; for (var w1 = 0; w1 < 12; w1++){ var wy = (w1 * 53 + dist * .9) % (H + 40) - 20, wx = (w1 * 71) % W; cx.beginPath(); cx.moveTo(wx, wy); cx.quadraticCurveTo(wx + 16, wy - 8, wx + 34, wy); cx.stroke(); }
      rayT -= dt; if (rayT <= 0){ rayT = 6 + Math.random() * 7; ray = 1; gmFx("rayo"); } ray = Math.max(0, ray - dt * 2.6);
''')
corte('gmJonas','        if (o.k === "pez"){ cx.fillStyle = "#fcd34d"','      if (!(inv > 0','''        if (o.k === "pez") gmDib(cx, I("pezoro"), x, o.y + 15 + Math.sin(t * 6 + o.y * .02) * 3, 29, Math.sin(t * 5 + o.y * .02) * .16);
        else if (o.k === "ola") gmDib(cx, I("ola"), x, o.y + 24, 52 + Math.sin(t * 7 + x) * 3, 0);
        else gmDib(cx, I("roca"), x, o.y + 24, 52, 0); });
''')
corte('gmJonas','cx.fillStyle = "#8a5a30"; cx.beginPath(); cx.moveTo(-26, 0)','cx.restore(); }\n','gmDib(cx, I("barcaj"), 0, 32, 96, Math.sin(t * 3.4) * .05); ')
cam('gmJonas',[('cx.ellipse(px, py + 26, 30, 5','cx.ellipse(px, py + 27, 40, 5'),('      gmDrawParts(cx, P, dt); cx.restore();','      gmDrawParts(cx, P, dt); cx.strokeStyle = "rgba(220,234,240,.34)"; cx.lineWidth = 1; cx.beginPath(); LL.forEach(function(g){ g[1] += dt * 620 * g[2]; g[0] -= dt * 60; if (g[1] > H){ g[1] = -14; g[0] = Math.random() * (W + 40); } cx.moveTo(g[0], g[1]); cx.lineTo(g[0] - 2, g[1] + 13 * g[2]); }); cx.stroke(); cx.restore();\n      if (ray > 0){ cx.fillStyle = "rgba(226,238,255," + (ray * .5 * (.7 + .3 * Math.sin(now * .09))) + ")"; cx.fillRect(0, 0, W, H); }')])
# ---- Rebaño
cam('gmRebano',[('flash = 0, combo = 0;','flash = 0, combo = 0, PO = [], FX = [], I = gmImgs(["f_prado", "leonf", "osof", "ovejaf", "mata"]);')])
open(F,'w',encoding='utf-8').write(s); print('ok')
