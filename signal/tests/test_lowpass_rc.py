"""Tes lowpass_rc (Low-Pass RC)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from lowpass_rc import lowpass_rc


def test_lowpass_rc():
    assert lowpass_rc([0, 10], 0.5)[1] == 5.0
