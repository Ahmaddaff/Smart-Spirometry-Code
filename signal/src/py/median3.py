"""Filter Median 3 — implementasi Python."""


def median3(*args, **kwargs):
    vals = args[0]
    return [sorted(vals[max(0,i-1):i+2])[len(vals[max(0,i-1):i+2])//2] for i in range(len(vals))]
