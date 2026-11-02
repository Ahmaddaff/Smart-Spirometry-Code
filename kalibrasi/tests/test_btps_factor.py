"""Tes btps_factor (Faktor Konversi BTPS)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from btps_factor import btps_factor


def test_btps_factor():
    assert btps_factor(25, 101.3) > 1.0
