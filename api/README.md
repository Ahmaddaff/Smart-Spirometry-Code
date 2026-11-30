# Ingest API

Minimal Express server accepting maneuver JSON from the ESP32.

```bash
cd api
npm install
npm start
```

## Endpoints

- `GET /api/health` -> `{ ok: true }`
- `GET /api/readings` -> array of stored maneuvers (latest 500)
- `POST /api/readings` -> body `{ deviceId, fev1_l, fvc_l, pef_lps, samples }`

Readings are persisted to `api/data/readings.json` (gitignored).
