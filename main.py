#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206 (stdlib only).

Ships the front-page image drawn by gen_image.py as entry.png beside
this file and copies it to /output/entry.png. Outside the grader,
MAKEFUN_OUTPUT_DIR overrides the destination directory:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "entry.png")
BYTE_CAP = 1048576
SIDE_CAP = 1024


def png_size(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", header[16:24])


def main():
    if not os.path.isfile(SOURCE):
        print("main.py: entry.png is missing beside main.py", file=sys.stderr)
        return 1
    dims = png_size(SOURCE)
    nbytes = os.path.getsize(SOURCE)
    if dims is None:
        print("main.py: entry.png is not a PNG", file=sys.stderr)
        return 1
    if nbytes > BYTE_CAP or dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        print(f"main.py: entry.png is {nbytes} bytes, {dims[0]}x{dims[1]}; "
              f"caps are {BYTE_CAP} bytes and {SIDE_CAP}x{SIDE_CAP}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(f"main.py: wrote {target} ({nbytes} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
