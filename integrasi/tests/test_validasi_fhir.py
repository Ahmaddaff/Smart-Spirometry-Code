"""Tes validasi_fhir (Validasi Observation)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from validasi_fhir import validasi_fhir


def test_validasi_fhir():
    assert validasi_fhir({'resourceType':'Observation','status':'final','valueQuantity':{}}) == True
