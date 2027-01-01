#!/usr/bin/env python3
"""Compare passive DNS observations with an approved baseline."""
import csv
import sys
from pathlib import Path


def read_pairs(path):
    with Path(path).open(newline="") as handle:
        return {(row["domain"].strip().lower(), row["ip"].strip()) for row in csv.DictReader(handle)}


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 dns_drift_watch.py baseline.csv observed.csv")
    baseline, observed = read_pairs(sys.argv[1]), read_pairs(sys.argv[2])
    new_pairs = sorted(observed - baseline)
    print(f"Baseline mappings: {len(baseline)}")
    print(f"Observed mappings: {len(observed)}")
    print("New mappings:")
    for domain, ip in new_pairs:
        print(f"  {domain} -> {ip}")
    if not new_pairs:
        print("  none")


if __name__ == "__main__":
    main()
