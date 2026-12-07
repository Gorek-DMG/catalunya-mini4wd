#!/usr/bin/env bash
# Compila android/ -> catalunya-mini4wd.apk
# Requisitos (Ubuntu/Debian): sudo apt install openjdk-17-jdk aapt apksigner zipalign dalvik-exchange android-sdk-platform-23
# Uso: KS=ruta/catalunya-mini4wd.jks KS_PASS=contraseña tools/build-apk.sh
# Sube android:versionCode en android/AndroidManifest.xml en cada versión nueva.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/build.py
AJ=${ANDROID_JAR:-/usr/lib/android-sdk/platforms/android-23/android.jar}   # recursos (aapt)
# Java contra API 36 (Insets, borde a borde). Descárgalo una vez:
#   curl -L -o android-36.jar https://raw.githubusercontent.com/Reginer/aosp-android-jar/main/android-36/android.jar
CJ=${COMPILE_JAR:-android-36.jar}
B=android/build; rm -rf "$B"; mkdir -p "$B/classes" android/assets
cp web/index.html android/assets/index.html
javac --release 8 -Xlint:-options -cp "$CJ" -d "$B/classes" android/src/cat/mini4wd/app/*.java
dalvik-exchange --dex --output="$B/classes.dex" "$B/classes"
aapt package -f -M android/AndroidManifest.xml -S android/res -A android/assets -I "$AJ" -F "$B/unsigned.apk"
(cd "$B" && aapt add unsigned.apk classes.dex >/dev/null)
zipalign -f -p 4 "$B/unsigned.apk" "$B/aligned.apk"
apksigner sign --ks "${KS:?pon KS=ruta al .jks}" --ks-pass "pass:${KS_PASS:?pon KS_PASS}" --ks-key-alias club --out catalunya-mini4wd.apk "$B/aligned.apk"
apksigner verify catalunya-mini4wd.apk && echo "OK: catalunya-mini4wd.apk"
