"""Deteksi Kebocoran — implementasi Python."""


def deteksi_bocor(*args, **kwargs):
    return leak_rate(*args) > 0.025
