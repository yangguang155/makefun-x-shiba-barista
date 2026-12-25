#!/usr/bin/env python3
"""Ship the shiba-barista picture: copy entry.png to the output folder.

Editor's pass (coordinator, 2026-12-25): verify the bundled PNG is
1024x1024 and under the 1 MiB gate, then copy it unchanged to
$MAKEFUN_OUTPUT_DIR, or /output when unset, or the current directory
when /output cannot be created. The barista drew himself; this
script just carries the cup to the counter. Offline, stdlib only.
"""

import os
import shutil
import struct
import sys

EXPECTED = (1024, 1024)
SIZE_LIMIT = 1024 * 1024


def png_dimensions(path):
    """Return (width, height) from the PNG IHDR chunk, or exit."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png: not a PNG file")
    return struct.unpack(">II", head[16:24])


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    return os.path.join(folder, "entry.png")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if png_dimensions(source) != EXPECTED:
        raise SystemExit("entry.png: expected a 1024x1024 picture")
    target = destination()
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size > SIZE_LIMIT:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    # Self-portrait in the cup, customer still processing it.
    print(f"shiba barista delivered: {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
