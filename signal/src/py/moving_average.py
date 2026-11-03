"""Rata-rata Bergerak — implementasi Python."""


def moving_average(*args, **kwargs):
    vals, w = args
    return [round(sum(vals[max(0,i-w+1):i+1])/len(vals[max(0,i-w+1):i+1]), 3) for i in range(len(vals))]
