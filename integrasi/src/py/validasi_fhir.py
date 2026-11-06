"""Validasi Observation — implementasi Python."""


def validasi_fhir(*args, **kwargs):
    o = args[0]
    return o.get('resourceType')=='Observation' and o.get('status')=='final' and 'valueQuantity' in o
