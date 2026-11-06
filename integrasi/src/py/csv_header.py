"""Header CSV — implementasi Python."""


def csv_header(*args, **kwargs):
    kolom = args[0]
    return ','.join(kolom)
