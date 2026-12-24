# Smart Spirometry — Kode Hardware (ESP8266)

**Firmware produksi terbaru untuk NodeMCU ESP8266 (ESP-12E)** pada proyek Smart Spirometry / BreatheSync, Universitas Amikom Purwokerto.

Repositori ini **khusus menyimpan kode perangkat keras (firmware)**. Dashboard, profile, dan uji tiupan ada di repositori terpisah dalam topic `smartspirometry`:

| Repo | Peran |
|---|---|
| **Smart-Spirometry-Code** (ini) | Firmware ESP8266 yang ditanam di alat |
| Smart-Spirometry-Dashboard | Dashboard web + API + diagnosa AI (`smart-spirometry-web.vercel.app`) |
| Smart-Spirometry-Profile | Company profile BreatheSync (`profilesmartspirometry.vercel.app`) |
| Smart-Spirometry-Uji-Tiup | Uji tiupan virtual tanpa alat (`breathesync-uji-tiup.vercel.app`) |

## File

- `esp8266_smart_spirometry.ino` — satu file sketch lengkap, siap di-flash ke NodeMCU ESP8266.

## Fitur firmware

1. **Heartbeat** tiap 8 detik ke `POST /api/device/heartbeat` agar indikator Device ON/OFF di dashboard akurat.
2. **Satu tiupan = satu `POST /api/data`** berisi PEF, FVC, FEV1, rasio FEV1/FVC, durasi, dan sampel kurva (volume–waktu + flow–volume loop), direkam tiap 200 ms.
3. **Kalibrasi sensor aliran air** berbasis Pulsa per Liter (PPL) + pengali PEF, disimpan permanen di EEPROM dan diatur lewat Serial Monitor (115200 baud): `PPL=260`, `PEF=11.00`, `CAL?`, `CALRESET`.
4. **LCD I2C (0x27, 16x2)** menampilkan status WiFi, animasi napas, dan 3 halaman hasil (zona/PEF, FVC/FEV1, rasio/pesan).
5. **LED zona**: Merah D8 / Kuning D7 / Hijau D6. Tombol D3 (FLASH) untuk reset tampilan.

## Konfigurasi sebelum flash

Ganti placeholder di bagian atas `esp8266_smart_spirometry.ino`:

```cpp
char ssid[] = "GANTI_DENGAN_NAMA_WIFI_ANDA";
char pass[] = "GANTI_DENGAN_PASSWORD_WIFI_ANDA";
const char* DEVICE_ID = "SPIRO-01";
```

Endpoint default mengarah ke `https://smart-spirometry-web.vercel.app/api/data` dan `/api/device/heartbeat`.

## Library yang dibutuhkan

`Wire`, `EEPROM`, `LiquidCrystal_I2C`, `ESP8266WiFi`, `ESP8266HTTPClient`, `ESP8266WebServer`, `WiFiClientSecure`. Core: `esp8266:esp8266@3.1.2` (board `nodemcuv2`).

> Pengukuran bersifat indikatif/edukasi, bukan pengganti diagnosis medis.
