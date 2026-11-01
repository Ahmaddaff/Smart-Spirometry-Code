"""Tes z_score (Z-Score)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from z_score import z_score


def test_z_score():
    assert z_score(4.0, 4.5, 0.5) == -1.0
