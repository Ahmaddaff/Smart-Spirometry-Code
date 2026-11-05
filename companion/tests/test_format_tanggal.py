"""Tes format_tanggal (Format Tanggal Indonesia)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from format_tanggal import format_tanggal


def test_format_tanggal():
    assert format_tanggal(2026, 12, 1) == '01 Des 2026'
