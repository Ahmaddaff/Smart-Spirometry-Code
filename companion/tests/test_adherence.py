"""Tes adherence (Persentase Kepatuhan)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from adherence import adherence


def test_adherence():
    assert adherence([True, False, True, True]) == 75.0
