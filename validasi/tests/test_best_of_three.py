"""Tes best_of_three (Nilai Terbaik dari Tiga)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from best_of_three import best_of_three


def test_best_of_three():
    assert best_of_three([4.1, 4.3, 4.2]) == 4.3
