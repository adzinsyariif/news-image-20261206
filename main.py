#!/usr/bin/env python3
"""news-image-20261206 entry (Python 3.13, standard library only).

Copies the committed entry.png beside this file to the output
directory: $MAKEFUN_OUTPUT_DIR when set (local runs), otherwise
/output (the grader). Every path resolves relative to this
script's location, never the working directory, so the program
works from any cwd. Both grader runs copy the same committed
bytes, so the outputs are identical.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"missing committed image: {SOURCE}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_DIR / "entry.png")


if __name__ == "__main__":
    main()
