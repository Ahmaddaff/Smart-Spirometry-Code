"""Repeatability FVC — implementasi Python."""


def repeatability(*args, **kwargs):
    a, b = args
    return abs(a-b) <= 0.15
