"""Root Mean Square — implementasi Python."""


def rms(*args, **kwargs):
    vals = args[0]
    return round((sum(x*x for x in vals)/len(vals))**0.5, 4) if vals else 0
