# UjiCoba — Keylogger + Screen Capture (Stabil + CLI)

- Package: com.ujicoba
- Label: UjiCoba
- C2: http://192.168.1.3:8080

## Build
Push ke GitHub -> Actions -> download `ujicoba-apk`.

## Jalankan C2
    python3 c2.py

## Uji
1. Install APK (uninstall dulu yang lama)
2. Buka app -> allow notifikasi
3. Klik "1. Test Koneksi C2" -> cek C2 log
4. Klik "2. Mulai Screen Capture" -> Start now
5. Klik "3. Buka Accessibility Settings" -> aktifkan "UjiCoba"
6. Di prompt `c2 >`:
   - `devices` -> cek device ONLINE
   - `screenshot` -> 1x frame
   - `stream_start` / `stream_stop`
   - `keylog_start` / `keylog_stop`
   - `tap 500 1000`
