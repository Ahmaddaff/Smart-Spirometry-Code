import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from parser import Sample
from features import compute_metrics


def make_samples():
    # 2 s maneuver, linear volume rise to 4.0 L, peak flow 6 L/s
    return [Sample(t_ms=i * 10, flow_lps=6.0 if i == 10 else 2.0,
                   volume_l=min(4.0, i * 0.02)) for i in range(201)]


def test_metrics():
    r = compute_metrics(make_samples())
    assert r.fvc_l == 4.0
    assert r.fev1_l == 2.0
    assert r.pef_lps == 6.0
    assert r.fev1_fvc_pct == 50.0
    assert r.quality_ok
