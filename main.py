#!/usr/bin/env python3
"""news-image-20261127 entry program.

Streams the finished front-page image (candidate-a.png, stored next to
this file) into the grader output directory as entry.png, copying in
64 KiB blocks so the whole file never sits in memory at once. The PNG
signature is checked on the first block and the byte count is tallied
while copying, so an oversized source is rejected mid-stream.

Standard library only: no Pillow, no fonts, no network, no clock,
no randomness -- the same bytes come out on every run.
"""

import os
import sys

MAX_BYTES = 1024 * 1024  # 1 MiB hard limit for the entry image
BLOCK_SIZE = 64 * 1024
PNG_SIGNATURE = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))
SOURCE_NAME = "candidate-a.png"
OUTPUT_NAME = "entry.png"


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def copy_checked(src, dest):
    """Stream src to dest block by block.

    Returns the number of bytes copied, or -1 when the source fails
    validation (empty, bad PNG signature, or over the size limit).
    """
    total = 0
    first = True
    with open(src, "rb") as fin, open(dest, "wb") as fout:
        while True:
            block = fin.read(BLOCK_SIZE)
            if not block:
                break
            if first:
                if block[: len(PNG_SIGNATURE)] != PNG_SIGNATURE:
                    return -1
                first = False
            total += len(block)
            if total > MAX_BYTES:
                return -1
            fout.write(block)
    if first:
        return -1  # nothing was read at all
    return total


def main():
    src = source_path()
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, OUTPUT_NAME)
    try:
        total = copy_checked(src, dest)
    except OSError as exc:
        print(f"cannot copy {src} -> {dest}: {exc}", file=sys.stderr)
        return 1
    if total < 0:
        try:
            os.unlink(dest)
        except OSError:
            pass
        print(
            "source image failed validation (signature or size)",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
