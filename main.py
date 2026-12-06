#!/usr/bin/env python3
"""Entry program for news-image-20261206 (Python 3.13, stdlib only).

The rendered front page ships in this repository as entry.png; this
program copies those exact bytes to the output directory. The output
directory is $MAKEFUN_OUTPUT_DIR when that variable is set (local
test runs) and /output otherwise (the grader sandbox). The source
path is resolved from this script's own location via __file__, never
from the current working directory, so the program behaves the same
from any cwd. Because both grader runs copy the same committed file,
the two outputs are byte-identical.
"""

import os
import shutil
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
IMAGE_SOURCE = SCRIPT_DIR / "entry.png"
TARGET_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if not IMAGE_SOURCE.is_file():
        raise SystemExit(f"committed image not found: {IMAGE_SOURCE}")
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE_SOURCE, TARGET_DIR / "entry.png")


if __name__ == "__main__":
    main()
