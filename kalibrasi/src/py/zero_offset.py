"""Offset Nol Flow — implementasi Python."""


def zero_offset(*args, **kwargs):
    vals = args[0]
    return round(sum(vals)/len(vals), 4) if vals else 0.0
