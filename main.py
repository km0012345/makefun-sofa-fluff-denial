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
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(src, out)
    size = os.path.getsize(out)
    if not 0 < size <= 1_048_576:
        raise SystemExit(f"entry image size {size} outside the 1 MiB gate")
    with open(out, "rb") as fh:
        magic = fh.read(3)
    if magic[:2] != b"\xff\xd8":  # JPEG start-of-image marker
        raise SystemExit("entry image is not the shipped JPEG")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
