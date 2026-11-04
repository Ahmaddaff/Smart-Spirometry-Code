"""Nilai Terbaik dari Tiga — implementasi Python."""


def best_of_three(*args, **kwargs):
    vals = args[0]
    return max(vals) if vals else 0
