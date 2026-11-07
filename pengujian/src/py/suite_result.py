"""Hasil Suite Uji — implementasi Python."""


def suite_result(*args, **kwargs):
    lulus, gagal = args
    return {'lulus':lulus,'gagal':gagal,'total':lulus+gagal}
