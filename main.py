#!/usr/bin/env python3
"""The Printer Apology — one-line entry.

Reads entry.txt (the final apology line) and prints it. When the
grader sets MAKEFUN_OUTPUT_DIR, the line is also written there as
entry.txt, because the grader mounts the repo read-only.
Standard library only.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir) / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    # Print exactly the stored line, ending with a single newline.
    sys.stdout.write(text if text.endswith("\n") else text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
