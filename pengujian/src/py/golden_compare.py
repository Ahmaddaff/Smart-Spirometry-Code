"""Bandingkan Golden Output — implementasi Python."""


def golden_compare(*args, **kwargs):
    aktual, golden, eps = args
    return assert_close(aktual, golden, eps)
