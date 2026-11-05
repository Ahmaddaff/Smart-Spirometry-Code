"""Hari Berturut-turut — implementasi Python."""


def streak(*args, **kwargs):
    flags = args[0]
    n = 0
    for v in reversed(flags):
        if v: n += 1
        else: break
    return n
