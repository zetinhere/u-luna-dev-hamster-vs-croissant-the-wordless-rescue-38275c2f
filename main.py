"""Hamster vs. Croissant: The Wordless Rescue.

Writes the entry picture (picture.png, beside this file) to
/output/entry.png for the judge. Pure standard library.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_SIDE = 1024  # gate: at most 1024 x 1024 pixels
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_gate(path: str) -> tuple[int, int, int]:
    """Verify the picture satisfies the gate before it is written out."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"picture is {size} bytes, over the {MAX_BYTES}-byte gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("picture is not a whole PNG")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"picture is {width}x{height}, over the {MAX_SIDE}px gate")
    return width, height, size


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.png")
    width, height, size = check_gate(src)
    print(f"picture.png: {width}x{height}, {size} bytes, inside the gate")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
