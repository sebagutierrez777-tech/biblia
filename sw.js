// Guarda la app en el celular para que funcione sin internet.
var SHELL = "biblia-shell-v493";
var DATA = "biblia-data-v1";
var FOTOS = "biblia-fotos-v1";
// Escenas rehechas: se borra la copia guardada para que baje la nueva.
var RENUEVA = /\/img\/esc\/(1cori10c|1cori11c|1cori15v35c|1cori15v50c|1cori3c|1cori5c|1cron24c|1cron27c|1juan2c|1pedr2c|1pedr2v21c|1pedr3c|1tesa3c|1tesa5v12c|1timo3c|1timo6c|2cori11c|2cori13c|2cori2c|2cori4c|2cori7c|2cori9c|2cron13c|2cron14c|2cron16c|2cron18v18c|2cron20c|2cron22c|2cron28c|2cron2c|2cron32c|2cron34c|2cron36c|2cron9c|2samu4c|2timo2c|2timo4v9c|amos5c|amos6c|amos9c|apoca10c|apoca15c|apoca16c|apoca18c|apoca19c|apoca20c|apoca22c|apoca5c|apoca7c|apoca9c|canta2c|canta4c|canta5c|canta7c|colos2c|colos4c|danie10c|danie12c|danie2v17c|danie3v8c|danie4v28c|danie4v4c|danie5c|danie5v10c|danie8c|ecles11c|ecles2c|ecles4c|ecles6c|ecles7c|ecles8c|efesi5c|efesi6v1c|esdra2c|esdra8c|ester10c|ester2c|ester7c|ezequ16v1c|ezequ20v33c|ezequ21v18c|ezequ22v17c|ezequ27v25c|ezequ32v1c|ezequ33v30c|ezequ34v1c|ezequ36v33c|ezequ40v1c|ezequ44v1c|galat2c|galat4c|genes13v14c|genes18v22c|genes19v12c|genes22v3c|genes23v1c|genes24v61c|genes27v1c|genes27v30c|genes2c|genes32v3c|genes37v1c|genes37v29c|genes39v7c|genes41v1c|genes41v46c|genes42v6c|genes44v1c|genes4v8c|genes50v1c|habac2c|hebre11v32c|hebre11v8c|hebre4c|hebre5c|hebre6c|hecho10c|hecho10v1c|hecho12v12c|hecho12v20c|hecho13v6c|hecho14v21c|hecho15c|hecho16v13c|hecho19c|hecho1v15c|hecho20v36c|hecho21v8c|hecho22c|hecho23c|hecho23v12c|hecho26c|hecho28v7c|hecho2v37c|hecho4v23c|hecho5c|hecho5v33c|hecho6v8c|hecho9v10c|hecho9v32c|isaia10v1c|isaia2v1c|isaia30v1c|isaia37v1c|isaia40v1c|isaia40v27c|isaia49v13c|isaia55v6c|isaia9v6c|jerem22v13c|jerem23v25c|jerem25v15c|jerem29v1c|jerem31v15c|jerem32v36c|jerem36v1c|jerem48v11c|jerem4v19c|jerem50v29c|jerem5v20c|jerem6v22c|joel1c|jonas2c|jonas4c|juan10v11c|juan11c|juan11v28c|juan13v21c|juan14v15c|juan15v12c|juan16c|juan17v6c|juan18c|juan19v38c|juan1v43c|juan20v11c|juan20v24c|juan21c|juan21v20c|juan3v14c|juan4v31c|juan5v24c|juan6v60c|juan7v45c|juan9v13c|juece14v12c|lamen2c|lamen3v52c|lamen5c|lucas10c|lucas11v1c|lucas11v33c|lucas11v37c|lucas12v22c|lucas12v35c|lucas13c|lucas14v1c|lucas14v7c|lucas15v3c|lucas15v8c|lucas16v1c|lucas17v20c|lucas17v5c|lucas18v15c|lucas18v1c|lucas1v39c|lucas21v5c|lucas22v24c|lucas22v39c|lucas22v47c|lucas22v7c|lucas23v26c|lucas23v50c|lucas24v1c|lucas2v41c|lucas3v21c|lucas3v7c|lucas4v1c|lucas5c|lucas6c|lucas6v12c|lucas6v27c|lucas6v46c|lucas7v11c|lucas8v1c|lucas8v26c|lucas8v4c|lucas9v10c|lucas9v28c|lucas9v37c|malaq4c|marco10v17c|marco10v1c|marco12v1c|marco14v12c|marco14v32c|marco14v3c|marco14v53c|marco14v66c|marco1v21c|marco1v35c|marco1v40c|marco3c|marco4c|marco4v21c|marco4v26c|marco5c|marco7v1c|marco7v24c|marco9c|mateo10v40c|mateo11v2c|mateo12v46c|mateo12v9c|mateo13v1c|mateo13v31c|mateo13v44c|mateo13v47c|mateo14v13c|mateo14v1c|mateo15v29c|mateo18v1c|mateo18v21c|mateo19v13c|mateo19v1c|mateo21v18c|mateo21v33c|mateo22v1c|mateo23v37c|mateo24v32c|mateo24v45c|mateo25v14c|mateo25v31c|mateo26v17c|mateo26v47c|mateo26v69c|mateo27v3c|mateo27v57c|mateo5v17c|mateo5v21c|mateo5v38c|mateo8v14c|mateo8v1c|mateo8v28c|mateo9v18c|mateo9v1c|mique3c|mique5c|mique7c|nahum2c|nahum3c|nehem10c|nehem2c|nehem8c|numer32c|oseas10c|oseas12c|oseas13c|oseas14c|oseas2c|oseas6c|oseas8c|oseas9c|prove12c|prove14c|prove14v19c|prove15c|prove18c|prove20c|prove21c|prove23c|prove24c|prove26c|prove28c|prove29c|prove3c|prove4c|prove6c|prove9c|roman12v14c|roman3c|roman8v26c|salmo112c|salmo71c|santi1v2c|santi3c|santi5c|santi5v16c|santi5v7c|sofon2c|zacar10c|zacar11c|zacar13c|zacar14c|zacar2c|zacar3c|zacar4c)-[dn]\./;
// Servidor de las escenas (Cloudflare). La copia guardada conserva la dirección de siempre, así no se pierde lo ya descargado.
var ESC_SRV = "https://biblia-escenas.sebastian-a59.workers.dev";
function pide(req) {
  var u = typeof req === "string" ? req : req.url, i = u.indexOf("/img/esc/");
  if (!ESC_SRV || i < 0) return fetch(req);
  return fetch(ESC_SRV + u.slice(i).split("?")[0], { mode: "cors", credentials: "omit" }).then(function (res) {
    if (!res || res.status !== 200) throw 0; return res;
  }).catch(function () { return fetch(u); });
}
var SHELL_FILES = ["./", "index.html", "meta.json", "manifest.json", "icon-192.png", "icon-512.png", "icon-biblia-r-192.png", "icon-biblia-r-512.png", "icon-mas-biblia-192.png", "icon-mas-biblia-512.png", "icon-mas-biblia-maskable-512.png", "icon-lanz-250.png", "apple-touch-icon.png", "logo-iglesia.png", "logo-emblema.png", "logo-emblema-claro.png", "logo-emblema-blanco.png", "logo-dev-blanco.png", "logo-dev-color.png", "logo-dev-simbolos.png", "logo-dev-v1.png", "logo-dev-v2.png", "logo-dev-v3.png", "logo-dev-v4.png", "logo-dev-v5.png", "qr-app.png", "intros.json", "fichas.json", "mapas.json", "mapabase.json", "mapas_tema.json", "mapas_detalle.json", "genealogias.json", "diccionario.json", "resumen.json", "curiosidades.json", "juegos.json", "historia.json", "necesidades.json", "intenciones.json", "inicio.mp3", "devocionales.json", "temas.json", "pasajes.json", "titulos.json"];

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
