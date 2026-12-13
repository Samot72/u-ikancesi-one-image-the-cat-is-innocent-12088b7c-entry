# SPDX-License-Identifier: MIT
"""The Cat Is Innocent: one 1024x1024 picture to /output/entry.png.

A ginger cat sits in prim composure -- eyes shut, paws together, a halo
of pure innocence -- while muddy pawprints lead from a tipped plant pot
straight to its own muddy paw, a leaf still stuck to its ear.
Pure standard library: own rasterizer and PNG encoder, deterministic.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)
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
GOLD = (246, 196, 64)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        rect(int(cx - dx), y, int(cx + dx) + 1, y + 1, c)


def ring(cx, cy, rx, ry, width, c):
    for y in range(int(cy - ry - width), int(cy + ry + width) + 1):
        for x in range(int(cx - rx - width), int(cx + rx + width) + 1):
            v = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if 0.82 < v < 1.22:
                put(x, y, c)


def polygon(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(int(nodes[i]), y, int(nodes[i + 1]) + 1, y + 1, c)


def line(x0, y0, x1, y1, width, c):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s / steps
        y = y0 + (y1 - y0) * s / steps
        ellipse(x, y, width / 2, width / 2, c)


def arc(cx, cy, rx, ry, a0, a1, width, c):
    steps = 90
    prev = None
    for s in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * s / steps)
        pt = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        if prev:
            line(int(prev[0]), int(prev[1]), int(pt[0]), int(pt[1]), width, c)
        prev = pt


def paw(cx, cy, r):
    ellipse(cx, cy, r, int(r * 0.8), SOIL)
    for dx, dy in ((-1.1, -1.2), (-0.4, -1.55), (0.4, -1.55), (1.1, -1.2)):
        ellipse(cx + dx * r, cy + dy * r, int(r * 0.42), int(r * 0.42), SOIL)


def leaf(cx, cy, size, flip=1):
    polygon([(cx, cy), (cx + flip * size * 7 // 10, cy - size * 55 // 100),
             (cx + flip * size * 3 // 2, cy - size * 35 // 100),
             (cx + flip * size * 4 // 5, cy + size // 4)], LEAF)
    line(cx, cy, cx + flip * size * 3 // 2, cy - size // 3, 4, LEAF_D)


def save_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n" +
           chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) +
           chunk(b"IDAT", zlib.compress(raw, 9)) +
           chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


def main() -> None:
    rect(0, 0, W, H, WALL)
    for x in range(0, 1024, 128):
        rect(x, 0, x + 64, 700, WALL2)
    rect(0, 688, 1024, 716, (255, 248, 232))
    rect(0, 716, 1024, 1024, FLOOR)
    for y in (772, 838, 912):
        rect(0, y, 1024, y + 5, FLOOR2)
    # crooked picture frame
    polygon([(742, 92), (952, 116), (936, 300), (726, 276)], (120, 82, 52))
    polygon([(762, 114), (930, 134), (918, 280), (750, 260)], (196, 226, 232))
    ellipse(828, 178, 28, 28, (250, 204, 84))
    polygon([(752, 258), (830, 196), (884, 258)], (110, 168, 110))
    polygon([(838, 258), (892, 214), (916, 258)], (84, 144, 92))
    # rug
    ellipse(512, 866, 416, 124, RUG)
    ellipse(512, 866, 372, 100, RUG2)
    ellipse(512, 866, 322, 78, RUG)
    # spilled soil + tipped pot + fallen plant
    ellipse(270, 849, 150, 43, SOIL)
    ellipse(275, 822, 105, 36, (100, 68, 42))
    polygon([(96, 700), (212, 742), (196, 842), (84, 806)], POT)
    polygon([(96, 700), (212, 742), (206, 772), (92, 732)], POT_D)
    ellipse(98, 754, 40, 72, POT_D)
    ellipse(100, 754, 24, 54, (96, 44, 30))
    line(240, 800, 330, 742, 8, LEAF_D)
    line(260, 792, 300, 716, 7, LEAF_D)
    leaf(322, 748, 62)
    leaf(292, 724, 54, -1)
    leaf(348, 792, 48)
    leaf(226, 768, 44, -1)
    # muddy pawprint trail, pot to cat
    for cx, cy in ((392, 872), (452, 838), (512, 876), (566, 840), (612, 872)):
        paw(cx, cy, 17)
    # tail curled round the side
    arc(731, 810, 171, 120, 200, 40, 40, FUR)
    arc(731, 810, 171, 120, 200, 40, 12, FUR_D)
    # prim seated body
    ellipse(736, 686, 140, 216, FUR)
    ellipse(736, 720, 84, 160, CREAM)
    ellipse(645, 811, 67, 91, FUR)
    ellipse(829, 811, 67, 91, FUR)
    arc(650, 817, 50, 69, 90, 270, 6, FUR_D)
    arc(824, 817, 50, 69, -90, 90, 6, FUR_D)
    rect(682, 640, 730, 884, FUR)
    rect(742, 640, 790, 884, FUR)
    ellipse(706, 640, 24, 24, FUR)
    ellipse(766, 640, 24, 24, FUR)
    ellipse(705, 877, 33, 25, CREAM)
    ellipse(767, 877, 33, 25, CREAM)
    for x in (756, 778):
        line(x, 874, x, 896, 4, FUR_D)
    ellipse(705, 881, 29, 19, SOIL)  # the muddy paw: smoking gun
    for x in (694, 716):
        line(x, 876, x, 896, 4, (64, 42, 26))
    for y in (600, 640):
        arc(736, y, 36, 26, 20, 160, 7, FUR_D)
    # head, chin up
    polygon([(622, 330), (648, 196), (730, 282)], FUR)
    polygon([(850, 330), (824, 196), (742, 282)], FUR)
    polygon([(640, 312), (654, 232), (706, 284)], PINK)
    polygon([(832, 312), (818, 232), (766, 284)], PINK)
    ellipse(736, 407, 140, 145, FUR)
    ellipse(736, 476, 76, 72, CREAM)
    for x in (700, 736, 772):
        line(x, 282, x, 330, 9, FUR_D)
    for x, y, dx in ((618, 396, 34), (622, 440, 34), (854, 396, -34),
                     (850, 440, -34)):
        line(x, y, x + dx, y + 8, 8, FUR_D)
    arc(682, 384, 34, 28, 15, 165, 8, INK)   # serene closed eyes
    arc(790, 384, 34, 28, 15, 165, 8, INK)
    arc(682, 348, 28, 18, 200, 340, 6, FUR_D)  # innocent brows
    arc(790, 348, 28, 18, 200, 340, 6, FUR_D)
    polygon([(720, 446), (752, 446), (736, 466)], (214, 96, 110))
    arc(721, 471, 17, 19, 10, 130, 6, INK)
    arc(751, 471, 17, 19, 50, 170, 6, INK)
    for x0, y0, x1, y1 in ((660, 452, 548, 432), (660, 472, 552, 478),
                           (812, 452, 924, 432), (812, 472, 920, 478)):
        line(x0, y0, x1, y1, 5, (255, 255, 255))
    ellipse(656, 462, 26, 16, (250, 176, 150))
    ellipse(816, 462, 26, 16, (250, 176, 150))
    leaf(806, 232, 58)  # still stuck to its ear
    ring(736, 164, 80, 26, 8, GOLD)  # halo of pure innocence
    for sx, sy in ((620, 150), (856, 128), (640, 210)):  # innocent sparkles
        line(sx - 12, sy, sx + 12, sy, 5, GOLD)
        line(sx, sy - 12, sx, sy + 12, 5, GOLD)
    os.makedirs("/output", exist_ok=True)
    save_png("/output/entry.png")


if __name__ == "__main__":
    main()
