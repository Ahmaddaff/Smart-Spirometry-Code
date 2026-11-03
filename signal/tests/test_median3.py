"""Tes median3 (Filter Median 3)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from median3 import median3


def test_median3():
    assert median3([1, 9, 2])[1] == 2
