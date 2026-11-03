from src.py.moving_average import moving_average
from src.py.median3 import median3
from src.py.lowpass_rc import lowpass_rc
from src.py.detect_peak import detect_peak
from src.py.baseline_drift import baseline_drift
from src.py.detrend import detrend
from src.py.rms import rms
from src.py.smooth import smooth

if __name__ == "__main__":
    print("Demo Pemrosesan Sinyal Aliran")
    print('moving_average:', callable(moving_average))
    print('median3:', callable(median3))
    print('lowpass_rc:', callable(lowpass_rc))
