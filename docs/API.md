# API Reference

## POST /api/readings

Upload a completed maneuver.

```json
{
  "deviceId": "SPIRO-ESP32-01",
  "fev1_l": 3.42,
  "fvc_l": 4.25,
  "pef_lps": 7.8,
  "fev1_fvc_pct": 80.5,
  "quality_ok": true,
  "samples": [{ "t_ms": 0, "flow_lps": 0, "volume_l": 0 }]
}
```

Response `201 { "ok": true, "entry": { ... } }`.

## GET /api/readings

Returns the most recent 500 maneuvers as a JSON array, newest last.
