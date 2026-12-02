"""One-picture entry for u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115 (make.fun program/v1).

Writes the AI-generated cute kitten picture to /output/entry.png.

The picture is a tiny orange tabby kitten with big amber eyes and a
playful head tilt, photographed in warm golden sunlight with soft bokeh.
Deterministic: no network, no clock, no randomness; the picture is
vendored in this repository as kitten.png (1024x1024, 399412 bytes).
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))

# Gate for this bounty: picture must be <= 1 MiB and <= 1024x1024 px.
MAX_BYTES = 1024 * 1024
MAX_PX = 1024


def check_picture(path):
    """Fail loudly if the vendored picture breaks the bounty gate.

    Reads the PNG signature and the IHDR width/height straight from the
    file header, so a corrupt or oversized picture is caught before any
    copy is written to the output directory.
    """
    size = os.path.getsize(path)
    assert size <= MAX_BYTES, f"kitten.png is {size} bytes, over the 1 MiB gate"
    with open(path, "rb") as f:
        header = f.read(33)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "kitten.png is not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    assert width <= MAX_PX and height <= MAX_PX, (
        f"kitten.png is {width}x{height}, over the 1024x1024 gate"
    )


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "kitten.png")
    check_picture(src)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The copy must be exact: a truncated write would fail the gate silently.
    assert os.path.getsize(dst) == os.path.getsize(src), "entry.png copy is incomplete"


if __name__ == "__main__":
    main()
