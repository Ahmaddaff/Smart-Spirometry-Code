"""Tes koreksi_offset (Koreksi Flow dengan Offset)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from koreksi_offset import koreksi_offset


def test_koreksi_offset():
    assert koreksi_offset(1.02, 0.02) == 1.0
