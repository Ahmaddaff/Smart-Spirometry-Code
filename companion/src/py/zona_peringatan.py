"""Zona Peringatan — implementasi Python."""


def zona_peringatan(*args, **kwargs):
    fev1_pct = args[0]
    if fev1_pct >= 80: return 'Hijau'
    if fev1_pct >= 50: return 'Kuning'
    return 'Merah'
