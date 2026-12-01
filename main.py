#!/usr/bin/env python3
"""One Funny Line entry.

Writes the entry line to /output/entry.txt (or to the directory named by
MAKEFUN_OUTPUT_DIR when the grader sets one). The line is fixed text:
the program takes no input and has no randomness, so two runs write
byte-identical output. The entry text measures 93 characters, inside
the gate of 1 to 200 characters.
"""

import os
from pathlib import Path

ENTRY = "My bank account and my stomach are both empty, but only one of them is making noise about it."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
