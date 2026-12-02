"""Cutest kitten picture entry.

The picture is a freshly generated photo of a fluffy grey kitten with
big blue eyes sitting on a warm cozy knitted blanket in soft natural
light, made for the cutest kitten picture showdown. This script
validates the picture and copies it to the output directory as entry.png.
"""

import os
import shutil
import struct

MAX_BYTES = 1024 * 1024
MAX_PX = 1024


def check_picture(path):
    """Check that the file at path is a PNG within the size limits."""
    size = os.path.getsize(path)
    assert size <= MAX_BYTES, f"picture too large: {size} bytes"
    with open(path, "rb") as f:
        header = f.read(33)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    # The PNG signature is 8 bytes; the IHDR width/height sit at offset 16.
    width, height = struct.unpack(">II", header[16:24])
    assert width <= MAX_PX, f"width too large: {width}px"
    assert height <= MAX_PX, f"height too large: {height}px"
    return width, height


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "kitten.png")
    check_picture(source)
    dest = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, dest)
    assert os.path.getsize(dest) == os.path.getsize(source), "copy size mismatch"


if __name__ == "__main__":
    main()
