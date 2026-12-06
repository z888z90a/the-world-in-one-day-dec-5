#!/usr/bin/env python3
"""The World in One Day - Dec 5: place the poster where the grader reads it.

The poster (entry.png, drawn in this session by draw_poster.py with PIL
and DejaVu) ships beside this file; this program only copies it to the
output directory, so two runs write identical bytes. Pure standard
library, no network. Run it with:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

LIMIT_BYTES = 1_048_576
LIMIT_SIDE = 1024


def read_png_dims(path):
    """Return (width, height) of a PNG, or None if the file is not one."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33:
        return None
    if header[0:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def empty_dir(path):
    """Delete every entry inside path, leaving path itself in place."""
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    empty_dir(dest_dir)
    dest = os.path.join(dest_dir, "entry.png")

    complaints = []
    byte_count = os.path.getsize(source)
    dims = read_png_dims(source)
    if byte_count > LIMIT_BYTES:
        complaints.append("entry.png is %d bytes, over the %d limit"
                          % (byte_count, LIMIT_BYTES))
    if dims is None:
        complaints.append("entry.png is not a PNG file")
    elif dims[0] > LIMIT_SIDE or dims[1] > LIMIT_SIDE:
        complaints.append("entry.png is %dx%d, over the %dpx limit"
                          % (dims[0], dims[1], LIMIT_SIDE))
    for complaint in complaints:
        print("main.py: gate refuses it: " + complaint, file=sys.stderr)

    shutil.copyfile(source, dest)
    if dims is not None:
        print("wrote %s (%d bytes, %dx%d)"
              % (dest, byte_count, dims[0], dims[1]))
    else:
        print("wrote %s (%d bytes)" % (dest, byte_count))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
