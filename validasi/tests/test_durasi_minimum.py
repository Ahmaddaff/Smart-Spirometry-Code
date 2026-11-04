"""Tes durasi_minimum (Cek Durasi Minimum)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from durasi_minimum import durasi_minimum


def test_durasi_minimum():
    assert durasi_minimum(100, 600) == True
