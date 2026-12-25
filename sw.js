// Guarda la app en el celular para que funcione sin internet.
var SHELL = "biblia-shell-v473";
var DATA = "biblia-data-v1";
var FOTOS = "biblia-fotos-v1";
// Escenas rehechas: se borra la copia guardada para que baje la nueva.
var RENUEVA = /\/img\/esc\/(1cron15c|1cron16c|1cron23c|1cron25c|1cron6c|2cron13c|2cron15c|2cron20c|2cron23c|2cron5c|2samu6c|ezequ7c|isaia27c|juece7c|nehem12c|nehem4c|numer10c|numer29c|oseas5c|salmo104c|salmo110c|salmo112c|salmo114c|salmo118c|salmo124c|salmo136c|salmo137c|salmo150c|salmo33c|salmo36c|salmo47c|salmo66c|salmo67c|salmo68c|salmo81c|salmo89c|salmo98c|salmo30c|isaia58c|jerem13c|jerem38c|ezequ16c|job27c|job31c|exodo22c|exodo26c|exodo36c|exodo39c|levit13c|levit15c|numer14c|1samu15c|1samu19c|1samu24c|1samu30c|2samu3c|2samu4c|2samu17c|2samu21c|1reye11c|2reye2c|2cron22c|2cron28c|ester2c|ester4c|ecles7c|zacar3c|hecho23c|hecho26c|2cori11c|hecho22c|roman15c|2cori5c|2cori7c|2timo2c|santi5c|mateo8c|marco15c|lucas23c|juan18c|juan19c|hecho10c|mateo9v1c|mateo9v18c|mateo14v1c|mateo18v21c|mateo26v47c|mateo26v69c|mateo27v57c|marco14v53c|marco14v66c|lucas7v1c|lucas7v11c|lucas8v26c|lucas15v8c|lucas18v1c|lucas22v47c|lucas22v66c|lucas23v26c|lucas23v50c|juan5v10c|juan7v45c|juan19v38c|hecho2v37c|hecho5v12c|hecho5v33c|hecho6v8c|hecho9v32c|hecho10v1c|hecho10v9c|hecho10v23c|hecho12v20c|hecho13v6c|hecho16v13c|hecho16v16c|hecho17v5c|hecho18v1c|hecho19v23c|hecho23v12c|hecho28v7c|hecho28v11c|genes24v50c|genes27v1c|genes37v29c|genes39v7c|roman13v1c|2timo4v9c|ezequ16v1c|mateo5v38c|lucas3v7c|hecho26v24c|hecho27v1c|1cori14v6c|apoca13c|apoca6v1c|zacar5c|job41c|jerem46c|2samu21v15c|zacar7v1c|2reye4v38c|lucas9v1c|juan2v18c|salmo115c|ezequ10c|1cori1c|prove11c|salmo91c|levit22c|2cron24c|levit12c|amos8c|exodo29c|deute15c|1samu17v12c|josue7v16c|jerem51v1c|marco11v1c|jerem20c|salmo87c|salmo83c|josue9v1c|jerem35c|genes11c|genes21v1c|exodo40v1c|hebre4v12c|isaia59c|jerem24c|juan7v1c|2cron30c|2cori10v1c|ezequ29c|ester6c|amos2c|mateo12v22c|mateo9v9c|ezequ42c|isaia8c|nehem13v15c|lucas8v43c|ezequ5c|1reye8v54c|salmo100c|1cron11c|jerem2v1c|1cron9c|numer19c|jerem19c|hecho11v27c|ester9v1c|juece19c|numer27c|2reye21v1c|lucas19v28c|isaia50c|mateo23v1c|2cron3c|hecho3v11c|1cori9c|2cron19c|mateo21v23c|2reye18v13c|deute1v9c|exodo35v4c|deute12v1c|1tesa4v9c|josue7v1c|efesi4v25c|ezequ8c|esdra4c|juan4v27c|lucas2v36c|isaia64c|sofon3c|mateo10v26c|numer18c|1samu2c|salmo11c|1cron29v1c|genes30c|job31v16c|1samu11c|deute26c|deute29v1c|isaia29c|malaq2c|juece8c|exodo6c|1cori3v10c|isaia19c|salmo9v1c|numer16v1c|isaia55c|lucas18v18c|deute23c|levit3c|2samu20c|ezequ22c|numer6c|salmo28c|isaia10c|levit18c|juan11v17c|ezequ45c|nehem6c|2cron7c|lucas14v25c|jerem52v12c|2cron35c|salmo10c|numer36c|salmo64c|numer30c|2reye12c|2reye10c|marco13v1c|2reye23c|1reye20v1c|juan4v39c|salmo22v22c|genes46c|deute13c|exodo16v1c|levit9c|isaia36v1c|levit7c|2cori6c|jerem41c|prove17c|jerem43c|1reye16c|salmo59c|isaia26c|mique2c|juan8v48c|deute33c|nehem9c|2reye24v1c|numer15v1c|jerem28c|deute19c|ezequ21c|1cori7v17c|oseas7c|apoca11c|salmo106c|2cron26c|lucas18v35c|levit4v1c|1samu18v6c|ezequ41c|2cron17v1c|1samu30v21c|ezequ20c|1samu27c|roman10v5c|sofon1v1c|ester3v1c|ezequ4v1c|juan17v20c|mateo15v1c|job4c|2cron29v20c|jerem42c|levit27c|exodo16v13c|2samu5v1c|1cron18c|exodo9c|josue12c|ezequ44c|numer2c|numer34v1c|nehem3v1c|salmo105v1c|hecho9v20c|ecles10c|job34c|nehem13c|1cron29c|genes34v1c|2cron34v1c|prove8v1c|levit5c|oseas4v1c|josue10v28c|genes43v1c|isaia54v1c|2cron4c|1cron12c|deute7c|marco12c|salmo14c|levit6c|2reye16c|hecho15v30c|marco2v13c|genes47v13c|genes26v26c|juan7v14c|ester9c|2cron18c|deute16c|exodo9v1c|2samu2c|salmo135v1c|isaia3c|marco12v13c|esdra10c|mateo21v12c|salmo146v1c|mateo22v34c|josue18c|numer12c|salmo111v1c|job30c|prove7c|2cron11c|esdra6c|exodo31c|1reye8c|2reye6v18c|numer26c|salmo96c|ezequ13c|jerem5c|salmo26c|exodo21v1c|josue21c|genes45v25c|1cron2c|2cron31c|amos4c|salmo149c|salmo127c|lucas4c|deute9v1c|2cron6v1c|isaia42c|nehem5c|2reye15v13c|ezequ43c|1cron7c|1reye22c|2cron20v1c|deute14c|numer7v1c|lucas11v14c|2cron27c|1cron5c|salmo92c|esdra5c|nehem7v5c|1reye12v25c|1samu2v12c|ezequ18v19c|hageo2c|isaia1v2c|isaia56v1c|deute18c|salmo113c|jerem44c|prove27c|job13c|lucas7v18c|lucas20c|mateo9v27c|zacar6c|hebre3v1c|2reye7c|isaia31c|zacar8c|1timo2v1c|levit17v1c|josue19c|numer31v1c|juan16v16c|marco12v28c|jerem34v1c|isaia37c|deute4v1c|juan12v27c|2reye19v20c|ezequ46c|2samu19v1c|isaia14v24c|exodo25v1c|1samu9c|mateo19c|1reye7c|juece9v22c|hecho8v9c|ezequ9c|levit2c|juan7c|numer13v25c|josue22v1c|job21c|numer31v48c|1reye6v1c|salmo94c|1cron26c|2samu2v1c|exodo38c|salmo56c|nehem11v1c|1cori6c|1cori12v12c|numer17c|josue20c|1reye6c|juan9v35c|2reye23v1c|exodo8v20c|lucas12v41c|1cori2v1c|1cori4v1c|1cron10v1c|1cron13v1c|1cron17v1c|1reye15v1c|1reye15v25c|1reye16v15c|1reye17v17c|1reye17v1c|1reye17v8c|1reye19v19c|1reye19v1c|1reye1v11c|1reye1v41c|1reye20v23c|1reye20v35c|1reye22v41c|1reye2v28c|1reye3v1c|1reye4v20c|1reye5v1c|1reye9v15c|1reye9v1c|1samu15v1c|1samu16v14c|1samu16v1c|1samu18v17c|1samu1v19c|1samu21v1c|1samu25v1c|1samu28v1c|2cori11v1c|2cori1v12c|2cron10v1c|2cron1v1c|2cron21v1c|2cron33v1c|2cron8v1c|2reye11v1c|2reye14v1c|2reye14v23c|2reye15v32c|2reye17v24c|2reye20v12c|2reye21v19c|2reye22v14c|2reye25v22c|2reye2v15c|2reye4v18c|2reye5v15c|2reye8v16c|2samu11v14c|2samu11v1c|2samu13v1c|2samu18v1c|2samu19v16c|2samu1v17c|2samu1v1c|2samu20v1c|2samu24v1c|2samu5v17c|2samu6v1c|2samu7v18c|2samu8v1c|amos3v1c|apoca14v14c|apoca17v1c|canta1v1c|danie2v1c|deute20c|deute28v15c|deute31v9c|ecles9v1c|esdra7v1c|ester5v1c|ester8v1c|exodo10v21c|exodo11v1c|exodo13v1c|exodo17v1c|exodo20v18c|exodo25v23c|exodo27c|exodo28v31c|exodo29v38c|exodo34v1c|exodo36v20c|exodo4v18c|ezequ18v1c|ezequ25v1c|ezequ30c|ezequ35v1c|ezequ3v16c|genes10v1c|genes11v10c|genes1v14c|genes20v1c|genes24v32c|genes25v1c|genes26v1c|genes32v13c|genes35v16c|genes39v1c|genes49v29c|genes6v13c|genes6v1c|genes9v18c|habac1v1c|hageo1v1c|hebre5v11c|hecho21v1c|hecho25v1c|isaia24v1c|isaia2v6c|isaia34v1c|isaia41v1c|isaia49v1c|isaia9v8c|jerem11v1c|jerem21v1c|jerem30v1c|jerem36c|jerem52c|job15v1c|job22v1c|joel2v18c|josue13v1c|josue24v29c|juan11v1c|juece13v1c|juece1v1c|juece6v25c|juece7v1c|lamen3v1c|lamen4v1c|levit21v1c|lucas10v38c|lucas19v11c|lucas23v44c|lucas5v17c|lucas8v22c|lucas9v18c|marco11v27c|marco14v12c|marco1v29c|marco2v23c|marco6v14c|marco6v45c|marco8v1c|marco9v2c|mateo17v14c|mateo17v24c|mateo26v57c|mateo28v1c|mateo2v13c|mateo4v12c|mateo7v1c|mique1v1c|mique4v1c|nehem1v1c|numer20v14c|numer20v1c|numer21v21c|numer25v1c|numer6v1c|oseas1v1c|prove13v1c|prove16v10c|prove19v1c|prove5v1c|roman9v1c|salmo101v1c|salmo105v25c|salmo120v1c|salmo140v1c|salmo21c|salmo27v1c|salmo35v1c|salmo50v1c|salmo52v1c|salmo61v1c|salmo89v38c|salmo90v1c|zacar12v1c|zacar1v1c)-[dn]\./;
// Servidor de las escenas (Cloudflare). La copia guardada conserva la dirección de siempre, así no se pierde lo ya descargado.
var ESC_SRV = "https://biblia-escenas.sebastian-a59.workers.dev";
function pide(req) {
  var u = typeof req === "string" ? req : req.url, i = u.indexOf("/img/esc/");
  if (!ESC_SRV || i < 0) return fetch(req);
  return fetch(ESC_SRV + u.slice(i).split("?")[0], { mode: "cors", credentials: "omit" }).then(function (res) {
    if (!res || res.status !== 200) throw 0; return res;
  }).catch(function () { return fetch(u); });
}
var SHELL_FILES = ["./", "index.html", "meta.json", "manifest.json", "icon-192.png", "icon-512.png", "icon-biblia-r-192.png", "icon-biblia-r-512.png", "icon-mas-biblia-192.png", "icon-mas-biblia-512.png", "icon-mas-biblia-maskable-512.png", "icon-lanz-250.png", "apple-touch-icon.png", "logo-iglesia.png", "logo-emblema.png", "logo-emblema-claro.png", "logo-emblema-blanco.png", "logo-dev-blanco.png", "logo-dev-color.png", "logo-dev-simbolos.png", "logo-dev-v1.png", "logo-dev-v2.png", "logo-dev-v3.png", "logo-dev-v4.png", "logo-dev-v5.png", "qr-app.png", "intros.json", "fichas.json", "mapas.json", "mapabase.json", "mapas_tema.json", "mapas_detalle.json", "genealogias.json", "diccionario.json", "resumen.json", "curiosidades.json", "juegos.json", "historia.json", "necesidades.json", "intenciones.json", "inicio.mp3", "devocionales.json", "temas.json", "pasajes.json"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(SHELL).then(function (c) { return c.addAll(SHELL_FILES); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener("activate", function (e) {
  var keep = [SHELL, DATA, "biblia-meta", "biblia-voz", FOTOS];
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return keep.indexOf(k) < 0; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return caches.open(DATA).then(function (c) { return c.keys().then(function (ks) { return Promise.all(ks.filter(function (r) { return RENUEVA.test(r.url); }).map(function (r) { return c.delete(r); })); }); }).catch(function () {}); }).then(podaEsc).then(function () { return self.clients.claim(); }));
});

// Las escenas se guardan al verlas, con tope: quedan las últimas 500 (unos 65 MB) y las más antiguas se borran solas.
var TOPE_ESC = 500;
function podaEsc() {
  return caches.open(DATA).then(function (c) { return c.keys().then(function (ks) {
    var e = ks.filter(function (r) { return r.url.indexOf("/img/esc/") >= 0; });
    return Promise.all(e.slice(0, Math.max(0, e.length - TOPE_ESC)).map(function (r) { return c.delete(r); }));
  }); }).catch(function () {});
}
function talVezPoda(url) { if (url.indexOf("/img/esc/") >= 0 && Math.random() < .06) podaEsc(); }

function cacheFirst(req, name) {
  return caches.open(name).then(function (c) {
    return c.match(req, { ignoreSearch: true }).then(function (hit) {
      if (hit) return hit;
      return pide(req).then(function (res) {
        if (res && (res.ok || res.type === "opaque")) { c.put(req, res.clone()); talVezPoda(req.url); }
        return res;
      });
    });
  });
}

// Fotos de los hallazgos (Wikimedia): se guardan al verlas y quedan disponibles sin internet.
function fotoFirst(req) {
  return caches.open(FOTOS).then(function (c) {
    return c.match(req.url).then(function (hit) {
      if (hit) return hit;
      return fetch(req.url, { mode: "cors" }).catch(function () { return fetch(req); }).then(function (res) {
        if (res && (res.ok || res.type === "opaque")) c.put(req.url, res.clone());
        return res;
      });
    });
  });
}

// Sirve lo guardado al instante y lo renueva en segundo plano, para que las correcciones lleguen sin volver a descargar todo.
function frescoDespues(req, name) {
  return caches.open(name).then(function (c) {
    return c.match(req, { ignoreSearch: true }).then(function (hit) {
      var red = fetch(req).then(function (res) { if (res && res.ok) c.put(req, res.clone()); return res; });
      return hit || red;
    });
  });
}
function networkFirst(req, name) {
  return caches.open(name).then(function (c) {
    return fetch(req).then(function (res) {
      if (res && res.ok) c.put(req, res.clone());
      return res;
    }).catch(function () {
      return c.match(req, { ignoreSearch: true }).then(function (hit) { return hit || c.match("index.html"); });
    });
  });
}

// El audio pide el archivo por partes (Range); se responde con la parte pedida para que suene también desde lo guardado.
function rangeResp(req) {
  return caches.match(req, { ignoreSearch: true }).then(function (hit) {
    // Las escenas animadas se bajan completas la primera vez y quedan guardadas para verlas sin internet.
    if (!hit && /\/img\/esc\/.+\.mp4$/.test(new URL(req.url).pathname)) return pide(req.url).then(function (res) {
      if (!res || res.status !== 200) return res;
      talVezPoda(req.url); return caches.open(DATA).then(function (c) { return c.put(req.url, res.clone()).then(function () { return parte(res); }, function () { return parte(res); }); });
    });
    if (!hit) return fetch(req);
    return parte(hit);
    function parte(hit) {
    return hit.arrayBuffer().then(function (buf) {
      var m = /bytes=(\d*)-(\d*)/.exec(req.headers.get("range") || ""), n = buf.byteLength;
      var s = m && m[1] ? +m[1] : 0, f = m && m[2] ? Math.min(+m[2], n - 1) : n - 1;
      return new Response(buf.slice(s, f + 1), { status: 206, headers: { "Content-Type": hit.headers.get("Content-Type") || "audio/mpeg", "Content-Range": "bytes " + s + "-" + f + "/" + n, "Content-Length": String(f - s + 1), "Accept-Ranges": "bytes" } });
    });
    }
  });
}

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (req.headers.has("range") && url.origin === self.location.origin) { e.respondWith(rangeResp(req)); return; }
  if (url.hostname === "cdnjs.cloudflare.com" || url.hostname === "cdn.jsdelivr.net") {
    e.respondWith(cacheFirst(req, "biblia-voz"));
    return;
  }
  if (url.hostname === "commons.wikimedia.org" || url.hostname === "upload.wikimedia.org") {
    if (url.pathname.indexOf("Special:FilePath") >= 0 || url.hostname === "upload.wikimedia.org") e.respondWith(fotoFirst(req));
    return;
  }
  if (url.origin !== self.location.origin) return;
  if (/\/data\/(rvr1960|rvg|rvc|bj|bl95|bls|dhh|lbla|nblh|ntv|pdt|tla)(\/|\.json)/.test(url.pathname)) { e.respondWith(frescoDespues(req, DATA)); return; }
  if (url.pathname.indexOf("/esc/") >= 0 && /\.html$/.test(url.pathname)) { e.respondWith(frescoDespues(req, DATA)); return; }
  if (url.pathname.indexOf("/img/") >= 0 || url.pathname.indexOf("/letra/") >= 0 || url.pathname.indexOf("/data/") >= 0) {
    e.respondWith(cacheFirst(req, DATA));
    return;
  }
  if (url.pathname.indexOf("avisos.json") >= 0) { e.respondWith(networkFirst(req, SHELL)); return; }
  // La app abre al instante con lo guardado; la versión nueva se instala sola y se ve al volver a abrir.
  e.respondWith(caches.open(SHELL).then(function (c) {
    return c.match(req, { ignoreSearch: true }).then(function (hit) { return hit || networkFirst(req, SHELL); });
  }));
});

// Recordatorio diario del devocional (Android decide la hora exacta).
function hoy() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
function mostrarRecordatorio() {
  return caches.open("biblia-meta").then(function (c) {
    return c.match("__recordatorio").then(function (r) {
      if (!r) return;
      return r.json().then(function (d) {
        if (!d || !d.on) return;
        return c.match("__ultimo").then(function (u) { return u ? u.text() : ""; }).then(function (ult) {
          if (ult === hoy()) return;
          return self.registration.showNotification(d.title || "Biblia Multiversión", { body: (d.days && d.days[hoy()]) || d.body, icon: "icon-192.png", badge: "icon-192.png", tag: "lectura", data: { url: d.url || "./" } })
            .then(function () { return c.put("__ultimo", new Response(hoy())); });
        });
      });
    });
  });
}
self.addEventListener("periodicsync", function (e) { if (e.tag === "lectura") e.waitUntil(mostrarRecordatorio()); });
self.addEventListener("notificationclick", function (e) {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (list) {
    var url = (e.notification.data && e.notification.data.url) || "./";
    for (var i = 0; i < list.length; i++) { if ("focus" in list[i]) { var c = list[i]; return (url !== "./" && c.navigate ? c.navigate(url).catch(function () { return c; }) : Promise.resolve(c)).then(function (x) { return (x || c).focus(); }); } }
    return self.clients.openWindow(url);
  }));
});
