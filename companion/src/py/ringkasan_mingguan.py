"""Ringkasan Mingguan — implementasi Python."""


def ringkasan_mingguan(*args, **kwargs):
    vals = args[0]
    return {'rata': round(sum(vals)/len(vals), 2) if vals else 0, 'min': min(vals) if vals else 0, 'max': max(vals) if vals else 0}
