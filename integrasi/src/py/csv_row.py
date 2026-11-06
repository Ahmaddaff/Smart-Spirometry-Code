"""Baris CSV — implementasi Python."""


def csv_row(*args, **kwargs):
    vals = args[0]
    return ','.join(str(v).replace(',', ';') for v in vals)
