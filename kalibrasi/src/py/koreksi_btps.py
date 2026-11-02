"""Koreksi Volume ke BTPS — implementasi Python."""


def koreksi_btps(*args, **kwargs):
    volume, faktor = args
    return round(volume*faktor, 4)
