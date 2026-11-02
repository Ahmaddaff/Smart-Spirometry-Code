from src.py.zero_offset import zero_offset
from src.py.koreksi_offset import koreksi_offset
from src.py.volumetric_error import volumetric_error
from src.py.kalibrasi_lulus import kalibrasi_lulus
from src.py.btps_factor import btps_factor
from src.py.koreksi_btps import koreksi_btps
from src.py.leak_rate import leak_rate
from src.py.deteksi_bocor import deteksi_bocor

if __name__ == "__main__":
    print("Demo Kalibrasi & Koreksi BTPS")
    print('zero_offset:', callable(zero_offset))
    print('koreksi_offset:', callable(koreksi_offset))
    print('volumetric_error:', callable(volumetric_error))
