"""Z-Score — implementasi Python."""


def z_score(*args, **kwargs):
    nilai, pred, sd = args
    return round((nilai - pred)/sd, 2) if sd else 0
