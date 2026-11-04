"""Tes plateau_volume (Cek Plateau Volume)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from plateau_volume import plateau_volume


def test_plateau_volume():
    assert plateau_volume([0]*10, 0.025) == True
