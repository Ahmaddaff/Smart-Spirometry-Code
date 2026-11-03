"""Tes detect_peak (Deteksi Puncak)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from detect_peak import detect_peak


def test_detect_peak():
    assert detect_peak([1, 5, 3])[1] == 1
