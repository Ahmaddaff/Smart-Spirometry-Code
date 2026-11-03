"""Tes baseline_drift (Estimasi Drift Baseline)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from baseline_drift import baseline_drift


def test_baseline_drift():
    assert baseline_drift([0.0, 0.1, 0.2]) == 0.2
