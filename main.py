#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture is a 1024x1024 JPEG (the gate accepts a whole PNG or JPEG
of at most 1 MiB at 1024x1024) shipped beside this file as entry.jpg:
a golden retriever sitting proudly amid exploded sofa cushion fluff,
fluff piled on its head like a wig, glancing innocently sideways as if
it never touched the torn-open teal sofa cushion behind it. Copying the
shipped bytes is deterministic: every run writes exactly the same
image. Standard library only, no network.
"""

import os
import shutil
import struct
import sys


def jpeg_dimensions(path: str) -> tuple[int, int]:
    """Read width and height from the JPEG start-of-frame segment.

    Walking the marker segments by hand keeps the check dependency-free:
    the shipped picture must really be the square the gate demands, not
    merely a file with the right magic bytes and a plausible size.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise SystemExit("entry image is not the shipped JPEG")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise SystemExit("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # start of frame, baseline or progressive
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        seg_len = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if seg_len < 2:
            raise SystemExit("corrupt JPEG segment length")
        pos += 2 + seg_len
    raise SystemExit("no JPEG frame header found")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    if not 0 < size <= 1_048_576:
        raise SystemExit(f"entry image size {size} outside the 1 MiB gate")
    width, height = jpeg_dimensions(out)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry image is {width}x{height}, gate wants 1024x1024")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
