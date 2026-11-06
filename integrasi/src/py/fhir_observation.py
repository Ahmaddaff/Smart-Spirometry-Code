"""Bangun Observation FHIR — implementasi Python."""


def fhir_observation(*args, **kwargs):
    kode, nilai, satuan = args
    return {'resourceType':'Observation','status':'final','code':{'coding':[{'system':'http://loinc.org','code':loinc_code(kode)}]},'valueQuantity':{'value':nilai,'unit':satuan}}
