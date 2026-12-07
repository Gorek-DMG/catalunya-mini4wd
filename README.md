# Catalunya Mini 4WD

App gratuïta de la comunitat de Mini 4WD de Catalunya: editor de pistes, tornejos, garatge, consells i club.

- **iPhone / web:** https://gorek-dmg.github.io/catalunya-mini4wd — a Safari, Comparteix → «Afegeix a pantalla inicial».
- **Android:** [descarregar APK](https://gorek-dmg.github.io/catalunya-mini4wd/catalunya-mini4wd.apk) (les versions noves s'instal·len a sobre).
- [Privadesa](https://gorek-dmg.github.io/catalunya-mini4wd/privacidad.html)

App de la comunitat, no afiliada a Tamiya. Mini 4WD és una marca de Tamiya Inc.

## Codi
- `src/` app (HTML/CSS/JS) · `tools/build.py` la uneix a `web/index.html`
- `android/` embolcall WebView · `tools/build-apk.sh` (necessita la signatura, que **no** és al repositori)
- `tools/build-github.sh` regenera `site/` (el que publica GitHub Pages) · `cloudflare/` alternativa amb Worker
- `test/` proves amb Playwright · detalls a [DESARROLLO.md](DESARROLLO.md)
