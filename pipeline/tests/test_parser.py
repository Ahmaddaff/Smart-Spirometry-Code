import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from parser import parse_csv


def test_parse_csv(tmp_path):
    csv = tmp_path / "m.csv"
    csv.write_text("t_ms,flow_lps,volume_l\n0,0.0,0.0\n10,1.5,0.015\n")
    s = parse_csv(csv)
    assert len(s) == 2
    assert s[1].flow_lps == 1.5
    assert s[1].volume_l == 0.015


def test_parse_csv_missing_column(tmp_path):
    csv = tmp_path / "bad.csv"
    csv.write_text("t_ms,flow_lps\n0,0.0\n")
    try:
        parse_csv(csv)
    except ValueError:
        return
    raise AssertionError("Expected ValueError")
