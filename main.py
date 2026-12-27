"""Write the entry picture to /output/entry.png.

The picture: a chubby orange tabby sits beside a teal sofa it swears it
never touched, both front paws raised in surrender, huge innocent eyes
staring at the viewer. The evidence says otherwise: the armrest is
shredded with stuffing bursting out, a cat-shaped dent covered in orange
fur is pressed into the seat, a cushion lies toppled on the floor, fur
tufts cover everything, a tuft of stuffing clings to the cat's whiskers,
and a loose teal thread still wraps one raised paw, trailing back to the
ruined sofa.

The image ships in this repository as entry.jpg (1024x1024, made with an
image model from the author's prompt). This program copies it to the
output directory as entry.png; the gate accepts a whole PNG or JPEG of
at most 1 MiB at 1024 by 1024 pixels.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
EXPECTED = (1024, 1024)


def jpeg_size(path: str) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry image is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame segment found")


def check_entry(path: str) -> None:
    """Fail locally, before the gate, if the picture breaks its caps."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"entry image is {size} bytes, over the 1 MiB cap")
    dims = jpeg_size(path)
    if dims != EXPECTED:
        raise ValueError(f"entry image is {dims[0]}x{dims[1]}, not 1024x1024")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    check_entry(src)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    # The copy must be byte-identical: a truncated write would fail the
    # gate's whole-image check, so verify size before reporting success.
    if os.path.getsize(dest) != os.path.getsize(src):
        raise IOError("copied entry.png size differs from entry.jpg")
    check_entry(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
