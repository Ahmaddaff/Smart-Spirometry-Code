"""Tes zona_peringatan (Zona Peringatan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from zona_peringatan import zona_peringatan


def test_zona_peringatan():
    assert zona_peringatan(65) == 'Kuning'
