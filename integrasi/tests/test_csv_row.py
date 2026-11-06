"""Tes csv_row (Baris CSV)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from csv_row import csv_row


def test_csv_row():
    assert csv_row([1, 'a,b']) == '1,a;b'
