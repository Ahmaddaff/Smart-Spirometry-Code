"""Perataan Eksponensial — implementasi Python."""


def smooth(*args, **kwargs):
    vals, a = args
    out = []
    prev = vals[0] if vals else 0
    for v in vals:
        prev = a*v + (1-a)*prev
        out.append(round(prev, 3))
    return out
