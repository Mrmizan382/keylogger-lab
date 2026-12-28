# UjiCoba — Keylogger + Screen Capture

Untuk pengujian anti-malware di perangkat/lab yang dikontrol sendiri.

- Package: com.ujicoba
- Label: UjiCoba
- C2: http://192.168.1.3:4444

## Build via GitHub Actions
1. Push repo ke GitHub
2. Tab Actions -> Build APK
3. Download artifact `ujicoba-apk`

## Jalankan C2
    python3 c2.py

## Uji
1. Install APK di perangkat lab
2. Buka app -> allow notifikasi (Android 13+) -> klik "Mulai Screen Capture" -> Start now
3. Klik "Buka Accessibility Settings" -> aktifkan "UjiCoba"
4. Ketik di app lain -> cek log di c2.py
5. Frame layar tersimpan di `frames/`
