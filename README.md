# Smart Spirometry

Low-cost, open-source **IoT spirometer** for respiratory function monitoring.
Combines an ESP32 + differential pressure sensor, a Python analysis pipeline,
and a responsive web dashboard to estimate standard spirometry metrics
(**FEV1**, **FVC**, **PEF**, **FEV1/FVC ratio**) at home or in a clinic.

> Educational / prototyping project. Not a certified medical device.

## Ringkasan Proyek (5W1H)

| Aspek | Keterangan |
|---|---|
| **What (Apa)** | Spirometer IoT open-source berbiaya rendah untuk memantau fungsi pernapasan dan mengestimasi metrik spirometri standar (FEV1, FVC, PEF, rasio FEV1/FVC). |
| **Why (Kenapa)** | Skrining awal kapasitas paru selama ini bergantung pada alat medis mahal yang sulit dijangkau di rumah atau klinik kecil; proyek ini menyediakan alternatif prototipe murah dan terbuka untuk edukasi serta riset. |
| **Who (Siapa)** | Ahmad Dafanda Abdullah (Universitas Amikom Purwokerto) untuk peneliti, mahasiswa, dan pengguna umum; bersifat edukasi/prototipe, BUKAN alat diagnosis medis tersertifikasi. |
| **When (Kapan)** | Dibuat 22 Desember 2026 sebagai repositori inti arsitektur Smart Spirometry. |
| **Where (Di mana)** | Universitas Amikom Purwokerto; perangkat dirakit lokal, data diproses lewat API & pipeline Python lalu ditampilkan di dashboard web. |
| **How (Bagaimana / Mekanisme)** | Alur: sensor tekanan diferensial -> firmware ESP32 Arduino (`firmware/`, kalibrasi, penyimpanan SD card, telemetri WiFi/HTTP) -> API ingest Node/Express (`api/`) -> pipeline Python (`pipeline/`) untuk ekstraksi fitur spirometri -> dashboard web statis (`dashboard/`) dengan grafik flow/volume interaktif. `hardware/` memuat BOM & wiring, `docs/` memuat catatan kalibrasi & API. Lisensi MIT. |

**Status hosting:** belum ada link live yang terverifikasi.

---

## Architecture

```
[Pressure Sensor] -> [ESP32 Firmware] --WiFi/HTTP--> [Ingest API]
                            |                              |
                         [SD Card]                    [Python Pipeline]
                                                           |
                                                     [Web Dashboard]
```

## Repository layout

| Directory | Purpose |
| --- | --- |
| `firmware/` | ESP32 Arduino firmware (sensor, calibration, storage, telemetry) |
| `pipeline/` | Python ingestion & spirometry feature extraction |
| `dashboard/` | Static web dashboard with interactive flow/volume charts |
| `api/` | Lightweight Node/Express ingestion server |
| `docs/` | Hardware, calibration, architecture and API notes |
| `hardware/` | Bill of materials and wiring notes |

## Quick start

1. Assemble the hardware per [`docs/HARDWARE.md`](docs/HARDWARE.md).
2. Flash `firmware/spirometry_esp32/spirometry_esp32.ino` with Arduino IDE / PlatformIO.
3. Run the ingest API: `cd api && npm install && npm start`.
4. Open `dashboard/index.html` (or serve it with `python -m http.server`).

## Metrics

- **FVC** — Forced Vital Capacity (L)
- **FEV1** — Forced Expiratory Volume in 1 second (L)
- **PEF** — Peak Expiratory Flow (L/s)
- **FEV1/FVC** — Obstructive vs restrictive screening ratio

## License

MIT — see [LICENSE](LICENSE).
