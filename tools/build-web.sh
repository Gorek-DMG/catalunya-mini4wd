#!/usr/bin/env bash
# Prepara la carpeta dist/ para subir a Cloudflare Pages (arrastrar la carpeta en el panel).
# Uso: M4_PROXY=https://m4wd.TUSUBDOMINIO.workers.dev tools/build-web.sh  [ruta del APK]
set -euo pipefail
cd "$(dirname "$0")/.."
: "${M4_PROXY:?pon M4_PROXY=URL del Worker (ver cloudflare/LEEME.md)}"
M4_PROXY="$M4_PROXY" python3 tools/build.py
rm -rf dist && mkdir dist && cp web/index.html web/sw.js web/manifest.json web/icon-192.png web/icon-512.png web/privacidad.html dist/
APK=${1:-catalunya-mini4wd.apk}; [ -f "$APK" ] && cp "$APK" dist/catalunya-mini4wd.apk || echo "Aviso: sin APK en dist/"
printf '/sw.js\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n/catalunya-mini4wd.apk\n  Content-Type: application/vnd.android.package-archive\n  Content-Disposition: attachment; filename="catalunya-mini4wd.apk"\n' > dist/_headers
python3 tools/build.py   # deja web/index.html sin el proxy (para el APK)
echo "OK: dist/ lista para subir"
