# Smart Spirometry

Low-cost, open-source **IoT spirometer** for respiratory function monitoring.
Combines an ESP32 + differential pressure sensor, a Python analysis pipeline,
and a responsive web dashboard to estimate standard spirometry metrics
(**FEV1**, **FVC**, **PEF**, **FEV1/FVC ratio**) at home or in a clinic.

> Educational / prototyping project. Not a certified medical device.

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
