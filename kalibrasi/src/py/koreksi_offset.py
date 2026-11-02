"""Koreksi Flow dengan Offset — implementasi Python."""


def koreksi_offset(*args, **kwargs):
    nilai, offset = args
    return round(nilai - offset, 4)
