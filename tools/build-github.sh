#!/usr/bin/env bash
# Prepara github/site/ (lo que se sube al repo catalunya-mini4wd.github.io). Uso: tools/build-github.sh [APK]
set -euo pipefail
cd "$(dirname "$0")/.."
M4_LSR=lsr.html python3 tools/build.py
S=site; rm -rf "$S"; mkdir -p "$S"
cp web/index.html web/sw.js web/manifest.json web/icon-192.png web/icon-512.png web/privacidad.html "$S/"
touch "$S/.nojekyll"
APK=${1:-catalunya-mini4wd.apk}; [ -f "$APK" ] && cp "$APK" "$S/catalunya-mini4wd.apk" || echo "Aviso: sin APK"
python3 tools/build.py   # web/index.html vuelve a quedar sin rutas de web (para el APK)
echo "OK: $S"
