"""CLI entry point for analyzing a maneuver CSV."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from features import compute_metrics
from parser import parse_csv


def main() -> None:
    ap = argparse.ArgumentParser(description="Analyze a Smart Spirometry CSV maneuver")
    ap.add_argument("csv_file", help="Path to spiro_*.csv")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    ap.add_argument("--out", help="Write JSON result to this path")
    args = ap.parse_args()

    samples = parse_csv(args.csv_file)
    result = compute_metrics(samples)
    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        print(f"FVC: {result.fvc_l} L | FEV1: {result.fev1_l} L | "
              f"PEF: {result.pef_lps} L/s | FEV1/FVC: {result.fev1_fvc_pct}%")
        if not result.quality_ok:
            print("Quality flags:", ", ".join(result.quality_issues))
    if args.out:
        from export import write_json
        write_json(result, args.out)


if __name__ == "__main__":
    main()
