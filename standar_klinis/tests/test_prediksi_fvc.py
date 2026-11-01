"""Tes prediksi_fvc (Prediksi FVC)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from prediksi_fvc import prediksi_fvc


def test_prediksi_fvc():
    assert prediksi_fvc(0.1, 0.007, -0.002, 170, 24) > 0
