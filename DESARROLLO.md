# Catalunya Mini 4WD · v0.13.1

App del club (Android + web) creada por Gorek para la comunidad catalana: editor de pistas Japan Cup,
torneos con el reglamento del club, garaje, consejos por pista y club (próxima carrera + campeonato
leído de lasallyracing.es). Idiomas: ES / CA / IT. Sin servidores: todo se comparte por código o QR.

## Estructura
- `src/head.html` – estilos, fuentes embebidas (OFL: Russo One, Barlow, Barlow Condensed).
- `src/body.html` – estructura de pantallas (`__LOGO__` se sustituye al compilar).
- `src/app.js` – toda la lógica, por secciones (`/* ==== ... ==== */`): geometría y dibujo de piezas,
  editor, torneo, garaje, consejos, club, QR, idiomas.
- `src/lib/` – qrcode-generator (MIT) y jsQR (Apache-2.0), minificados.
- `web/` – versión compilada lista para GitHub Pages / instalar como PWA (también en iPhone con Safari › Añadir a pantalla de inicio).
- `android/` – envoltorio WebView (MainActivity.java): carga `assets/index.html`, puente `Native.fetch`
  para leer webs sin CORS, cámara para escanear QR y selector de archivos.
- `tools/` – `build.py` (src → web/index.html), `i18n.py` (regenera traducciones), `translations.py`
  (textos: clave = español, valor = (catalán, italiano)), `build-apk.sh`.
- `test/` – pruebas con Playwright (`pip install playwright && playwright install chromium`).

## Flujo de trabajo
1. Edita `src/`. Textos nuevos: envuélvelos en `T('texto en español')` y añádelos a `tools/translations.py`.
2. `python3 tools/i18n.py && python3 tools/build.py`
3. Prueba `web/index.html` en el navegador (modo móvil).
4. APK: `KS=… KS_PASS=… tools/build-apk.sh` (clave en `firma/`; sin ella no se pueden publicar actualizaciones encima de la app instalada).

## Medidas (cm)
Recta 54 · curva 45° con radio central 53,75 · carril 11,5 · ancho total 36 · cambio de carril 162 · bank 28 ·
salto 54 · ondulada 54. Calibrado con el Japan Cup Junior Circuit (óvalo ≈ 20 m en 3 vueltas) y Pimentoso (1 px = 1 cm).

## Imagen de la pista (v0.6)
Botón «Imagen» del editor: genera un PNG con cabecera del club, datos de la pista, el trazado y un QR con el código M4T
(se escanea desde Mis pistas › Importar). En Android usa `Native.shareImage` (menú de compartir, vía `ImageProvider`)
y `Native.saveImage` (Galería › Catalunya Mini 4WD, Android 10+). En la web usa `navigator.share` o descarga.
Sustituye a la antigua «Foto» de fondo para calcar.

## Editor
Toca una pieza para seleccionarla: barra con ◀ ▶ (moverla en la secuencia), Invertir (curva izq./der., cambio normal/espejo,
subida/bajada), Cambiar (la siguiente pieza de la paleta la sustituye) y ✕. Lo nuevo se inserta detrás de la seleccionada.
Admite horizontal: pista a la izquierda, paleta y botones a la derecha.

## Copia de seguridad
Botón de idioma (ES/CA/IT) › Copia de seguridad: exporta todo (`localStorage` m4b.*) a un .json que se comparte
(«Guardar en Drive») y se restaura eligiendo ese archivo. Sin cuenta de Google ni servidor.

## WebView
Solo carga `assets/index.html`; cualquier enlace externo se abre en el navegador. `Native.fetch` (solo GET https) sirve
para importar datos (lasallyracing.es, CSV, JSON). `Native.shareFile`/`saveImage` para compartir y guardar archivos.

## Firma
`firma/catalunya-mini4wd.jks` (alias `club`, contraseña en `firma/FIRMA-LEEME.txt`). No la subas a un repositorio público.
Compilar: `KS=firma/catalunya-mini4wd.jks KS_PASS=… tools/build-apk.sh`.

## Colores de piezas
Igualados a los assets de la web (1 px = 1 cm): puente y puente del cambio de carril verdes (sin sombra), bank azul; la ondulada va del color de la recta
(constante `SKIN` en `src/app.js`).

## v0.13.1
- Engranajes: nombre del color de cada código (`GNAME`), orden de más velocidad a más aceleración y guía velocidad/aceleración.

## v0.13
- Consejos › Comparativa de motores (sin conexión): datos de la ficha de Tamiya en `MOTOR_INFO`, filtrados por chasis
  (PRO = doble eje), gráfico velocidad/par en SVG y ficha de cada motor. No se usa la imagen de Tamiya.
- Consejos › Engranajes por chasis (sin conexión): tabla oficial de Tamiya «Grade-Up Parts Matching List» (09/2017) en
  `GEAR_TABLE` (relación, engranaje contador, engranaje recto, chasis, nota), corona del eje (`CROWN`) y piñones de 8T
  (`PIN_TXT`). Se puede compartir como imagen. Los puntos se leyeron del PDF detectando las celdas automáticamente.
- Corregido: el FM-A no es de doble eje (usa motores normales); `PRO` = MA, MS, VZ.
- Garaje › Lista de deseos: «¡Conoce nuevos coches!» abre las novedades Mini 4WD de tamiya.com.

## v0.12.2
- Ondulada, salto y puente cuentan como rectas al generar y al cerrar (`workInvOf` + `decorate`).
- Banks por parejas en rectas opuestas (sus 28 cm se compensan). Puentes para cruces en 8 (`crossings`).
- `overlaps` ya no da falsos choques con piezas cortas (mide la distancia a lo largo del recorrido).
- Cerrar pista: si no llega con vuestras piezas, dice cuáles faltarían y deja «Cerrar igualmente».

## v0.12.1
- Generador por tramos (`MACROS`: rectas de 1–4, curvas de 45°/90°, horquillas, eses, chicanes), hasta 2 cambios de
  carril en rectas largas, tipos Sencilla / Normal / Ambiciosa (usa casi todo el inventario). Puntuación (`trackScore`)
  que premia horquillas, cambios de sentido y rectas largas. El cierre (A*) ya cuenta el inventario mientras busca.

## v0.12
- Circuitos › ⋯ › Mis piezas: inventario por pieza física (`m4b.inv`; curva = L o R, cambio = X o Y, rampa = U o D).
  Avisa de las que faltan para la pista actual.
- Cerrar pista automáticamente (botón azul cuando está abierta): A* sobre rumbos de 45° (`closeTails`), exige volver
  al origen con rumbo 0, altura 0 y rotación de carriles; descarta colas que pisan la pista (`overlaps`) o que no caben
  en el inventario.
- Generar pistas: paseo aleatorio sin pisarse + cierre automático; tamaño pequeña/mediana/grande; cambia rectas por
  ondulada/salto si hay. No usa rampas ni puentes (pendiente).
- Torneo: botón azul de «siguiente paso» (0.11.1).

## v0.11
- Torneo: botón «Se salieron todos» en cada carrera (`win=-1`): cuenta como hecha y nadie suma victoria.
- Desempates explicados (plaza de final: el ganador va a la final y el resto a la semifinal; plaza de semifinal).
  La lógica ya era: desempate por el corte del top 3 y después por el del top 6.
- Torneos guardados (`m4b.history`, copia completa en `tour`): al finalizar, y también al pulsar «Nuevo torneo» o
  importar encima (sin terminar). Ver, reabrir, compartir y borrar. «Puntos acumulados» por categoría con los
  torneos terminados (15-12-10-8-6-4).
- Notas del B-MAX: saltos de línea, **negrita** y *cursiva* (0.10.1).

## v0.10 (feedback del club)
- Menú: Inicio · Circuitos · Torneos · Garaje · Consejos. La app se abre siempre en Inicio (antes «Club»).
- Inicio: próxima carrera, ranking de La Sally (B-MAX / Stock) y, debajo y solo si hay, campeonatos del club.
- Garaje en 4 apartados: Lista de deseos (con enlace a la Mini 4WD Wiki), Mi colección, Mis B-MAX (ficha completa:
  carrocería, chasis, motor, engranaje, neumáticos, ruedas, extras, rollers y mass dampers por parachoques, laterales,
  4 fotos) y B-MAX compartidos (importados). Fotos en IndexedDB (`m4wd/photos`, clave `id:slot`), incluidas en la copia;
  no viajan en el código M4B. Las fichas antiguas se migran solas (rollers/pesos pasan a Notas).
- Consejos: «Guía para principiantes» con las guías de lasallyracing.es.

## v0.9 (beta para el club)
- Ajustes (botón ⚙ de la cabecera): idioma, copia de seguridad, bienvenida, privacidad, acerca de.
- Bienvenida de 3 pasos la primera vez (con selector de idioma).
- Carrera: ✕ en la tarjeta la quita de tu móvil; «Soy organizador › Cancelar carrera para todos» genera un código
  de cancelación (`M4C {cancel:{name,date}}`). Una carrera quitada no vuelve aunque una hoja la siga trayendo.
- Editor: Deshacer · Borrar · Guardar · Mis pistas · ⋯ (compartir, imagen, ir al final, nueva).
- Consejos: tu coche favorito del Garaje aparece en la estimación.
- Android: targetSdk 36, borde a borde (márgenes de barras vía `--sat/--sab`, el teclado encoge el contenedor).
  Compilar Java contra `android-36.jar` (ver `tools/build-apk.sh`).
- Web/iPhone: `cloudflare/` (Worker puente + guía `LEEME.md`), `tools/build-web.sh` genera `dist/` con web + APK +
  `privacidad.html`. Avisos para instalar (iPhone: añadir a inicio; Android en navegador: descargar APK).

## Club (v0.6)
- **La Sally Racing** = campeonato principal. Se lee de lasallyracing.es (solo lectura); el organizador actualiza la web como siempre.
- **Próxima carrera** (solo una): Club › Soy organizador. Nombre, fecha, lugar, pista y para qué puntúa:
  La Sally (por defecto), otro campeonato del club (hoja de Google) o ninguno. Genera mensaje + código M4C + **cartel con QR**
  (imagen con la pista; se escanea con la cámara o con «QR desde una imagen» si llega por WhatsApp).
  Todos ven la pista, los consejos (Consejos › Próxima carrera) y el ranking. Al pasar la fecha (+12 h) o al finalizar el
  torneo, la carrera va a «Carreras anteriores» con el podio.
- **Campeonatos secundarios**: cada uno es una hoja de Google compartida «cualquiera con el enlace» (`export?format=csv`).
  Columnas Nombre, Puntos, Categoría, Equipo; una fila por piloto y carrera (se suman). Filas opcionales `#evento #fecha
  #lugar #pista #campeonato` cambian la próxima carrera para todos. Torneo › Resultado › «Copiar para la hoja» copia las
  filas (TSV) para pegarlas debajo.
- Datos en `localStorage` `m4b.club3` (`club2` de v0.5 se migra solo).

## Datos compartidos
Códigos `M4T.` (pista, texto legible), `M4O` torneo, `M4B` build, `M4C` club `{event,sec}` (JSON comprimido deflate-raw + base64url).
No contienen textos traducidos: son compatibles entre idiomas.

## Pendiente / ideas
Modo carrera con cuenta atrás · exportar a Excel ·
probar en móviles reales (lectura de lasallyracing.es y cámara).
