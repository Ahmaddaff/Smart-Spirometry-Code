from src.py.loinc_code import loinc_code
from src.py.fhir_observation import fhir_observation
from src.py.validasi_fhir import validasi_fhir
from src.py.csv_row import csv_row
from src.py.csv_header import csv_header
from src.py.json_export import json_export
from src.py.webhook_payload import webhook_payload
from src.py.sanitize_nama import sanitize_nama

if __name__ == "__main__":
    print("Demo Integrasi FHIR & Ekspor Data")
    print('loinc_code:', callable(loinc_code))
    print('fhir_observation:', callable(fhir_observation))
    print('validasi_fhir:', callable(validasi_fhir))
