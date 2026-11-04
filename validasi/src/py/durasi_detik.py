"""Durasi Ekspirasi — implementasi Python."""


def durasi_detik(*args, **kwargs):
    sample_rate, n = args
    return round(n/sample_rate, 2) if sample_rate else 0
