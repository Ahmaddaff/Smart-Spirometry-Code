"""Estimasi Drift Baseline — implementasi Python."""


def baseline_drift(*args, **kwargs):
    vals = args[0]
    return round(vals[-1]-vals[0], 4) if vals else 0
