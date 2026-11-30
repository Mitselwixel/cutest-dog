#!/usr/bin/env python3
"""Golden Hour Puppy - Cutest Dog Picture Showdown entry.

Checks the bundled AI-generated dog picture (dog.jpg) against the
bounty's gate, then writes it unchanged to /output/entry.png.

Gate (competition.yaml):
  - the output must be a whole PNG or JPEG
  - at most 1 MiB (1,048,576 bytes)
  - exactly 1024 x 1024 pixels

The input here is a JPEG, so the program reads its width and height
from the JPEG start-of-frame marker and copies the file byte for byte.
The copy is written with mode 0644 and verified afterwards by comparing
sha256 digests of input and output.

Standard library only. Deterministic: repeated runs produce an
identical output file.

Exit codes:
  0  success
  1  generic / structural error (missing input, unreadable output dir)
  2  input is not a JPEG (bad magic bytes)
  3  dimensions are not 1024 x 1024 (or no SOF marker found)
  4  input is over the 1 MiB size limit
  5  the written copy failed sha256 verification
"""

import argparse
import hashlib
import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
JPEG_SOI = b"\xff\xd8"
OUTPUT_MODE = 0o644

# SOF markers that carry the image dimensions: baseline, extended,
# progressive and lossless variants. SOF4/SOF8/SOF12 have no dimensions.
SOF_MARKERS = frozenset({
    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
})

EXIT_NOT_JPEG = 2
EXIT_BAD_DIMENSIONS = 3
EXIT_TOO_LARGE = 4
EXIT_VERIFY_FAILED = 5


def fail(message, code=1):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(code)


def read_dimensions(data):
    """Return (width, height) parsed from the first SOF marker."""
    if len(data) < 2 or data[:2] != JPEG_SOI:
        fail("input is not a JPEG (missing FF D8 magic bytes)",
             EXIT_NOT_JPEG)
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            pos += 1
            continue
        # Skip 0xFF fill bytes: the marker code is the first non-0xFF
        # byte after the run, and the length field follows the code.
        marker_pos = pos + 1
        while marker_pos < len(data) and data[marker_pos] == 0xFF:
            marker_pos += 1
        if marker_pos >= len(data):
            break
        marker = data[marker_pos]
        if marker in SOF_MARKERS:
            if marker_pos + 8 > len(data):
                break
            height, width = struct.unpack(
                ">HH", data[marker_pos + 4:marker_pos + 8])
            if width == 0 or height == 0:
                fail("SOF marker carries zero dimensions",
                     EXIT_BAD_DIMENSIONS)
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            # Standalone markers carry no length field; step past the code.
            pos = marker_pos + 1
            continue
        if marker_pos + 3 > len(data):
            break
        length = struct.unpack(">H", data[marker_pos + 1:marker_pos + 3])[0]
        if length < 2:
            fail("malformed JPEG segment length", EXIT_NOT_JPEG)
        pos = marker_pos + 1 + length
    fail("no SOF marker found in JPEG", EXIT_BAD_DIMENSIONS)


def main():
    parser = argparse.ArgumentParser(
        description="Validate dog.jpg and copy it to /output/entry.png.")
    parser.add_argument("--input", default="dog.jpg",
                        help="entry image to validate (default: dog.jpg)")
    parser.add_argument("--output", default="/output/entry.png",
                        help="where to write the entry image "
                             "(default: /output/entry.png)")
    args = parser.parse_args()

    try:
        with open(args.input, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        fail(f"cannot read input {args.input!r}: {exc}")

    if len(data) > MAX_BYTES:
        fail(f"input is {len(data)} bytes, over the 1 MiB limit",
             EXIT_TOO_LARGE)

    width, height = read_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(f"dimensions are {width}x{height}, expected "
             f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
             EXIT_BAD_DIMENSIONS)

    out_dir = os.path.dirname(os.path.abspath(args.output))
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(args.output, "wb") as handle:
            handle.write(data)
        os.chmod(args.output, OUTPUT_MODE)
    except OSError as exc:
        fail(f"cannot write output {args.output!r}: {exc}")

    digest_in = hashlib.sha256(data).hexdigest()
    try:
        with open(args.output, "rb") as handle:
            digest_out = hashlib.sha256(handle.read()).hexdigest()
    except OSError as exc:
        fail(f"cannot re-read output {args.output!r}: {exc}")
    if digest_out != digest_in:
        fail("output sha256 does not match input", EXIT_VERIFY_FAILED)

    print(f"ok: {args.input} ({width}x{height}, {len(data)} bytes, "
          f"sha256 {digest_in[:16]}...) -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
