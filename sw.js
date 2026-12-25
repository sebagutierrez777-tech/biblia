// Guarda la app en el celular para que funcione sin internet.
var SHELL = "biblia-shell-v477";
var DATA = "biblia-data-v1";
var FOTOS = "biblia-fotos-v1";
// Escenas rehechas: se borra la copia guardada para que baje la nueva.
var RENUEVA = /\/img\/esc\/(1cori12v12c|1cori14v6c|1cori1c|1cori2v1c|1cori3v10c|1cori4v1c|1cori6c|1cori7v17c|1cori7v25c|1cori9c|1cron10v1c|1cron11c|1cron12c|1cron12v23c|1cron13v1c|1cron14c|1cron15c|1cron16c|1cron16v37c|1cron17v1c|1cron18c|1cron19c|1cron1v28c|1cron20c|1cron21c|1cron23c|1cron23v24c|1cron24v20c|1cron25c|1cron25v9c|1cron26c|1cron26v20c|1cron27v16c|1cron29c|1cron29v1c|1cron2c|1cron3c|1cron4c|1cron4v11c|1cron4v9c|1cron5c|1cron6c|1cron6v31c|1cron6v54c|1cron7c|1cron7v20c|1cron8c|1cron9c|1cron9v35c|1reye10c|1reye10v14c|1reye11c|1reye11v14c|1reye12v25c|1reye13c|1reye14c|1reye14v21c|1reye15v16c|1reye15v1c|1reye15v25c|1reye16c|1reye16v15c|1reye16v1c|1reye17v17c|1reye17v1c|1reye17v8c|1reye18c|1reye19v19c|1reye19v1c|1reye1v11c|1reye1v41c|1reye20v1c|1reye20v23c|1reye20v35c|1reye21c|1reye22c|1reye22v41c|1reye2c|1reye2v28c|1reye3v1c|1reye4c|1reye4v20c|1reye5v1c|1reye6c|1reye6v1c|1reye7c|1reye7v27c|1reye8c|1reye8v41c|1reye8v54c|1reye9v15c|1reye9v1c|1samu10c|1samu11c|1samu12c|1samu13v1c|1samu14c|1samu15c|1samu15v1c|1samu16v14c|1samu16v1c|1samu17c|1samu17v12c|1samu17v31c|1samu18v17c|1samu18v6c|1samu19c|1samu1v19c|1samu20c|1samu21v1c|1samu22c|1samu23c|1samu24c|1samu25v1c|1samu26c|1samu27c|1samu28v1c|1samu29c|1samu2c|1samu2v12c|1samu30c|1samu30v21c|1samu31c|1samu4v1c|1samu5c|1samu6c|1samu7c|1samu9c|1tesa4v9c|1timo2v1c|2cori10v1c|2cori11c|2cori11v1c|2cori1v12c|2cori5c|2cori6c|2cori7c|2cron10v1c|2cron11c|2cron12c|2cron13c|2cron15c|2cron17v1c|2cron18c|2cron19c|2cron1v1c|2cron20c|2cron20v1c|2cron21v1c|2cron22c|2cron23c|2cron24c|2cron25c|2cron26c|2cron26v1c|2cron27c|2cron28c|2cron29v20c|2cron30c|2cron31c|2cron32v24c|2cron33v1c|2cron34v1c|2cron35c|2cron3c|2cron4c|2cron5c|2cron6v1c|2cron7c|2cron8v1c|2reye10c|2reye10v18c|2reye11v1c|2reye12c|2reye13c|2reye13v14c|2reye13v1c|2reye14v1c|2reye14v23c|2reye15c|2reye15v13c|2reye15v32c|2reye16c|2reye17c|2reye17v24c|2reye18v13c|2reye19c|2reye19v20c|2reye1v1c|2reye20c|2reye20v12c|2reye21v19c|2reye21v1c|2reye22c|2reye22v14c|2reye23c|2reye23v1c|2reye24v1c|2reye25c|2reye25v22c|2reye2c|2reye2v15c|2reye3v1c|2reye4c|2reye4v18c|2reye4v38c|2reye5c|2reye5v15c|2reye5v1c|2reye6v18c|2reye6v24c|2reye7c|2reye8c|2reye8v16c|2samu10c|2samu11v14c|2samu11v1c|2samu12c|2samu12v26c|2samu13v1c|2samu13v23c|2samu14c|2samu15c|2samu15v13c|2samu16c|2samu16v15c|2samu17c|2samu17v1c|2samu17v24c|2samu18c|2samu18v19c|2samu18v1c|2samu19v16c|2samu19v1c|2samu1v17c|2samu1v1c|2samu20c|2samu20v1c|2samu21c|2samu21v15c|2samu22c|2samu23c|2samu23v24c|2samu24c|2samu24v1c|2samu2c|2samu2v12c|2samu2v1c|2samu3c|2samu3v1c|2samu3v31c|2samu4c|2samu5v17c|2samu5v1c|2samu6c|2samu6v1c|2samu7v18c|2samu8v1c|2samu9c|2timo2c|2timo4v9c|amos2c|amos3v1c|amos4c|amos8c|apoca11c|apoca13c|apoca14v14c|apoca17v1c|apoca6v1c|canta1v1c|danie11c|danie11v21c|danie2v1c|deute10c|deute11c|deute12v15c|deute12v1c|deute13c|deute14c|deute15c|deute16c|deute18c|deute19c|deute1v9c|deute20c|deute21c|deute23c|deute24c|deute25c|deute26c|deute28c|deute28v15c|deute28v45c|deute29v1c|deute2c|deute2v24c|deute30c|deute31v9c|deute32c|deute32v19c|deute32v44c|deute33c|deute34c|deute3c|deute4v1c|deute4v32c|deute4v44c|deute5c|deute7c|deute8c|deute9v1c|ecles10c|ecles7c|ecles7v15c|ecles9v1c|efesi4v25c|esdra10c|esdra2v36c|esdra2v59c|esdra4c|esdra5c|esdra6c|esdra7v1c|ester1v1c|ester2c|ester3v1c|ester4c|ester5v1c|ester6c|ester8v1c|ester9c|ester9v1c|exodo10c|exodo10v21c|exodo11v1c|exodo12c|exodo13v1c|exodo14c|exodo16v13c|exodo16v1c|exodo17c|exodo17v1c|exodo20c|exodo20v18c|exodo21v12c|exodo21v1c|exodo22c|exodo23c|exodo23v20c|exodo25v1c|exodo25v23c|exodo26c|exodo26v15c|exodo27c|exodo28v31c|exodo29c|exodo29v29c|exodo29v38c|exodo31c|exodo34c|exodo34v1c|exodo35v4c|exodo36c|exodo36v20c|exodo37c|exodo38c|exodo38v21c|exodo39c|exodo39v32c|exodo40c|exodo40v1c|exodo4c|exodo4v18c|exodo6c|exodo8c|exodo8v20c|exodo9c|exodo9v1c|ezequ10c|ezequ11c|ezequ11v14c|ezequ13c|ezequ14c|ezequ14v12c|ezequ15c|ezequ16c|ezequ16v1c|ezequ16v44c|ezequ17c|ezequ18v19c|ezequ18v1c|ezequ19c|ezequ20c|ezequ21c|ezequ22c|ezequ23c|ezequ23v22c|ezequ24c|ezequ25v1c|ezequ26c|ezequ27c|ezequ28c|ezequ29c|ezequ2c|ezequ30c|ezequ31c|ezequ32c|ezequ33v21c|ezequ34c|ezequ35v1c|ezequ36c|ezequ36v16c|ezequ39c|ezequ3c|ezequ3v16c|ezequ41c|ezequ42c|ezequ43c|ezequ44c|ezequ45c|ezequ46c|ezequ47c|ezequ48c|ezequ48v30c|ezequ4v1c|ezequ5c|ezequ6c|ezequ7c|ezequ8c|ezequ9c|genes10v1c|genes10v21c|genes11c|genes11v10c|genes12v10c|genes13c|genes19v30c|genes1v14c|genes1v26c|genes20v1c|genes21c|genes21v1c|genes24c|genes24v32c|genes24v50c|genes25v1c|genes26c|genes26v1c|genes26v26c|genes27v1c|genes28c|genes30c|genes31c|genes31v43c|genes32v13c|genes33c|genes34v18c|genes34v1c|genes35c|genes35v16c|genes36c|genes36v9c|genes37v29c|genes39v1c|genes39v7c|genes3v1c|genes40c|genes41v25c|genes43c|genes43v1c|genes44c|genes45v25c|genes46c|genes47c|genes47v13c|genes49c|genes49v29c|genes5v1c|genes5v28c|genes6v13c|genes6v1c|genes7c|genes8c|genes9v18c|habac1v1c|hageo1v1c|hageo2c|hebre3v1c|hebre4v12c|hebre5v11c|hecho10c|hecho10v1c|hecho10v23c|hecho10v9c|hecho11v27c|hecho12v20c|hecho13v6c|hecho15v30c|hecho16v13c|hecho16v16c|hecho17v5c|hecho18v1c|hecho19v23c|hecho21v1c|hecho22c|hecho23c|hecho23v12c|hecho25v1c|hecho26c|hecho26v24c|hecho27v1c|hecho27v27c|hecho28v11c|hecho28v7c|hecho2v37c|hecho3v11c|hecho5v12c|hecho5v33c|hecho6v8c|hecho8v9c|hecho9v20c|hecho9v32c|isaia10c|isaia12c|isaia14c|isaia14v24c|isaia15c|isaia16c|isaia17c|isaia18c|isaia19c|isaia19v16c|isaia1v18c|isaia1v2c|isaia20c|isaia21c|isaia22c|isaia22v15c|isaia23c|isaia24v1c|isaia25c|isaia26c|isaia27c|isaia29c|isaia2v6c|isaia30c|isaia30v18c|isaia31c|isaia32c|isaia33c|isaia34v1c|isaia35c|isaia36v1c|isaia37c|isaia37v21c|isaia38c|isaia39c|isaia3c|isaia3v16c|isaia41v1c|isaia42c|isaia42v1c|isaia43c|isaia44c|isaia45c|isaia47c|isaia48c|isaia49v1c|isaia4c|isaia50c|isaia51c|isaia52c|isaia54v1c|isaia55c|isaia56v1c|isaia57c|isaia58c|isaia59c|isaia5c|isaia5v20c|isaia61c|isaia62c|isaia64c|isaia66c|isaia8c|isaia9v8c|jerem10c|jerem11v1c|jerem12c|jerem13c|jerem14c|jerem15c|jerem15v10c|jerem16c|jerem17c|jerem19c|jerem20c|jerem21v1c|jerem22c|jerem23c|jerem23v9c|jerem24c|jerem25c|jerem26c|jerem27c|jerem28c|jerem29c|jerem2v1c|jerem2v20c|jerem30v1c|jerem31c|jerem32c|jerem32v26c|jerem33c|jerem34v1c|jerem35c|jerem36c|jerem37c|jerem38c|jerem39c|jerem3c|jerem41c|jerem42c|jerem43c|jerem44c|jerem45c|jerem46c|jerem47c|jerem48c|jerem48v26c|jerem49c|jerem49v7c|jerem4c|jerem50c|jerem50v21c|jerem51c|jerem51v1c|jerem51v27c|jerem51v59c|jerem52c|jerem52v12c|jerem5c|jerem6c|jerem7v16c|jerem8c|jerem9c|job10c|job11c|job12c|job13c|job14c|job15v1c|job16c|job17c|job18c|job19c|job20c|job21c|job22v1c|job23c|job24c|job25c|job26c|job27c|job2c|job30c|job30v16c|job31c|job31v16c|job31v24c|job33c|job34c|job34v21c|job35c|job36c|job37c|job39c|job40c|job41c|job41v12c|job4c|job5c|job6c|job7c|job8c|job9c|joel2v18c|josue10c|josue10v16c|josue10v28c|josue12c|josue13v15c|josue13v1c|josue14c|josue15c|josue15v13c|josue15v20c|josue16c|josue17c|josue18c|josue19c|josue19v49c|josue20c|josue21c|josue21v43c|josue22v10c|josue22v1c|josue22v21c|josue23c|josue24c|josue24v29c|josue4c|josue5c|josue7v16c|josue7v1c|josue8c|josue8v1c|josue9v1c|juan10v31c|juan11v17c|juan11v1c|juan12v27c|juan16v16c|juan16v25c|juan17v20c|juan18c|juan18v19c|juan19c|juan19v17c|juan19v28c|juan19v31c|juan19v38c|juan1v1c|juan1v6c|juan2v18c|juan3v9c|juan4v27c|juan4v39c|juan5v10c|juan7c|juan7v14c|juan7v1c|juan7v45c|juan8v21c|juan8v48c|juan9v35c|juece10c|juece11c|juece12c|juece13v1c|juece14c|juece15c|juece16c|juece18c|juece18v14c|juece19c|juece1v1c|juece1v27c|juece20c|juece20v26c|juece21c|juece2c|juece4v17c|juece5c|juece5v19c|juece6v25c|juece7c|juece7v1c|juece8c|juece8v22c|juece9v22c|juece9v42c|lamen3v1c|lamen4v1c|levit10c|levit11v24c|levit12c|levit13c|levit13v47c|levit14c|levit14v33c|levit15c|levit15v19c|levit16v20c|levit17v1c|levit18c|levit19c|levit19v32c|levit20c|levit21v1c|levit22c|levit22v17c|levit23c|levit24c|levit25v23c|levit25v39c|levit26c|levit26v14c|levit26v40c|levit27c|levit27v26c|levit2c|levit3c|levit4v1c|levit4v22c|levit5c|levit6c|levit7c|levit7v22c|levit8v22c|levit9c|lucas10v38c|lucas11v14c|lucas12v41c|lucas14v25c|lucas15v8c|lucas18v18c|lucas18v1c|lucas18v35c|lucas19v11c|lucas19v28c|lucas1v67c|lucas20c|lucas22v47c|lucas22v66c|lucas23c|lucas23v26c|lucas23v32c|lucas23v44c|lucas23v50c|lucas2v1c|lucas2v36c|lucas3v23c|lucas3v7c|lucas4c|lucas5v17c|lucas6v37c|lucas7v11c|lucas7v18c|lucas7v1c|lucas8v22c|lucas8v26c|lucas8v43c|lucas9v18c|lucas9v1c|malaq2c|marco11v1c|marco11v27c|marco12c|marco12v13c|marco12v28c|marco13v1c|marco14v12c|marco14v53c|marco14v66c|marco15c|marco15v21c|marco1v29c|marco2v13c|marco2v23c|marco6v14c|marco6v45c|marco8v14c|marco8v1c|marco9v2c|mateo10v16c|mateo10v26c|mateo12v22c|mateo12v38c|mateo14v1c|mateo15v1c|mateo17v14c|mateo17v24c|mateo18v21c|mateo19c|mateo21v12c|mateo21v23c|mateo22v34c|mateo23v1c|mateo26v47c|mateo26v57c|mateo26v69c|mateo27v27c|mateo27v57c|mateo28v11c|mateo28v1c|mateo2v13c|mateo4v12c|mateo5v13c|mateo5v38c|mateo6v16c|mateo6v1c|mateo7v13c|mateo7v1c|mateo8c|mateo9v18c|mateo9v1c|mateo9v27c|mateo9v9c|mique1v1c|mique2c|mique4v1c|mique6v9c|nehem10v28c|nehem11v1c|nehem11v20c|nehem12c|nehem13c|nehem13v15c|nehem1v1c|nehem3v17c|nehem3v1c|nehem4c|nehem5c|nehem6c|nehem7v5c|nehem9c|nehem9v22c|numer10c|numer12c|numer13v25c|numer14c|numer15v1c|numer15v22c|numer16c|numer16v1c|numer16v41c|numer17c|numer18c|numer18v21c|numer19c|numer1v47c|numer20v14c|numer20v1c|numer21c|numer21v1c|numer21v21c|numer23c|numer24c|numer25v1c|numer26c|numer26v52c|numer27c|numer29c|numer2c|numer2v18c|numer30c|numer31v1c|numer31v25c|numer31v48c|numer32v20c|numer33c|numer34v1c|numer35c|numer36c|numer3c|numer3v14c|numer4c|numer4v21c|numer5v11c|numer6c|numer6v1c|numer7v10c|numer7v1c|numer7v84c|numer8c|numer9c|oseas1v1c|oseas3c|oseas4v1c|oseas5c|oseas7c|prove10v17c|prove11c|prove13v1c|prove16v10c|prove17c|prove19v1c|prove1v1c|prove23v19c|prove24v23c|prove27c|prove30v18c|prove3v21c|prove5v1c|prove7c|prove8v1c|roman10v5c|roman11v25c|roman13v1c|roman15c|roman9v1c|salmo100c|salmo101v1c|salmo102c|salmo103c|salmo104c|salmo104v19c|salmo105v16c|salmo105v1c|salmo105v25c|salmo106c|salmo106v34c|salmo108c|salmo109c|salmo109v21c|salmo10c|salmo110c|salmo111v1c|salmo112c|salmo113c|salmo114c|salmo115c|salmo116c|salmo117c|salmo118c|salmo119v137c|salmo119v17c|salmo119v49c|salmo119v89c|salmo11c|salmo120v1c|salmo121c|salmo122c|salmo123c|salmo124c|salmo125c|salmo126c|salmo127c|salmo128c|salmo129c|salmo12c|salmo130c|salmo131c|salmo132c|salmo133c|salmo134c|salmo135v1c|salmo136c|salmo137c|salmo138c|salmo139c|salmo13c|salmo140v1c|salmo141c|salmo142c|salmo143c|salmo144c|salmo145c|salmo146v1c|salmo147c|salmo148c|salmo149c|salmo14c|salmo150c|salmo16c|salmo17c|salmo21c|salmo22v22c|salmo25c|salmo26c|salmo27v1c|salmo28c|salmo29c|salmo2c|salmo30c|salmo31c|salmo33c|salmo34c|salmo35v1c|salmo36c|salmo37c|salmo38c|salmo39c|salmo40c|salmo41c|salmo43c|salmo44c|salmo45c|salmo46c|salmo47c|salmo48c|salmo49c|salmo4c|salmo50v1c|salmo51c|salmo52v1c|salmo53c|salmo54c|salmo55c|salmo56c|salmo57c|salmo58c|salmo59c|salmo5c|salmo60c|salmo61v1c|salmo62c|salmo63c|salmo64c|salmo66c|salmo67c|salmo68c|salmo68v19c|salmo69v19c|salmo6c|salmo70c|salmo72c|salmo74c|salmo75c|salmo76c|salmo77c|salmo78v40c|salmo78v56c|salmo79c|salmo7c|salmo80c|salmo81c|salmo82c|salmo83c|salmo85c|salmo86c|salmo87c|salmo88c|salmo89c|salmo89v19c|salmo89v38c|salmo90v1c|salmo91c|salmo92c|salmo94c|salmo95c|salmo96c|salmo97c|salmo98c|salmo99c|salmo9v1c|santi5c|sofon1v1c|sofon3c|zacar12v1c|zacar1v1c|zacar3c|zacar5c|zacar6c|zacar7v1c|zacar8c)-[dn]\./;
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
