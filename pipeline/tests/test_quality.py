import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from parser import Sample
from quality import check_quality


def test_short_maneuver_flagged():
    s = [Sample(t_ms=i * 10, flow_lps=1.0, volume_l=i * 0.01) for i in range(20)]
    ok, issues = check_quality(s)
    assert not ok
    assert "duration_below_1s" in issues


def test_valid_maneuver():
    s = [Sample(t_ms=i * 10, flow_lps=2.0, volume_l=i * 0.02) for i in range(150)]
    ok, issues = check_quality(s)
    assert ok and issues == []
