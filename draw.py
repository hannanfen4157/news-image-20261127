#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page, 1024x1024 PNG.

Stories verified against wire reporting (Reuters/AP) on 27 Nov 2026.
Deterministic: no network, no time, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
BLACK = (15, 15, 15)
RED = (178, 34, 34)
BLUE = (0, 51, 102)
GOLD = (212, 175, 55)
TEAL = (0, 102, 102)
GREY = (90, 90, 90)
PANEL = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Outer frame
d.rectangle([6, 6, W - 7, H - 7], outline=BLACK, width=4)

# ---------- Masthead ----------
d.rectangle([10, 10, W - 11, 128], fill=BLACK)
d.text((512, 26), "THE WORLD TODAY", font=font(SERIF_B, 58),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 92), "FRIDAY 27 NOVEMBER 2026  •  ONE DAY'S WORLD NEWS IN ONE IMAGE",
       font=font(SANS_B, 21), fill=GOLD, anchor="ma")

# ---------- Lead story: EU summit ----------
lx, ly, lw, lh = 24, 142, 976, 252
d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=BLACK, width=2)
d.rectangle([lx, ly, lx + lw, ly + 34], fill=BLUE)
d.text((lx + 14, ly + 5), "EUROPE  •  LEAD STORY", font=font(SANS_B, 20), fill=(255, 255, 255))
# EU stars circle, right side
cx, cy, r = lx + lw - 128, ly + 128, 78
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLUE, outline=GOLD, width=3)
for i in range(12):
    a = -math.pi / 2 + i * math.pi / 6
    sx, sy = cx + 60 * math.cos(a), cy + 60 * math.sin(a)
    d.regular_polygon((sx, sy, 7), 5, rotation=-90, fill=GOLD)
d.text((cx, ly + 216), "€1.58 TRILLION", font=font(SANS_B, 22), fill=BLUE, anchor="ma")
# Lead text, left side
tx = lx + 18
d.text((tx, ly + 48), "EU leaders deadlocked", font=font(SERIF_B, 40), fill=INK)
d.text((tx, ly + 96), "over budget and Ukraine aid", font=font(SERIF_B, 40), fill=INK)
body = ("A two-day summit in Brussels ended its first day with no deal on the "
        "2028–2034 budget or a €45 billion loan for Ukraine. A deal is now "
        "aimed for 17–18 December.")
draw_text_block(d, tx, ly + 152, body, font(SANS, 22), INK, 630, 29)

# ---------- Story panels (2 x 2 grid) ----------
stories = [
    ("MIDDLE EAST", RED, "Gaza: Hamas weighs response",
     "Israeli strikes killed 10 people in Gaza on Thursday, including a senior "
     "Hamas official. Hamas is consulting factions on a response.", "10", "killed in Gaza"),
    ("UKRAINE  •  DIPLOMACY", TEAL, "Biggest prisoner swap 'very soon'",
     "US envoy Jared Kushner says thousands could come home before Christmas "
     "in the largest Russia–Ukraine exchange of the war.", "1,000+", "prisoners each side"),
    ("UNITED STATES", (120, 72, 0), "Black Friday: shoppers spend, warily",
     "US holiday sales are forecast to rise 4.2% to just over $1 trillion, "
     "but 82% of shoppers say they are cutting back.", "$1 TN", "holiday sales forecast"),
    ("ASIA  •  SECURITY", BLUE, "Japan plans ¥56.3 trillion defence build-up",
     "Tokyo is considering $353 billion in defence spending over five years "
     "from fiscal 2027 — below what the military sought.", "¥56.3 TN", "five-year plan"),
]

px, py = 24, 410
pw, ph = 481, 236
gap = 14
for i, (tag, color, head, body, big, biglabel) in enumerate(stories):
    x = px + (i % 2) * (pw + gap)
    y = py + (i // 2) * (ph + gap)
    d.rectangle([x, y, x + pw, y + ph], fill=PANEL, outline=BLACK, width=2)
    d.rectangle([x, y, x + pw, y + 32], fill=color)
    d.text((x + 12, y + 5), tag, font=font(SANS_B, 18), fill=(255, 255, 255))
    hy = draw_text_block(d, x + 14, y + 44, head, font(SERIF_B, 26), INK, pw - 28, 31)
    by = draw_text_block(d, x + 14, hy + 6, body, font(SANS, 18), INK, pw - 28, 24)
    # big number strip at the bottom of the panel
    d.rectangle([x, y + ph - 40, x + pw, y + ph], fill=(240, 236, 224))
    d.text((x + 14, y + ph - 36), big, font=font(SANS_B, 24), fill=color)
    d.text((x + 14 + d.textlength(big, font=font(SANS_B, 24)) + 12, y + ph - 32),
           biglabel, font=font(SANS, 19), fill=GREY)

# ---------- Duterte strip (full width, below grid) ----------
# (grid ends at 410 + 2*236 + 14 = 896; footer below)
fy = 906
d.rectangle([24, fy, 1000, fy + 52], fill=BLACK)
d.text((38, fy + 6), "ALSO TODAY", font=font(SANS_B, 20), fill=GOLD)
d.text((38, fy + 28), "Duterte goes on trial at the ICC on Monday, aged 81 — charged over 85 murders, 2011–2018",
       font=font(SANS, 19), fill=(255, 255, 255))

# ---------- Footer ----------
fy2 = 968
d.text((24, fy2), "Trump says Putin may attend the G20 in Florida, 14–15 Dec  •  IAEA seeks a ceasefire to repair",
       font=font(SANS, 16), fill=GREY)
d.text((24, fy2 + 20), "Zaporizhzhia's power link  •  Serbia sets early elections for 27 December",
       font=font(SANS, 16), fill=GREY)
d.text((1000, fy2 + 20), "Drawn from wire reporting, 27 Nov 2026",
       font=font(SANS, 15), fill=GREY, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
