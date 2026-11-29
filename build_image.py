"""Draw the 29 November 2026 front page as a 1024x1024 PNG.

Every fact on the page comes from DOSSIER.md: six verified stories,
their section labels and their captions. No network access, no
randomness and no timestamps inside the image, so the output is
byte-deterministic for the same input.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 44
CONTENT_W = PAGE_W - 2 * MARGIN
GUTTER = 20
COLUMN_W = (CONTENT_W - GUTTER) // 2

PAPER = (247, 243, 232)
INK = (18, 18, 18)
SOFT_INK = (74, 74, 74)
ACCENT = (139, 26, 26)
RULE = (30, 30, 30)
FAINT = (196, 190, 174)
BAND = (31, 42, 68)
BAND_SOFT = (214, 216, 224)
BAND_KICKER = (235, 184, 164)
BAR_BG = (216, 211, 196)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = FONT_DIR / "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR / "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"


def _font(path, size):
    return ImageFont.truetype(str(path), size)


STORIES = [
    {
        "section": "EUROPE \u2022 SPAIN",
        "headline": "Spain votes today in snap election",
        "deck": "38.7m voters, polls 09:00-20:00 CET. 350 seats at stake; "
                "PP leads the polls and may need Vox to reach 176.",
    },
    {
        "section": "ASIA \u2022 TAIWAN",
        "headline": "KMT keeps 11 seats; DPP doubles",
        "deck": "KMT 11, DPP 10, independent 1. DPP takes Taichung; "
                "count ended early 29 Nov.",
    },
    {
        "section": "ASIA \u2022 AFGHANISTAN",
        "headline": "Kunar school blast kills 10, wounds 110",
        "deck": "Blast at a school near Asadabad; most victims are children. "
                "It came from a mining-explosives depot.",
    },
    {
        "section": "MIDDLE EAST \u2022 HORMUZ",
        "headline": "Iran claims two more tankers hit mines",
        "deck": "IRGC says both caught fire near Khasab. Unconfirmed; "
                "US Central Command disputes it.",
    },
    {
        "section": "MIDDLE EAST \u2022 ISRAEL",
        "headline": "Netanyahu: Eisenkot can go first as PM",
        "deck": "Netanyahu would go second in a rotation, after "
                "October's inconclusive election.",
    },
    {
        "section": "AMERICAS \u2022 USA",
        "headline": "Black Friday online sales hit $13.1bn",
        "deck": "US online spending up 11% to a record, Adobe says \u2014 "
                "beating its $12.9bn forecast.",
    },
]


def _wrap(draw, text, font, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        current = ""
        for word in words:
            trial = f"{current} {word}".strip()
            if not current or draw.textlength(trial, font=font) <= width:
                current = trial
            else:
                lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def _text_block(draw, x, y, text, font, fill, width, leading):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in _wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def _masthead(draw):
    draw.line([(MARGIN, 30), (PAGE_W - MARGIN, 30)], fill=RULE, width=2)
    name = "THE WORLD TODAY"
    name_font = _font(SERIF_BOLD, 62)
    name_w = draw.textlength(name, font=name_font)
    draw.text(((PAGE_W - name_w) / 2, 40), name, font=name_font, fill=INK)
    date = "SUNDAY, 29 NOVEMBER 2026"
    date_font = _font(SANS, 17)
    date_w = draw.textlength(date, font=date_font)
    draw.text(((PAGE_W - date_w) / 2, 116), date, font=date_font, fill=SOFT_INK)
    draw.line([(MARGIN, 142), (PAGE_W - MARGIN, 142)], fill=RULE, width=3)
    draw.line([(MARGIN, 148), (PAGE_W - MARGIN, 148)], fill=RULE, width=1)
    return 164


def _seats_bar(draw, x, y, width):
    label = "350 SEATS IN PLAY  \u2014  176 TO WIN"
    draw.text((x, y), label, font=_font(SANS_BOLD, 14), fill=SOFT_INK)
    bar_y = y + 24
    draw.rectangle([x, bar_y, x + width, bar_y + 12], fill=BAR_BG)
    tick = x + int(width * 176 / 350)
    draw.rectangle([tick - 2, bar_y - 4, tick + 2, bar_y + 16], fill=ACCENT)
    draw.text((tick + 9, bar_y - 5), "176", font=_font(SANS_BOLD, 14),
              fill=ACCENT)
    return bar_y + 28


def _lead(draw, y, story):
    draw.text((MARGIN, y), story["section"], font=_font(SANS_BOLD, 17),
              fill=ACCENT)
    y += 30
    y = _text_block(draw, MARGIN, y, story["headline"],
                    _font(SERIF_BOLD, 52), INK, CONTENT_W, 62)
    y += 12
    y = _text_block(draw, MARGIN, y, story["deck"],
                    _font(SERIF, 21), SOFT_INK, CONTENT_W, 28)
    y += 16
    return _seats_bar(draw, MARGIN, y, CONTENT_W)


def _column_story(draw, x, y, width, story):
    draw.text((x, y), story["section"], font=_font(SANS_BOLD, 15),
              fill=ACCENT)
    y += 26
    y = _text_block(draw, x, y, story["headline"],
                    _font(SERIF_BOLD, 29), INK, width, 36)
    y += 8
    y = _text_block(draw, x, y, story["deck"],
                    _font(SERIF, 18), SOFT_INK, width, 24)
    return y


def _pair_row(draw, y, left, right):
    left_end = _column_story(draw, MARGIN, y, COLUMN_W, left)
    right_x = MARGIN + COLUMN_W + GUTTER
    right_end = _column_story(draw, right_x, y, COLUMN_W, right)
    row_end = max(left_end, right_end)
    divider_x = MARGIN + COLUMN_W + GUTTER // 2
    draw.line([(divider_x, y), (divider_x, row_end)], fill=FAINT, width=1)
    return row_end


def _bottom_band(draw, y, story):
    top = y
    bottom = PAGE_H - 28
    draw.rectangle([MARGIN, top, PAGE_W - MARGIN, bottom], fill=BAND)
    inner_x = MARGIN + 20
    inner_w = CONTENT_W - 40
    draw.text((inner_x, top + 14), story["section"],
              font=_font(SANS_BOLD, 15), fill=BAND_KICKER)
    end = _text_block(draw, inner_x, top + 38, story["headline"],
                      _font(SERIF_BOLD, 30), (245, 244, 240), inner_w, 36)
    _text_block(draw, inner_x, end + 8, story["deck"],
                _font(SERIF, 17), BAND_SOFT, inner_w, 22)
    return bottom


def _footer(draw):
    note = "Sources: Reuters \u2022 AP \u2022 Adobe Analytics \u2022 Taiwan CEC"
    note_font = _font(SANS, 12)
    note_w = draw.textlength(note, font=note_font)
    draw.text(((PAGE_W - note_w) / 2, PAGE_H - 20), note,
              font=note_font, fill=SOFT_INK)


def compose_page():
    """Render the whole front page and return the PIL image."""
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(page)
    y = _masthead(draw)
    y = _lead(draw, y, STORIES[0])
    y += 12
    draw.line([(MARGIN, y), (PAGE_W - MARGIN, y)], fill=RULE, width=2)
    y += 14
    y = _pair_row(draw, y, STORIES[1], STORIES[2])
    y += 12
    draw.line([(MARGIN, y), (PAGE_W - MARGIN, y)], fill=RULE, width=1)
    y += 14
    y = _pair_row(draw, y, STORIES[3], STORIES[4])
    y += 14
    _bottom_band(draw, y, STORIES[5])
    _footer(draw)
    return page


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    compose_page().save(here / "entry.png", format="PNG")
    print("wrote entry.png")
