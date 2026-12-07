# Publicar la web (iPhone) y el APK en Cloudflare — gratis y sin tu nombre

Todo se hace una sola vez, salvo el paso 4 (en cada versión nueva).

## 1. Cuenta
1. Crea un Gmail del club (por ejemplo `catalunyamini4wd@gmail.com`). Úsalo también para las hojas de Google de los campeonatos.
2. Regístrate en https://dash.cloudflare.com/sign-up con ese correo (plan **Free**). Cloudflare no tiene perfil público.

## 2. El «puente» (Worker) para el ranking y las hojas
1. Panel → **Workers & Pages** → **Create** → **Create Worker** → nombre: `m4wd` → **Deploy**.
2. Te pedirá un subdominio para tu cuenta: pon algo neutro, por ejemplo `catalunya-mini4wd`.
3. **Edit code** → borra lo que haya, pega el contenido de `cloudflare/worker.js` → **Deploy**.
4. Apunta la dirección: `https://m4wd.catalunya-mini4wd.workers.dev`
   (comprueba que `…/lsr` muestra la página de La Sally).

## 3. La web
1. Panel → **Workers & Pages** → **Create** → pestaña **Pages** → **Upload assets** (subir archivos).
2. Nombre del proyecto: `catalunya-mini4wd` → la web será `https://catalunya-mini4wd.pages.dev`.
3. Arrastra **el contenido de la carpeta `dist/`** (te la paso preparada en cada versión) → **Deploy**.

## 4. Cada versión nueva
Workers & Pages → `catalunya-mini4wd` → **Create deployment** → arrastra la nueva `dist/` → Deploy.
Los iPhone reciben la versión nueva al abrir la app con conexión; en Android se descarga el APK nuevo
de `https://catalunya-mini4wd.pages.dev/catalunya-mini4wd.apk` y se instala encima.

## Para generar dist/ tú mismo
`M4_PROXY=https://m4wd.catalunya-mini4wd.workers.dev tools/build-web.sh catalunya-mini4wd.apk`

Límites del plan gratuito: 100.000 peticiones/día al Worker y 500 publicaciones/mes en Pages. De sobra.
