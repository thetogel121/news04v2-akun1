#!/usr/bin/env python3
"""Copy entry.png to the output directory.

The output directory comes from MAKEFUN_OUTPUT_DIR and defaults to /output.
Standard library only; no network access.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote " + dst)


if __name__ == "__main__":
    main()


# entry image: 1024x1024 front page, Friday 4 December 2026
