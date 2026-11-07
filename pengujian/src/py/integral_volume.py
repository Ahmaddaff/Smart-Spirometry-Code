"""Integral Volume dari Flow — implementasi Python."""


def integral_volume(*args, **kwargs):
    samples, dt_s = args
    return round(sum(s['flow_lps']*dt_s for s in samples), 4)
