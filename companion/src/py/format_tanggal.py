"""Format Tanggal Indonesia — implementasi Python."""


def format_tanggal(*args, **kwargs):
    y, m, d = args
    bulan = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
    return f'{d:02d} {bulan[m-1]} {y}'
