"""Tes fhir_observation (Bangun Observation FHIR)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from fhir_observation import fhir_observation


def test_fhir_observation():
    assert fhir_observation('FVC', 4.2, 'L')['resourceType'] == 'Observation'
