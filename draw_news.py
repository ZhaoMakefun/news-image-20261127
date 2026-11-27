"""Paint the 27 November 2026 news image.

Build-time only: the submitted program (main.py) merely copies the
finished picture into the output folder. This module draws it with
Pillow — six full-width strips, one story each, under a navy banner.
"""
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

CANVAS = 1024
EDGE = 40
BANNER_H = 170
STRIP_H = 112
STRIP_GAP = 12
FIRST_STRIP_TOP = 194

PAPER = (248, 245, 238)
INK = (26, 30, 38)
MUTED = (88, 94, 104)
CARD = (255, 255, 255)
RULE = (212, 208, 200)
NAVY = (15, 35, 63)
SCARLET = (172, 32, 32)
TEAL = (13, 110, 105)
OCHRE = (176, 126, 18)
GOLD_TEXT = (255, 214, 90)
PALE_TEXT = (198, 208, 224)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(bold, size):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


TITLE_FONT = load(True, 62)
DATE_FONT = load(True, 29)
TAG_FONT = load(True, 19)
HEAD_FONT = load(True, 30)
BODY_FONT = load(False, 19)
SMALL_FONT = load(False, 18)

STORIES = [
    {
        "place": "KUWAIT",
        "ink": SCARLET,
        "title": "Two Italians killed in drone strike on Kuwait",
        "detail": "Italian technicians hit at a Kuwaiti base; Rome blames Iran, Tehran denies it.",
    },
    {
        "place": "BRUSSELS",
        "ink": NAVY,
        "title": "EU leaders fail to agree budget and Ukraine loan",
        "detail": "Twelve hours of talks end with no deal on the 2028-34 budget or a \u20ac45bn loan.",
    },
    {
        "place": "UKRAINE",
        "ink": TEAL,
        "title": "Russia fires 155 drones at Ukraine overnight",
        "detail": "Defences down 110 of 155 drones; 27 sites hit, one killed in Zaporizhzhia.",
    },
    {
        "place": "MARKETS",
        "ink": OCHRE,
        "title": "Global stocks rally as AI trade rebounds",
        "detail": "Nasdaq futures up 2.7% as AI shares rebound; Shanghai climbs 3.7% on the day.",
    },
    {
        "place": "CONGO",
        "ink": SCARLET,
        "title": "Congo Ebola outbreak passes 12,000 cases",
        "detail": "12,021 cases and 5,904 deaths; fighting in Ituri disrupts the response.",
    },
    {
        "place": "NEW ZEALAND",
        "ink": TEAL,
        "title": "New Zealand parliament deadlocked after count",
        "detail": "Ruling coalition holds 65 of 130 seats, one short of a majority.",
    },
]


def paint_strip(draw, top, story):
    left = EDGE
    right = CANVAS - EDGE
    draw.rounded_rectangle(
        [left, top, right, top + STRIP_H], radius=12, fill=CARD, outline=RULE, width=2
    )
    draw.rectangle([left, top, left + 10, top + STRIP_H], fill=story["ink"])
    text_x = left + 28
    draw.text((text_x, top + 13), story["place"], font=TAG_FONT, fill=story["ink"])
    draw.text((text_x, top + 38), story["title"], font=HEAD_FONT, fill=INK)
    draw.text((text_x, top + 78), story["detail"], font=BODY_FONT, fill=MUTED)


def main():
    picture = Image.new("RGB", (CANVAS, CANVAS), PAPER)
    draw = ImageDraw.Draw(picture)
    draw.rectangle([0, 0, CANVAS, BANNER_H], fill=NAVY)
    draw.text((EDGE, 24), "WORLD NEWS", font=TITLE_FONT, fill=(255, 255, 255))
    draw.text((EDGE, 104), "FRIDAY 27 NOVEMBER 2026", font=DATE_FONT, fill=GOLD_TEXT)
    draw.text(
        (EDGE, 136),
        "Six stories that defined the day",
        font=SMALL_FONT,
        fill=PALE_TEXT,
    )
    for index, story in enumerate(STORIES):
        top = FIRST_STRIP_TOP + index * (STRIP_H + STRIP_GAP)
        paint_strip(draw, top, story)
    footer_top = FIRST_STRIP_TOP + 6 * STRIP_H + 5 * STRIP_GAP + 22
    draw.line([EDGE, footer_top, CANVAS - EDGE, footer_top], fill=RULE, width=2)
    draw.text(
        (EDGE, footer_top + 12),
        "Reported 27 November 2026 \u00b7 One image, six stories, five regions",
        font=SMALL_FONT,
        fill=MUTED,
    )
    out_path = "/home/hatch/workspace/makefun-bounty/news-image-20261127/entry.png"
    picture.save(out_path, optimize=True)
    print("image written:", out_path)


if __name__ == "__main__":
    main()
