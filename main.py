#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Copies the AI-generated dog portrait (dog.png, stored next to this file)
to the grader's output directory as entry.png.

Output directory preference (in order):
  1. MAKEFUN_OUTPUT_DIR environment variable (set by the grader)
  2. OUTPUT_DIR environment variable
  3. /output

Stdlib only. No network, no image processing -- the picture is shipped
as a binary file and copied byte-for-byte.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

SOURCE_NAME = "dog.png"
ENTRY_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path: Path) -> tuple[int, int]:
    """Validate the PNG header and return (width, height).

    Raises ValueError if the file is not a whole PNG or exceeds the
    gate's dimension cap, so a bad source fails loudly instead of
    producing an invalid entry.
    """
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError(f"{path} is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"{path} is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} limit")
    return width, height


def resolve_output_dir() -> Path:
    """Pick the output directory, preferring the grader's variable."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"error: {SOURCE_NAME} not found next to main.py ({here})",
              file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / ENTRY_NAME

    try:
        width, height = check_png(source)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    shutil.copyfile(source, entry)

    size = entry.stat().st_size
    print(f"wrote {entry} ({width}x{height}, {size} bytes)")
    if size > MAX_BYTES:
        print(f"error: entry.png is {size} bytes, over the "
              f"{MAX_BYTES}-byte limit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
