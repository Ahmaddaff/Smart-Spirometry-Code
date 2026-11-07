"""Tingkat Kelulusan — implementasi Python."""


def pass_rate(*args, **kwargs):
    lulus, total = args
    return round(lulus/total*100, 1) if total else 0
