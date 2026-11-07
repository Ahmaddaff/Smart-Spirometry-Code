"""Tes integral_volume (Integral Volume dari Flow)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from integral_volume import integral_volume


def test_integral_volume():
    assert integral_volume([{'flow_lps':2},{'flow_lps':3}], 0.5) == 2.5
