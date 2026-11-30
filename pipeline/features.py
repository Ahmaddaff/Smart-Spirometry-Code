"""Compute standard spirometry metrics from flow/volume samples."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from parser import Sample


@dataclass
class SpirometryResult:
    fvc_l: float
    fev1_l: float
    pef_lps: float
    fev1_fvc_pct: float
    duration_s: float
    sample_count: int
    quality_ok: bool
    quality_issues: list[str]

    def to_dict(self) -> dict:
        return asdict(self)


def compute_metrics(samples: list[Sample], quality_ok: bool = True,
                    quality_issues: list[str] | None = None) -> SpirometryResult:
    from quality import check_quality
    ok, issues = check_quality(samples)
    quality_ok = quality_ok and ok
    quality_issues = (quality_issues or []) + issues

    t0 = samples[0].t_ms if samples else 0.0
    duration_s = (samples[-1].t_ms - t0) / 1000.0 if samples else 0.0
    fvc = max((s.volume_l for s in samples), default=0.0)
    pef = max((s.flow_lps for s in samples), default=0.0)
    fev1 = max(
        (s.volume_l for s in samples if (s.t_ms - t0) <= 1000.0),
        default=0.0,
    )
    ratio = (fev1 / fvc * 100.0) if fvc > 0 else 0.0
    return SpirometryResult(
        fvc_l=round(fvc, 3),
        fev1_l=round(fev1, 3),
        pef_lps=round(pef, 3),
        fev1_fvc_pct=round(ratio, 1),
        duration_s=round(duration_s, 2),
        sample_count=len(samples),
        quality_ok=quality_ok,
        quality_issues=quality_issues,
    )
