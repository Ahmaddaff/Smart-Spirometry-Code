"""Tes moving_average (Rata-rata Bergerak)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from moving_average import moving_average


def test_moving_average():
    assert moving_average([1,2,3], 2)[2] == 2.5
