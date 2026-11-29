# Contributing

Contributions are welcome — especially calibration data, sensor driver ports,
and clinical validation feedback.

## Workflow

1. Fork the repo and create a feature branch.
2. Keep changes focused (one concern per PR).
3. For firmware changes, note the ESP32 board and sensor used.
4. For pipeline changes, add or update a unit test under `pipeline/tests/`.
5. Never commit real patient data; use synthetic fixtures only.

## Coding style

- C++: 2-space indent, `snake_case` functions, `CamelCase` classes.
- Python: PEP 8, type hints on public functions.
- JS: ES modules, semicolons optional but consistent.

## Ethics

This is a research/prototyping tool. Do not represent it as a certified
medical device or use it for clinical decisions without regulatory approval.
