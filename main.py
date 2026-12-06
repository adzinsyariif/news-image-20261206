#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261206 (v2).

The front-page image was drawn on 6 December 2026 and is committed
next to this file as entry.png. Running this program copies those
exact bytes to the grader output directory, so every run writes an
identical file. All paths are resolved from this script's own
location, never from the process working directory, and nothing
here touches the network.
"""
import os
import shutil
import sys


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
