# SPDX-License-Identifier: MIT
"""Entry program for the make.fun guard-dog snack-heist bounty.

The picture was drawn by draw.py (shipped in this repository) and the
rendered frame ships as a bundled asset. Running this program places
that picture at the output location the grader reads: entry.png inside
MAKEFUN_OUTPUT_DIR when that variable is set, otherwise /output.
Pure standard library: the grader sandbox has no Pillow.
"""

import os
import shutil
import sys


def locate_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "entry.png")


def choose_output_folder():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def check_png(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("bundled picture is not a PNG: " + path)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit("bundled picture is not 1024x1024: " + path)
    if os.path.getsize(path) > 1048576:
        raise SystemExit("bundled picture exceeds 1 MiB: " + path)
    return width, height


def main():
    asset = locate_asset()
    check_png(asset)
    out_dir = choose_output_folder()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(asset, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
