"""Tes streak (Hari Berturut-turut)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from streak import streak


def test_streak():
    assert streak([True, True, False, True, True]) == 2
