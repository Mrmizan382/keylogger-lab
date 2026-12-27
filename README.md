# Keylogger Lab (AccessibilityService)

Untuk pengujian anti-malware pada perangkat/lab yang dikontrol sendiri.

## Build APK (GitHub Actions)
1. Push repo ke GitHub
2. Tab Actions -> Build APK
3. Download artifact `keylogger-lab-apk`

## Build lokal
    gradle wrapper --gradle-version 8.7
    ./gradlew assembleDebug

Output: app/build/outputs/apk/debug/app-debug.apk

## Jalankan C2 uji
    python3 c2.py

## Uji
1. Install APK di perangkat lab
2. Buka app -> diarahkan ke Accessibility Settings -> aktifkan LabKeylogger
3. Ketik di app lain -> cek log di c2.py

## Signing release (opsional)
    zipalign -v 4 app-debug.apk aligned.apk
    apksigner sign --ks test.jks --ks-key-alias test-key \
      --ks-pass pass:pass123 --key-pass pass:pass123 \
      --out final.apk aligned.apk
