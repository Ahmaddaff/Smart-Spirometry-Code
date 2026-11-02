"""Tes zero_offset (Offset Nol Flow)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from zero_offset import zero_offset


def test_zero_offset():
    assert zero_offset([0.01, -0.01, 0.0]) == 0.0
