"""Kelulusan Kalibrasi — implementasi Python."""


def kalibrasi_lulus(*args, **kwargs):
    return abs(volumetric_error(args[0], args[1])) <= 3.0
