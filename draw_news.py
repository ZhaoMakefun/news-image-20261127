"""Draw the news image for 27 November 2026 (build-time tool only).

Not part of the entry program: main.py is the entrypoint and only copies
entry.png to /output/entry.png. This script is how the image itself was
made, with Pillow, so the text stays crisp and legible.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (250, 247, 240)
INK = (24, 28, 36)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
TEAL = (14, 116, 110)
GOLD = (180, 130, 20)
GREY = (90, 96, 106)
CARD = (255, 255, 255)
LINE = (210, 206, 198)

def font(name, size):
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)

F_TITLE = font("DejaVuSans-Bold.ttf", 64)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_TAG = font("DejaVuSans-Bold.ttf", 20)
F_HEAD = font("DejaVuSans-Bold.ttf", 29)
F_BODY = font("DejaVuSans.ttf", 21)
F_FOOT = font("DejaVuSans.ttf", 19)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header
d.rectangle([0, 0, W, 168], fill=NAVY)
d.text((36, 26), "WORLD NEWS", font=F_TITLE, fill=(255, 255, 255))
d.text((36, 106), "FRIDAY  27  NOVEMBER  2026", font=F_DATE, fill=(255, 214, 90))
d.text((36, 138), "Six stories that defined the day", font=F_FOOT, fill=(200, 210, 225))

panels = [
    ("KUWAIT", RED, "Two Italians killed in\ndrone strike on Kuwait",
     "Technicians hit at a Kuwaiti military\nsite; Italy blames Iran, Tehran denies it."),
    ("BRUSSELS", NAVY, "EU leaders fail to agree\nbudget and Ukraine loan",
     "Twelve hours of talks end with no deal\non the 2028-34 budget or a \u20ac45bn loan."),
    ("UKRAINE", TEAL, "Russia fires 155 drones\nat Ukraine overnight",
     "Air defences down 110; strikes hit 27\nsites, one killed in Zaporizhzhia."),
    ("MARKETS", GOLD, "Global stocks rally as\nAI trade rebounds",
     "Nasdaq futures up 2.7%; Shanghai\nclimbs 3.7% on the day."),
    ("CONGO", RED, "Congo Ebola outbreak\npasses 12,000 cases",
     "12,021 infections and 5,904 deaths;\nfighting in Ituri disrupts the response."),
    ("NEW ZEALAND", TEAL, "New Zealand parliament\ndeadlocked after count",
     "Ruling coalition holds 65 of 130 seats,\none short of a majority."),
]

# 2 columns x 3 rows of cards
x0, y0 = 28, 192
cw, ch, gap = 472, 240, 16
for i, (tag, color, head, body) in enumerate(panels):
    x = x0 + (i % 2) * (cw + gap)
    y = y0 + (i // 2) * (ch + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=14, fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y, x + cw, y + 6], fill=color)
    d.text((x + 20, y + 22), tag, font=F_TAG, fill=color)
    d.text((x + 20, y + 52), head, font=F_HEAD, fill=INK)
    d.text((x + 20, y + 152), body, font=F_BODY, fill=GREY)

# Footer
d.line([28, 958, W - 28, 958], fill=LINE, width=2)
d.text((28, 970), "Reported 27 November 2026  \u00b7  One image, six stories, five regions",
       font=F_FOOT, fill=GREY)

img.save("/home/hatch/workspace/makefun-bounty/news-image-20261127/entry.png", optimize=True)
print("saved, bytes:", len(open("/home/hatch/workspace/makefun-bounty/news-image-20261127/entry.png", "rb").read()))
