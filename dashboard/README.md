# Web Dashboard

Zero-build static dashboard (`index.html` + vanilla JS + canvas charts).

## Run

```bash
cd dashboard
python -m http.server 8080
# open http://localhost:8080
```

When the ingest API is reachable it loads live readings; otherwise it falls
back to `sample-data.json` so the UI is always demonstrable offline.

## Files

- `index.html` — layout
- `styles.css` — teal theme, responsive grid
- `charts.js` — flow-volume and volume-time canvas charts
- `api.js` — fetch + offline fallback
- `interpretation.js` — FEV1/FVC educational label
- `history.js` — list of past maneuvers
- `app.js` — bootstrap
