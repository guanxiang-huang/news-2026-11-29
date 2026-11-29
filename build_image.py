#!/usr/bin/env python3
"""Build entry.png (1024x1024) for make.fun news-image-20261129.

Deterministic: no timestamps, no randomness, no network.
Requires Pillow only for this build step. The submitted main.py
needs only the Python standard library.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/news-image-20261129/entry.png"

REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, max_w, fill, leading=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def tag(draw, x, y, text, bg):
    f = font(BOLD, 17)
    w = draw.textlength(text, font=f) + 20
    draw.rounded_rectangle([x, y, x + w, y + 28], radius=6, fill=bg)
    draw.text((x + 10, y + 4), text, font=f, fill="white")
    return w


def icon_ballot(d, x, y, s):
    # Ballot box: Spain votes today.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#6D28D9")
    d.rectangle([x + 22, y + 54, x + s - 22, y + 92], fill="white")
    d.rectangle([x + 36, y + 38, x + s - 36, y + 54], fill="white")
    d.line([x + 38, y + 66, x + 48, y + 80, x + 72, y + 58], fill="#6D28D9", width=6)


def icon_bars(d, x, y, s):
    # Vote tally bars: Taiwan local elections, KMT 11 vs DPP 10.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#0E7490")
    d.rectangle([x + 22, y + 30, x + 44, y + 82], fill="#2563EB")
    d.rectangle([x + 52, y + 38, x + 74, y + 82], fill="#16A34A")
    d.rectangle([x + 18, y + 82, x + 78, y + 88], fill="white")
    d.text((x + 22, y + 8), "11-10", font=font(BOLD, 18), fill="white")


def icon_school(d, x, y, s):
    # Schoolhouse: Kunar school blast.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#B45309")
    d.polygon([(x + 12, y + 52), (x + s / 2, y + 24), (x + s - 12, y + 52)], fill="white")
    d.rectangle([x + 20, y + 52, x + s - 20, y + 88], fill="white")
    d.rectangle([x + 42, y + 64, x + 54, y + 88], fill="#B45309")
    d.rectangle([x + 24, y + 58, x + 34, y + 68], fill="#B45309")
    d.rectangle([x + 62, y + 58, x + 72, y + 68], fill="#B45309")


def icon_tanker(d, x, y, s):
    # Tanker on waves: Strait of Hormuz.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#C2410C")
    d.polygon([(x + 12, y + 60), (x + s - 12, y + 60), (x + s - 22, y + 80), (x + 22, y + 80)], fill="white")
    d.rectangle([x + 22, y + 32, x + 48, y + 60], fill="white")
    d.rectangle([x + 54, y + 42, x + 78, y + 60], fill="#FED7AA")
    for wx in (x + 14, x + 44, x + 74):
        d.arc([wx, y + 84, wx + 24, y + 98], 0, 180, fill="white", width=4)


def icon_rotation(d, x, y, s):
    # Circular arrows: Netanyahu-Eisenkot rotation offer.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#1D4ED8")
    cx, cy = x + s / 2, y + s / 2
    d.arc([cx - 30, cy - 30, cx + 30, cy + 30], 40, 200, fill="white", width=7)
    d.arc([cx - 30, cy - 30, cx + 30, cy + 30], 220, 20, fill="white", width=7)
    d.polygon([(cx + 30, cy - 18), (cx + 42, cy - 4), (cx + 22, cy - 2)], fill="white")
    d.polygon([(cx - 30, cy + 18), (cx - 42, cy + 4), (cx - 22, cy + 2)], fill="white")


def icon_bag(d, x, y, s):
    # Shopping bag: Black Friday online sales.
    d.rounded_rectangle([x, y, x + s, y + s], radius=12, fill="#FACC15")
    d.rounded_rectangle([x + 16, y + 22, x + s - 16, y + s - 8], radius=6, fill="#0F2A44")
    d.arc([x + 24, y + 8, x + s - 24, y + 28], 180, 360, fill="#0F2A44", width=4)
    d.text((x + 27, y + 30), "$", font=font(BOLD, 20), fill="white")


img = Image.new("RGB", (W, H), "#F7F3E8")
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 118], fill="#0F2A44")
d.text((28, 16), "THE WORLD IN ONE PAGE", font=font(BOLD, 46), fill="white")
d.text((28, 72), "SUNDAY  •  29 NOVEMBER 2026  •  WORLD NEWS", font=font(BOLD, 24), fill="#FACC15")
d.text((W - 28 - d.textlength("6 STORIES", font=font(BOLD, 24)), 72),
       "6 STORIES", font=font(BOLD, 24), fill="white")
d.rectangle([0, 118, W, 124], fill="#B42318")


def card(x, y, w, h, tag_text, tag_bg, headline, body, icon_fn, head_size=28, body_size=19):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill="white", outline="#D9D2BD", width=2)
    tag(d, x + 16, y + 14, tag_text, tag_bg)
    ix, iy, isz = x + 16, y + 52, 96
    icon_fn(d, ix, iy, isz)
    tx = x + 128
    tw = x + w - 16 - tx
    y2 = draw_wrapped(d, (tx, y + 52), headline, font(BOLD, head_size), tw, "#111827", leading=3)
    draw_wrapped(d, (tx, y2 + 6), body, font(REG, body_size), tw, "#374151", leading=4)


# Lead: Spain votes today
card(28, 140, 968, 208, "EUROPE  •  SPAIN", "#6D28D9",
     "Spain votes today in snap election",
     "38.7m voters, polls 09:00-20:00 CET. 350 seats at stake; PP leads the polls and may need Vox to reach 176.",
     icon_ballot, head_size=34, body_size=21)

# Row 2
card(28, 364, 476, 218, "ASIA  •  TAIWAN", "#0E7490",
     "KMT keeps 11 seats; DPP doubles",
     "KMT 11, DPP 10, independent 1. DPP takes Taichung; count ended early 29 Nov.",
     icon_bars, head_size=28, body_size=19)
card(520, 364, 476, 218, "ASIA  •  AFGHANISTAN", "#B45309",
     "Kunar school blast kills 10, wounds 110",
     "Blast at a school near Asadabad; most victims are children. It came from a mining-explosives depot.",
     icon_school, head_size=28, body_size=19)

# Row 3
card(28, 598, 476, 218, "MIDDLE EAST  •  HORMUZ", "#C2410C",
     "Iran: two more tankers hit mines",
     "IRGC says both caught fire near Khasab. Unconfirmed; US Central Command disputes it.",
     icon_tanker, head_size=28, body_size=19)
card(520, 598, 476, 218, "MIDDLE EAST  •  ISRAEL", "#1D4ED8",
     "Netanyahu: Eisenkot can go first as PM",
     "Netanyahu would go second in a rotation, after October's inconclusive election.",
     icon_rotation, head_size=28, body_size=19)

# Bottom strip: Black Friday
d.rounded_rectangle([28, 832, 996, 962], radius=12, fill="#0F2A44")
tag(d, 44, 846, "AMERICAS  •  USA", "#B45309")
icon_bag(d, 44, 884, 64)
d.text((124, 878), "BLACK FRIDAY ONLINE SALES HIT $13.1BN", font=font(BOLD, 24), fill="white")
d.text((124, 912), "US online spending up 11% to a record, Adobe says — beating its $12.9bn forecast.",
       font=font(REG, 19), fill="#D1D5DB")

# Footer
d.text((28, 978), "Sources: Reuters  •  Taiwan CEC  •  AP  •  IRNA  •  Adobe Analytics",
       font=font(REG, 16), fill="#6B7280")

img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT)
