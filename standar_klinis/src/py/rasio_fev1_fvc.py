"""Rasio FEV1/FVC — implementasi Python."""


def rasio_fev1_fvc(*args, **kwargs):
    fev1, fvc = args
    return round(fev1/fvc*100, 1) if fvc else 0
