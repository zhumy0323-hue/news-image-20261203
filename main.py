#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

Copies the front-page image (entry.png, drawn at build time by compose.py
from the generated lead photo) to the grader's output directory as
entry.png. Pure standard library, no network, deterministic: the same
bytes are written on every run.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    if not SOURCE.is_file():
        print(f"main.py: missing {SOURCE}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    size = png_size(target)
    nbytes = target.stat().st_size
    if size is None:
        print("main.py: entry.png is not a PNG", file=sys.stderr)
        return 1
    if nbytes > MAX_BYTES or size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        print(
            f"main.py: entry.png is {nbytes} bytes, {size[0]}x{size[1]} "
            f"(limits {MAX_BYTES} bytes, {MAX_SIDE}x{MAX_SIDE})",
            file=sys.stderr,
        )
        return 1
    print(f"main.py: wrote {target} ({nbytes} bytes, {size[0]}x{size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
