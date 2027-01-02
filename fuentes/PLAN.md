# 42 tandas (33–74): escena propia para cada pasaje
Kit: kit.py (escenarios ext/cal/inte/pal/desi/cost/patio_templo/campamento, P() personajes, coro() gente, utilería) · auto.py (capas+globos) · scNN.py + dNN.py (META, PAS, DLG) · tNN.py = "from auto import *; import dNN; TG={};TIT={}; S3,MAP=arma(dNN,N)" (N único: 400+16*(tanda-33)).
Flujo: escribir sc41+n y d41+n → sed import en run.py/pases.py → bash pres.sh k:d … → ver v.png → nombres a cola.txt → esp.sh → publ.sh tNN "[...]" → pub.sh NNN.
sc41=t33 · d41 · t56 | sc42=t34 · d42 · t57 | sc43=t35 · d43 · t58 | sc44=t36 · d44 · t59 | sc45=t37 · d45 · t60 | sc46=t38 · d46 · t61 (todas escritas y revisadas; en cola)
Publicado: t56 (v416), t57+t58 (v417). publ.sh acepta "t59,t60". Escritas y en cola: sc48..sc53 (t63..t68, tandas 40-45). nubep.py = nubes suaves (bancos()).
Lista de escenas compartidas: script en el historial (estudio/*.json per[].l.i menos PAS de los dNN).
Publicado hasta t65 (v423). Escritas y en cola: hasta sc63/d63/t78 (tanda 55). Siguiente: sc64/d64/t79 N=768. Ojo con nombres repetidos: comprobar con grep antes (arresto3 ya existía → yosoyhuerto3). restantes.txt = lista de pasajes con títulos y diálogos.
Escritas y en cola hasta sc78/d78/t93 (tanda 70). Siguiente sc79/d79/t94 N=1008. python3 quedan.py = qué falta.
Tandas 71-76 escritas (sc79..sc84, t94..t99): YA NO QUEDAN PASAJES COMPARTIDOS. Solo falta render+integrar+publicar desde t66.
Trabajadores nuevos: rend.sh (final+pases juntos, 18 muestras) y animq.sh (anima en paralelo). ~3 min por escena. pubt.sh 66,67 [ver] = integra y prueba tandas.
Publicado hasta t67 (v424).
Publicado hasta t69 (v425). GitHub Actions anima (rama taller, resultados en ramas salida-N; bash trae.sh los baja). Al terminar: borrar ramas taller y salida-*.
Publicado hasta t73 (v426).
Publicado hasta t77 (v427).
Publicado hasta t81 (v428).
Publicado hasta t85 (v429).
Publicado hasta t93 (v430). tapa.py = quita llamas detrás de figuras.
TERMINADO: las 42 tandas publicadas (v431, 621 pasajes con escena propia, 17 con foto). Ramas salida-* no se pueden borrar desde aquí (403): las borra Sebastián en GitHub. Rama taller = respaldo del taller 3D.
PROPUESTAS (23 dic 20:30): 656 capítulos sin escena propia = 82 tandas nuevas (77-158). Prueba de juego 3D, sonidos y 3 inicios en propuestas/web; esperar que Sebastián elija A/B/C, juegos y sonidos antes de tocar la app. Las escenas sí están preaprobadas.
APROBADO 23 dic 20:42: 82 tandas + juegos en 3D + sonidos. INICIO NO (no tocar). Orden: sonidos y David (v432), resto de juegos, tandas 77+.
PEDIDO 23 dic 20:43: usar GitHub para render; arranque: se ve cuadrado y luego círculo → arreglar. PENDIENTE: mudar la app a servidor más privado/seguro sin su correo asociado.
v432: sonidos (son.js + sonmap.py; correr sonmap.py tras cada integración) y arranque sin iniIntro.
v433: gmCedro 3D (cedro.js), escenas partidas en site/esc/*.html (fuente b3/escenas.js, partir.py). P.l.c={cap:{i,t,dl}} = escena propia por capítulo (escCap). juego.py prueba juegos. FALTAN juegos: rebano,pesca,jonas,torre,muros,arpa + cartas.
v434: 7 juegos de acción en 3D (juegos3d.py/jb.py ya aplicados; arte sprites.py, sprites2.py). FALTA: cartas/memorias/preguntas; tandas por capítulo con motor de guion corto.
- MEMORIA: Sebastián pidió NO cambiar el diseño de las cartas (era espectacular); solo se admiten efectos nuevos.

## v437 (24 dic): 656 escenas por capítulo integradas (guion.py nuevo reparto de figuras, sets sinai/cerro/marsolo/gloria, cofre, gigante, poses womda/womabraza/womalza); sw RENUEVA lista de escenas rehechas; dlCorta. PENDIENTE: servidor privado sin su correo; borrar ramas salida-*

## v438 (24 dic): letras propias en /letra (sin Google Fonts; la caché mezclaba Literata con Figtree), pizza/autos/carretera 3D (autos.py), jx2.py, duelo probado con duelo.py (Firestore simulado, 9 modos). Curiosidades: recomendé sacarla, ESPERAR su OK.
v439 (24 dic): CURIOSIDADES sacada del menú (OK del usuario): 17 datos como «¿Sabías que…?» al terminar juegos (función sabias, curiosidades.json), arqueología en Hallazgos (54). 
ARRANQUE: la pantalla azul con cuadrado la dibuja Chrome con el icono MASKABLE (no el "any"; por eso v432 no sirvió). Ahora icon-carga-1024 (azul #1f2a7a, icono/splash.py) + icon-lanz-250 (blanco, lanzador). Tamaños: carga ideal 128dp, lanzador ideal 83dp. Se actualiza solo con app cerrada + cargando + wifi, o reinstalando. NO probado en teléfono real.
v440: él pidió MANTENER el fondo blanco del logo en la carga → tarjeta blanca redondeada sobre azul (icono/splash2.py, icon-carga-b-1024.png). No volver a la versión sin fondo.
v441 (24 dic): 34 escenas nuevas (gu_13repes.txt) para capítulos que repetían la del pasaje que cruza de capítulo. repes.py cuenta repetidas (ahora 0 en 3D). Quedan 5 FOTOS reales usadas en 19 lecturas; 5 capítulos solo con foto repetida (Mt 8, Lc 13, Jn 9, Hch 10, 1Co 1): preguntado al usuario, NO cambiar sin OK. Rol nuevo 'novia'. OJO: no correr prev.py mientras trae.sh baja (pisa out/*.png).
v442 (24 dic): 14 escenas (gu_14fotos.txt) en los capítulos que repetían foto real; cada foto queda en un solo capítulo (barca Jn 6, Pilato Mt 27, Siloé Jn 9, Caifás Mt 26, Galión Hch 18). En l.c: f:'' apaga la foto y s={i,dl} muestra debajo la escena que ya había. Objetivo del usuario: cada capítulo, e incluso cada TEMA de versículos, con su imagen propia. Siguiente nivel = más de una escena por capítulo; el tope es el espacio (GitHub 1 GB) → servidor primero.
v443 (24 dic): TANDA 1 de escenas por TEMA de versículos: Mateo (gu_15mateo.txt, 31). Línea "mateo 8:1-4 | …" → clave mateo8v1c → P.l.v=[[cap,desde,hasta,{i,t,dl}]] y escCap(P,c,v). Quedan pasajes largos del resto (89 menos los de Mateo). CLOUDFLARE: cuenta creada; el usuario crea repo privado biblia-escenas (yo no puedo) → add_repo push, subir img/esc, conectar Pages, apuntar jxSrc/video/esc/*.html a la dirección nueva.
Repo privado biblia-escenas lleno (clon /home/claude/biblia-escenas, mismas rutas img/esc, _headers con CORS). Falta: usuario conecta Cloudflare Pages (sin build, salida /), luego apuntar la app.
v445: vuelve #iniIntro (icono REDONDO + aureola dorada; le gusta, NO sacarla), icon-carga-c-1024 (círculo blanco sobre azul), premio espera al splash, tope 500 archivos de escenas en el teléfono (podaEsc en sw.js).
TANDA 2 en curso: gu_16marluc.txt (59: Marcos y Lucas), claves /tmp/kv.
v446: TANDA 2 publicada: 59 (16 Marcos, 43 Lucas). Correr siempre manual.py después de armac.py. SIGUE: Juan, Hechos, Génesis, Isaías, cartas (pasajes largos). Al terminar cada tanda: copiar img/esc nuevos a /home/claude/biblia-escenas y push. Tamaño 858 MB (tope 1000).
PROPUESTAS (24 dic, artifact Km4m7y8rz3fWMtH9CM8Fdw, ESPERAR su elección): 1-2 Carretera con garaje de 5 autos originales (coches.py, coches/*.png; sin marcas reales), 3 ¿Quién soy? con escena que se aclara, 4 Sopa con colores, 5A menú Más con escenas / 5B lista. Recomendé 5A.
CLOUDFLARE: va por Workers (no Pages): repo biblia-escenas con wrangler.jsonc y archivos en public/. Dirección *.workers.dev. Sin Range (206): el service worker ya responde por partes, pero hay que extender rangeResp al dominio nuevo.
24 dic 14:04: Sebastián APROBÓ Carretera+garaje, ¿Quién soy? y Sopa (propuestas 1-4). Menú Más NO: lo pulirán después, no tocar.
ESC_SRV ya preparado (vacío) en index.html y sw.js, probado en local (/home/claude/pcf/t.py): 1a visita directo al servidor, después por sw.js con copia guardada; si falla vuelve a GitHub. Falta poner la dirección workers.dev.
DIRECCIÓN escenas: https://biblia-escenas.sebastian-a59.workers.dev (24 dic 14:07, puesta en ESC_SRV de index.html y sw.js)
v447 PUBLICADA (24 dic): garaje+carretera, ¿Quién soy?, sopa nuevos; ESC_SRV con Cloudflare. qsmapa.py (escena por personaje/tema, corre en pub.sh), jnuevos.py y todos.py (pruebas). Autos: puntos ACUMULADOS (store caSum) 60 y 100.
FALTA confirmar desde un teléfono que workers.dev responde (aquí la red no lo permite). img/esc sigue en el repo público como respaldo: NO borrar aún. Escenas nuevas: agregarlas TAMBIÉN a biblia-escenas/public/img/esc y push.
SIGUIENTE: tandas por tema Juan, Hechos, Génesis, Isaías, cartas.
workers.dev CONFIRMADO por el usuario desde el teléfono (24 dic 14:35)
gu_17juahec.txt (57: 26-27 Juan, 30 Hechos) mandada a GitHub 24 dic ~14:55; al terminar: trae.sh → revisar → mmeta.py/armac (todos gu_*)/manual/partir/tapag/repes/app.sh → copiar a biblia-escenas → pub 448. qsmapa: Lidia=hecho16v13c
24 dic ~14:58: PLAN DE ORACIÓN Y AYUNO: artifact XNdP7VgRYfyKH8iQQmbFpY (slug f5f7331f…, fuentes /home/claude/oyp/project, objetos 3D: b3/objetos_oyp.py → lámpara on/off y 4 piedras). ESPERAR su OK, no tocar la app. Idea: la escena redentor3 pasa de noche a día según el avance; memorial Eben-ezer; cadena 24 h. Usa lo que ya hay: colección /oracion (ok:1) y retos de grupo.
Menú Más C y buscador: se agregan al artifact de propuestas 97eb8a14 (fuentes /home/claude/prop/project).
v448: TANDA 3 (57: Juan y Hechos) publicada y copiada a biblia-escenas. Ortografía revisada en todos los textos propios (orto/saca.py, rev.mjs, gram.py): sin faltas; solo unificado «se rio» y «Nippur».
gu_18gencar.txt (50: 22 Génesis, 8 Isaías, 20 cartas) escrita; previas en /tmp/pg.
24 dic 15:35: mandadas 75 (48 de gu_18gencar + 27 rehechas con trompeta: salmo33c salmo47c salmo66c salmo68c salmo81c salmo89c salmo98c salmo150c isaia27c ezequ7c numer10c numer29c juece7c 2samu6c 1cron6c 1cron15c 1cron16c 1cron23c 1cron25c 2cron5c 2cron13c 2cron15c 2cron20c 2cron23c nehem4c nehem12c oseas5c  ). Al bajar: las 27 rehechas van a la lista RENUEVA de sw.js (ya guardadas en teléfonos) y hay que copiarlas a biblia-escenas. guion.py: pose trompa ahora lleva shofar y mira de lado.
24 dic 15:33: Sebastián APROBÓ el PLAN DE ORACIÓN Y AYUNO tal como el artifact → hacerlo en la app (v449).
PENDIENTE ÚLTIMO (pedido 24 dic 15:40): revisar TODA la app buscando errores raros e incongruencias de las escenas con su pasaje, de día y de noche.
v449: Plan de oración y ayuno (plan.py genera el bloque PLANOR en index.html; prueba tplan.py dia|noche ancho). Para la revisión final: botones .btn casi invisibles de noche en Comunidad y grupos; texto dorado 'Dios respondió' con poco contraste de noche.
v450: TANDA 4 (48: Génesis, Isaías, cartas) + 27 rehechas con cuerno, en RENUEVA. armac.py ya no vuelve a graduar lo que no cambió (tarda 30 s).
REVISIÓN FINAL (anotado al mirar): 1) la prop «ropa» se ve roja, blanca y azul como bandera (gén 37:29, 39:7, 27:1, 2 tim 4:9): cambiar colores; 2) narrador «Moisés» dentro de escenas donde no está (gén 23, 24, 50…): evaluar quitar la cola del globo o el nombre; 3) globos cortados en mala parte («entre Dios y los…», 1 tim 2:5); 4) botones .btn de noche en Comunidad; 5) dorado con poco contraste de noche.
v452: plan compartido del grupo (reto /x con d="Plan del grupo. …"; días de cada persona en a[id].q, ayunos en .y, respuesta en .ok/.te de quien lo creó); prueba tgr.py. Historial propio NAV en tab()/renderMore(): Atrás y ‹ vuelven a la pantalla anterior con la altura; prueba tnav.py. Textos hablan de días, no de lámparas (pedido suyo).
CUENTA 24 dic 17:15: 621 pasajes y 1.189 capítulos con escena propia (1.520 escenas, 198 de tema). Tramos de 30+ versículos con una sola escena: 301 (Génesis–Ester 188, Job/Sal/Prov 41, profetas 43, NT 29) = 6 tandas de ~50. Sitio 902 MB de 1.000: caben ~2 tandas antes de tener que sacar img/esc del repo público.
v453: buscador flotante PC (flb.py, prueba tfl.py); parseRef entiende abreviaturas.
v454: TANDA 5 (81: Isaías a Daniel y NT, gu_19). chkv valida lugares. armac exige que el rango esté dentro de un pasaje y no pise otro tema. Corrida 21: gu_20 (Gén–Jue 59) y gu_21 (Sam–Prov 82) + 1cori14v6c (agregar a la tanda). El Mateo 5:41 decía «vecon». 
v455: buscador flotante también en tablet (html.fl-on: ancho>=700 y lado menor de pantalla>=600).
v456: TANDAS 6-7 (141: Génesis a Proverbios) SOLO EN CLOUDFLARE (.git/info/exclude del sitio las ignora; si se vuelve a clonar, copiar img/esc desde biblia-escenas). dlTxt arreglado (#n sin separador) y dlCorta no termina en palabras sueltas. PEDIDO 19:12: dividir estudios largos (1 Rey 15-16…), revisar ortografía y coherencia imagen-texto.
v457: estudios cortos (es/libro.txt → es.py → P.e; app: estCorto/estPanorama; mkpas los mete al buscador). HECHOS: 1-2 Reyes, 1-2 Samuel, Génesis. SIGUE: Éxodo, Levítico, Números, Deuteronomio, Josué, Jueces, Crónicas, Esdras-Ester, Job, Salmos, Prov, profetas, NT (pasajes de más de 40 versículos).
v458: sonido u (murmullo) y h (interior); ya ninguna escena queda sin sonido.
v459: leo.py (recuerda versículo: biblia.leo), avescielo.py (aves solo en cielo; correr tras armac), sonidos c y s k o + variación por escena (tson.py), una sola escena por versículo, pie de imagen .es-cap. Estudios cortos: TODOS los pasajes de más de 40 v. hechos (1.399 estudios). Rehacer: soldados dorados en lucas23c/23v26c/juan19c (deben ser romanos), Jesús sin cruz en lucas23v26c, tela-bandera lucas23v50c.
v460: estudios cortos completos; ortografía y puntuación revisadas en todos los textos (orto/), 46 erratas corregidas en rvr1960 (y Hch 7:43 que estaba vacío). citas.py compara cada cita con la RVR1960.
SIGUE (revisión de imágenes, tarea #111): hoja por hoja, escena vs texto; rehacer las anotadas y ponerlas en RENUEVA. Ojo: 2 Crónicas parece venir de otra fuente (giros de 1909), comparar con una RVR1960 confiable.

## v461 (25 dic 2026) — auditoría «espía»
- 251 escenas nuevas (gu_22–25) + 96 rehechas; escenas principales de pasajes de varios capítulos puestas en su lugar con aplica.py (reub.json, globos2.txt, hogar.json). Orden: armac → manual.py → aplica.py ya → avescielo → pub.
- Estudios divididos: esn1–3.txt con mete.py. Quedan 246 estudios de más de 30 versículos (el más largo Números 7:10-83, a propósito).
- Escenas nuevas solo en Cloudflare (exclude del sitio). Sitio público 963,9 MB de 1000.
- tapag/mmeta antes de armac. trae.sh «faltan» depende de cola.txt: revisar con ls out/.
v462 (25 dic): sonidos por escena, 435 estudios, 2 Crónicas. v463: contraste de noche (.btn, --sobre, .sv, .col-card) y tildes RVR.
CAMINANTES Y GESTOS (25 dic): anda{H,M,J,V,N} + andar.py + pasea.py (camino hasta y=8.6 y suelo parejo) + gestos.py (mov2/). rp.py con PASEA=1. Tandas: /tmp/lote1 (gu_26 83 nuevas + 8 arregladas en /tmp/arreglos + 370 calles) corrida 27 = /tmp/pend1; hechas en r26 = /tmp/hechas1 (genes42v1c se rehace). /tmp/lote2 = 996 escenas restantes: mandarlas en 2 corridas de ~500 al terminar la 27. Copia de listas en lotes_*.txt
AL INTEGRAR gu_26: tapag, mmeta, armac gu_26faltan.txt, manual, aplica ya, repes, sonmap; RENUEVA en sw.js para las ya existentes; escenas a biblia-escenas/public/img/esc.
PROPUESTAS: artifact Tt2ZJkNVfQ3RfvUBQZmEYG (fuente /home/claude/prop2): 1 Carrera al templo, 2 ¿Qué escena es?, 3 Sala de la iglesia, 4 Modo cine, 5 girar juegos, 6 cadena arriba, 7 Dios respondió aparte, 8 Leamos juntos. ESPERAR elección.

## 25-dic-2026 (v464–v466)
- v464 sonidos nuevos (pasos i, armaduras z, trueno lejano d), medidos con tson2.py (simula parlante de celular). v465: se SACÓ el llanto (no le gustó, nunca reponer llanto sintético).
- Estudios con contexto propio y referencias: Mateo, Marcos, Lucas, Juan y Hechos completos (ne_*.txt, ctx_1..4.txt). Falta el resto de la Biblia.
- gu_27propias (174) y gu_28propias (10): una escena por estudio. Calvario: juan19v17/23/28/31c, lucas23v32/44c, marco15v21c en guion.py.
- Videos: ligero.py (crf 32 y quita filo negro) después de trae.sh; tapamp4.py rehace portadas viejas. anim.py ya sale liviano.
- v467: «Todo el pasaje» vuelve abierto en cada estudio (se quejó de estudios cortos: Esdras 6). v468: 160 escenas nuevas (una por estudio), compartir Reto (historia, grupo, texto), cadena de 24 h de toda la iglesia (grupo general HRSZ24, campo a.cad), pestaña «Dios respondió». Pruebas con Firestore falso: pruebas/treto.py, tcom.py.
- APROBÓ LAS 9 propuestas (25-dic 10:51). Hechas: 6, 7, 9. FALTAN: 1 Carrera al templo, 2 ¿Qué escena es?, 3 Sala de la iglesia, 4 Modo cine, 5 juegos girados, 8 Leamos juntos. Prototipos en /home/claude/prop2.
- PC: artifact «Biblia Multiversión en PC» (slug 95cfeb00-7b60-491b-90be-65379342750b, fuente /home/claude/prop3, estilos en taller_pc/). ESPERAR que elija A o B antes de ponerlo en la app.
- Estudios: falta contexto propio y texto más largo en AT, cartas y Apocalipsis (seguir formato ne_*.txt / ctx_*.txt).
- v469: ¿Qué escena es? (juegos.json escena, js en index), modo cine (cineAbre), gz = pantalla completa girada. v470: Leamos juntos (b3/js/leamos.*). OJO: Pages comparte las 20 máquinas con Escenas; comprobar siempre 'pages build … success' del commit (v468 y v469 quedaron en cola y no salieron). max-parallel 17.
- v471: PC (≥1100 px con mouse) = opción B: js/pc.css, js/pc.js, js/pc.py (aplica entre marcas PCFIN/PCJSFIN). Sin pestaña Buscar ni micrófono suelto en PC, solo la barra. Fotos: pruebas/tpc.py ANCHOxALTO
- v472: Carrera al templo y Sala de la iglesia (js/vivo.*, pruebas/tvivo.py). Usan un grupo pasajero (nm 'Carrera al templo'/'Sala de la iglesia', código 6, ?vivo=CODIGO, QR propio). Los 9 puntos aprobados el 25 dic quedaron hechos. Personajes: spr6.py → img/vivo. Falta probar con teléfonos reales.
- v473: data-theme sigue al modo de la app (antes, con el teléfono en modo oscuro y la app en día, la prédica salía con cuadros oscuros). Prueba: /tmp/dk.py compara las dos. v474: corrida 29 integrada (594 con movimiento, 18 nuevas).
- Corrida 30 enviada (338: lotes_30 primeras 330 + 8 que salieron vacías). DESPUÉS mandar lotes_30b.txt (292) = última tanda con movimiento.
- v475: Noticias y Cadena aprobadas y publicadas (js/mejoras.py ya aplicado; no volver a correrlo).

- v476-v477 (25 dic): memoria por turnos arreglada (duEsc), juegos de a dos en pantalla completa, Carrera y Sala dentro de Duelo en vivo, "Dos en un solo teléfono" en el menú Juegos. PROPUESTA enviada (espera elección): rehacer los 4 juegos de un teléfono + Trompetas de Jericó + Maná (/tmp/pr/p.py).

- v478: los sonidos de juegos estaban MUDOS desde el 8 dic (var AC chocaba con el autocorrector). Ahora JAC + js/sonj.js (bus jBus, SFXJ), boton data-sj, musica en mas juegos. MP de memorizar -> MPR. Pruebas: tson.py (volumen), tsonj.py (cada juego), /tmp/ac/d.js (choques de nombres).

- v479-v480 (25 dic, 18:05): juegos rehechos (js/duo.js, duoa.js, duo.css; aplicar con js/duo.py; sprites3.py + sprk3.py; prueba pruebas/tduo.py [red mana estadio primero] [tablet|pc]). Estudios con contexto propio: Efesios, Filipenses, Gálatas, Santiago, 1 Juan (ne_cartas1.txt).
- PEDIDO DE SEBASTIÁN (17:22): alargar los ESTUDIOS muy cortos, NO los sermones. Orden: romanos, hebreos, colosenses, 1-2 tesalonicenses, 1-2 timoteo, tito, filemon, 1-2 pedro, 2-3 juan, judas, rut, jonas, abdias; luego joel, habacuc, cantares, 2corintios, malaquias, apocalipsis y AT. Mismo formato que ne_cartas1.txt; citas.py antes de publicar.
- Escenas: corrida 30 (51826273883) casi lista; al terminar integrar /tmp/manda1.txt y mandar lotes_30b.txt.

- v481 (25 dic, 18:55): 337 escenas (corrida 30), estudios ne_cartas2.txt (Colosenses a Judas menos Timoteos), cinta de Noticias devuelta. gestos.py: arreglado un pixel de mas que dejaba escenas sin movimiento. Corrida 32 en curso (296, última tanda). PROPUESTA menú Juegos A/B/C enviada, espera elección (pruebas/propuesta_menu_juegos.py).

- v482: menú de Juegos opción B aprobada y en vivo (js/menujg.py, tapasjg.py -> img/jg/m_*.webp). v483: estudios ne_cartas3.txt (Timoteos, Rut, Jonás, Abdías). SIGUEN: romanos y hebreos; luego joel, habacuc, cantares, 2corintios, malaquias, apocalipsis, miqueas, 1corintios, daniel, eclesiastes.

- v484: Romanos y Hebreos (ne_romheb.txt). SIGUEN: 2corintios, apocalipsis, 1corintios, joel, habacuc, cantares, malaquias, miqueas, daniel, eclesiastes, lamentaciones, hageo, ester, genesis.

- v485: 1-2 Corintios y Apocalipsis (ne_corapo.txt). NT completo con contexto propio. SIGUEN (AT): joel, habacuc, cantares, malaquias, miqueas, daniel, eclesiastes, lamentaciones, hageo, ester, genesis, amos, nahum, isaias.

- v486: Joel, Habacuc, Cantares, Malaquias, Miqueas, Hageo, Nahum, Lamentaciones (ne_profetas.txt, 48 temas). SIGUEN: daniel, eclesiastes, ester, genesis, amos, oseas, sofonias, zacarias, isaias, resto AT.

- v487: Daniel, Eclesiastes, Ester (ne_daniel.txt), Amos, Oseas, Sofonias, Zacarias (ne_menores.txt), 74 temas. Quedan 21 del AT; SIGUEN: genesis, exodo, esdras, nehemias, josue, jueces, samuel, reyes, job, proverbios, isaias, jeremias, ezequiel, salmos, levitico, numeros, deut, cronicas.
- v488: cita de Oseas 9:1 corregida.

- v489-v490: Genesis completo (ne_genesis1/2.txt, 89 temas). Quedan 20 del AT; SIGUEN: exodo, esdras, nehemias, josue, jueces, samuel, reyes, job, proverbios, isaias...
- REGLA: no publicar si citas.py muestra *** NO.

- v491 (27 dic): Sala de la iglesia: el que dirige puede probar solo o jugar tambien (V.yo/V.ya, data-slyo), reloj desajustado corregido, Reintentar; codigo de 6 letras aceptado en la casilla de Duelo en vivo. NUEVO grupo de oracion privado (js/orar.js/.css/.py, dentro de Comunidad > Grupos): cifrado en el telefono, codigo de 14 (6 grupo + 8 clave), enlace #orar=, sin tocar reglas de Firestore. Prueba: pruebas/torar.py.

- v492 (27 dic): versiones en otros idiomas: BSB y KJV (inglés), BLIVRE (portugués, CC BY 4.0, crédito al pie de Versiones), Bib La (creole, dominio público). idiomas.py, idi_ui.py. PEDIDO DE SEBASTIÁN (27 dic, 16:55): TODA la app en inglés, portugués, mapudungun y creole. Orden: 1 biblias (hecho), 2 menús y botones (31 mil palabras), 3 devocionales, historias, juegos, 4 estudios (336 mil palabras por idioma). Mapudungun: NT de Wycliffe 2011, CC BY-NC-ND (no cambiar texto), falta que él adjunte arnNT_vpl.zip de ebible.org; la traducción de menús debe hacerla o revisarla un hablante. «Sacar biblia multiversion» = SIN ACLARAR, no tocar el nombre.

- v493 (27 dic): títulos de sección en la lectura (titulos.json, sale de mkpas.py con los títulos de nuestros estudios) para las 9 versiones que no los traían; lo pidió una persona cercana por WhatsApp («le faltan los títulos»). Ella tiene otra idea para la búsqueda del versículo: ESPERAR que él la cuente.
- ÍCONO CUADRADO al abrir: su Xiaomi dibuja el maskable SIN recorte de forma (solo corta ~6,5 % por lado). En v503 TODO maskable (también los viejos: icon-maskable-512, icon-mas-biblia-maskable-512, icon-lanz-250) es círculo blanco sobre #1f2a7a; NUNCA volver a un maskable con esquinas blancas. manifest e íconos: red primero en sw.js. Falta que él lo confirme reinstalando.
- IDEA DE SEBASTIÁN (27 dic, 17:10): preguntar el idioma la primera vez que se abre. Hacerlo junto con los menús en inglés, para que la elección cambie menús y Biblia.

- v494 (27 dic, 17:35): corrida 32 integrada (296, última tanda). BSB sacada, en inglés solo KJV (lo pidió). Quedan: 86 temas que comparten escena con otro (83 escenas repetidas) y 30 escenas por revisar sin marca de movimiento en fin/.
- MOVIMIENTO (pidió mejorarlo, 27 dic 17:22): el visor Three.js solo muestra escenas dentro del chat, no sirve para los personajes de Blender. Hoy gestos.py mueve en 3D a 2 personas como máximo (cuantos=2) y el ciclo dura 4,8 s (96 cuadros a 20). PILOTO: cuantos=4, ciclo de 192 cuadros, escuchas con gesto propio y cabezas que giran al que habla; hacerlo en 2 o 3 escenas en local (bpy 5.3.1) y MOSTRARLE antes/después antes de mandar todas.

- v495: Éxodo 1-18 (ne_exodo1.txt, 29 temas). SIGUE Éxodo 19-40.
- PILOTO movimiento: gesto3.py (movimientos de 48 poses, mov3/), andar3/gestos3/anim3 (hasta 7 personas, turbantes incluidos), rp3b.py. Escenas de prueba hecho7v1c y josue24v24c (día); originales en /tmp/antes.
- v496: Éxodo 19–40 (Éxodo completo, 67 estudios). andar3.tapa(): lo que va debajo de la ropa no asoma. anim3.destizna(): quita manchas negras del fondo sin gente (sirve también para las escenas ya publicadas: solo rehacer el video).
- v497: app en inglés (menús). Motor js/idioma.js + js/idioma.py; textos i18n/en1.txt (índices de lote1.json), en_*.txt, en_patrones.lst, en_libros.lst → `python3 i18n/mk.py en`. junta_falta.py lista lo que falta. Selector en la bienvenida y en Ajustes. Corregido: Inicio se congelaba si se tocaba antes de cargar meta.json (pruebas/tlento.py).
- Faltan en inglés: preguntas de juegos, avisos, «Acerca de» de los libros, diccionario, necesidades, creemos, historia, devocionales, estudios. Después pt y ht (mismo formato).
- Piloto de movimiento LISTO y enviado (hecho7v1c, josue24v24c): esperar su decisión antes de rehacer.
- v498 (27 dic): sin sonido al tocar en juegos, «15 versiones», créditos 2027 en Ajustes, APP_URL sale de la dirección donde esté la app, rkToken comparte un solo registro (antes 4 por teléfono; Firebase permite 100 por hora por IP), noticias y reacciones con caché.
- NOCHE: workflow .github/workflows/noche.yml en main, 2:30 (5:30 UTC), 18 máquinas, 285 min, cola fuentes/cola.txt (1635). Entrega en ramas salida-n<corrida>-<n> (mp4+webp), lista de hechas en ramas hechas-<n>. ~12 min por escena, ~400 por noche. Traer: git ls-remote 'salida-n*', git archive. REVISAR hojas antes de integrar al sitio y a biblia-escenas; borrar out viejos. Los artefactos de GitHub no se pueden bajar desde aquí.
- MUDANZA (pedida para el 5 ene, reunión con el obispo): la app pesa 1,3 GB y Pages permite 1 GB. Recomendado Cloudflare Workers (archivos gratis e ilimitados, tope 20.000 archivos; hay ~13.900) + dominio propio. Pendiente que elija nombre. Al mudar: autorizar dominio en la clave de Firebase, OneSignal (rutas /biblia/push), QR nuevo, traspaso de favoritos/notas desde la dirección vieja con aviso, sin borrar la vieja. Congelar cambios el 3 ene.
- Propuestas enviadas, esperar elección: ayuno en grupo privado (envio/ayuno_en_grupo.png), fondo A crema #faf6ec o B papel #f8f7f3 en vez de #f7eee8 (--at-wash).
- v499 (27 dic, 22:30): ranking reiniciado (RK_T="T2027" en /semanas/T2027; para otro reinicio cambiar RK_T), pantalla de carga con «Iglesia de Dios de la Profecía 2027», traspaso #trae= (MU_A vacío hasta que exista la dirección nueva), sw.js acepta páginas redirigidas, OneSignal con ruta según la dirección.
- MUDANZA: elegido GRATIS → Cloudflare Pages, proyecto «bibliamultiversion» → bibliamultiversion.pages.dev. Rama `nube` del repo biblia (nube.sh, 4.843 archivos, 203 MB, sin img/esc). Correr nube.sh después de cada pub.sh. Él crea el proyecto: Pages → conectar Git → repo biblia → rama de producción nube, sin comando, carpeta de salida «/». Después: MU_A con la dirección, qr-app.png nuevo, Site URL de OneSignal (OJO: no antes del aviso del 1 de enero), revisar restricción de la clave de Firebase. Probado con wrangler pages dev (pruebas/tmudanza.py).
- v501: Esdras y Nehemías extensos. Siguen Josué, Jueces, 1–2 Samuel, 1–2 Reyes, Job, Proverbios, Isaías…
- v500 (27 dic, 22:40): AYUNO en el grupo privado (js/orar.js: fichas con f= ayunos propuestos, s= a cuáles me sumé; pruebas/tayuno.py), tarjeta en Inicio, fondo papel #f8f7f3 en Antiguo Testamento. Tanda de escenas lanzada a las 22:20 (235 min); la de las 2:30 parte cuando esa termina.
- 27 dic, 23:05: Sebastián dice que tiene licencia y quiere los TÍTULOS ORIGINALES de RVR1960 y las demás versiones en vez de los nuestros. Ningún archivo suyo los trae (solo bls, rvc y tla tienen títulos en data/titulos). NO escribirlos de memoria. Cuando mande el archivo de la editorial (USX/USFM/EPUB/DOCX): convertir a data/titulos/<ver>.json {libro:cap:vers: [títulos]}, sumar la versión a TIT_V en index.html y correr todo. Preguntar línea de créditos que exige la licencia.
- v502: titulos_lectura.txt manda en la lectura (Génesis y Evangelios, 368, propios y descriptivos). Falta el resto de los libros. Él pidió copiarlos de Bible Gateway: NO se hace; solo si trae archivo y licencia de la editorial.
- v503 (28 dic): títulos de lectura propios en los 66 libros (1.903; mete_tl.py mete «@libro c:v título ; …»), ícono de carga redondo.
- v504 (28 dic, 00:15): #actMemo al centro en teléfono; .es-3d[data-vis=""] pausa las ~77 animaciones de la escena cuando no se ve; estudio y sermón se bajan a la vez (pruebas/tabre.py mide la apertura en teléfono lento).
- v505 (28 dic): Josué y Jueces extensos (66 estudios). Quedan 15 libros: Samuel, Reyes, Crónicas, Job, Salmos, Proverbios, Isaías, Jeremías, Ezequiel, Levítico, Números, Deuteronomio; después alargar evangelios y Hechos (texto ~58 palabras). orto/: saca.py+rev.mjs+filtra.mjs (textos propios), biblias.py y elpron.py («El»→«Él», ~2.080 versículos), tildes.py (tildes de cada cita).
- PEDIDO (28 dic, 00:18, por voz): SERMÓN PROPIO POR TEMA: hoy hay 621 sermones por pasaje grande y ~1.900 temas; al pasar de un tema a otro debe cambiar también el sermón (faltan ~1.300). Empezar cuando termine con los 15 libros. También: revisión general de juegos, devocionales, imágenes, creación de video y noticias antes del 5 de enero.
- v506 (28 dic, 1:00): 1–2 Samuel y 1 Reyes extensos (144 estudios). Quedan 12 libros: 2 Reyes, 1–2 Crónicas, Job, Proverbios, Isaías, Jeremías, Ezequiel, Levítico, Números, Deuteronomio, Salmos.
- v507 (28 dic, 1:10): 2 Reyes extenso (46). Quedan 11: 1–2 Crónicas, Job, Proverbios, Isaías, Jeremías, Ezequiel, Levítico, Números, Deuteronomio, Salmos. ESPAÑOL NEUTRO: él dice que la app es «para todo el mundo»; evitar chilenismos (botar, plata por dinero, retar, amurrarse, coima, pieza por cuarto).
- v508 (28 dic): versión visible 2.9.5 (pantalla de carga y Ajustes) y aviso push, pedido por él a la 1:03. OneSignal tiene 1 solo suscrito.
- v509 (28 dic, 1:40): juegos de a dos sin requestFullscreen (el mensaje de Chrome tapaba al jugador de abajo). 1–2 Crónicas extensos (90). PIDIÓ lenguaje FORMAL y entendible, nada chileno: orto/neutro.py (correrlo después de cada tanda) y orto/chile.py (busca). orto/erratas.py: 80 erratas de tipeo en las Biblias. Quedan 9 libros: Job (incluir cap. 28 y 42, que no están divididos), Proverbios, Isaías, Jeremías, Ezequiel, Levítico, Números, Deuteronomio, Salmos.
- v510 (28 dic): 621 sermones revisados: citas biblicas entre comillas, sin mezcla vosotros/tu, sin modismos. Herramienta orto/sermon.py
- v511 (28 dic): 2.487 preguntas para meditar pasadas de yo a tu (orto/tu.py, orto/mapa_tu.json). REGLA: en las tandas nuevas la pregunta va SIEMPRE de tu, directa y formal (padre, dinero, no 'recien', no 'de a poco').
- v512 (28 dic): Job listo, 51 estudios largos (28 y 42 ya divididos). Siguen Proverbios, Isaías, Jeremías, Ezequiel, Levítico, Números, Deuteronomio, Salmos.
- 28 dic 1:52: Sebastián confirmó que el icono de inicio ya carga redondo.
- v513 (28 dic): Proverbios listo, 45 estudios largos. SIGUE Isaías, luego Jeremías, Ezequiel, Levítico, Números, Deuteronomio, Salmos.
- v514 (28 dic): Isaías listo, 73 estudios largos (6, 11, 12, 34, 35, 53, 54 y 55 ya divididos). SIGUE Jeremías, luego Ezequiel, Levítico, Números, Deuteronomio, Salmos. leer.py libro desde hasta (máx ~9 capítulos por vez).

## v515–v520 (28 dic, noche): estudios largos de Jeremías (70), Ezequiel (61), Levítico (43), Números (60), Deuteronomio (45) y Salmos (176, con 1, 2, 8, 19, 20, 21 y 23 nuevos). Archivos ne_*.txt. Siguiente: Mateo, Marcos, Lucas, Juan y Hechos (todos cortos), y luego sermón propio por tema.
v521 Mateo (94) + 16 erratas corregidas en RVR1960 y otras en 7 versiones (orto/erratas2.py y 3.py). v522 Marcos (63). Sigue: Lucas, Juan, Hechos.
PROPUESTAS 28 dic 03:50 (secciones de Más): A portada con escena, B a todo color, C editorial (pruebas/propuesta_secciones.py). ESPERAR su elección. Auditoría de color: pruebas/colores.py (6 temas).
v523 Lucas (82) y Juan (81); v524 Hechos (61). ESTUDIOS LARGOS TERMINADOS: 66 libros, 1.957 estudios, ninguno corto ni pasaje sin temas. Sigue: sermón propio por tema (estudio/predica/*.json).

## Sermón por tema (28 dic, v525–v528)
- HECHO: Mateo, Marcos, Lucas, Juan, Hechos (212) y Salmos 2–44 (33). Archivos se_*.txt, se insertan con `python3 serm.py se_x.txt` (debe dar problemas 0).
- Faltan: ver `python3 falta.py`. Orden: resto de Salmos (109), Proverbios, Génesis, Éxodo, cartas, Apocalipsis, profetas, históricos.
- Publicar: `bash publica.sh NNN "mensaje"` (compara fuente/publicado, todos.py, pub, nube y respaldo a taller).
- Regla nueva: después de corregir es/*.txt hay que volver a correr es.py; `igual.py` lo comprueba (se encontraron 16 citas corregidas que no habían llegado a la app; arreglado en v525).
- index.html: predKy/predLis/predTema eligen el sermón del tema; prueba `pruebas/tserm.py libro cap vers` (desde 0).

- 28 dic (2.ª tanda): Salmos completos (v529), Proverbios, Romanos a Filipenses (v530). Siguen: Colosenses a Judas, Apocalipsis, Génesis, Éxodo, profetas, históricos. Ortografía de se_*: `orto/rev_se.mjs` sobre /tmp/pal_se.json.

- 28 dic (3.ª tanda, v531): Colosenses a Judas, Apocalipsis y Génesis completos: TODO el Nuevo Testamento tiene sermón por tema. Siguen: Éxodo, Levítico, Números, Deuteronomio, históricos, Job, Eclesiastés, Cantares, profetas.

- 28 dic (4.ª tanda, v532): Éxodo, Rut, Jonás, Joel, Daniel, Nehemías, Ester e Isaías. Siguen: Josué, Jueces, 1-2 Samuel, Job, Jeremías, Reyes, etc.
v533 (28 dic 07:00): 8 arreglos de color (style#ajColor), casilla de marca de agua arriba en Devocional con imagen, sopa en Principiantes. Menús A/B/C: puede pedir MEZCLA, esperar.

- 28 dic (5.ª tanda, v534): Josué, Jueces y 1 Samuel completos. Siguen: 2 Samuel, Job, Jeremías, Reyes, Levítico, Números, Deuteronomio, Ezequiel, Crónicas, Esdras, Eclesiastés, Cantares, Lamentaciones, profetas menores.

- 28 dic 07:17: Sebastián aprobó tandas de escenas también DE DÍA, cada día hasta ponerse al día (gh workflow run noche.yml --ref main). 256/1635 hechas. El cron de GitHub no partió la noche del 28; comprobar 2:40.
  (usar SIEMPRE: gh workflow run noche.yml --ref main ; sin --ref da 403)

- 28 dic (6.ª tanda, v535): 2 Samuel y Job completos (80). Faltan 461. Siguen: Jeremías (61), Reyes, Levítico, Números, Deuteronomio, Ezequiel, Crónicas, Esdras, Eclesiastés, Cantares, Lamentaciones, profetas menores. /tmp/v.py <libro idx> c:v-v imprime versículos.
v536: Usar sin internet: otros idiomas (KJV, Livre, Bib La) y estudios/sermones (srEst, SW estudio->DATA). Vista previa del devocional más baja.

- 28 dic (7.ª tanda, v537): Jeremías completo (61). Faltan 400. Siguen: 1 Reyes (49), 2 Reyes (37), Levítico, Números, Deuteronomio, Ezequiel, Crónicas, Esdras, Eclesiastés, Cantares, Lamentaciones, profetas menores.

- 28 dic (8.ª tanda, v538): 1 y 2 Reyes completos (86). Faltan 314. Siguen: Levítico, Números, Deuteronomio, Ezequiel, Crónicas, Esdras, Eclesiastés, Cantares, Lamentaciones, profetas menores.

- 28 dic SEGURIDAD (v539): política de contenido con huellas (csp.py corre dentro de pub.sh, SIEMPRE después de cualquier cambio a index.html; si se cambia index.html a mano y no se corre, la app queda en blanco). Nada de onclick/onerror dentro del HTML: usar data-sin o addEventListener. Todo dominio nuevo (fetch, iframe) se agrega en csp.py. fotoOk (fotos), fsRevisa (números y listas que llegan de Firestore), azarSeg (códigos), ntCod fuera del respaldo, Leaflet propio en lib/leaflet. Pruebas: tsegur.py (base hostil), tpolitica.py (recorre todo), seg_reglas.py (reglas reales, NO corre desde el taller: Google bloqueado).

- 28 dic 09:35 ESCENAS: revisadas las 353 que había (corridas n2 a n4). Se ven bien, pero 336 SALTABAN al repetir: el gesto dura 192 cuadros y el video cortaba a 96 o 288. Corregido en anim3.py y gestos3.py (rama taller, commit 41b167b4), probado en mateo6v16c. Corrida n4 detenida; n5 (52293707359) lanzada 09:20 con el arreglo; las listas hechas-* quedaron solo con las 27 sanas o sin personas. v540 integra 17. IGNORAR las ramas salida-n2, n3 y n4: usar solo salida-n5 en adelante.
  Para integrar: git archive de salida-n5+ a una carpeta, pruebas/costura.py CARPETA (salto), mirar hojas (hojas_nuevas.py), copiar a site/img/esc y biblia-escenas/public/img/esc, sumar los nombres a RENUEVA en sw.js, publicar y hacer push de biblia-escenas.
  PENDIENTE rehacer: exodo4v27c, genes18v22c, mateo27v27c (salto leve): quitarlas de hechas-* cuando no haya una corrida en marcha.
  Ritmo: ~12-15 min por escena y 18 máquinas, ~350 por corrida. Faltan ~1.600: 5 corridas.

- Reglas de la base: nuevas publicadas el 28 dic 10:13 y probadas; detalle en /home/claude/SEGURIDAD_PRIVADO.md (no copiar al repositorio, es público).

- 28 dic (9.ª tanda, v542): Levítico completo (35). Faltan 279. Siguen Números (48), Deuteronomio (35), Ezequiel...

- 28 dic (10.ª tanda, v543): Números completo (48). Faltan 231. Siguen Deuteronomio (35), Ezequiel, Crónicas...

- 28 dic, 10:35: CLOUDFLARE PAGES LISTO. Proyecto bibliamultiversion (cuenta sebastian@emabel.cl), rama nube, Preview en Ninguno. https://bibliamultiversion.pages.dev/ abre v543; probado en su Chrome: encabezados, service worker, registro anónimo, lectura de la base, escena en video. Se actualiza solo con nube.sh.
  FALTA PARA EL CAMBIO (propuesto: 1 ene, después de las 10:00, cuando ya salió el aviso de Año Nuevo): MU_A con la dirección nueva, reemplazar qr-app.png por b3/qr-app-nuevo.png (ya apunta a la nueva), csp.py + publicar, Site URL de OneSignal, probar traspaso de datos y un aviso SOLO si él lo ordena. Enlace viejo queda vivo. Revisar que no aparezcan publicaciones «Vista previa» nuevas después de las 10:35.

- 28 dic (v544): CAMBIO DE DIRECCIÓN PROGRAMADO dentro de la app (MU_N/MU_YA al comienzo de index.html): desde el 1 ene 10:30 Chile, en github.io, la persona nueva pasa sola a pages.dev y quien ya la usaba ve el botón de traspaso; QR y enlaces de compartir apuntan a la nueva. Prueba: pruebas/tcambio.py (adelanta la fecha). A mano ese día: Site URL de OneSignal. Para mover la fecha: editar MU_YA. Pantalla de carga grande en PC y tablet.

- 28 dic (v545): bienvenida a dos columnas en tablet horizontal y PC, y más grande en tablet vertical (pruebas/ttablet.py saca hojas de contacto). Menú Más en tablet: NO tocado, espera su elección A/B/C.

- 28 dic (11.ª tanda, v546): Deuteronomio completo (35). Con eso, TODO el Pentateuco. Faltan 196. Siguen Ezequiel (51), 1 Crónicas (41), 2 Crónicas (35), Esdras...

- 28 dic (12.ª tanda, v547): Ezequiel completo (51). Faltan 145. Siguen 1 Crónicas (41), 2 Crónicas (35), Esdras (10), Eclesiastés (7), Cantares, Lamentaciones y profetas menores.

- 28 dic (13.ª tanda, v548): 1 Crónicas completo (41). Faltan 104.

- 28 dic (14.ª tanda, v549): 2 Crónicas completo (35). Faltan 69: Esdras (10), Eclesiastés (7), Cantares (4), Lamentaciones (4), Oseas (9), Amós (6), Abdías, Miqueas (6), Nahum (2), Habacuc (3), Sofonías (2), Hageo (2), Zacarías (8), Malaquías (5).
- TEXTO BÍBLICO: 2 Crónicas de la RVR1960 (libro 13) viene de una fuente mala, mezcla giros y puntuación de 1909 (dos puntos por punto y coma, etc.). En v549 se corrigieron 55 erratas evidentes y 46 mayúsculas (orto/erratas_2cr.py). La redacción NO se tocó: hace falta el archivo confiable de 2 Crónicas para reemplazarlo entero. Dudoso: 10:16 «No herencia en el hijo de Isaí» (falta una palabra). Pedido a Sebastián el 28 dic.

- 28 dic (15.ª tanda, v550): los últimos 69 sermones por tema: Esdras, Eclesiastés, Cantares, Lamentaciones, Oseas, Amós, Abdías, Miqueas, Nahum, Habacuc, Sofonías, Hageo, Zacarías y Malaquías. Textos difíciles tratados con cuidado (Esdras 10, Oseas 1-3 y 9, Malaquías 2 y 3).

- 28 dic (v551): devocionales leídos completos (98), 5 palabras regionales cambiadas y 31 nuevos (30 sin fecha y Viernes Santo 26-mar-2027). La rotación sin fecha pasa de 31 a 61 días. tnoti.py arreglada (la CSP bloqueaba la prueba, no la app). tvivo, tpublica, tcine, tayuno y tleamos: bien.

- 28 dic 12:30 ESCENAS: n5 en curso, 177 escenas (día y noche) bajadas. costura.py acepta ahora saltos < 1,5 % de píxeles (mirados: es un píxel, no se nota); los malos de n4 dan mucho más. Falta mirar hojas e integrar a las 14:25. La corrida n6 (52317907159) ya está en cola y parte sola.

- 28 dic (v552): Devocional con imagen y video: la luna ya no cruza el texto, letra que baja hasta caber (antes un pasaje largo se salía sobre la marca), firma y marca legibles en Amanecer y Cielo, vista previa más grande en PC. Imagen del versículo: pasajes largos también caben. Pruebas nuevas: timagen.py (d, v, i) y treac.py. tmejoras.py ya no sirve (usa páginas zz_ de una propuesta vieja). Video probado: 1080x1350, 6,5 s, mp4.

- 28 dic 14:25 (v553): CAMBIO DE DIRECCIÓN HECHO, adelantado por orden de Sebastián (ya no habrá aviso de Año Nuevo). MU_YA ya no depende de la fecha: en github.io quien llega sin datos pasa solo a https://bibliamultiversion.pages.dev/ y quien ya la usaba ve el botón para llevarse sus cosas. El enlace viejo se queda vivo SIEMPRE (es la puerta de quienes lo reciban reenviado). FALTA: Site URL de OneSignal → https://bibliamultiversion.pages.dev (sin eso no se activan avisos en la nueva), reglas v2 de Firestore (nreacn), y probar en vivo. Chrome del PC no conectado a las 14:15.

- 28 dic 14:45 (v554): integradas 279 escenas de n5 (Génesis, algo de Éxodo y Hechos, Juan, Lucas, Marcos, Mateo), todas miradas en hojas y sin salto (costura.py). También en biblia-escenas. La copia de revisión sigue en ramas salida-n5; las que n5 suba DESPUÉS de las 14:25 faltan por integrar (comparar con RENUEVA en sw.js). Hojas: /tmp/hojas5.py = hojas_nuevas.py con N en la carpeta bajada.

- 28 dic 14:40 2 CRÓNICAS: Sebastián pega capítulos en el chat. Guardar en b3/cr2/<cap>.txt (sin los títulos de sección) y correr `python3 cr2/compara.py <cap>` y luego con «pon». Hecho: cap 2 (2:2 decía 3.500, son 3.600; 2:7 faltaba «en»). El cap 2 estaba casi igual al suyo: el archivo NO es tan malo como se pensó. Se publica con la próxima versión.

- 28 dic 14:48: OneSignal: Site URL ya es https://bibliamultiversion.pages.dev (guardado y comprobado). pages.dev sirve v554 en vivo y OneSignal carga ahí. Migración COMPLETA. Falta solo que alguien active avisos en un teléfono real desde la dirección nueva. 2 Crónicas: Sebastián pega los capítulos; no copiar el libro de sitios web.

- 28 dic 14:55 (v555) 2 CRÓNICAS revisado entero SIN copiarlo de la web: cr2/cruza.py (cifras y largo contra RVG, LBLA, NBLH y RVC) y cr2/nombres.py (nombres y puntuación). Corregidos: 2:2 y 2:7 (texto que pegó Sebastián), 10:16 «No tenemos herencia», 11:19 Jeús y Semarías, 16:1-6 Ramá, 25:1 Joadán, 31:15 Miniamín (decía Benjamín). Todas las cifras calzan ya. Sebastián pidió sacarlo de una página: se le dijo que no. Lo que estas pruebas NO ven: una palabra cambiada por un sinónimo.

- 28 dic 15:20: PRESENTACION OBISPO: artifact Slides 915def1d-8d02-4f81-97b6-af8eb44440fa (17 laminas, notas del orador), PDF /home/claude/salida/reunion-obispo-biblia-2027-01-05.pdf; propuestas UX e icono en artifact a7e91443-80e7-4490-beac-cc25c17e78b9 (ESPERA que elija A/B/C y si aplica las 5 mejoras). Cierre app antigua programado 2 ene 10:00; recordatorio reunion 5 ene 8:05.

- 28 dic 15:35 (v556): 43 escenas integradas (3 que quedaban de n5, 40 de n6), miradas en hojas y sin salto. n5 termino con 282; su maquina 6 fallo. n6 (52317907159) sigue; lo que falta se trae comparando el hash de las ramas salida-n5/n6 con img/esc.

- 28 dic 16:40 (v557): Inicio nuevo (js/inicio2.py, prueba pruebas/tinicio.py): versiculo, devocional, seguir leyendo, album (solo hasta el 31 dic; Josue pasa al 31), avisos en una barra (nuevo = sin abrir y de los ultimos 30 dias: sube con borde dorado; leido: baja). Leer: Acerca de y Personajes como botones junto a Escuchar. Bienvenida sin edad. Titulo Inicio si no hay nombre. PENDIENTE elegir: seguir leyendo al lado en PC y tablet horizontal, icono A ligero.

- 28 dic 16:50 (v558): «Te escucho» quedaba detrás del buscador flotante: ahora encima y sin abrir teclado. «Lo que cree nuestra iglesia» en diccionario, buscador flotante y Buscar (js/voz_cree.py; campo i en diccionario.json apunta a doctrina_idp.json o CREE; prueba pruebas/tvozcree.py). PANEL LATERAL: aprobado solo para PC; en tablet mostrar propuesta y esperar.

- 28 dic 17:00 (v559): PANEL LATERAL también en tablet horizontal (elegido por Sebastián 16:36; js/pc.css, >=1000 px táctil horizontal; prueba pruebas/tpanel.py). En vertical y celular sigue el menú abajo. Animación al abrir: DEJAR LA DE HOY. RV1909: preguntó por qué; no agregar sin su sí. SIN RESPUESTA: seguir leyendo al lado, planes en tarjetas, favoritos junto a resaltados (artifact a7e91443), menú Más A/B/C.

## v560 (28 dic)
- Reina-Valera 1909 (dominio público) agregada como versión 16 (13 en español); sale en Usar sin internet. Generador rv1909.py, prueba pruebas/trv09.py.
- Inicio en tablet y computador: planes en tarjetas (2 columnas en vertical, 4 en horizontal y computador) y Favoritos junto a Resaltados (.fv-2/.fv-b).
- Tablet horizontal y computador: Sigue leyendo, álbum y avisos al lado del versículo (.ld).
- Tablet horizontal: Sebastián eligió el menú ABAJO; el panel al costado queda solo para computador. Juegos usa más ancho.

## v561 (28 dic, tarde)
- 128 escenas de la corrida n6. Terminadas 483 de 1.635. Para saber qué falta integrar, comparar con el repo biblia-escenas y no solo con el sitio (n5 está allá).
- REHACER: exodo4v27c, genes18v22c, mateo27v27c; juece6v33c (el vellón debe ser una lana en el suelo, no una oveja viva), danie10c (quitar al hombre del río; los demás huyeron), 2samu4c (la nodriza debe huir con el niño en brazos). No pasan la costura: hecho10v1c, hecho13v44c, hecho19v23c, hecho22v1c, hecho5v12c, mateo16v21c.

## v562 (28 dic): buscador de historias
- pasajes.json p[9] = palabras que más se repiten en cada pasaje (mkpas.py), pesa 3,8. «Faraón carros» lleva a Éxodo 14. «pez» ya no se confunde con «pecado». Prueba: pruebas/tbusca.py (50+ búsquedas).

## v563 (28 dic, noche)
- exodo14c nueva (guion.py): Faraón y sus carros dorados alcanzan a Israel junto al mar. exodo14v15c usa la escena del mar abierto (copia de marrojo3). PENDIENTE: 14:23-31 muestra la misma del mar abierto; hacerle una propia (las aguas vuelven sobre los carros).
- Para una escena propia: función en guion.py, rp3.py 26 k:dn con PASEA=1, anim3.py k:dn, touch fin/k.{d,n}.a, armac.py con su línea de gu_. NO borrar líneas de cola.txt (cambia el reparto entre máquinas).

## v564 (28 dic, noche)
- 177 escenas de n6 y n7 (terminadas 674 de 1.635).
- REHACER también: 1samu17c (David debe ser joven y llevar la honda), juece16v4c (Sansón salió anciano y canoso), 2samu6v1c (el arca va en carro con bueyes, sobra el caballo), 1samu19c (David baja por la ventana), juece9v42c (Abimelec debe caer junto a la torre).
- corcel.py: caballo nuevo con pelaje, arneses y movimiento, y carro_real(). ex14.py + an14.py fabrican Éxodo 14 en capas con polvo. Pendiente: usar corcel en todas las escenas con caballos y mejorar asno y buey.

## v565 (28 dic, noche)
- Éxodo 14:1-14 renovado: caballos corcel.py, carros de oro labrado, huellas, polvo (ex14.py por etapas: final, pases, capab, capaa, capaf; an14.py arma el video). Ojo con la memoria: 8 GB, una etapa por proceso.

## v566 (28 dic, noche)
- Éxodo 14:5-9: escena nueva al galope (galope14.py, clave exodo14v5c) con sonido «q» de carros al galope sincronizado.
- Historia y arqueología: línea de tiempo nueva, una etapa por pantalla (HT en index.html). Avanza sola (11 s o más según el texto), se detiene al tocar, al escuchar y con el botón de pausa. Pestañas con iconos.

## v567 (28 dic, noche)
- Sala de la iglesia: aviso de quién contesta (slQuien), nombres con marca al contestar, «Jugar también / Solo dirigir» (en teléfono parte en «Jugar también»), y la escena también se ve en el teléfono de quien juega. Prueba: pruebas/tsala2.py.

## v568 (28 dic, noche)
- Corregido: la sincronización de sermones (sermonSync) dibujaba «Mis sermones» encima de cualquier sección abierta. Ahora solo refresca si ya se está ahí. Prueba: pruebas/tsync.py.

## v569 (28 dic, noche)
- Genealogías: árbol con retratos (AG en index.html; rostros en img/gen, retratos.py). Una línea a la vez. Prueba: pruebas/tgen.py. Corregidas fichas de personas con el mismo nombre (Jacob y José de Mateo 1, Simeón hijo de Lea).

## Para 2027 (pedido de Sebastián, 29 dic)
- Correo de soporte para consultas generales o peticiones: soporte@emabel.cl (decidido). Crearlo como alias gratis de sebastian@emabel.cl; ponerlo en la app solo cuando reciba correos.
- Colección por niveles: nivel 1, más personajes; nivel 2, completar objetos preciosos; nivel 3, grandes milagros con efectos y mini video de cada uno (idea por conversar). Se desarrolla DESPUÉS de la presentación del 5 de enero; todo gratis.

## v570 (29 dic)
- Historia y arqueología: cada pestaña con su diseño. Judaísmo (años, grupos con rostro, lugares), Hallazgos (museo con pieza del día y salas), Cuadros (rostros en los cuadrantes), Evidencias (dato grande). Clases mz-, xa-, jd-, ev-, cq-. Prueba: pruebas/thist.py. Ojo: MU y muHtml ya existían en Inicio.

## v572 (29 dic, mañana)
- 540 escenas integradas de las corridas n5 a n8 (544 revisadas en hojas de día y de noche, y comparadas con la versión publicada). Terminadas 1.202 de 1.635 de la cola; ya rehechas también las 66 con animales nuevos.
- No integradas: deute5v22c (salta al repetir), 2samu6v1c y 1cron13v1c (el arca debe ir sobre el carro nuevo tirado por bueyes, sin caballo), 2reye2c (perdió el carro de fuego y los caballos: rehacer con corcel).
- Ojo: escenas con animales viejos que no estaban en cola_anim.txt: nehem13v15c nehem2c 2reye10c 2reye17c 1reye22v29c 1reye18v1c esdra2c 2cron26v1c 1cron12c 1cron12v23c 1cron21v18c ezequ39c 2samu10c. Mejorar cuando termine la cola.
- Por mejorar en contenido (se ven bien, pero falta detalle): 1reye12v25c (becerros de oro), 1samu17v12c (David más joven), 2cron6v12c (Salomón de rodillas), apoca6v1c (el ala tapa al jinete rojo).
- Herramientas: /tmp/hojas9.py (hojas), /tmp/dif.py (compara con lo publicado).

## v573 (29 dic, 10:30): escenas corregidas a mano
- En línea: 2reye2c (carro y caballos de fuego, Elías sube; cosa «carrofuego») y 9 apartadas por el salto: genes18v22c mateo27v27c hecho10v1c hecho13v44c hecho19v23c hecho22v1c hecho5v12c, y mateo16v21c deute5v22c suavizadas con pruebas/lazo.py.
- Guion corregido y probado en baja calidad; se fabrican en la nube (cola_anim.txt, marca #b1, corrida 52534637587 (la de la hora programada reemplazó a la que pedí a mano), después de la de la mañana): 2samu6v1c 1cron13v1c (arca en carro de bueyes, «arcabueyes») 1samu17c (David joven con honda, pose «honda») juece16v4c 1samu19c («ventana») juece9v42c («torre», «molino») juece6v33c («vellon») danie10c 2samu4c exodo4v27c.
- OJO al integrar esas 10: cambió el decorado, así que DESPUÉS de copiar los videos correr «python3 capa.py k k...» (rehace luces, llamas y globos con out/k_d.json y out/k_n.json, que ya están) y mirar con «python3 pruebas/capav.py salida.jpg k k...» antes de publicar.

## v574 (29 dic): noticias que no cargaban (Génesis)
- Si la sesión anónima guardada ya no existe, rkToken crea otra (rkNueva); antes quedaba bloqueado para siempre. Noticias: muestra las últimas guardadas si falla, botón «Intentar de nuevo», dato del error y, si la señal es lenta, aparecen solas al llegar. Prueba: pruebas/tnoti.py.

## v575 (29 dic): 2 Reyes 2 al galope
- carrofuego.py: fondo con Eliseo (CARROFUEGO=sin rp3.py), 48 cuadros del carro con transparencia, llamas y chispas en el armado (post de anim3). Sonido «qfv». OJO: la nube también fabrica 2reye2c#b1 (versión quieta): NO integrarla.

## v576 (29 dic): buscador flotante movible
- #flP se arrastra (dedo o mouse), guarda el lugar en flSitio como fracción de la pantalla, vuelve a casa si se suelta donde estaba, y se esconde mientras se escribe (html.fl-w). En PC sale de la barra de arriba. Prueba: pruebas/tflot.py.

- v577: las escenas corregidas llegan de inmediato. sw.js pide las escenas con cache "no-cache"; antes el navegador devolvía hasta 7 días la copia antigua. Prueba: pruebas/tcache.py.

- v578: tablero de presentar: el texto largo se reparte en pantallas completas (presCortar; «parte 2 de 5»); antes el comienzo quedaba cortado arriba. PDF y PowerPoint también se reparten (presLargas). Un sermón importado ya no recibe contexto, propósito ni oración del estudio de la app; aplicación y conclusión van separadas. Prueba: pruebas/timpserm.py con Word reales.
- v579: fondos del tablero renombrados pq-* (chocaban con .pt-* de un juego; el oscuro, claro, crema y negro salían desarmados).

- v580: Resumen de la Biblia = estante (elegido por Sebastián, propuesta 1): rsSaca, .el-*; portada y escenas del bosquejo en resumen.json (e, ei). Genealogías: todos los nombres abren su descripción (genealogias.json «fichas», GENF; clave «5:Jacob» cuando es otra persona con el mismo nombre). Prueba: pruebas/testante.py.
- PARA 2027 (idea de Sebastián, 29 dic; no antes de la reunión del 5 de enero): dos ventanas de trabajo dentro de la misma app en tablet y PC (ej.: Biblia a la izquierda y sermón, estudio o diccionario a la derecha), con divisor movible. Mostrar propuestas antes de desarrollar.

- v581: Historia en alta calidad (img/ht/*.webp 2400x960, hd.py + workflow hd.yml; hdPon cambia la liviana por la grande). Retrato en las fichas de personaje (#fiC, fichaCara). Noticias: un corte de conexión ya no pide el código otra vez (ntYo, NT.err). Pruebas: tcodigo.py, tcara.py. FALTA: img/ht/abramcamino3 (rama salida-hd-abramcamino3); mientras tanto usa la normal.

## 29 dic noche: propuestas enviadas (esperan su elección, NO desarrollar antes)
- Dos ventanas: video de muestra enviado (propuestas29/film.py). Idea para 2027.
- Panel izquierdo PC y tablet: 1 por grupos, 2 barra angosta, 3 panel con imagen (en tablet el menú sigue abajo). Las tres con accesos editables (máx. 8, orden, volver a los de siempre). Fuente: propuestas29/panel.html.

- v582: saludo de avisos en español (welcomeNotification en O.init; antes salía «Thanks for subscribing!»). Historia: abramcamino3 en alta calidad; ya están las 13.
- ELEGIDO por Sebastián (29 dic, 22:33): panel izquierdo propuesta 1 (por grupos) para PC y propuesta 2 (barra angosta, a la izquierda) para TABLET horizontal, las dos con accesos editables (máx. 8, orden, volver a los de siempre; guardar y respaldar). Esto reemplaza la regla «en tablet el menú va abajo». Hacer el domingo 3 de enero después de las 16:00 (recarga), publicar antes del martes 5. Modelo: propuestas29/panel.html.
- Dos ventanas: le encantó; APROBADO para 2027, después de la reunión. Modelo: propuestas29/mock.html y film.py.
- PEDIDO (29 dic, 23:03), hacer el domingo 3 junto con el panel: teclado en PC. Flechas para mover dentro de los juegos (Jonás, Carretera, Carrera y los demás que se muevan; en los de tarjetas u opciones, moverse y Enter para elegir), Esc = atrás en juegos y en toda la app (cierra primero ventana u hoja abierta), flechas para avanzar y retroceder capítulo o pantalla. Que no actúe mientras se escribe ni mueva la página durante el juego. Probar juego por juego.

## v583 (30 dic): 406 escenas nuevas
- Integradas las corridas n9 y n11 (incluye 9 de las 10 corregidas a mano: arca en carro de bueyes, ventana de Mical, vellón, piedra de molino, etc.; capa.py y capav.py hechos). OJO: al listar ramas, salida-n11 queda antes que n2; usar sort -V.
- Falta: 1samu17c (David con honda; falló en la nube porque no tenía lib/correj.blend; ya subido a libnueva y encolada como #c1), 1cron24c (salto leve al repetir: suavizar con pruebas/lazo.py), 2reye2c NO (la buena es la publicada).
- Por mejorar después del domingo: numer7v1c dice bueyes y salen caballos.
- 35 escenas de una persona orando o leyendo (salmo55c, job23c, etc.) la nube las marca IGUAL porque la pose es quieta: miradas el 30 dic, se ven bien y ya tienen ambiente en movimiento; se quedan como están.

## v584 (30 dic, mediodía): 20 escenas más
- Incluye 1samu17c (David con la honda) y 1cron24c suavizada. Quedan por fabricar o revisar el domingo: numer35c, prove30v18c, sofon2c (ver salida-n14-1).

## v585 (30 dic, tarde): últimas 6 escenas. Cola de 1.635 terminada.
- Por mejorar después del 5 de enero: prove30v18c nombra hormigas y conejos y no se ven; numer7v1c dice bueyes y salen caballos.
- PENDIENTE (Sebastián, 30 dic 19:06): 1samu17c, David y Goliat, «se ve muy burda, hay que pulir demasiado». Rehacer por completo, para después (no antes de la reunión salvo que lo pida): postura natural de David al correr, honda creíble girando, Goliat de estatura mucho mayor (1 S 17:4) con lanza y armadura detallada, cuerpos y rostros mejor hechos, valle de Ela con los dos ejércitos, luz de cine. Mostrarle una muestra antes de publicar.
- 31 dic: Sebastián confirma: Jorge Pacheco de acuerdo en aparecer (lámina 12); la voz del video le gusta (4K hecho con voz masculina, reenviado); Génesis ya ve las Noticias.

## v586 (31 dic, noche)
- Noticias: los enlaces cortos de Facebook (share/, fb.watch) ya no muestran «Video no disponible»: botón «Ver el video en Facebook». Etiquetas legibles en modo noche.

## v587 (2 ene): app antigua cerrada
- github.io redirige siempre a pages.dev; con datos, los lleva solos la primera vez (marca muIdo); `github.io/biblia/?traer` repite el traspaso. Prueba: pruebas/tcierre.py. NO borrar el repo.
