"""Persentase Kepatuhan — implementasi Python."""


def adherence(*args, **kwargs):
    flags = args[0]
    return round(sum(bool(x) for x in flags)/len(flags)*100, 1) if flags else 0
