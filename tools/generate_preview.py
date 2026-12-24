#!/usr/bin/env python3
"""Erzeugt preview.png (1200x630) für die WhatsApp-/Social-Vorschau.

Wird im GitHub-Actions-Workflow ausgeführt, damit im Repo nur Textdateien liegen.
Aufruf: python3 tools/generate_preview.py _site/preview.png
"""
import math
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1200, 630
OUT = sys.argv[1] if len(sys.argv) > 1 else "preview.png"
random.seed(24)

img = Image.new("RGB", (W, H), (7, 19, 31))
d = ImageDraw.Draw(img, "RGBA")

# Himmel: vertikaler Verlauf
for y in range(H):
    t = y / H
    r = int(5 + 10 * t)
    g = int(13 + 26 * t)
    b = int(24 + 42 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# Violetter Schimmer links, goldener rechts oben
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-320, 60, 420, 700], fill=(68, 1, 105, 90))
gd.ellipse([820, -260, 1420, 300], fill=(232, 196, 118, 70))
img = Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(90)))
d = ImageDraw.Draw(img, "RGBA")

# Sterne
for _ in range(220):
    x, y = random.uniform(0, W), random.uniform(0, H * 0.72)
    r = random.uniform(0.7, 2.2)
    a = random.randint(70, 230)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))

# Mond
mx, my, mr = 1062, 96, 38
moon_glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(moon_glow).ellipse([mx - 95, my - 95, mx + 95, my + 95],
                                  fill=(243, 221, 171, 80))
img = Image.alpha_composite(img, moon_glow.filter(ImageFilter.GaussianBlur(38)))
d = ImageDraw.Draw(img, "RGBA")
d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(250, 240, 210, 255))
d.ellipse([mx - 18, my - 12, mx + 2, my + 8], fill=(232, 214, 170, 120))

# Ferne Skyline mit Münsterturm
sky = [(0, 520), (0, 478), (70, 478), (70, 452), (120, 452), (120, 478),
       (185, 478), (205, 372), (225, 478), (300, 478), (300, 458), (360, 458),
       (360, 478), (1200, 478), (1200, 520)]
d.polygon(sky, fill=(10, 30, 51, 110))
for wx, wy in [(88, 492), (150, 500), (330, 494), (700, 496), (880, 490), (1060, 500)]:
    d.rectangle([wx, wy, wx + 7, wy + 10], fill=(255, 217, 138, 220))

# Schneehügel
d.ellipse([-260, 525, 760, 815], fill=(185, 210, 230, 255))
d.ellipse([420, 552, 1460, 852], fill=(233, 242, 248, 255))

# Baum (rechts)
cx, base = 945, 612
d.rectangle([cx - 16, base - 58, cx + 16, base], fill=(91, 58, 34, 255))
layers = [(252, 68), (332, 108), (412, 148), (492, 188)]  # (Spitze y, halbe Breite)
for top, half in layers:
    d.polygon([(cx, top), (cx - half, top + 128), (cx + half, top + 128)],
              fill=(24, 92, 55, 255))
    d.polygon([(cx, top), (cx - half, top + 128), (cx, top + 128)],
              fill=(34, 116, 70, 255))

# Girlanden + Kugeln
ornaments = [(912, 322, (178, 58, 72)), (982, 356, (232, 196, 118)),
             (882, 428, (42, 157, 143)), (1012, 458, (124, 92, 191)),
             (918, 522, (217, 123, 63)), (988, 556, (74, 127, 201))]
for gy, half in [(340, 84), (442, 124), (548, 164)]:
    pts = []
    for i in range(41):
        t = i / 40
        x = cx - half + 2 * half * t
        y = gy + 26 * math.sin(t * math.pi)
        pts.append((x, y))
    d.line(pts, fill=(232, 196, 118, 200), width=3)
for ox, oy, col in ornaments:
    d.ellipse([ox - 24, oy - 24, ox + 24, oy + 24], fill=col + (55,))
    d.ellipse([ox - 15, oy - 15, ox + 15, oy + 15], fill=col + (255,))
    d.ellipse([ox - 9, oy - 11, ox - 1, oy - 3], fill=(255, 255, 255, 190))

# Stern
sx, sy, sr = cx, 214, 30
star = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rad = sr if i % 2 == 0 else sr * 0.45
    star.append((sx + rad * math.cos(ang), sy + rad * math.sin(ang)))
star_glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(star_glow).ellipse([sx - 78, sy - 78, sx + 78, sy + 78],
                                  fill=(255, 214, 110, 95))
img = Image.alpha_composite(img, star_glow.filter(ImageFilter.GaussianBlur(30)))
d = ImageDraw.Draw(img, "RGBA")
d.polygon(star, fill=(255, 233, 168, 255))

# Schneeflocken
for _ in range(260):
    x, y = random.uniform(0, W), random.uniform(0, H)
    r = random.uniform(1.0, 3.4)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, random.randint(90, 220)))

# Text
def font(size, bold=False):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()

def sans(size):
    for n in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()

d.text((84, 128), "E I N   W E I H N A C H T S G R U S S", font=sans(25),
       fill=(232, 196, 118, 255))
d.text((80, 188), "Frohe", font=font(92, bold=True), fill=(255, 247, 230, 255))
d.text((80, 292), "Weihnachten", font=font(92, bold=True), fill=(243, 221, 171, 255))
d.line([(86, 428), (300, 428)], fill=(232, 196, 118, 255), width=3)
d.text((84, 444), "Tippe die Kugeln am Baum an …", font=sans(31),
       fill=(233, 242, 248, 255))
d.text((84, 488), "— von Benny", font=font(36), fill=(243, 221, 171, 255))

img.convert("RGB").save(OUT, "PNG", optimize=True)
print(f"wrote {OUT}")
