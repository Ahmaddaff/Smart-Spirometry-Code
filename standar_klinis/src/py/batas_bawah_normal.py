"""Batas Bawah Normal (LLN) — implementasi Python."""


def batas_bawah_normal(*args, **kwargs):
    pred, sd = args
    return round(pred - 1.645*sd, 3)
