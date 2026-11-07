from src.py.assert_close import assert_close
from src.py.make_fixture import make_fixture
from src.py.integral_volume import integral_volume
from src.py.suite_result import suite_result
from src.py.pass_rate import pass_rate
from src.py.coverage_pct import coverage_pct
from src.py.golden_compare import golden_compare
from src.py.report_line import report_line

if __name__ == "__main__":
    print("Demo Pengujian End-to-End & CI")
    print('assert_close:', callable(assert_close))
    print('make_fixture:', callable(make_fixture))
    print('integral_volume:', callable(integral_volume))
