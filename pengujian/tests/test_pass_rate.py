"""Tes pass_rate (Tingkat Kelulusan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from pass_rate import pass_rate


def test_pass_rate():
    assert pass_rate(9, 10) == 90.0
