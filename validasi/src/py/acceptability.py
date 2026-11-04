"""Acceptability Manuver — implementasi Python."""


def acceptability(*args, **kwargs):
    durasi_ok, plateau_ok, start_ok = args
    return durasi_ok and plateau_ok and start_ok
