"""Tes suite_result (Hasil Suite Uji)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from suite_result import suite_result


def test_suite_result():
    assert suite_result(8, 2)['total'] == 10
