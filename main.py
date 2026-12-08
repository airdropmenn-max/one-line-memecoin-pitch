#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).

Standard library only: the grader's sandbox ships no third-party
packages, so this program imports nothing beyond os and pathlib.
No network, no input files: the pitch is a constant in this file,
so every run produces byte-identical output. The file holds exactly
the pitch with no trailing newline — 82 characters, inside the
1-160 gate.
"""

import os
from pathlib import Path

PITCH = (
    "NoBuyCoin begs you not to buy it, so its holders never "
    "panic-sold \u2014 they listened."
)


def main() -> None:
    # Self-check the gate before writing: one line, 1-160 characters,
    # not only whitespace. Fail loudly instead of shipping a bad file.
    if not PITCH or not PITCH.strip() or "\n" in PITCH or len(PITCH) > 160:
        raise SystemExit("PITCH violates the entry gate (1 line, 1-160 chars)")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
