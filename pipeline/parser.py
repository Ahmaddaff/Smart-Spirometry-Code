"""Parse maneuver CSV files produced by the ESP32 firmware."""
from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Sample:
    t_ms: float
    flow_lps: float
    volume_l: float


def parse_csv(path: str | Path) -> list[Sample]:
    samples: list[Sample] = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        required = {"t_ms", "flow_lps", "volume_l"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing columns: {required - set(reader.fieldnames or [])}")
        for row in reader:
            samples.append(
                Sample(
                    t_ms=float(row["t_ms"]),
                    flow_lps=float(row["flow_lps"]),
                    volume_l=float(row["volume_l"]),
                )
            )
    return samples
