# Testing

## Python pipeline

```bash
python -m pytest pipeline/tests -q
```

Tests cover CSV parsing, metric computation (FEV1, FVC, PEF, ratio), and
quality control flags. All fixtures are synthetic — no patient data.

## Dashboard

Serve `dashboard/` and open in a browser. With the API offline, the dashboard
loads `sample-data.json` and renders both charts plus the metric cards.

## API

```bash
cd api && npm start
curl http://localhost:3000/api/health
curl -X POST http://localhost:3000/api/readings \
  -H 'Content-Type: application/json' \
  -d '{"deviceId":"SPIRO-TEST","fev1_l":3.4,"fvc_l":4.2}'
```
