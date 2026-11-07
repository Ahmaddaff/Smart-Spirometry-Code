"""Tes assert_close (Bandingkan dengan Toleransi)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from assert_close import assert_close


def test_assert_close():
    assert assert_close(4.2, 4.201, 0.01) == True
