from src.py.durasi_detik import durasi_detik
from src.py.durasi_minimum import durasi_minimum
from src.py.plateau_volume import plateau_volume
from src.py.repeatability import repeatability
from src.py.best_of_three import best_of_three
from src.py.acceptability import acceptability
from src.py.manuver_valid import manuver_valid
from src.py.skor_kualitas import skor_kualitas

if __name__ == "__main__":
    print("Demo Validasi Manuver Spirometri")
    print('durasi_detik:', callable(durasi_detik))
    print('durasi_minimum:', callable(durasi_minimum))
    print('plateau_volume:', callable(plateau_volume))
