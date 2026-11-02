"""Error Kalibrasi Volumetri — implementasi Python."""


def volumetric_error(*args, **kwargs):
    aktual, referensi = args
    return round((aktual-referensi)/referensi*100, 2) if referensi else 0
