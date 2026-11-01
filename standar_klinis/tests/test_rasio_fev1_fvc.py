"""Tes rasio_fev1_fvc (Rasio FEV1/FVC)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from rasio_fev1_fvc import rasio_fev1_fvc


def test_rasio_fev1_fvc():
    assert rasio_fev1_fvc(3.6, 4.2) == 85.7
