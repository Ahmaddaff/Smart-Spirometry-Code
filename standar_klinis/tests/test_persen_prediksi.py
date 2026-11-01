"""Tes persen_prediksi (Persen Prediksi)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from persen_prediksi import persen_prediksi


def test_persen_prediksi():
    assert persen_prediksi(3.6, 4.0) == 90.0
