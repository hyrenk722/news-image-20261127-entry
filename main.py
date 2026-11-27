"""news-image-20261127 entry: draw a newspaper front page summing up
Friday 27 November 2026 and write it to /output/entry.png.

Lead story: the Thanksgiving storm postpones the Macy's parade for the
first time in 100 years, as rain, wind and floods sweep the US. Also
covered: 31 killed in a fuel-tanker fire near Cairo; a blaze shuts the
Bangkok oil refinery; a Pakistani astronaut becomes the first foreigner
to fly on a Chinese space mission; Musk promises two SpaceX shares to
every child in America; Trump proposes a 25% tariff on Indian goods;
SpaceX is cleared to launch up to 1m satellites; Kim Jong Un vows to
expand North Korea's nuclear arsenal.

The program does no network access, reads no clock and no randomness:
running it twice writes the same bytes.
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
BLUE = (31, 58, 95)
GREY = (90, 90, 90)
RULE = (120, 110, 95)

FDIR = "/usr/share/fonts/truetype"
SERIF_BLACK = f"{FDIR}/noto/NotoSerifDisplay-Black.ttf"
SERIF_BOLD = f"{FDIR}/dejavu/DejaVuSerif-Bold.ttf"
SERIF = f"{FDIR}/noto/NotoSerif-Bold.ttf"
SANS = f"{FDIR}/dejavu/DejaVuSans.ttf"
SANS_BOLD = f"{FDIR}/dejavu/DejaVuSans-Bold.ttf"

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; return y just below the last line."""
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def hline(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def storm_panel(draw, x, y, w, h):
    """Rain-lashed parade street: dark sky, giant balloon, umbrellas."""
    for i in range(h):
        t = i / h
        c = tuple(int(a + (b - a) * t) for a, b in zip((38, 52, 74), (96, 116, 138)))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    for cx, cy, cw, ch in [(x + 30, y + 18, 180, 34), (x + 260, y + 8, 220, 40),
                           (x + 460, y + 26, 170, 30)]:
        draw.ellipse([cx, cy, cx + cw, cy + ch], fill=(52, 66, 88))
    # rain streaks first, so the balloon stays clean
    for i in range(46):
        rx = x + (i * 137) % (w - 10)
        ry = y + (i * 53) % (h - 40)
        draw.line([(rx, ry), (rx - 9, ry + 22)], fill=(200, 215, 230), width=2)
    # giant balloon with basket
    bx, by = x + w // 2 - 20, y + 58
    draw.ellipse([bx - 100, by - 24, bx + 110, by + 116], fill=(244, 197, 66),
                 outline=(180, 140, 20), width=3)
    draw.ellipse([bx - 100, by - 24, bx + 110, by + 38], fill=(250, 214, 110))
    draw.line([(bx - 62, by + 2), (bx - 62, by + 100)], fill=(180, 140, 20), width=2)
    draw.line([(bx + 72, by + 2), (bx + 72, by + 100)], fill=(180, 140, 20), width=2)
    draw.polygon([(bx - 8, by + 116), (bx + 14, by + 116), (bx + 3, by + 130)],
                 fill=(180, 140, 20))
    gy = y + h - 66
    for rx in (bx - 70, bx - 20, bx + 30, bx + 80):
        draw.line([(rx, by + 128), (bx - 34 + (rx - (bx - 70)) * 0.45, gy)],
                  fill=(230, 230, 230), width=2)
    draw.rectangle([bx - 34, gy, bx + 38, gy + 26], fill=(120, 72, 30),
                   outline=(80, 48, 20), width=2)
    # street + umbrellas
    draw.rectangle([x, y + h - 52, x + w, y + h], fill=(24, 30, 40))
    for ux in (x + 70, x + 190, x + 330, x + 470, x + 560):
        col = (220, 60, 60) if (ux // 70) % 2 == 0 else (60, 140, 220)
        draw.arc([ux - 26, y + h - 82, ux + 26, y + h - 38], 180, 360, fill=col, width=5)
        draw.line([(ux, y + h - 60), (ux, y + h - 50)], fill=(220, 220, 220), width=2)
    draw.rectangle([x, y + h - 30, x + 258, y + h], fill=(17, 17, 17))
    draw.text((x + 10, y + h - 26), "NEW YORK  •  THANKSGIVING DAY",
              font=font(SANS_BOLD, 15), fill=(247, 243, 234))


def flame_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(40, 26, 20))
    draw.polygon([(x + w * .5, y + 12), (x + w * .78, y + h * .55),
                  (x + w * .62, y + h * .82), (x + w * .38, y + h * .82),
                  (x + w * .22, y + h * .55)], fill=(240, 120, 30))
    draw.polygon([(x + w * .5, y + 34), (x + w * .68, y + h * .62),
                  (x + w * .58, y + h * .8), (x + w * .42, y + h * .8),
                  (x + w * .32, y + h * .62)], fill=(250, 200, 60))


def rocket_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(12, 24, 48))
    for sx, sy in [(x + 18, y + 16), (x + w - 22, y + 30), (x + 30, y + h - 20),
                   (x + w - 30, y + h - 14), (x + w // 2, y + 12)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    draw.ellipse([x + w * .36, y + 14, x + w * .64, y + 78], fill=(230, 230, 235),
                 outline=(150, 150, 160), width=2)
    draw.polygon([(x + w * .36, y + 60), (x + w * .64, y + 60),
                  (x + w * .5, y + 96)], fill=(240, 90, 40))
    draw.ellipse([x + w * .45, y + 30, x + w * .55, y + 44], fill=(120, 200, 240))


def factory_icon(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(52, 40, 30))
    draw.rectangle([x + 14, y + 44, x + 64, y + h - 8], fill=(120, 120, 125))
    draw.rectangle([x + 70, y + 30, x + 104, y + h - 8], fill=(95, 95, 100))
    draw.polygon([(x + 118, y + 20), (x + 128, y + 20), (x + 124, y + h - 8),
                  (x + 114, y + h - 8)], fill=(150, 150, 155))
    draw.polygon([(x + w * .62, y + 6), (x + w * .82, y + h * .4),
                  (x + w * .7, y + h * .55), (x + w * .55, y + h * .4)],
                 fill=(240, 120, 30))


def masthead(draw, w):
    draw.text((w // 2, 18), "THE WORLD TODAY", font=font(SERIF_BLACK, 84),
              fill=INK, anchor="ma")
    hline(draw, 36, w - 36, 118, 3)
    draw.text((w // 2, 128), "FRIDAY, 27 NOVEMBER 2026  •  ONE DAY, ONE PAGE",
              font=font(SANS_BOLD, 21), fill=RED, anchor="ma")
    hline(draw, 36, w - 36, 162, 2)


def footer(draw, y):
    hline(draw, 36, W - 36, y, 2)
    draw.text((W // 2, y + 10),
              "Sources: Associated Press  •  Agence France-Presse  •  NDTV  •  "
              "The Economic Times  •  Manila Times  —  27 November 2026",
              font=font(SANS, 15), fill=GREY, anchor="ma")


def rail_item(draw, x, y, width, icon, head, body):
    """Icon left, headline beside it, body below; return y below item."""
    ih = 92
    icon(draw, x, y, 112, ih)
    hy = text_block(draw, x + 124, y, head, font(SERIF_BOLD, 21), width - 124,
                    leading=25)
    y = max(y + ih, hy) + 8
    y = text_block(draw, x, y, body, font(SANS, 17), width, leading=21)
    return y + 12


def draw_front_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d, W)
    storm_panel(d, 36, 182, 620, 300)
    y = text_block(d, 36, 500, "STORM GROUNDS THE PARADE",
                   font(SERIF_BOLD, 52), 620, leading=58)
    y = text_block(d, 36, y + 8,
                   "Thanksgiving march postponed for the first time in 100 years "
                   "as rain, wind and floods sweep the United States.",
                   font(SERIF, 25), 620, leading=31)
    y = text_block(d, 36, y + 10,
                   "Heavy rain and high winds battered the US on Thanksgiving. "
                   "The Macy's parade in New York was called off, king tides "
                   "pounded California's coast, and travel stalled nationwide.",
                   font(SANS, 19), 620, leading=25)
    # right rail
    x, rw = 688, W - 36 - 688
    d.text((x, 182), "ALSO TODAY", font=font(SANS_BOLD, 24), fill=RED)
    hline(d, x, W - 36, 216, 2)
    yy = 232
    for icon, head, body in [
            (flame_icon, "31 KILLED IN CAIRO TANKER FIRE",
             "A fuel tanker crashed and burst into flames on a highway near Cairo."),
            (factory_icon, "BLAZE SHUTS BANGKOK REFINERY",
             "A major fire injured several workers; Bangchak shut all its units."),
            (rocket_icon, "FIRST FOREIGN ASTRONAUT FLIES WITH CHINA",
             "A Pakistani astronaut joined Shenzhou-24 to the Tiangong station.")]:
        yy = rail_item(d, x, yy, rw, icon, head, body)
        hline(d, x, W - 36, yy - 2, 1, fill=RULE)
        yy += 10
    # bottom strip
    y0 = 812
    hline(d, 36, W - 36, y0, 2)
    cols = [
        ("MUSK'S $18BN PROMISE",
         "Every child in America to get two SpaceX shares, Musk says."),
        ("TRUMP: 25% TARIFF",
         "Washington proposes the levy on Indian goods after trade inquiries."),
        ("SPACE GETS CROWDED",
         "SpaceX cleared to launch up to 1m satellites; Kim vows more nukes."),
    ]
    cx = 36
    cw = 300
    for head, body in cols:
        y1 = text_block(d, cx, y0 + 14, head, font(SERIF_BOLD, 20), cw - 16,
                        fill=BLUE, leading=24)
        text_block(d, cx, y1 + 4, body, font(SANS, 17), cw - 16, leading=22)
        cx += cw + 16
    footer(d, 966)
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / "entry.png"
    img = draw_front_page()
    img.save(dest, optimize=True)
    size = dest.stat().st_size
    if size == 0 or size > 1048576:
        raise SystemExit(f"entry.png has unexpected size: {size} bytes")
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
