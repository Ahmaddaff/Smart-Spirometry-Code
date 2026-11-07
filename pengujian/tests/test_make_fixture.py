"""Tes make_fixture (Buat Fixture Sampel)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src" / "py"))
from make_fixture import make_fixture


def test_make_fixture():
    assert len(make_fixture(10, 100)) == 10
