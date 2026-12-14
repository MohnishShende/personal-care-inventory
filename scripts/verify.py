#!/usr/bin/env python3
"""Verify the repository snapshot against its SHA-256 manifest."""
from pathlib import Path
import hashlib
import sys
root = Path(__file__).resolve().parents[1]
failed = False
for line in (root / "SHA256SUMS.txt").read_text().splitlines():
    expected, name = line.split("  ", 1)
    path = root / name
    actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    ok = actual == expected
    print(f"{'OK' if ok else 'FAIL'}  {name}")
    failed |= not ok
sys.exit(int(failed))
