"""Tes volumetric_error (Error Kalibrasi Volumetri)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from volumetric_error import volumetric_error


def test_volumetric_error():
    assert volumetric_error(3.03, 3.0) == 1.0
