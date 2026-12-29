// Guarda la app en el celular para que funcione sin internet.
var SHELL = "biblia-shell-v568";
var DATA = "biblia-data-v1";
var FOTOS = "biblia-fotos-v1";
// Escenas rehechas: se borra la copia guardada para que baje la nueva.
var RENUEVA = /\/img\/esc\/(exodo14v5c|1cori10v1c|1cori11v2c|1cori14v6c|1cori15v1c|1cori15v20c|1cori1v18c|1cori2v1c|1cori4v1c|1cron10v1c|1cron11v10c|1cron13v1c|1cron17v1c|1cron21v18c|1reye10c|1reye10v14c|1reye11c|1reye11v1c|1reye12v1c|1reye13c|1reye13v11c|1reye14c|1reye14v21c|1reye15v16c|1reye15v1c|1reye15v25c|1reye15v9c|1reye16v15c|1reye16v1c|1reye17v17c|1reye17v1c|1reye17v8c|1reye18v17c|1reye18v1c|1reye18v41c|1reye19v19c|1reye19v1c|1reye1v11c|1reye1v28c|1reye1v41c|1reye20v1c|1reye20v23c|1reye20v35c|1reye21c|1reye21v1c|1reye22v29c|1reye22v41c|1reye2c|1reye2v13c|1reye2v1c|1reye2v28c|1reye3v1c|1reye4v20c|1reye5v1c|1reye6v1c|1reye7c|1reye7v13c|1reye7v27c|1reye9v15c|1reye9v1c|1samu11c|1samu12c|1samu13v1c|1samu14v24c|1samu15c|1samu15v10c|1samu15v1c|1samu16v14c|1samu16v1c|1samu17c|1samu17v31c|1samu18v17c|1samu18v1c|1samu18v6c|1samu19c|1samu1v19c|1samu20v1c|1samu21v1c|1samu23c|1samu24c|1samu25v1c|1samu25v23c|1samu26c|1samu27c|1samu28v1c|1samu29c|1samu2c|1samu2v12c|1samu30v21c|1samu31c|1samu4v1c|1samu5c|1samu6c|1samu7c|1samu9c|2cori11v1c|2cori1v12c|2cron10v1c|2cron18v18c|2cron1v1c|2cron21v1c|2cron33v1c|2cron6v12c|2cron8v1c|2cron9v1c|2reye11v1c|2reye13v14c|2reye14v1c|2reye14v23c|2reye15c|2reye15v32c|2reye16c|2reye17v24c|2reye18v13c|2reye18v1c|2reye19c|2reye1v1c|2reye20v12c|2reye21v19c|2reye22c|2reye22v14c|2reye24v1c|2reye25v22c|2reye2v15c|2reye4v18c|2reye4v32c|2reye4v38c|2reye4v8c|2reye5v15c|2reye6v1c|2reye8c|2reye8v16c|2reye9v1c|2samu11v14c|2samu11v1c|2samu12c|2samu12v13c|2samu13v1c|2samu13v23c|2samu14v25c|2samu15c|2samu16v15c|2samu17c|2samu17v1c|2samu18v1c|2samu19v16c|2samu19v1c|2samu19v31c|2samu1v17c|2samu1v1c|2samu20v1c|2samu21c|2samu23c|2samu23v1c|2samu24c|2samu24v1c|2samu2c|2samu3c|2samu5v17c|2samu6c|2samu6v1c|2samu7v18c|2samu8v1c|amos3v1c|apoca14v14c|apoca17v1c|canta1v1c|danie11c|danie11v21c|danie12c|danie2v17c|danie2v1c|danie3v1c|danie3v8c|danie4v28c|danie4v4c|danie5c|danie5v10c|danie6v1c|danie8c|deute28v15c|deute31v1c|deute31v9c|deute32v9c|deute5v22c|ecles9v1c|esdra10v1c|esdra7v1c|esdra8v21c|ester10c|ester1v1c|ester2c|ester2v19c|ester4c|ester5v1c|ester7c|ester8v1c|ester9c|ester9v1c|exodo10c|exodo10v21c|exodo11v1c|exodo12c|exodo12v29c|exodo12v37c|exodo13v1c|exodo14c|exodo14v15c|exodo15v22c|exodo16v13c|exodo16v1c|exodo17c|exodo17v1c|exodo1v15c|exodo20c|exodo20v18c|exodo21v12c|exodo21v1c|exodo22c|exodo23c|exodo23v1c|exodo23v20c|exodo25v1c|exodo25v23c|exodo26c|exodo26v15c|exodo27c|exodo28v31c|exodo29c|exodo29v29c|exodo29v38c|exodo2v11c|exodo30v22c|exodo31c|exodo32v15c|exodo32v30c|exodo33v1c|exodo34v1c|exodo34v27c|exodo35v30c|exodo35v4c|exodo36c|exodo36v20c|exodo37c|exodo38c|exodo38v21c|exodo39c|exodo39v32c|exodo40v1c|exodo4c|exodo4v18c|exodo4v27c|exodo6c|exodo8c|exodo8v20c|exodo9c|exodo9v1c|exodo9v22c|ezequ18v1c|ezequ25v1c|ezequ35v1c|ezequ3v16c|genes10v1c|genes10v21c|genes11c|genes11v10c|genes12v10c|genes13c|genes13v14c|genes19v12c|genes19v17c|genes19v1c|genes19v30c|genes1v14c|genes1v26c|genes20v1c|genes21c|genes21v1c|genes21v22c|genes22v3c|genes23v1c|genes24c|genes24v1c|genes24v32c|genes24v50c|genes24v61c|genes25v19c|genes25v1c|genes26c|genes26v1c|genes26v26c|genes27v1c|genes27v30c|genes28c|genes28v1c|genes29v15c|genes29v31c|genes30c|genes30v25c|genes31c|genes31v1c|genes31v43c|genes32v13c|genes32v1c|genes32v3c|genes33c|genes34v18c|genes34v1c|genes35c|genes35v16c|genes36c|genes36v9c|genes37v1c|genes37v29c|genes39v1c|genes3v1c|genes3v8c|genes40c|genes41v1c|genes41v25c|genes41v46c|genes42v18c|genes42v1c|genes42v6c|genes43c|genes43v1c|genes44c|genes44v1c|genes45v25c|genes46c|genes46v1c|genes46v28c|genes47c|genes47v13c|genes47v1c|genes47v7c|genes49c|genes49v22c|genes49v29c|genes4v17c|genes4v8c|genes50v1c|genes5v1c|genes5v28c|genes6v13c|genes6v1c|genes7c|genes8c|genes8v1c|genes9v18c|habac1v1c|hageo1v1c|hebre5v11c|hecho10c|hecho10v17c|hecho10v23c|hecho10v9c|hecho11v27c|hecho12v12c|hecho12v20c|hecho13v44c|hecho13v6c|hecho14v21c|hecho15c|hecho15v22c|hecho15v30c|hecho16v13c|hecho16v16c|hecho17v1c|hecho17v5c|hecho18v1c|hecho19c|hecho1v15c|hecho20v36c|hecho21v15c|hecho21v1c|hecho21v8c|hecho22c|hecho23c|hecho23v12c|hecho25v1c|hecho26c|hecho26v24c|hecho27v1c|hecho27v27c|hecho28v11c|hecho28v7c|hecho2v37c|hecho3v11c|hecho4v23c|hecho5c|hecho5v33c|hecho6v8c|hecho7v1c|hecho7v30c|hecho7v35c|hecho8v9c|hecho9v10c|hecho9v20c|hecho9v26c|hecho9v32c|isaia24v1c|isaia2v6c|isaia34v1c|isaia41v1c|isaia49v1c|isaia9v8c|jerem11v1c|jerem21v1c|jerem30v1c|job15v1c|job22v1c|job33v14c|job38v1c|job39v19c|job9v1c|joel2v18c|josue10c|josue10v16c|josue10v28c|josue12c|josue13v15c|josue13v1c|josue14c|josue15c|josue15v13c|josue15v20c|josue16c|josue17c|josue18c|josue19c|josue19v49c|josue21c|josue21v43c|josue22v10c|josue22v1c|josue22v21c|josue23c|josue24c|josue24v24c|josue24v29c|josue4c|josue5c|josue5v1c|josue7v16c|josue7v1c|josue8v1c|josue9v1c|juan10v11c|juan10v31c|juan11c|juan11v17c|juan11v1c|juan11v28c|juan12v27c|juan12v37c|juan13v12c|juan13v21c|juan14v15c|juan15v12c|juan16c|juan16v16c|juan16v25c|juan17v20c|juan17v6c|juan18c|juan18v19c|juan19c|juan19v17c|juan19v23c|juan19v28c|juan19v31c|juan19v38c|juan1v19c|juan1v1c|juan1v43c|juan1v6c|juan20v11c|juan20v1c|juan20v24c|juan21c|juan21v20c|juan2v18c|juan3v14c|juan3v9c|juan4v16c|juan4v27c|juan4v31c|juan4v39c|juan5v10c|juan5v24c|juan5v31c|juan6v25c|juan6v60c|juan7c|juan7v14c|juan7v1c|juan7v45c|juan8v21c|juan8v48c|juan9v13c|juan9v35c|juece10c|juece11c|juece13v1c|juece14v12c|juece15c|juece16v4c|juece18c|juece18v14c|juece19c|juece1v1c|juece1v27c|juece2c|juece6v11c|juece6v1c|juece6v25c|juece6v33c|juece7c|juece7v1c|juece7v9c|juece9v22c|juece9v42c|juece9v7c|lamen3v1c|lamen4v1c|levit19v9c|levit21v1c|levit23v33c|levit25v35c|levit8v1c|lucas10c|lucas10v38c|lucas11v14c|lucas11v1c|lucas11v24c|lucas11v33c|lucas11v37c|lucas12v22c|lucas12v35c|lucas12v41c|lucas12v49c|lucas12v4c|lucas13c|lucas13v22c|lucas14v1c|lucas14v25c|lucas14v7c|lucas15v3c|lucas15v8c|lucas16v1c|lucas17v1c|lucas17v20c|lucas17v5c|lucas18v15c|lucas18v18c|lucas18v1c|lucas18v31c|lucas18v35c|lucas19v11c|lucas19v28c|lucas1v1c|lucas1v39c|lucas1v67c|lucas20c|lucas20v1c|lucas20v27c|lucas20v41c|lucas20v9c|lucas21v29c|lucas21v5c|lucas22v1c|lucas22v24c|lucas22v39c|lucas22v47c|lucas22v66c|lucas22v7c|lucas23c|lucas23v26c|lucas23v32c|lucas23v44c|lucas23v50c|lucas24v1c|lucas24v50c|lucas2v1c|lucas2v36c|lucas2v41c|lucas3v21c|lucas3v23c|lucas3v7c|lucas4c|lucas5c|lucas5v17c|lucas6c|lucas6v12c|lucas6v27c|lucas6v37c|lucas6v46c|lucas7v11c|lucas7v18c|lucas7v1c|lucas8v1c|lucas8v22c|lucas8v26c|lucas8v43c|lucas8v4c|lucas9v10c|lucas9v18c|lucas9v1c|lucas9v28c|lucas9v37c|lucas9v44c|marco10v17c|marco10v1c|marco10v32c|marco11v1c|marco11v27c|marco12c|marco12v13c|marco12v1c|marco12v28c|marco13v1c|marco14v12c|marco14v32c|marco14v3c|marco14v53c|marco14v66c|marco15c|marco15v21c|marco15v42c|marco16v9c|marco1v21c|marco1v29c|marco1v35c|marco1v40c|marco2v13c|marco2v23c|marco3c|marco3v20c|marco4c|marco4v21c|marco4v26c|marco5c|marco5v35c|marco6v14c|marco6v45c|marco6v7c|marco7v1c|marco7v24c|marco8v14c|marco8v1c|marco9c|marco9v2c|mateo10v16c|mateo10v26c|mateo10v34c|mateo10v40c|mateo11v2c|mateo12v22c|mateo12v38c|mateo12v46c|mateo12v9c|mateo13v1c|mateo13v31c|mateo13v44c|mateo13v47c|mateo13v53c|mateo14v13c|mateo14v1c|mateo15v1c|mateo15v29c|mateo16v1c|mateo17v14c|mateo17v24c|mateo18v1c|mateo18v21c|mateo19c|mateo19v13c|mateo19v1c|mateo1v1c|mateo20v17c|mateo21v12c|mateo21v18c|mateo21v23c|mateo21v33c|mateo22v1c|mateo22v23c|mateo22v34c|mateo23v1c|mateo23v37c|mateo24v32c|mateo24v36c|mateo24v45c|mateo25v14c|mateo25v31c|mateo26v17c|mateo26v47c|mateo26v57c|mateo26v69c|mateo27v3c|mateo27v57c|mateo28v11c|mateo28v1c|mateo2v13c|mateo3v1c|mateo4v12c|mateo5v13c|mateo5v17c|mateo5v21c|mateo5v27c|mateo5v38c|mateo6v16c|mateo6v19c|mateo6v1c|mateo7v13c|mateo7v1c|mateo8c|mateo8v14c|mateo8v18c|mateo8v1c|mateo8v28c|mateo9v18c|mateo9v1c|mateo9v27c|mateo9v9c|mique1v1c|mique4v1c|nehem11v1c|nehem13c|nehem1v1c|nehem3v1c|nehem4c|nehem5c|nehem7v1c|nehem9c|numer11v4c|numer14v11c|numer15v37c|numer20v14c|numer20v1c|numer21v10c|numer21v21c|numer22v1c|numer25v1c|numer5v5c|numer6v1c|oseas1v1c|prove11v1c|prove13v1c|prove14v19c|prove15v13c|prove16v10c|prove16v1c|prove19v1c|prove20v4c|prove24v30c|prove31v1c|prove3v13c|prove5v1c|prove8v12c|prove8v22c|roman11v1c|roman11v33c|roman9v1c|rut4v13c|rut4v1c|salmo101v1c|salmo104v10c|salmo105v25c|salmo107v1c|salmo107v33c|salmo119v161c|salmo119v1c|salmo119v33c|salmo119v65c|salmo119v97c|salmo120v1c|salmo12c|salmo132c|salmo140v1c|salmo17c|salmo18v1c|salmo22v22c|salmo27v1c|salmo28c|salmo29c|salmo35v1c|salmo36c|salmo37v23c|salmo39c|salmo43c|salmo47c|salmo48c|salmo4c|salmo50v1c|salmo52v1c|salmo54c|salmo58c|salmo5c|salmo61v1c|salmo66c|salmo67c|salmo69v1c|salmo71c|salmo78v12c|salmo78v1c|salmo80c|salmo81c|salmo89v38c|salmo90v1c|salmo94c|salmo99c|zacar12v1c|zacar1v1c)-[dn]\./;
// Servidor de las escenas (Cloudflare). La copia guardada conserva la dirección de siempre, así no se pierde lo ya descargado.
var ESC_SRV = "https://biblia-escenas.sebastian-a59.workers.dev";
// Cloudflare quita el .html con una redirección, y el navegador no acepta una respuesta redirigida al abrir una página: se entrega como directa.
function limpia(res) { return res && res.redirected ? new Response(res.body, { status: res.status, statusText: res.statusText, headers: res.headers }) : res; }
function pide(req) {
  var u = typeof req === "string" ? req : req.url, i = u.indexOf("/img/esc/");
  if (!ESC_SRV || i < 0) return fetch(req);
  return fetch(ESC_SRV + u.slice(i).split("?")[0], { mode: "cors", credentials: "omit" }).then(function (res) {
    if (!res || res.status !== 200) throw 0; return res;
  }).catch(function () { return fetch(u); });
}
var SHELL_FILES = ["./", "index.html", "meta.json", "i18n/en.json", "manifest.json", "icon-192.png", "icon-512.png", "icon-biblia-r-192.png", "icon-biblia-r-512.png", "icon-mas-biblia-192.png", "icon-mas-biblia-512.png", "icon-mas-biblia-maskable-512.png", "icon-inicio-d-250.png", "apple-touch-icon.png", "logo-iglesia.png", "logo-emblema.png", "logo-emblema-claro.png", "logo-emblema-blanco.png", "logo-dev-blanco.png", "logo-dev-color.png", "logo-dev-simbolos.png", "logo-dev-v1.png", "logo-dev-v2.png", "logo-dev-v3.png", "logo-dev-v4.png", "logo-dev-v5.png", "qr-app.png", "qr-nueva.png", "intros.json", "fichas.json", "mapas.json", "mapabase.json", "mapas_tema.json", "mapas_detalle.json", "genealogias.json", "diccionario.json", "resumen.json", "curiosidades.json", "juegos.json", "historia.json", "necesidades.json", "intenciones.json", "inicio.mp3", "devocionales.json", "temas.json", "pasajes.json", "titulos.json", "lib/leaflet/leaflet.js", "lib/leaflet/leaflet.css"];

self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(SHELL).then(function (c) { return Promise.all(SHELL_FILES.map(function (f) { return fetch(f, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error(f); return c.put(f, limpia(r)); }); })); }).then(function () { return self.skipWaiting(); }));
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
      var red = fetch(req).then(limpia).then(function (res) { if (res && res.ok) c.put(req, res.clone()); return res; });
      return hit || red;
    });
  });
}
function networkFirst(req, name) {
  return caches.open(name).then(function (c) {
    return fetch(req).then(limpia).then(function (res) {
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
  if (/\/estudio\/(predica\/)?[^\/]+\.json$/.test(url.pathname)) { e.respondWith(frescoDespues(req, DATA)); return; }
  if (url.pathname.indexOf("/esc/") >= 0 && /\.html$/.test(url.pathname)) { e.respondWith(frescoDespues(req, DATA)); return; }
  if (url.pathname.indexOf("/img/") >= 0 || url.pathname.indexOf("/letra/") >= 0 || url.pathname.indexOf("/data/") >= 0) {
    e.respondWith(cacheFirst(req, DATA));
    return;
  }
  // El manifiesto y los iconos se piden siempre a internet primero: así una instalación nueva nunca toma un icono antiguo.
  if (/\/(manifest\.json|icon-[^\/]+\.png)$/.test(url.pathname)) { e.respondWith(networkFirst(req, SHELL)); return; }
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
