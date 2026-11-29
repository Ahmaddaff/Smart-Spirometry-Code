# System Architecture

## Data flow

1. **Sensing** — A differential pressure transducer measures the pressure drop
   across a calibrated orifice mouthpiece at ~100 Hz.
2. **Acquisition** — ESP32 samples the sensor over I2C, converts pressure to
   volumetric flow using the orifice calibration curve, and integrates flow
   over time to obtain volume.
3. **Buffering** — Each maneuver (one forced expiration) is buffered in RAM
   and mirrored to a microSD card as CSV so no sample is lost if WiFi drops.
4. **Transport** — On completion, the device POSTs the maneuver JSON to the
   ingest API over WiFi; failures retry with exponential backoff.
5. **Analysis** — The Python pipeline computes FEV1, FVC, PEF, and FEV1/FVC
   from the flow-volume curve after quality checks.
6. **Presentation** — The dashboard renders flow-volume and volume-time
   loops and stores results locally for trend comparison.

## Design principles

- **Offline-first**: SD card is authoritative; network is best-effort.
- **Deterministic sampling**: fixed-timer interrupt keeps dt constant.
- **Calibration-driven**: sensor zero and orifice gain are explicit constants.
- **Open formats**: CSV + JSON, no proprietary blobs.
