"""Low-Pass RC — implementasi Python."""


def lowpass_rc(*args, **kwargs):
    vals, alpha = args
    out = []
    prev = vals[0] if vals else 0
    for v in vals:
        prev = alpha*v + (1-alpha)*prev
        out.append(round(prev, 4))
    return out
