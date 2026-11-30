"""Quality control for spirometry maneuvers."""
from __future__ import annotations

from parser import Sample


def check_quality(samples: list[Sample]) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if len(samples) < 10:
        issues.append("too_few_samples")
    duration_s = (samples[-1].t_ms - samples[0].t_ms) / 1000.0 if samples else 0.0
    if duration_s < 1.0:
        issues.append("duration_below_1s")
    if duration_s > 15.0:
        issues.append("duration_above_15s")
    max_vol = max((s.volume_l for s in samples), default=0.0)
    if max_vol <= 0.0 or max_vol > 12.0:
        issues.append("implausible_volume")
    max_flow = max((abs(s.flow_lps) for s in samples), default=0.0)
    if max_flow > 20.0:
        issues.append("implausible_flow")
    return (len(issues) == 0, issues)
