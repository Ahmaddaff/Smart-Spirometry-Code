"""Tes kalibrasi_lulus (Kelulusan Kalibrasi)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from kalibrasi_lulus import kalibrasi_lulus


def test_kalibrasi_lulus():
    assert kalibrasi_lulus(3.03, 3.0) == True
