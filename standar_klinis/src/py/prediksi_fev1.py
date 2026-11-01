"""Prediksi FEV1 — implementasi Python."""


def prediksi_fev1(*args, **kwargs):
    a, b, c, tinggi, umur = args
    return round(a + b*tinggi - c*umur, 3)
