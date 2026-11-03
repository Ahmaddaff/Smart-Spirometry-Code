"""Hapus Drift Linear — implementasi Python."""


def detrend(*args, **kwargs):
    vals = args[0]
    n = len(vals)
    if n < 2: return list(vals)
    d = baseline_drift(vals)/(n-1)
    return [round(v - d*i, 4) for i,v in enumerate(vals)]
