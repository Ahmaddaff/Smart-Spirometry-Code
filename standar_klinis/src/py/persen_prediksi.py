"""Persen Prediksi — implementasi Python."""


def persen_prediksi(*args, **kwargs):
    nilai, pred = args
    return round(nilai/pred*100, 1) if pred else 0
