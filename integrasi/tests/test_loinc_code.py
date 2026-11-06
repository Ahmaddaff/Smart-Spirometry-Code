"""Tes loinc_code (Kode LOINC)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from loinc_code import loinc_code


def test_loinc_code():
    assert loinc_code('FEV1') == '20150-9'
