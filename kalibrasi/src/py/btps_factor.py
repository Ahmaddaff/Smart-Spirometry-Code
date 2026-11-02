"""Faktor Konversi BTPS — implementasi Python."""


def btps_factor(*args, **kwargs):
    suhu_c, tekanan_kpa = args
    return round(((273.15+37)/(273.15+suhu_c))*((tekanan_kpa-6.3)/(101.3-6.3)), 4)
