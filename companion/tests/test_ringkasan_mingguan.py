"""Tes ringkasan_mingguan (Ringkasan Mingguan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from ringkasan_mingguan import ringkasan_mingguan


def test_ringkasan_mingguan():
    assert ringkasan_mingguan([3.0, 4.0])['rata'] == 3.5
