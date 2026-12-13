# SPDX-License-Identifier: MIT
"""The Cat Is Innocent: one 1024x1024 picture to /output/entry.png.

A ginger cat sits in perfect, prim composure -- eyes shut, paws together,
chin up -- while a trail of muddy pawprints leads in a dead straight line
from a tipped-over plant pot to its own front paws, and a single green
leaf is still stuck to its ear. Drawn at 2x, downscaled, deterministic.
"""

import os

from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
INK = (52, 38, 32)
WALL = (250, 231, 199)
WALL2 = (244, 214, 170)
FLOOR = (176, 118, 78)
FLOOR2 = (156, 102, 66)
RUG = (94, 140, 150)
RUG2 = (76, 120, 132)
FUR = (242, 150, 60)
FUR_D = (214, 112, 38)
CREAM = (255, 240, 214)
PINK = (244, 150, 150)
POT = (186, 84, 52)
POT_D = (150, 62, 40)
SOIL = (84, 56, 36)
LEAF = (72, 160, 84)
LEAF_D = (50, 128, 64)


def b(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def p(x, y):
    return (x * S, y * S)


def paw(d, cx, cy, r, angle_up=True):
    d.ellipse(b(cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=SOIL)
    for dx, dy in ((-r * 1.1, -r * 1.2), (-r * 0.4, -r * 1.55),
                   (r * 0.4, -r * 1.55), (r * 1.1, -r * 1.2)):
        d.ellipse(b(cx + dx - r * 0.42, cy + dy - r * 0.42,
                    cx + dx + r * 0.42, cy + dy + r * 0.42), fill=SOIL)


def leaf(d, cx, cy, size, flip=1):
    pts = [p(cx, cy), p(cx + flip * size * 0.7, cy - size * 0.55),
           p(cx + flip * size * 1.5, cy - size * 0.35),
           p(cx + flip * size * 0.8, cy + size * 0.25)]
    d.polygon(pts, fill=LEAF)
    d.line([p(cx, cy), p(cx + flip * size * 1.45, cy - size * 0.33)],
           fill=LEAF_D, width=4 * S)


def main() -> None:
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)
    # wall stripes + skirting + floor boards
    for x in range(0, 1024, 128):
        d.rectangle(b(x, 0, x + 64, 700), fill=WALL2)
    d.rectangle(b(0, 688, 1024, 716), fill=(255, 248, 232))
    d.rectangle(b(0, 716, 1024, 1024), fill=FLOOR)
    for y in (772, 838, 912):
        d.line([p(0, y), p(1024, y)], fill=FLOOR2, width=5 * S)
    for x, y in ((180, 716), (560, 772), (860, 838), (300, 912), (720, 912)):
        d.line([p(x, y), p(x, y + 62)], fill=FLOOR2, width=5 * S)
    # picture frame on wall, slightly crooked
    d.polygon([p(742, 92), p(952, 116), p(936, 300), p(726, 276)], fill=(120, 82, 52))
    d.polygon([p(762, 114), p(930, 134), p(918, 280), p(750, 260)], fill=(196, 226, 232))
    d.ellipse(b(800, 150, 856, 206), fill=(250, 204, 84))
    d.polygon([p(752, 258), p(830, 196), p(884, 258)], fill=(110, 168, 110))
    d.polygon([p(838, 258), p(892, 214), p(916, 258)], fill=(84, 144, 92))
    # rug
    d.ellipse(b(96, 742, 928, 990), fill=RUG)
    d.ellipse(b(140, 766, 884, 966), fill=RUG2)
    d.ellipse(b(190, 788, 834, 944), fill=RUG)
    # spilled soil mound + tipped pot (left)
    d.ellipse(b(120, 806, 420, 892), fill=SOIL)
    d.ellipse(b(170, 786, 380, 858), fill=(100, 68, 42))
    for x, y, r in ((210, 822, 12), (300, 846, 10), (350, 818, 9), (255, 800, 8)):
        d.ellipse(b(x - r, y - r, x + r, y + r), fill=(64, 42, 26))
    d.polygon([p(96, 700), p(212, 742), p(196, 842), p(84, 806)], fill=POT)
    d.polygon([p(96, 700), p(212, 742), p(206, 772), p(92, 732)], fill=POT_D)
    d.ellipse(b(58, 682, 138, 826), fill=POT_D)
    d.ellipse(b(76, 700, 124, 808), fill=(96, 44, 30))
    d.line([p(108, 730), p(150, 790), p(138, 828)], fill=POT_D, width=6 * S)
    # fallen plant, leaves splayed on the soil
    d.line([p(240, 800), p(330, 742)], fill=LEAF_D, width=8 * S)
    d.line([p(260, 792), p(300, 716)], fill=LEAF_D, width=7 * S)
    leaf(d, 322, 748, 62, 1)
    leaf(d, 292, 724, 54, -1)
    leaf(d, 348, 792, 48, 1)
    leaf(d, 226, 768, 44, -1)
    # muddy pawprint trail: pot -> cat, dead straight, alternating
    for cx, cy, r in ((392, 872, 17), (452, 838, 17), (512, 876, 17),
                      (566, 840, 17), (612, 872, 16)):
        paw(d, cx, cy, r)
    # tail curled neatly around the side
    d.arc(b(560, 690, 902, 930), 300, 150, fill=FUR_D, width=52 * S)
    d.arc(b(560, 690, 902, 930), 300, 150, fill=FUR, width=38 * S)
    for a in (330, 15, 55):
        pass
    # body: prim seated pear
    d.ellipse(b(596, 470, 876, 902), fill=FUR)
    d.ellipse(b(652, 560, 820, 880), fill=CREAM)
    # haunches
    d.ellipse(b(578, 720, 712, 902), fill=FUR)
    d.ellipse(b(762, 720, 896, 902), fill=FUR)
    d.arc(b(600, 748, 700, 886), 90, 270, fill=FUR_D, width=6 * S)
    d.arc(b(774, 748, 874, 886), 270, 90, fill=FUR_D, width=6 * S)
    # front legs straight down, paws together like a statue
    d.rounded_rectangle(b(682, 640, 730, 884), radius=22 * S, fill=FUR)
    d.rounded_rectangle(b(742, 640, 790, 884), radius=22 * S, fill=FUR)
    d.ellipse(b(672, 852, 738, 902), fill=CREAM)
    d.ellipse(b(734, 852, 800, 902), fill=CREAM)
    for x in (694, 716, 756, 778):
        d.line([p(x, 874), p(x, 896)], fill=FUR_D, width=4 * S)
    # one front paw is muddy -- the smoking gun
    d.ellipse(b(676, 862, 734, 900), fill=SOIL)
    for x in (694, 716):
        d.line([p(x, 876), p(x, 896)], fill=(64, 42, 26), width=4 * S)
    # chest stripes
    for y in (600, 640):
        d.arc(b(700, y - 26, 772, y + 26), 20, 160, fill=FUR_D, width=7 * S)
    # head, chin up
    d.polygon([p(622, 330), p(648, 196), p(730, 282)], fill=FUR)
    d.polygon([p(850, 330), p(824, 196), p(742, 282)], fill=FUR)
    d.polygon([p(640, 312), p(654, 232), p(706, 284)], fill=PINK)
    d.polygon([p(832, 312), p(818, 232), p(766, 284)], fill=PINK)
    d.ellipse(b(596, 262, 876, 552), fill=FUR)
    d.ellipse(b(660, 404, 812, 548), fill=CREAM)
    # forehead stripes
    for x in (700, 736, 772):
        d.line([p(x, 282), p(x, 330)], fill=FUR_D, width=9 * S)
    for x, y in ((618, 396), (622, 440), (854, 396), (850, 440)):
        d.line([p(x, y), p(x + (34 if x < 736 else -34), y + 8)],
               fill=FUR_D, width=8 * S)
    # serene closed eyes, raised brows of pure innocence
    d.arc(b(648, 356, 716, 412), 15, 165, fill=INK, width=8 * S)
    d.arc(b(756, 356, 824, 412), 15, 165, fill=INK, width=8 * S)
    d.arc(b(654, 330, 710, 366), 200, 340, fill=FUR_D, width=6 * S)
    d.arc(b(762, 330, 818, 366), 200, 340, fill=FUR_D, width=6 * S)
    # nose + tiny smug mouth
    d.polygon([p(720, 446), p(752, 446), p(736, 466)], fill=(214, 96, 110))
    d.arc(b(704, 452, 738, 490), 10, 130, fill=INK, width=6 * S)
    d.arc(b(734, 452, 768, 490), 50, 170, fill=INK, width=6 * S)
    # whiskers, perfectly tidy
    for x0, y0, x1, y1 in ((660, 452, 548, 432), (660, 472, 552, 478),
                           (812, 452, 924, 432), (812, 472, 920, 478)):
        d.line([p(x0, y0), p(x1, y1)], fill=(255, 255, 255), width=5 * S)
    d.ellipse(b(630, 446, 682, 478), fill=(250, 176, 150))
    d.ellipse(b(790, 446, 842, 478), fill=(250, 176, 150))
    # the leaf still stuck to its ear
    leaf(d, 806, 232, 58, 1)
    # a halo of pure innocence, worn without a hint of irony
    d.ellipse(b(656, 138, 816, 190), outline=(246, 196, 64), width=13 * S)
    d.ellipse(b(656, 138, 816, 190), outline=(252, 222, 120), width=5 * S)
    img = img.resize((1024, 1024), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)


if __name__ == "__main__":
    main()
