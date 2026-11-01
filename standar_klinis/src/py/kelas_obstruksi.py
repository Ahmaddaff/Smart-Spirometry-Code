"""Kelas Obstruksi GOLD — implementasi Python."""


def kelas_obstruksi(*args, **kwargs):
    fev1_pct, rasio = args
    if rasio >= 70: return 'Normal'
    if fev1_pct >= 80: return 'GOLD 1'
    if fev1_pct >= 50: return 'GOLD 2'
    if fev1_pct >= 30: return 'GOLD 3'
    return 'GOLD 4'
