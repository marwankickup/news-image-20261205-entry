#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

All art is drawn with Pillow primitives and DejaVu/Liberation fonts.
Stories (all verified against reporting dated 5 Dec 2026):
  hero: Bitcoin falls below $50,000 (WSJ, 5 Dec)
  1: Fort Hood firing-squad execution set for 1 p.m. CT (Reuters/AP, 5 Dec)
  2: SpaceX Falcon 9 NROL-132 launch from Vandenberg (VC Star, 5 Dec)
  3: 2,700 still displaced three months after Nepal floods (IOM, 5 Dec)
Ticker: Gaza winter rains, SMAT final, World Soil Day.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (179, 38, 30)
NAVY = (16, 35, 63)
NAVY2 = (24, 52, 88)
GOLD = (201, 151, 28)
SLATE = (52, 66, 84)
SKY = (174, 205, 226)
SKY2 = (226, 238, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def panel(draw, box, fill, outline=INK, width=2):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=outline, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
f_mast = font(SERIF_B, 62)
f_date = font(SANS_B, 25)
draw_center(d, W // 2, 22, "THE WORLD IN ONE DAY", f_mast, INK)
d.line([(20, 100), (1004, 100)], fill=INK, width=3)
d.text((20, 112), "SATURDAY, 5 DECEMBER 2026", font=f_date, fill=RED)
right = "WORLD SOIL DAY"
d.text((1004 - d.textlength(right, font=f_date), 112), right, font=f_date, fill=INK)
d.line([(20, 148), (1004, 148)], fill=INK, width=2)

# ---------- hero: Bitcoin crash ----------
hx0, hy0, hx1, hy1 = 20, 162, 1004, 556
panel(d, (hx0, hy0, hx1, hy1), NAVY)
# gold bitcoin disc (drawn B with two strokes: DejaVu has no U+20BF glyph)
cx, cy, r = 120, 250, 62
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(255, 214, 90), width=3)
b_font = font(SANS_B, 76)
bw = d.textlength("B", font=b_font)
d.text((cx - bw / 2, cy - 56), "B", font=b_font, fill=(255, 255, 255))
d.line([(cx - 12, cy - 58), (cx - 12, cy + 56)], fill=(255, 255, 255), width=4)
d.line([(cx + 12, cy - 58), (cx + 12, cy + 56)], fill=(255, 255, 255), width=4)
f_hero = font(SANS_B, 47)
d.text((205, 190), "BITCOIN FALLS BELOW", font=f_hero, fill=(255, 255, 255))
d.text((205, 242), "$50,000", font=f_hero, fill=(255, 214, 90))
f_sub = font(SANS, 21)
d.text((205, 306), "Lowest since January 2024 · Worst week since 2022",
       font=f_sub, fill=(210, 220, 235))
# chart area
cx0, cy0, cx1, cy1 = 60, 350, 700, 530
d.rectangle([cx0, cy0, cx1, cy1], fill=NAVY2, outline=(70, 95, 130), width=1)
# gridlines + labels
f_lab = font(SANS, 15)
for val, yy in ((" $60k", cy0 + 8), (" $50k", cy0 + 62), (" $40k", cy0 + 118)):
    d.line([(cx0, yy + 8), (cx1, yy + 8)], fill=(60, 85, 120), width=1)
    d.text((cx0 + 4, yy - 6), val.strip(), font=f_lab, fill=(160, 175, 195))
# $50,000 dashed line
y50 = cy0 + 70
for xx in range(cx0, cx1, 14):
    d.line([(xx, y50), (min(xx + 8, cx1), y50)], fill=(255, 214, 90), width=2)
d.text((cx1 - 118, y50 - 22), "$50,000", font=font(SANS_B, 15), fill=(255, 214, 90))
# plunging price line: Mon 61k -> Fri 48.7k
pts = [(cx0 + 10, cy0 + 18), (cx0 + 120, cy0 + 26), (cx0 + 230, cy0 + 34),
       (cx0 + 340, cy0 + 30), (cx0 + 430, cy0 + 52), (cx0 + 520, cy0 + 92),
       (cx0 + 600, cy0 + 150)]
d.line(pts, fill=(255, 90, 80), width=5, joint="curve")
for px, py in pts:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 120, 110))
for day, xx in (("MON", cx0 + 10), ("TUE", cx0 + 120), ("WED", cx0 + 230),
                ("THU", cx0 + 340), ("FRI", cx0 + 600)):
    d.text((xx - 12, cy1 + 6), day, font=f_lab, fill=(160, 175, 195))
# right-hand figures
f_big = font(SANS_B, 52)
d.text((740, 360), "$49,752", font=f_big, fill=(255, 255, 255))
f_fig = font(SANS_B, 24)
d.text((740, 428), "−7.4% in a day", font=f_fig, fill=(255, 120, 110))
d.text((740, 462), "−18.5% this week", font=f_fig, fill=(255, 120, 110))
f_note = font(SANS, 18)
for i, line in enumerate(wrap(d, "AI fears shake crypto security.", font(SANS, 18), 240)):
    d.text((740, 500 + i * 22), line, font=f_note, fill=(210, 220, 235))

# ---------- three panels ----------
py0, py1 = 572, 868
pw, gap = 320, 12
panels = [
    ("FORT HOOD", "FIRING SQUAD TODAY",
     "Army to execute Fort Hood gunman Nidal Hasan at 1 p.m. CT — first military execution since 1961.",
     SLATE),
    ("SPACE", "FALCON 9 LIFTS OFF TODAY",
     "SpaceX to launch NROL-132 spy satellites from Vandenberg, California, on Saturday.",
     SKY2),
    ("NEPAL", "2,700 STILL DISPLACED",
     "Three months after Nepal's floods, the UN migration agency says families still face the cold.",
     (232, 222, 200)),
]
f_tag = font(SANS_B, 17)
f_ph = font(SANS_B, 22)
f_pb = font(SANS, 18)
for i, (tag, head, body, fill) in enumerate(panels):
    x0 = 20 + i * (pw + gap)
    x1 = x0 + pw
    panel(d, (x0, py0, x1, py1), fill)
    # illustration strip at top of each panel
    iy0, iy1 = py0 + 8, py0 + 118
    if i == 0:
        # US flag
        for s in range(7):
            d.rectangle([x0 + 14, iy0 + s * 16, x1 - 14, iy0 + s * 16 + 8],
                        fill=(178, 34, 34) if s % 2 == 0 else (245, 245, 245))
        d.rectangle([x0 + 14, iy0, x0 + 110, iy0 + 56], fill=(30, 50, 96))
        for r_ in range(4):
            for c_ in range(5):
                d.ellipse([x0 + 24 + c_ * 18, iy0 + 8 + r_ * 13,
                           x0 + 30 + c_ * 18, iy0 + 14 + r_ * 13], fill=(255, 255, 255))
    elif i == 1:
        # sky + rocket
        d.rectangle([x0 + 8, iy0, x1 - 8, iy1], fill=SKY)
        d.polygon([(x0 + 150, iy0 + 8), (x0 + 166, iy0 + 34), (x0 + 150, iy0 + 34)],
                  fill=(40, 40, 40))
        d.rectangle([x0 + 138, iy0 + 34, x0 + 162, iy0 + 96], fill=(245, 245, 245),
                    outline=(120, 120, 120))
        d.polygon([(x0 + 138, iy0 + 96), (x0 + 122, iy1 - 6), (x0 + 138, iy1 - 6)],
                  fill=(179, 38, 30))
        d.polygon([(x0 + 162, iy0 + 96), (x0 + 178, iy1 - 6), (x0 + 162, iy1 - 6)],
                  fill=(179, 38, 30))
        d.polygon([(x0 + 142, iy1 - 6), (x0 + 158, iy1 - 6), (x0 + 150, iy1 + 4)],
                  fill=(255, 160, 40))
        for sx, sy in ((x0 + 40, iy0 + 20), (x0 + 250, iy0 + 44), (x0 + 90, iy0 + 70)):
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    else:
        # mountains + tents
        d.rectangle([x0 + 8, iy0, x1 - 8, iy1], fill=(190, 205, 220))
        d.polygon([(x0 + 8, iy1), (x0 + 110, iy0 + 14), (x0 + 210, iy1)], fill=(90, 105, 130))
        d.polygon([(x0 + 120, iy1), (x0 + 220, iy0 + 30), (x1 - 8, iy1)], fill=(70, 84, 108))
        d.polygon([(x0 + 96, iy0 + 14), (x0 + 110, iy0 + 14), (x0 + 118, iy0 + 34),
                   (x0 + 102, iy0 + 34)], fill=(255, 255, 255))
        for tx in (x0 + 60, x0 + 150, x0 + 235):
            d.polygon([(tx, iy1 - 26), (tx + 22, iy1 - 26), (tx + 11, iy1 - 48)],
                      fill=(210, 110, 40), outline=(120, 60, 20))
    # headline + body
    y = py0 + 132
    d.text((x0 + 14, y), tag, font=f_tag, fill=RED)
    y += 26
    for line in wrap(d, head, f_ph, pw - 28):
        d.text((x0 + 14, y), line, font=f_ph, fill=INK)
        y += 30
    y += 6
    for line in wrap(d, body, f_pb, pw - 28):
        d.text((x0 + 14, y), line, font=f_pb, fill=(40, 40, 40))
        y += 23

# ---------- ticker ----------
ty0, ty1 = 884, 948
d.rectangle([20, ty0, 1004, ty1], fill=INK)
tick = ("WINTER RAINS FLOOD GAZA CAMPS  •  ANDHRA & BARODA REACH SMAT FINAL  •  "
        "WORLD SOIL DAY MARKED")
tick_size = 19
while d.textlength(tick, font=font(SANS_B, tick_size)) > 950 and tick_size > 10:
    tick_size -= 1
f_tick = font(SANS_B, tick_size)
tw = d.textlength(tick, font=f_tick)
d.text(((W - tw) / 2, ty0 + (ty1 - ty0 - tick_size) / 2 - 4), tick, font=f_tick,
       fill=(255, 255, 255))

# ---------- footer ----------
f_foot = font(SANS, 16)
draw_center(d, W // 2, 966, "Sources: Wall Street Journal · Reuters · AP · Cricbuzz · IOM — 5 December 2026",
            f_foot, (90, 90, 90))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
