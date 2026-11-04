"""Cek Plateau Volume — implementasi Python."""


def plateau_volume(*args, **kwargs):
    vals, toleransi = args
    if len(vals) < 10: return False
    return max(vals[-10:]) - min(vals[-10:]) <= toleransi
