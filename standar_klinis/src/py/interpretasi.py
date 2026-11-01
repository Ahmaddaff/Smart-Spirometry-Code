"""Interpretasi Hasil — implementasi Python."""


def interpretasi(*args, **kwargs):
    fev1_pct, rasio = args
    return {'obstruksi': rasio < 70, 'kelas': kelas_obstruksi(fev1_pct, rasio)}
