#!/usr/bin/env python3
"""Deliver the Shiba barista latte-art picture to the output folder.

The artwork ships next to this script as entry.png. Running the
script sanity-checks that the PNG really is 1024x1024, then copies
it unchanged to $MAKEFUN_OUTPUT_DIR when set, otherwise /output,
falling back to the current directory if /output cannot be made.
Standard library only, no network.
"""

import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def check_png(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    return os.path.join(folder, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_png(source)
    target = output_path()
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    print(f"entry.png written to {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
