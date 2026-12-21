#!/usr/bin/env python3
"""One image: rain starts the second the laundry goes out.

Drawn with Pillow only, no text anywhere: a clothesline of fresh
bright laundry under a sky that is half sunshine, half one fat
grey cloud; the first huge raindrops already splashing on the
white shirt; the owner below, empty basket in hand, staring up
in disbelief at a sky that clearly waited for this moment.
"""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (150, 195, 230))
d = ImageDraw.Draw(img, "RGBA")

# --- sky: sunny left, storm creeping in from the right ---
for x in range(W):
    t = x / W
    d.line([(x, 0), (x, 760)],
           fill=(int(140 + 30 * t), int(200 - 70 * t), int(235 - 45 * t)))
# sun, still shining on the left like nothing is wrong
d.ellipse([60, 60, 230, 230], fill=(255, 214, 84))
for a in range(0, 360, 30):
    x1 = 145 + 105 * math.cos(math.radians(a))
    y1 = 145 + 105 * math.sin(math.radians(a))
    x2 = 145 + 140 * math.cos(math.radians(a))
    y2 = 145 + 140 * math.sin(math.radians(a))
    d.line([(x1, y1), (x2, y2)], fill=(255, 200, 60), width=10)
# one enormous grey cloud parked exactly over the laundry
for cx, cy, r in [(560, 150, 150), (720, 110, 180), (880, 160, 150),
                  (650, 200, 160), (820, 210, 140)]:
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62],
              fill=(96, 104, 122))
d.rounded_rectangle([430, 130, 1010, 270], 70, fill=(96, 104, 122))
for cx, cy, r in [(600, 235, 90), (760, 250, 100), (900, 240, 80)]:
    d.ellipse([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
              fill=(78, 86, 104))

# --- ground ---
d.rectangle([0, 760, W, H], fill=(104, 168, 92))
for x in range(0, W, 46):
    d.line([(x, 1024), (x + 26, 800)], fill=(88, 150, 78), width=6)

# --- clothesline poles and sagging line ---
for px in (120, 904):
    d.rectangle([px - 9, 330, px + 9, 830], fill=(120, 84, 52))
    d.line([(px - 46, 356), (px + 46, 356)], fill=(120, 84, 52), width=10)
line_pts = []
for x in range(120, 905, 8):
    sag = 44 * math.sin(math.pi * (x - 120) / 784)
    line_pts.append((x, 352 + sag))
d.line(line_pts, fill=(60, 60, 66), width=5)


def line_y(x):
    return 352 + 44 * math.sin(math.pi * (x - 120) / 784)


def shirt(x, color, stripe=None):
    y = line_y(x + 55)
    d.polygon([(x, y + 26), (x + 34, y + 4), (x + 76, y + 4),
               (x + 110, y + 26), (x + 88, y + 66), (x + 88, y + 168),
               (x + 22, y + 168), (x + 22, y + 66)], fill=color,
              outline=(70, 70, 80))
    if stripe:
        d.rectangle([x + 22, y + 96, x + 88, y + 122], fill=stripe)
    for px in (x + 34, x + 68):
        d.rectangle([px, y - 14, px + 9, y + 16], fill=(240, 180, 60))


def towel(x, color):
    y = line_y(x + 45)
    d.rectangle([x, y, x + 90, y + 150], fill=color, outline=(70, 70, 80))
    d.line([(x, y + 118), (x + 90, y + 118)], fill=(255, 255, 255), width=8)
    for px in (x + 12, x + 68):
        d.rectangle([px, y - 14, px + 9, y + 16], fill=(240, 180, 60))


def socks(x, color):
    y = line_y(x + 30)
    for dx in (0, 38):
        d.polygon([(x + dx, y), (x + dx + 26, y), (x + dx + 26, y + 62),
                   (x + dx + 46, y + 84), (x + dx + 40, y + 108),
                   (x + dx, y + 96)], fill=color, outline=(70, 70, 80))
        d.rectangle([x + dx + 8, y - 14, x + dx + 17, y + 12],
                    fill=(240, 180, 60))


# fresh laundry, bright and dry, hung seconds ago
shirt(185, (250, 250, 246))            # the white shirt takes the hit
shirt(345, (238, 92, 92), stripe=(255, 220, 120))
towel(505, (84, 160, 220))
shirt(635, (96, 196, 120), stripe=(250, 250, 246))
socks(785, (250, 180, 60))

# --- the first fat raindrops, only over the laundry ---
drops = [(250, 300), (300, 430), (420, 330), (470, 500), (560, 380),
         (620, 300), (700, 460), (760, 350), (840, 430), (880, 300),
         (380, 560), (660, 580), (520, 620), (800, 600)]
for x, y in drops:
    d.polygon([(x, y - 34), (x - 13, y + 8), (x + 13, y + 8)],
              fill=(70, 140, 235))
    d.ellipse([x - 14, y - 4, x + 14, y + 24], fill=(70, 140, 235))
    d.ellipse([x - 6, y + 2, x + 2, y + 14], fill=(190, 225, 255))
# splash crowns where drops already hit the white shirt and ground
for x, y in [(240, 470), (285, 520), (430, 640), (700, 700), (860, 720)]:
    for a in (-50, -25, 0, 25, 50):
        d.line([(x, y), (x + 30 * math.sin(math.radians(a)),
                         y - 30 * math.cos(math.radians(a)))],
               fill=(90, 160, 240), width=6)
    d.ellipse([x - 26, y - 6, x + 26, y + 8], outline=(90, 160, 240), width=5)
# dark wet blotches blooming on the white shirt
for x, y, r in [(238, 478, 26), (282, 528, 20), (255, 560, 15)]:
    d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7],
              fill=(150, 180, 215, 200))

# --- the owner: empty basket, face turned up in disbelief ---
ox, oy = 470, 800
d.polygon([(ox - 52, oy + 40), (ox + 52, oy + 40), (ox + 66, oy + 190),
           (ox - 66, oy + 190)], fill=(240, 150, 60))          # dress
d.line([(ox - 40, oy + 70), (ox - 118, oy + 140)],
       fill=(244, 194, 150), width=26)                          # arm to basket
d.line([(ox + 40, oy + 70), (ox + 96, oy + 6)],
       fill=(244, 194, 150), width=26)                          # arm raised at sky
d.ellipse([ox + 84, oy - 22, ox + 116, oy + 14], fill=(244, 194, 150))
d.line([(ox - 30, oy + 190), (ox - 34, oy + 238)],
       fill=(244, 194, 150), width=24)
d.line([(ox + 30, oy + 190), (ox + 38, oy + 238)],
       fill=(244, 194, 150), width=24)
# head tilted up
d.ellipse([ox - 52, oy - 78, ox + 52, oy + 34], fill=(248, 205, 160))
d.pieslice([ox - 58, oy - 92, ox + 58, oy + 30], 150, 390,
           fill=(92, 58, 36))                                   # hair
d.ellipse([ox + 34, oy - 96, ox + 78, oy - 52], fill=(92, 58, 36))  # bun
for ex in (-26, 14):                                            # wide eyes, up
    d.ellipse([ox + ex, oy - 52, ox + ex + 24, oy - 26],
              fill=(255, 255, 255))
    d.ellipse([ox + ex + 7, oy - 52, ox + ex + 17, oy - 40],
              fill=(40, 36, 36))
d.line([(ox - 28, oy - 66), (ox - 4, oy - 74)], fill=(92, 58, 36), width=6)
d.line([(ox + 12, oy - 74), (ox + 36, oy - 66)], fill=(92, 58, 36), width=6)
d.ellipse([ox - 12, oy - 8, ox + 14, oy + 22], fill=(150, 70, 60))  # open mouth
# one drop landing right on her forehead
d.polygon([(ox, oy - 128), (ox - 11, oy - 92), (ox + 11, oy - 92)],
          fill=(70, 140, 235))
d.ellipse([ox - 12, oy - 100, ox + 12, oy - 76], fill=(70, 140, 235))
# the empty laundry basket, job just finished
bx, by = 300, 905
d.polygon([(bx, by), (bx + 150, by), (bx + 132, by + 86), (bx + 18, by + 86)],
          fill=(196, 150, 96), outline=(140, 104, 62))
for i in range(1, 5):
    d.line([(bx + i * 30, by + 4), (bx + 14 + i * 26, by + 82)],
           fill=(140, 104, 62), width=5)
d.line([(bx, by + 30), (bx + 146, by + 30)], fill=(140, 104, 62), width=5)

# Revision pass: checked at thumbnail size; the cloud, the drops
# and her face all read before any detail does, so nothing moves.
# The joke needs no caption: sunshine on one side, betrayal on
# the other, and exactly one drop already on her forehead.
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)  # 1024x1024, under the cap
