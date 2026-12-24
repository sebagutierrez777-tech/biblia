// Guarda la app en el celular para que funcione sin internet.
var SHELL = "biblia-shell-v451";
var DATA = "biblia-data-v1";
var FOTOS = "biblia-fotos-v1";
// Escenas rehechas: se borra la copia guardada para que baje la nueva.
var RENUEVA = /\/img\/esc\/(1cron15c|1cron16c|1cron23c|1cron25c|1cron6c|2cron13c|2cron15c|2cron20c|2cron23c|2cron5c|2samu6c|ezequ7c|isaia27c|juece7c|nehem12c|nehem4c|numer10c|numer29c|oseas5c|salmo104c|salmo110c|salmo112c|salmo114c|salmo118c|salmo124c|salmo136c|salmo137c|salmo150c|salmo33c|salmo36c|salmo47c|salmo66c|salmo67c|salmo68c|salmo81c|salmo89c|salmo98c)-[dn]\./;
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
