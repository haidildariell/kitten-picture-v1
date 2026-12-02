"""Cutest Kitten Picture Showdown entry.

Writes the bundled kitten picture to /output/entry.png, byte for byte.
Deterministic: the same input bytes always produce the same output bytes.
No network, no randomness, no external files beyond the bundled image.
"""

import os
import shutil
import sys

ASSET_NAME = "kitten.png"
OUTPUT_PATH = "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET_NAME)
    if not os.path.isfile(source):
        print("missing bundled image: " + ASSET_NAME, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(source, "rb") as src, open(OUTPUT_PATH, "wb") as dst:
        shutil.copyfileobj(src, dst)
    print("wrote " + OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
