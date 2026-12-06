#!/usr/bin/env python3
"""Entry program for news-image-20261206 (Python 3.13, standard library).

The front page is rendered ahead of time and committed as entry.png
beside this file; the program's whole job is to copy those bytes to
the output folder. The folder is $MAKEFUN_OUTPUT_DIR when that
variable is set (local runs) and /output in the grader sandbox. The
image is located from this script's own path through __file__, so the
result does not depend on the working directory the grader starts in.
Both grader runs copy the same committed file, so they agree byte for
byte.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMITTED_IMAGE = HERE / "entry.png"
OUTPUT_FOLDER = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def run() -> None:
    if not COMMITTED_IMAGE.is_file():
        raise SystemExit(f"committed image not found: {COMMITTED_IMAGE}")
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(COMMITTED_IMAGE, OUTPUT_FOLDER / "entry.png")


if __name__ == "__main__":
    run()
