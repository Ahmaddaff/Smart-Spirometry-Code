from src.py.prediksi_fvc import prediksi_fvc
from src.py.prediksi_fev1 import prediksi_fev1
from src.py.z_score import z_score
from src.py.persen_prediksi import persen_prediksi
from src.py.rasio_fev1_fvc import rasio_fev1_fvc
from src.py.batas_bawah_normal import batas_bawah_normal
from src.py.kelas_obstruksi import kelas_obstruksi
from src.py.interpretasi import interpretasi

if __name__ == "__main__":
    print("Demo Standar Klinis ATS/ERS & GLI-2012")
    print('prediksi_fvc:', callable(prediksi_fvc))
    print('prediksi_fev1:', callable(prediksi_fev1))
    print('z_score:', callable(z_score))
