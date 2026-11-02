"""Laju Kebocoran — implementasi Python."""


def leak_rate(*args, **kwargs):
    v_awal, v_akhir, detik = args
    return round(abs(v_akhir-v_awal)/detik, 4) if detik else 0
