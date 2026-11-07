"""Buat Fixture Sampel — implementasi Python."""


def make_fixture(*args, **kwargs):
    n, rate = args
    return [{'t_ms': round(i*1000/rate, 1), 'flow_lps': round(6.0*max(0.0, 1 - i/n), 3)} for i in range(n)]
