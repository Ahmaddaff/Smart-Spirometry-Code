"""Ringkasan untuk Pasien — implementasi Python."""


def ekspor_pasien(*args, **kwargs):
    nama, fev1_pct, zona = args
    return {'nama': nama, 'fev1_pct': fev1_pct, 'zona': zona, 'tip': edukasi_tip(zona)}
