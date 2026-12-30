"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

How this picture was picked
---------------------------
I drafted three different stagings and generated a candidate for each:

1. Bright photoreal comedy: a chubby orange tabby sitting upright on the
   floor beside a teal sofa, paws placed neatly together, huge round eyes
   aimed straight at the viewer, while the sofa arm and seat next to it are
   ripped open with stuffing bursting out.
2. Flat editorial illustration: a black cat in prim side profile, chin up
   and eyes closed, pointedly looking away from a mustard sofa covered in
   claw gashes, stuffing clouds and a cat-shaped dent in the seat cushion.
3. Cinematic low angle: a small fluffy white cat beside a rust-red sofa,
   looking up angelically with one paw raised as if swearing an oath, a
   strand of stuffing clinging to that raised paw.

Comparing them against the brief, the illustration had the boldest
silhouette and the cat-shaped dent was a lovely gag, but the cat's closed
eyes and turned-away profile made the innocence harder to read, and the
floating fur specks looked a little like flies. The white-cat version had
the best "caught red-pawed" detail, yet the darker room and the white cat
against white stuffing softened the thumbnail read. The orange tabby won:
orange against teal is instantly legible at small size, the wide-eyed stare
at the camera sells total blamelessness, and the evidence is everywhere at
once -- parallel claw tears down the sofa arm, a seat cushion torn open with
white stuffing spilling out, a toppled cushion on the rug, and orange fur
tufts (matching the suspect) stuck to every damaged surface and scattered
across the floor. No flaw in it hurt the joke, so I kept it as generated
and only converted it to a 1024x1024 PNG under the size limit.

The final picture, as I see it: a plump orange tabby sits bolt upright on a
wooden floor at the left of the frame, front paws together, ears up, eyes
wide and innocent, staring at the viewer. To its right a teal sofa is in
ruins -- its arm shredded into hanging strips, its seat cushion ripped open
with stuffing erupting, a matching cushion toppled onto the rug and torn
open too, orange fur and white fluff strewn over the sofa, the cushion, the
rug and the floorboards. A warm, lived-in living room sits softly out of
focus behind them. There is no text anywhere in the frame.

This program simply copies the bundled picture to the output path after
checking that it really is a 1024x1024 PNG within the size limit, and then
verifies the written bytes match the source exactly.
"""

import os
import struct
import sys
import tempfile
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)

REPO_DIR = Path(__file__).resolve().parent
SOURCE = REPO_DIR / "assets" / "entry.png"
DEFAULT_OUTPUT = Path("/output/entry.png")


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the PNG IHDR chunk, or raise ValueError."""
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        raise ValueError("not a PNG file (bad magic bytes)")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    output = Path(os.environ.get("ENTRY_OUTPUT", str(DEFAULT_OUTPUT)))

    if not SOURCE.is_file():
        raise SystemExit(f"bundled image is missing: {SOURCE}")
    data = SOURCE.read_bytes()
    if not data:
        raise SystemExit("bundled image is empty")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"bundled image is {len(data)} bytes, over the 1 MiB limit")
    dimensions = png_dimensions(data)
    if dimensions != EXPECTED_SIZE:
        raise SystemExit(f"bundled image is {dimensions}, expected {EXPECTED_SIZE}")

    # Write atomically via a sibling temp file so a crash mid-write can
    # never leave a truncated entry.png behind for the harness to judge.
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=output.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as tmp:
            tmp.write(data)
        # mkstemp creates the temp file as 0600; the grader may run as a
        # different user, so make the output world-readable before moving
        # it into place.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise

    written = output.read_bytes()
    if written != data:
        raise SystemExit("written output does not byte-match the bundled image")
    if png_dimensions(written) != EXPECTED_SIZE:
        raise SystemExit("written output is not a 1024x1024 PNG")

    print(f"wrote {output} ({len(written)} bytes, {dimensions[0]}x{dimensions[1]} PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
