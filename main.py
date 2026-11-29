#!/usr/bin/env python3
"""news-image-20261129 entry: deliver the day's front page as /output/entry.png.

The image is a newspaper front page for Sunday 29 November 2026, laid out
at build time from four flat editorial illustrations (Spain's snap election,
Taiwan's local elections, the tanker mines in the Strait of Hormuz, the
school blast in Kunar) plus three short briefs (Ukraine's drone barrage on
Moscow, the MSF funerals in Gaza, the record US Black Friday), with every
word drawn as crisp type so the page stays legible at any size.

This program does no drawing and needs no network: it reads the bundled
front page, confirms it is a whole PNG inside the competition's limits, and
writes the identical bytes to the output directory. Because the bytes are
copied unchanged, two runs always produce the same file.
"""

import hashlib
import os
import shutil
import struct
import sys

# The front page shipped beside this program, in the repository root.
HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLED = os.path.join(HERE, "entry.png")

# The grader mounts the output directory and expects entry.png inside it;
# MAKEFUN_OUTPUT_DIR stands in for it when running outside the grader.
OUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
OUT_DIR_DEFAULT = "/output"
OUT_NAME = "entry.png"

# Competition gate limits: at most 1 MiB, at most 1024 by 1024 pixels.
BYTE_LIMIT = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024

# A PNG starts with these eight bytes; the IHDR chunk follows, holding the
# width and height as big-endian uint32s at offsets 16 and 20.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IHDR_TAG = b"IHDR"


def sha256_of(path):
    """Hex digest of a file, read in chunks so a large file stays cheap."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """(width, height) from a PNG file's IHDR chunk.

    Raises ValueError when the file is not a PNG or its header is short.
    """
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("%s is not a PNG file" % path)
    if head[12:16] != IHDR_TAG:
        raise ValueError("%s has no IHDR chunk where one belongs" % path)
    return struct.unpack(">II", head[16:24])


def gate_check(path):
    """Check the bundled image against every limit the gate enforces.

    Returns (size, width, height, sha256). Raises ValueError naming the
    first limit the image breaks, so a bad image fails loudly here instead
    of silently passing the gate.
    """
    size = os.path.getsize(path)
    if size > BYTE_LIMIT:
        raise ValueError(
            "bundled image is %d bytes, over the %d-byte limit"
            % (size, BYTE_LIMIT)
        )
    width, height = png_dimensions(path)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(
            "bundled image is %dx%d, over the %dx%d limit"
            % (width, height, MAX_WIDTH, MAX_HEIGHT)
        )
    if width < 1 or height < 1:
        raise ValueError("bundled image is %dx%d, below the 1x1 minimum"
                         % (width, height))
    return size, width, height, sha256_of(path)


def resolve_output_dir():
    """Where the entry is written: the harness variable, else /output."""
    return os.environ.get(OUT_DIR_ENV, OUT_DIR_DEFAULT)


def main():
    size, width, height, digest = gate_check(BUNDLED)
    out_dir = resolve_output_dir()
    # Create the directory when it is missing. Never delete it or anything
    # inside it: the harness may have mounted it as a volume.
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUT_NAME)
    shutil.copyfile(BUNDLED, target)
    # The copy must be byte-identical, or the two graded runs could differ.
    if sha256_of(target) != digest:
        raise ValueError("written file does not match the bundled image")
    print("wrote %s (%d bytes, %dx%d PNG, sha256 %s)"
          % (target, size, width, height, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
