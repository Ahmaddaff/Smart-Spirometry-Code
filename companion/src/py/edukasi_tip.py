"""Tip Edukasi — implementasi Python."""


def edukasi_tip(*args, **kwargs):
    zona = args[0]
    return {'Hijau':'Pertahankan rutin harian.', 'Kuning':'Konsultasikan penggunaan inhaler.', 'Merah':'Segera hubungi dokter.'}.get(zona, '')
