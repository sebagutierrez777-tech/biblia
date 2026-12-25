# leo.py : la lectura recuerda el versículo, no solo el capítulo (aplicado en v459)
p='/home/claude/site/index.html'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r('''    $("refLabel").textContent = vi != null && vi > 0 ? refText(cur.b, cur.c, vi) : refText(cur.b, cur.c);
  }''','''    $("refLabel").textContent = vi != null && vi > 0 ? refText(cur.b, cur.c, vi) : refText(cur.b, cur.c);
    if (vi != null) leoPon(cur.b, cur.c, vi);
  }
  /* Recuerda el versículo donde va la lectura de cada capítulo reciente */
  var LEO = store.get("leo", {}) || {}, leoTm = 0, leoQ = "", leoIv = 0;
  function leoDe(b, c){ var v = LEO[b + "." + c]; return v > 0 ? v : null; }
  function leoGuarda(){ clearTimeout(leoTm); leoTm = 0; store.set("leo", LEO); }
  function leoPon(b, c, v){ var k = b + "." + c; if ((LEO[k] || 0) === v) return; if (v > 0) LEO[k] = v; else delete LEO[k]; if (!leoTm) leoTm = setTimeout(leoGuarda, 700); }
  document.addEventListener("visibilitychange", function(){ if (document.hidden && leoTm) leoGuarda(); });
  window.addEventListener("pagehide", function(){ if (leoTm) leoGuarda(); });
  /* Vuelve al versículo guardado; insiste un momento por si el texto se acomoda al cargar */
  function leoIr(v){
    clearInterval(leoIv); if (!(v > 0)) return false; var m = $("main"), n = $("vRead").querySelector('.v[data-i="' + v + '"]'), k = 0; if (!n) return false;
    function pon(){ var d = n.getBoundingClientRect().top - m.getBoundingClientRect().top - 5; if (Math.abs(d) > 2) m.scrollTop += d; }
    pon(); n.classList.add("flash"); setTimeout(function(){ n.classList.remove("flash"); }, 1600);
    leoIv = setInterval(function(){ if (++k > 14 || !n.isConnected || !$("vRead").classList.contains("on")) return clearInterval(leoIv); pon(); }, 100); return true;
  }
  ["touchstart", "wheel", "pointerdown", "keydown"].forEach(function(ev){ document.addEventListener(ev, function(){ clearInterval(leoIv); }, { capture: true, passive: true }); });''')
r('''    m.scrollTop = 0;
  }
  function nbr(d){''','''    clearInterval(leoIv); var lq = leoQ; leoQ = "";
    if (lq === cur.b + "." + cur.c && leoIr(leoDe(cur.b, cur.c))) return;
    m.scrollTop = 0; if (!refRaf) refRaf = requestAnimationFrame(refUpd);
  }
  function nbr(d){''')
r('''    $("main").scrollTop = 0; try{ updFab(); }catch(e){}
  }''','''    $("main").scrollTop = 0; try{ updFab(); }catch(e){}
    if (id === "vRead" && prev && prev.id !== id && navModo !== "atras") leoIr(leoDe(cur.b, cur.c));
  }''')
r('''para ver los resultados en ' + esc(ver(cur.v).code) + '.</p>';
    renderRead();''','''para ver los resultados en ' + esc(ver(cur.v).code) + '.</p>';
    leoQ = cur.b + "." + cur.c; renderRead();''')
r('''    renderRead(); loadAvisos(); remSave();''','''    leoQ = cur.b + "." + cur.c; renderRead(); loadAvisos(); remSave();''')
r('''<small>Seguir leyendo</small><b>' + esc(refText(cur.b, cur.c)) +''','''<small>Seguir leyendo</small><b>' + esc(refText(cur.b, cur.c, leoDe(cur.b, cur.c))) +''')
r('''RECENT.length = 8; store.set("recent", RECENT);''','''RECENT.length = 8; store.set("recent", RECENT);
    var ok = {}; RECENT.forEach(function(r){ ok[r[0] + "." + r[1]] = 1; }); Object.keys(LEO).forEach(function(k){ if (!ok[k]) delete LEO[k]; });''')
r('''data-c="' + last[1] + '"><span class="nm">' + esc(refText(last[0], last[1])) +''','''data-c="' + last[1] + '" data-leo="1"><span class="nm">' + esc(refText(last[0], last[1], leoDe(last[0], last[1]))) +''')
r('''data-b="' + x[0] + '" data-c="' + x[1] + '">' + esc(refText(x[0], x[1])) + '</button>'; }); h += '</div>'; }''','''data-b="' + x[0] + '" data-c="' + x[1] + '" data-leo="1">' + esc(refText(x[0], x[1], leoDe(x[0], x[1]))) + '</button>'; }); h += '</div>'; }''')
r('''if ((x = t.closest(".plan-go,.cont,.chip[data-b]"))){ go(''','''if ((x = t.closest(".plan-go,.cont,.chip[data-b]"))){ if (x.dataset.leo) leoQ = x.dataset.b + "." + x.dataset.c; go(''')
r('''    EST.b = b; EST.c = c; EST.v = v; EST.w = null; EST.sel = null;
    $("estRef")''','''    EST.b = b; EST.c = c; EST.v = v; EST.w = null; EST.sel = null; if (b === cur.b && c === cur.c) leoPon(b, c, v);
    $("estRef")''')
open(p,'w',encoding='utf-8').write(s)
