"""Bersihkan Nama Pasien — implementasi Python."""


def sanitize_nama(*args, **kwargs):
    return ' '.join(str(args[0]).split())[:60]
