#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Copies the committed broadsheet image (entry.png, drawn 6 Dec 2026)
to the grader output path. Paths resolve relative to this script,
never the process working directory, and the copy is byte-identical
on every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
