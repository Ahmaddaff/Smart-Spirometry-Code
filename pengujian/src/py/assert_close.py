"""Bandingkan dengan Toleransi — implementasi Python."""


def assert_close(*args, **kwargs):
    a, b, eps = args
    return abs(a-b) <= eps
