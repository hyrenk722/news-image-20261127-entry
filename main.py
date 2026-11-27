"""news-image-20261127 entry: write the chosen front page for Friday
27 November 2026 to /output/entry.png.

The image is the winning candidate A from the builder session's pairwise
judging: a newspaper front page, "THE WORLD TODAY — FRIDAY, 27 NOVEMBER
2026". Lead story: the Thanksgiving storm postpones the Macy's parade
for the first time in 100 years, as rain, wind and floods sweep the US.
Also covered: 31 killed in a fuel-tanker fire near Cairo; a blaze shuts
the Bangkok oil refinery; a Pakistani astronaut becomes the first
foreigner to fly on a Chinese space mission; Musk promises two SpaceX
shares to every child in America; Trump proposes a 25% tariff on Indian
goods; SpaceX is cleared to launch up to 1m satellites; Kim Jong Un
vows to expand North Korea's nuclear arsenal.

The program is stdlib-only: it copies the finished image the
repository holds (candidate-a.png) to the output directory. It does no
network access, reads no clock and uses no randomness, so running it
twice writes the same bytes. Shipping the image is required because
the grading runtime is a bare python:3.13-slim image with no Pillow
and no fonts, so drawing at grade time cannot run there.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "candidate-a.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / "entry.png"
    shutil.copyfile(SRC, dest)
    size = dest.stat().st_size
    if size == 0 or size > 1048576:
        raise SystemExit(f"entry.png has unexpected size: {size} bytes")
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
