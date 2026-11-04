"""Skor Kualitas 0-100 — implementasi Python."""


def skor_kualitas(*args, **kwargs):
    dur_ok, plateau_ok, start_ok, rep_ok = args
    return 25*int(dur_ok) + 25*int(plateau_ok) + 25*int(start_ok) + 25*int(rep_ok)
