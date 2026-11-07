"""Cakupan Kode — implementasi Python."""


def coverage_pct(*args, **kwargs):
    tertutup, total = args
    return round(tertutup/total*100, 1) if total else 0
