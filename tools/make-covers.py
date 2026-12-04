#!/usr/bin/env python3
"""Generate the demo covers as Fluent-flavoured abstract PNGs.

The art is deliberately structural rather than photographic: layered rounded
rectangles, a 24px grid and a brand ramp, so a card reads the same in light and
dark mode and no external image host is involved.

    python3 tools/make-covers.py
"""

from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "seed" / "media"
W, H = 1200, 675

# Fluent 2 brand ramp
BRAND = {
    20: "#082338",
    40: "#0c3b5e",
    60: "#0f548c",
    70: "#115ea3",
    80: "#0f6cbd",
    90: "#2886de",
    100: "#479ef5",
    120: "#77b7f7",
    140: "#b4d6fa",
    160: "#ebf3fc",
}

ACCENTS = {
    "blue": (BRAND[80], BRAND[120], BRAND[160]),
    "navy": (BRAND[40], BRAND[80], BRAND[140]),
    "teal": ("#0b6a5b", "#4fb3a2", "#d9f2ec"),
    "purple": ("#5b3fa8", "#9b83e0", "#ece7fb"),
    "gold": ("#8a5a00", "#d9a441", "#fdf1d6"),
    "rose": ("#a4264b", "#e0708f", "#fbe4ea"),
    "green": ("#3c6e1e", "#7fb45c", "#e6f3da"),
    "slate": ("#3b3a39", "#7a7876", "#e8e6e4"),
}


def rounded(draw: ImageDraw.ImageDraw, box, radius, fill):
    draw.rounded_rectangle(box, radius=radius, fill=fill)


def grid(colour, step=50, alpha=26):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    fill = ImageColor.getrgb(colour) + (alpha,)
    for x in range(0, W, step):
        od.line([(x, 0), (x, H)], fill=fill, width=1)
    for y in range(0, H, step):
        od.line([(0, y), (W, y)], fill=fill, width=1)
    return overlay


def cover(name: str, accent: str, seed: int):
    deep, mid, tint = ACCENTS[accent]
    random.seed(seed)
    base = Image.new("RGB", (W, H), "#f7f7f7")
    draw = ImageDraw.Draw(base)

    # Quiet diagonal field
    for i in range(14):
        offset = i * 90
        draw.polygon(
            [(offset, H), (offset + 220, H), (offset + 520, 0), (offset + 300, 0)],
            fill=tint if i % 2 == 0 else "#ffffff",
        )

    base = base.filter(ImageFilter.GaussianBlur(0.4))
    base = Image.alpha_composite(base.convert("RGBA"), grid("#ffffff", 50, 30))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # Brand plate
    d.rounded_rectangle((70, 80, 470, 595), radius=24, fill=deep + "f2")
    d.rounded_rectangle((104, 118, 436, 557), radius=16, outline=mid + "cc", width=2)

    # Stepped ramp bars inside the plate
    bar_heights = [56, 88, 120, 152, 184, 216]
    for i, height in enumerate(bar_heights):
        x = 132 + i * 48
        d.rounded_rectangle(
            (x, 520 - height, x + 30, 520),
            radius=8,
            fill=(mid if i % 2 else tint) + "e6",
        )

    # Floating surface cards
    cards = [
        (520, 120, 1090, 300, 18, "#fffffff2"),
        (560, 340, 960, 540, 18, "#fffffff2"),
        (980, 380, 1140, 560, 18, tint + "f2"),
    ]
    for x1, y1, x2, y2, radius, fill in cards:
        d.rounded_rectangle((x1 + 8, y1 + 10, x2 + 8, y2 + 10), radius=radius, fill="#00000018")
        d.rounded_rectangle((x1, y1, x2, y2), radius=radius, fill=fill)
        # A hairline keeps the white cards legible when the cover is ~300px wide.
        d.rounded_rectangle((x1, y1, x2, y2), radius=radius, outline="#24242433", width=2)

    # Micro-details so the empty surfaces read as authored, not unfinished.
    d.ellipse((1020, 420, 1100, 500), outline=deep + "55", width=4)
    d.ellipse((1048, 448, 1072, 472), fill=deep + "cc")
    d.rounded_rectangle((598, 352, 626, 380), radius=6, fill=mid + "cc")
    d.rounded_rectangle((604, 362, 620, 368), radius=3, fill="#ffffff")


    # Type specimen lines
    for i, width in enumerate([420, 360, 250]):
        d.rounded_rectangle((560, 158 + i * 34, 560 + width, 172 + i * 34), radius=7, fill=deep + "33")

    # Controls
    d.rounded_rectangle((560, 424, 700, 468), radius=6, fill=deep + "e6")
    d.rounded_rectangle((716, 424, 860, 468), radius=6, outline=deep + "66", width=2)

    # Accent circle
    d.ellipse((1010, 170, 1150, 310), fill=mid + "33")
    d.ellipse((1040, 200, 1120, 280), fill=mid + "cc")

    out = Image.alpha_composite(base, layer)

    # Fine corner mark
    dd = ImageDraw.Draw(out)
    dd.rounded_rectangle((1090, 610, 1130, 650), radius=8, fill=deep + "ff")
    dd.line([(1100, 630), (1120, 630)], fill="#ffffff", width=3)

    out.convert("RGB").save(OUT / f"{name}.png", optimize=True)
    print("wrote", OUT / f"{name}.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    covers = [
        ("cover-fluent", "blue", 11),
        ("cover-tokens", "navy", 22),
        ("cover-light-dark", "slate", 33),
        ("cover-typography", "gold", 44),
        ("cover-content-model", "teal", 55),
        ("cover-motion", "purple", 66),
        ("cover-edge", "green", 77),
        ("cover-accessibility", "rose", 88),
    ]
    for name, accent, seed in covers:
        cover(name, accent, seed)


if __name__ == "__main__":
    main()
