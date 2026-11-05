from src.py.format_tanggal import format_tanggal
from src.py.streak import streak
from src.py.adherence import adherence
from src.py.zona_peringatan import zona_peringatan
from src.py.ringkasan_mingguan import ringkasan_mingguan
from src.py.edukasi_tip import edukasi_tip
from src.py.jadwal_pagi import jadwal_pagi
from src.py.ekspor_pasien import ekspor_pasien

if __name__ == "__main__":
    print("Demo Companion App Pasien")
    print('format_tanggal:', callable(format_tanggal))
    print('streak:', callable(streak))
    print('adherence:', callable(adherence))
