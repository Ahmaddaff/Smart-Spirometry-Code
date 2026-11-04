"""Validitas Keseluruhan — implementasi Python."""


def manuver_valid(*args, **kwargs):
    dur, plateau, start, fvc1, fvc2 = args
    return acceptability(dur, plateau, start) and repeatability(fvc1, fvc2)
