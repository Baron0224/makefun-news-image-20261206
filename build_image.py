#!/usr/bin/env python3
"""Build the Dec 6, 2026 world-news summary image (1024x1024 PNG).

Drawn with PIL only; all text is set in code so nothing is garbled.
Stories first reported on Dec 6, 2026, verified from Dec 6 reporting
(SimpleLife daily news Dec 6, Manila Times / AP / AFP wires Dec 6,
BBC, Reuters, SCMP) citing the F-16 downing, tunnel fire, Fort Hood
execution, Reko Diq attack, Saudi coalition response and the UK spy
chief's Ukraine toll. Image is 1024x1024 per the bounty gate
(at most 1024 by 1024 pixels, at most 1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 245, 240)      # paper
NAVY = (15, 27, 45)       # header band
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (255, 255, 255)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("HORMUZ", (30, 90, 160),
     "F-16 goes down over Hormuz",
     "A U.S. F-16 went down over the Strait of Hormuz; a drone boat "
     "helped rescue the pilot. The U.S. is probing friendly fire, and "
     "Iran claimed it recovered the drone boat."),
    ("CHINA", (150, 100, 0),
     "Tunnel fire kills 26 in China",
     "A blaze in an expressway tunnel in eastern China killed 26 people "
     "trapped after a truck caught fire, state media said \u2014 the "
     "world's deadliest road tunnel fire."),
    ("FORT HOOD", (178, 34, 34),
     "Fort Hood gunman executed",
     "Ex-Army Maj. Nidal Hasan was executed by firing squad at Fort "
     "Hood, Texas \u2014 the first U.S. military execution since 1961 "
     "\u2014 for killing 13 in 2009, after a years-long legal battle."),
    ("PAKISTAN", (0, 110, 90),
     "8 killed in Pakistan mine attack",
     "Gunmen hit Barrick's Reko Diq mine camp in Balochistan, killing 8 "
     "hostages \u2014 an Australian, two South Africans and five "
     "Pakistanis; all 7 gunmen died, and a soldier was killed too."),
    ("RIYADH", (90, 60, 160),
     "Coalition hits back at Houthis",
     "The Saudi-led coalition launched a \u2018decisive military "
     "response\u2019 after Houthi attacks, as the group threatened sites "
     "in Riyadh; the coalition said it downed a missile bound for the "
     "city."),
    ("UKRAINE", (180, 90, 20),
     "600,000 Russian troops killed",
     "Britain's spy chief said more than 600,000 Russian troops have "
     "been killed in Ukraine since the full-scale invasion began nearly "
     "five years ago."),
]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header band
d.rectangle([0, 0, W, 122], fill=NAVY)
d.text((28, 12), "THE WORLD IN ONE PICTURE",
       font=font(FONT_B, 24), fill=(255, 255, 255))
d.text((28, 42), "Sunday, December 6, 2026",
       font=font(FONT_B, 36), fill=(255, 210, 90))
d.text((28, 92), "Six stories that defined the day  \u2022  AP \u2022 AFP \u2022 BBC \u2022 Reuters",
       font=font(FONT_R, 16), fill=(200, 205, 215))

# Story cards: 2 cols x 3 rows
MARGIN = 28
GAP_X = 20
GAP_Y = 18
TOP = 140
CARD_W = (W - 2 * MARGIN - GAP_X) // 2
CARD_H = (H - TOP - 24 - 2 * GAP_Y) // 3

for i, (tag, color, head, body) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x = MARGIN + col * (CARD_W + GAP_X)
    y = TOP + row * (CARD_H + GAP_Y)
    d.rounded_rectangle([x, y, x + CARD_W, y + CARD_H], radius=10, fill=CARD)
    d.text((x + 18, y + 14), tag, font=font(FONT_B, 19), fill=color)
    head_lines = wrap(d, head, font(FONT_B, 24), CARD_W - 36)
    hy = y + 42
    for ln in head_lines[:2]:
        d.text((x + 18, hy), ln, font=font(FONT_B, 24), fill=INK)
        hy += 29
    body_lines = wrap(d, body, font(FONT_R, 18), CARD_W - 36)
    by = hy + 6
    for ln in body_lines[:5]:
        d.text((x + 18, by), ln, font=font(FONT_R, 18), fill=(40, 40, 40))
        by += 26

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
