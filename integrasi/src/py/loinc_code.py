"""Kode LOINC — implementasi Python."""


def loinc_code(*args, **kwargs):
    return {'FVC': '19870-5', 'FEV1': '20150-9', 'PEF': '20175-7'}.get(args[0], '')
