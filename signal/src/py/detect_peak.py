"""Deteksi Puncak — implementasi Python."""


def detect_peak(*args, **kwargs):
    vals = args[0]
    if not vals: return (0, -1)
    i = max(range(len(vals)), key=lambda k: vals[k])
    return (vals[i], i)
