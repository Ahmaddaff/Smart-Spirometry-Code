"""Label Jadwal Pagi — implementasi Python."""


def jadwal_pagi(*args, **kwargs):
    jam = args[0]
    return f'Pukul {jam:02d}:00 WIB'
