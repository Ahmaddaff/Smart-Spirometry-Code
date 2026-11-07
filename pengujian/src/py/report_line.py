"""Baris Laporan CI — implementasi Python."""


def report_line(*args, **kwargs):
    lulus, total = args
    return f'PASS {lulus}/{total} ({pass_rate(lulus,total)}%)'
