# THE WORLD — Sunday, 29 November 2026.
#
# Draws the front page for news-image-20261129 with Pillow: flat vector
# scenes plus real text, fully deterministic (same input, same bytes).
# Run: python3 render.py  ->  writes entry.png next to this file.
#
# The six stories were all checked against the day's reporting before
# they were drawn: each happened, or was first reported, on 29 November
# 2026 in some time zone (see README.md for the date notes).

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
SKY = (178, 205, 224)
SAND = (232, 214, 176)
RULE = (26, 26, 26)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_BLK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, leading, color=INK):
    """Draw wrapped paragraph; returns the y below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=color)
    return y + 22


def headline(draw, x, y, text, fnt, width, leading):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---------------------------------------------------------------- masthead
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

d.text((512, 18), "THE WORLD", font=font(SERIF_BLK, 92),
       fill=INK, anchor="ma")
rule(d, 32, 128, 992, 3)
d.text((32, 138), "SUNDAY, 29 NOVEMBER 2026", font=font(SANS_B, 17),
       fill=RED)
d.text((992, 138), "SIX STORIES FROM AROUND THE GLOBE",
       font=font(SANS_B, 17), fill=INK, anchor="ra")

# ---------------------------------------------------------------- lead: LA quake
LY = 168
d.rectangle([32, LY, 992, 468], outline=INK, width=2)
# illustration panel on the right: cracked street, tilted towers, seismograph
ix0, iy0, ix1, iy1 = 640, LY + 8, 984, 330
d.rectangle([ix0, iy0, ix1, iy1], fill=SKY)
d.polygon([(ix0, iy1), (ix0, 250), (760, 250), (ix1, 300), (ix1, iy1)],
          fill=(120, 130, 140))
# two tilted buildings
d.polygon([(700, 250), (700, 190), (748, 178), (748, 250)], fill=(70, 70, 78))
d.polygon([(770, 250), (770, 205), (812, 198), (812, 250)], fill=(96, 96, 104))
for bx, by in [(700, 190), (770, 205)]:
    for wy in range(by + 8, 244, 14):
        d.rectangle([bx + 6, wy, bx + 16, wy + 8], fill=(230, 220, 180))
        d.rectangle([bx + 24, wy, bx + 34, wy + 8], fill=(230, 220, 180))
# jagged crack across the ground
crack = [(ix0, 300), (700, 288), (730, 306), (770, 292), (810, 310),
         (850, 296), (890, 312), (ix1, 300)]
d.line(crack, fill=INK, width=4)
# seismograph strip
d.rectangle([ix0, 336, ix1, 392], fill=(255, 255, 255), outline=INK, width=2)
pts = [(ix0 + 4, 364)]
import random as _r
_r.seed(29)
x = ix0 + 4
while x < ix1 - 8:
    pts.append((x, 364 + _r.choice([-22, -10, 0, 10, 22, 34, -30])))
    x += 9
pts.append((ix1 - 4, 364))
d.line(pts, fill=RED, width=2)
d.text((ix0 + 8, 398), "M 5.0  ·  OFF MANHATTAN BEACH",
       font=font(SANS_B, 14), fill=RED)
d.text((ix0 + 8, 420), "BIGGEST SINCE 2014",
       font=font(SANS_B, 14), fill=INK)

y = kicker(d, 48, LY + 14, "EARTHQUAKE  ·  CALIFORNIA")
y = headline(d, 48, y, "5.0 quake rattles Los Angeles",
             font(SERIF_B, 40), 560, 46)
y += 6
y = para(d, 48, y,
         "A magnitude 5.0 earthquake struck off Manhattan Beach, the "
         "strongest to hit the region since 2014. Dozens of aftershocks "
         "followed, the largest 4.5, shaking homes across Los Angeles "
         "and sending shoppers into the streets.",
         font(SANS, 18), 560, 25)
y += 8
para(d, 48, y,
     "No major damage was reported, but the shaking was felt by millions "
     "across the city.",
     font(SANS, 18), 560, 25)

# ---------------------------------------------------------------- middle row
MY = 484
# Spain, left half
d.rectangle([32, MY, 500, 772], outline=INK, width=2)
d.rectangle([48, MY + 10, 484, MY + 100], fill=(250, 226, 120))
d.rectangle([48, MY + 10, 484, MY + 28], fill=(198, 12, 48))
d.rectangle([48, MY + 82, 484, MY + 100], fill=(198, 12, 48))
d.text((266, MY + 32), "VOTE", font=font(SERIF_BLK, 36), fill=RED,
       anchor="ma")
y = kicker(d, 48, MY + 112, "ELECTION  ·  SPAIN")
y = headline(d, 48, y, "Spain votes as far right eyes power",
             font(SERIF_B, 27), 436, 30)
y += 4
para(d, 48, y,
     "Spaniards vote in a snap election today. Polls point to a "
     "centre-right win, with the People's Party and far-right Vox set "
     "for a majority — Vox in national government for the first time "
     "since the Franco era.",
     font(SANS, 15), 436, 20)

# Saudi, right half
d.rectangle([524, MY, 992, 772], outline=INK, width=2)
d.rectangle([540, MY + 10, 976, MY + 100], fill=(222, 226, 232))
# dashed trajectory from a small missile to the interception burst
mx, my = 580, MY + 30
d.polygon([(mx, my), (mx + 34, my + 8), (mx, my + 16)], fill=RED)
d.line([(mx + 34, my + 8), (700, MY + 52)], fill=INK, width=2)
for t in range(0, 11):
    px = mx + 34 + (700 - (mx + 34)) * t / 10
    py = my + 8 + (MY + 52 - (my + 8)) * t / 10
    if t % 2 == 0:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)
import math as _m
bx, by = 740, MY + 55
for ang in range(0, 360, 45):
    x0 = bx + int(16 * _m.cos(_m.radians(ang)))
    y0 = by + int(16 * _m.sin(_m.radians(ang)))
    x1 = bx + int(30 * _m.cos(_m.radians(ang)))
    y1 = by + int(30 * _m.sin(_m.radians(ang)))
    d.line([(x0, y0), (x1, y1)], fill=RED, width=3)
d.text((758, MY + 78), "INTERCEPTED", font=font(SANS_B, 14), fill=INK,
       anchor="ma")
y = kicker(d, 540, MY + 112, "MISSILES  ·  SAUDI ARABIA")
y = headline(d, 540, y, "Saudi stops two Houthi missiles",
             font(SERIF_B, 27), 436, 30)
y += 4
para(d, 540, y,
     "Saudi air defences intercepted two Houthi ballistic missiles "
     "aimed at the Eastern Province today. The coalition said it "
     "destroyed the launch platform in Yemen used in the attack on "
     "Jazan.",
     font(SANS, 15), 436, 20)

# ---------------------------------------------------------------- bottom row
BY = 788
cols = [(32, 336), (360, 664), (688, 992)]
stories = [
    ("ISRAEL  ·  UNITY TALKS",
     "Netanyahu offers rival first turn as PM",
     "Benjamin Netanyahu proposed a unity government in which rival "
     "Gadi Eisenkot serves first as prime minister. The two meet for "
     "talks in Herzliya today after weeks of deadlock."),
    ("CYBERATTACK  ·  BRITAIN",
     "Benefits system still offline after hack",
     "Britain's pensions and benefits system stayed offline today "
     "after a deliberate cyberattack on the Department for Work and "
     "Pensions. Payments continue as normal, officials said."),
    ("FLOODS  ·  ECUADOR",
     "Ecuador votes as floods disrupt polls",
     "Ecuador holds local elections today as El Niño floods swamp "
     "cities in Peru and Ecuador. At least 34 people have died and "
     "47,000 have been affected across the region."),
]
for (x0, x1), (kick, head, body) in zip(cols, stories):
    d.rectangle([x0, BY, x1, 984], outline=INK, width=2)
    y = kicker(d, x0 + 14, BY + 12, kick)
    y = headline(d, x0 + 14, y, head, font(SERIF_B, 22), x1 - x0 - 28, 26)
    y += 4
    para(d, x0 + 14, y, body, font(SANS, 15), x1 - x0 - 28, 20)

# ---------------------------------------------------------------- footer
rule(d, 32, 998, 992, 2)
d.text((512, 1006),
       "THE WORLD — Sunday, 29 November 2026  ·  All six stories happened, "
       "or were first reported, on 29 November 2026.",
       font=font(SANS, 13), fill=MUTED, anchor="ma")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
