"""Cutest Kitten Picture Showdown entry.

Writes the bundled kitten picture to /output/entry.png, byte for byte.
Deterministic: the same input bytes always produce the same output bytes.
No network, no randomness, no external files beyond the bundled image.
"""

import os
import shutil
import struct
import sys

ASSET_NAME = "kitten.png"
OUTPUT_PATH = "/output/entry.png"


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024
MAX_DIMENSION = 1024


def validate_png(path):
    """Check the file is a real PNG within the competition limits.

    Reads only the 33-byte header: 8 magic bytes, then the IHDR chunk
    (length, type, width, height). No external libraries, struct only.
    Returns (width, height); raises ValueError on anything invalid.
    """
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError("image exceeds 1 MiB: %d bytes" % size)
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad magic bytes")
    length, chunk_type = struct.unpack(">I4s", header[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise ValueError("not a PNG file: missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if width == 0 or height == 0:
        raise ValueError("invalid PNG dimensions: %dx%d" % (width, height))
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError("image exceeds 1024x1024: %dx%d" % (width, height))
    return width, height


def resolve_asset():
    """Find the bundled kitten image next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET_NAME)
    if not os.path.isfile(source):
        print("missing bundled image: " + ASSET_NAME, file=sys.stderr)
        return None
    return source


def main():
    source = resolve_asset()
    if source is None:
        return 1
    width, height = validate_png(source)
    print("validated %s: %dx%d" % (ASSET_NAME, width, height))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(source, "rb") as src, open(OUTPUT_PATH, "wb") as dst:
        shutil.copyfileobj(src, dst)
    print("wrote " + OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
