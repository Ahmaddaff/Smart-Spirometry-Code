# Desain Integrasi FHIR & Ekspor Data

Pemetaan LOINC, resource Observation FHIR, ekspor CSV/JSON, dan payload webhook.

## Prinsip

- Fungsi murni tanpa efek samping agar mudah diuji secara deterministik.
- Implementasi ganda (Python & JavaScript) untuk validasi silang.
- Satuan mengikuti ATS/ERS: volume liter, aliran L/s, waktu ms/detik.
