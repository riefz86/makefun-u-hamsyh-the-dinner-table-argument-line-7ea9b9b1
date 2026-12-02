#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, unpopular food opinion.

Writes a single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only.
"""

import os
from pathlib import Path

ENTRY = "Salting your food before tasting it is just insulting the cook with extra steps."

assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
assert ENTRY.endswith(".") and ENTRY.count(".") == 1, "must be exactly one sentence"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
