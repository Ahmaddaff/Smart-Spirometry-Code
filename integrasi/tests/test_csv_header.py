"""Tes csv_header (Header CSV)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from csv_header import csv_header


def test_csv_header():
    assert csv_header(['t_ms','flow']) == 't_ms,flow'
