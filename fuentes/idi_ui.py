f='/home/claude/site/index.html'; s=open(f,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
r('''    var h = '<p class="vr-t">Versión principal</p>';
    META.versions.forEach(function(v){
      var nb''','''    var h = '<p class="vr-t">Versión principal</p>', ln0 = "";
    META.versions.forEach(function(v){
      if (v.ln && v.ln !== ln0){ if (!ln0) h += '<p class="vr-t" style="margin-top:18px">En otros idiomas</p>'; ln0 = v.ln; }
      var nb''')
r("(nb < 66 ? '<small>Solo Nuevo Testamento</small>' : '') + '</span></button>';\n    });","(nb < 66 ? '<small>Solo Nuevo Testamento</small>' : '') + (v.ln ? '<small>' + v.ln + '</small>' : '') + '</span></button>';\n    });\n    h += '<p class=\"vr-s\">La Bíblia Livre es de Diego Santos, Mario Sérgio y Marco Teles (licencia CC BY 4.0). BSB, KJV y Bib La son de dominio público.</p>';")
r('var el = $("vMore"), V = META.versions;\n    Promise','var el = $("vMore"), V = META.versions.filter(function(v){ return !v.lang || v.id === cur.v; });\n    Promise')
r('''    u.lang = tts.voice ? tts.voice.lang : "es-ES"; try{ if (tts.voice) u.voice = tts.voice; }catch(e){} u.rate = tts.rate;
    var me = u;''','''    var lx = ver(cur.v).lang, vz = lx ? vozDe(lx) : tts.voice; u.lang = vz ? vz.lang : lx ? { en: "en-US", pt: "pt-BR", ht: "fr-FR" }[lx] : "es-ES"; try{ if (vz) u.voice = vz; }catch(e){} u.rate = tts.rate;
    var me = u;''')
r('  function pickVoice(){\n','''  /* Voz para leer una versión en otro idioma; el creole casi no tiene voces y se lee con la francesa */
  function vozDe(l){ var V = TTS ? TTS.getVoices() : [], P = { en: ["en-US", "en-GB", "en"], pt: ["pt-BR", "pt"], ht: ["ht", "fr"] }[l] || [l]; for (var i = 0; i < P.length; i++) for (var k = 0; k < V.length; k++) if (V[k].lang.replace("_", "-").toLowerCase().indexOf(P[i].toLowerCase()) === 0) return V[k]; return null; }
  function pickVoice(){
''')
r('12 versiones para leer, buscar y comparar, y funciona sin internet','12 versiones en español y 4 en otros idiomas para leer, buscar y comparar, y funciona sin internet')
open(f,'w',encoding='utf-8').write(s)
