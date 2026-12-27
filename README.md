# UjiCoba — Keylogger Lab (AccessibilityService)

Untuk pengujian anti-malware di perangkat/lab yang dikontrol sendiri.

- Package: com.ujicoba
- Label: UjiCoba
- C2: http://192.168.1.3:8080

## Build via GitHub Actions
1. Push repo ke GitHub
2. Tab Actions -> Build APK
3. Download artifact `ujicoba-apk`

## Jalankan C2
    python3 c2.py

## Uji
1. Install APK di perangkat lab
2. Buka app -> diarahkan ke Accessibility Settings -> aktifkan "UjiCoba"
3. Ketik di app lain -> cek log di c2.py
