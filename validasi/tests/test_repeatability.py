"""Tes repeatability (Repeatability FVC)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from repeatability import repeatability


def test_repeatability():
    assert repeatability(4.20, 4.28) == True
