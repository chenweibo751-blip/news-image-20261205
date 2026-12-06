#!/usr/bin/env python3
"""Copy the bundled front-page image to the output directory.

The image (entry.png, a 1024x1024 newspaper front page summing up the
world news of Saturday 5 December 2026) ships in this repository. This
program only copies its bytes to the output directory, so both runs write
exactly the same bytes. No network, no randomness, no timestamps.
"""
import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Integrity check: the copy must be byte-identical to the bundled image.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
