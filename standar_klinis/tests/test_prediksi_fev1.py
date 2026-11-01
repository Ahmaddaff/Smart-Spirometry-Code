"""Tes prediksi_fev1 (Prediksi FEV1)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from prediksi_fev1 import prediksi_fev1


def test_prediksi_fev1():
    assert prediksi_fev1(0.2, 0.006, 0.001, 170, 24) > 0
