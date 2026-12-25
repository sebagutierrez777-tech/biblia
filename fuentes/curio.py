import json,re
S='/home/claude/site/'
# --- manifest y sw
m=json.load(open(S+'manifest.json'))
m['icons']=[i for i in m['icons'] if i['purpose']=='any']+[
 {"src":"icon-lanz-250.png","sizes":"250x250","type":"image/png","purpose":"maskable"},
 {"src":"icon-carga-c-1024.png","sizes":"1024x1024","type":"image/png","purpose":"maskable"}]
json.dump(m,open(S+'manifest.json','w'),ensure_ascii=False,indent=2)
s=open(S+'sw.js').read()
if 'icon-carga' not in s: s=s.replace('"icon-mas-biblia-maskable-512.png",','"icon-mas-biblia-maskable-512.png", "icon-lanz-250.png",',1)
open(S+'sw.js','w').write(s)
# --- hallazgos
raw=open(S+'historia.json').read(); h=json.loads(raw); H=h['hallazgos']; T={x['t']:x for x in H}
def mas(t,txt,refs=()):
    x=T[t]
    if txt not in x['d']: x['d']=x['d'].rstrip()+' '+txt
    for r in refs:
        if r not in x['r']: x['r'].append(r)
mas('Los hititas','Su capital, Hattusa, había aparecido en 1906.')
mas('Hazael y el reino arameo de Damasco','La estela presenta a Ben-adad como hijo de Tabrimón y nieto de Hezión, los mismos tres nombres de 1 Reyes. Y los asirios llaman a Hazael «hijo de nadie», algo que calza con la Biblia: llegó al trono después de matar a Ben-adad.')
if '¿Dónde estaba Tarsis?' not in T:
    H.append({"t":"¿Dónde estaba Tarsis?","w":"Lugar en debate: España, Cerdeña o la India","d":"La Biblia la nombra en 23 textos, y Jonás embarcó en Jope rumbo a ella, lo que apunta al Mediterráneo. Muchos piensan en el sur de España; otros, en Cerdeña o en la India. Sigue en debate.","r":[[31,1,3]]})
    H.append({"t":"Un templo judío junto al Nilo","w":"Isla de Elefantina, Egipto","d":"Allí vivía una colonia de soldados judíos con su propio templo, destruido en el año 410 a.C. Pidieron ayuda por carta al gobernador de Judá y al sumo sacerdote Johanán, el nieto de Eliasib que nombra Nehemías. Sus papiros mencionan también a «los hijos de Sambalat, gobernador de Samaria», y otro documento de Samaria lleva un sello con «Yahu, hijo de Sambalat».","r":[[15,12,10],[15,2,10]]})
json.dump(h,open(S+'historia.json','w'),ensure_ascii=False,**({} if raw[:3].count('\n') else {'separators':(',',':')}))
# --- curiosidades: quedan las 17 del texto
c=json.load(open(S+'curiosidades.json')); c['items']=[{k:v for k,v in x.items() if k!='k'} for x in c['items'] if x.get('k','texto')=='texto']; c['nota']='¿Sabías que…? de los juegos: datos contados sobre la Reina-Valera 1960.'
json.dump(c,open(S+'curiosidades.json','w'),ensure_ascii=False,separators=(',',':')); print(len(c['items']),'datos;',len(H),'hallazgos')
raw=open(S+'intenciones.json').read(); d=json.loads(raw)
for a in d['a']:
    if a['s']=='otros': a.update(t='Historia y arqueología',i='🏺',s='historia')
v=[a for a in d['a'] if a['s']=='historia']; print(v)
if len(v)>1:
    v[0]['k']=list(dict.fromkeys(sum((x['k'] for x in v),[]))); d['a']=[a for a in d['a'] if a['s']!='historia' or a is v[0]]
json.dump(d,open(S+'intenciones.json','w'),ensure_ascii=False,separators=(',',':'))
s=open(S+'avisos.json').read(); open(S+'avisos.json','w').write(s.replace('leer el Resumen de la Biblia con los 66 libros, descubrir curiosidades en Otros y guardar','leer el Resumen de la Biblia con los 66 libros y guardar'))
# --- index
s=open(S+'index.html').read()
s,n=re.subn(r'    \["otros", "Curiosidades".*?\n','',s,1); assert n==1
s=s.replace('["Jugar y descubrir", ["juegos", "otros"]]','["Jugar", ["juegos"]]')
s,n=re.subn(r'  \$\("vMore"\)\.addEventListener\("click", function\(e\)\{ var b = e\.target\.closest\("\[data-cf\]"\).*?\n','',s,1); assert n==1
a=s.index('  /* ---------- Curiosidades ---------- */'); b=s.index('  /* ---------- Usar sin internet ---------- */')
s=s[:a]+'''  /* ---------- «¿Sabías que…?» al terminar un juego: un dato distinto cada vez ---------- */
  var CURIO = null, SQ = { t: 0, k: "", c: null };
  function sabias(w){
    if (!w || masSub === "duelo") return;
    if (!CURIO){ getJSON("curiosidades.json").then(function(j){ CURIO = j.items; sabias(w); }, function(){}); return; }
    if (!w.isConnected || (w.nextElementSibling && w.nextElementSibling.classList.contains("sq"))) return;
    var k = masSub + "|" + (w.querySelector("b") || {}).textContent, now = Date.now();
    if (k !== SQ.k || now - SQ.t > 60000){ if (now - SQ.t < 20000) return; var i = store.get("sabias", 0) % CURIO.length; store.set("sabias", i + 1); SQ = { t: now, k: k, c: CURIO[i] }; }
    var c = SQ.c, d = document.createElement("div"); d.className = "cu sq"; d.style.setProperty("--c", c.c);
    d.innerHTML = '<span class="cu-i">' + (ICO_EP[c.i] ? '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">' + ICO_EP[c.i] + '</svg>' : '') + '</span><div><small>¿Sabías que…?</small><b>' + esc(c.t) + '</b><p>' + esc(c.d) + '</p>' + (c.r ? refChips([c.r]) : '') + '</div>';
    w.insertAdjacentElement("afterend", d);
  }

'''+s[b:]
s=s.replace('    if (sub === "otros") return renderCurio();\n','    if (sub === "otros") return renderHistoria("hallazgos");\n')
s=s.replace('{ win = w; jxConfeti(w); } if (!w) win = null; }','{ win = w; jxConfeti(w); } if (w && w.classList.contains("g-win")) sabias(w); if (!w) win = null; }')
s=s.replace('.g-win .jx-v{margin:10px 0}','.g-win .jx-v{margin:10px 0}\n.sq{margin:12px 0;text-align:left;animation:sqIn .5s .5s both}.sq small{display:block;font-size:13px;font-weight:600;color:var(--muted);margin-bottom:2px}@keyframes sqIn{from{opacity:0;transform:translateY(10px)}}@media (prefers-reduced-motion:reduce){.sq{animation:none}}',1)
open(S+'index.html','w').write(s)
