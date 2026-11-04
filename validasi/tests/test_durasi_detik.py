"""Tes durasi_detik (Durasi Ekspirasi)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from durasi_detik import durasi_detik


def test_durasi_detik():
    assert durasi_detik(100, 600) == 6.0
