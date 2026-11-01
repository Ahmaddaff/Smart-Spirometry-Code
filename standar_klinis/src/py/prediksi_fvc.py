"""Prediksi FVC — implementasi Python."""


def prediksi_fvc(*args, **kwargs):
    a, b, c, tinggi, umur = args
    return round(a + b*tinggi + c*umur, 3)
