"""Export computed results to JSON or CSV."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from features import SpirometryResult


def write_json(result: SpirometryResult, path: str | Path) -> None:
    Path(path).write_text(json.dumps(result.to_dict(), indent=2), encoding="utf-8")


def write_csv(results: list[SpirometryResult], path: str | Path) -> None:
    fields = ["fvc_l", "fev1_l", "pef_lps", "fev1_fvc_pct",
              "duration_s", "sample_count", "quality_ok", "quality_issues"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in results:
            d = r.to_dict()
            d["quality_issues"] = ";".join(d["quality_issues"])
            w.writerow(d)
