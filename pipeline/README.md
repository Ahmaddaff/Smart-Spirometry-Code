# Analysis Pipeline

Turns raw `t_ms,flow_lps,volume_l` CSV maneuvers into spirometry metrics.

## Usage

```bash
python pipeline/cli.py data/readings/spiro_1.csv --json
python pipeline/cli.py data/readings/spiro_1.csv --plot
```

## Metrics

- **FVC** — max recorded volume during the maneuver
- **FEV1** — max volume reached within the first 1.0 s
- **PEF** — peak expiratory flow
- **FEV1/FVC** — ratio expressed as a percentage

## Quality checks

Maneuvers shorter than 1 s, with impossible volume, or with non-monotonic
volume drop are flagged rather than silently accepted.
