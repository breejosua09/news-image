#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed geometry, fixed fonts, fixed palette, PNG saved with
no metadata. Run: python3 render.py  ->  entry.png
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 34)
NAVY = (24, 52, 96)
GOLD = (212, 160, 23)
TEAL = (18, 110, 105)
GREY = (90, 88, 82)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill, leading=6):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def draw_spain(d, x, y, s):
    """Ballot box in Spanish red/yellow over a map-ish backdrop."""
    d.rectangle([x, y, x + s, y + s], fill=(250, 246, 236), outline=INK, width=3)
    d.rectangle([x, y, x + s, int(y + s * 0.34)], fill=(198, 34, 40))
    d.rectangle([x, y + int(s * 0.34), x + s, int(y + s * 0.66)], fill=(246, 196, 0))
    d.rectangle([x, y + int(s * 0.66), x + s, y + s], fill=(198, 34, 40))
    # ballot box
    bx, by = x + int(s * 0.22), y + int(s * 0.42)
    bw, bh = int(s * 0.56), int(s * 0.42)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([bx - 6, by - 14, bx + bw + 6, by], fill=NAVY, outline=INK, width=2)
    d.rectangle([bx + int(bw * 0.3), by - 8, bx + int(bw * 0.7), by - 2], fill=INK)
    # ballot paper going in, with a check
    px, py = bx + int(bw * 0.28), by - int(s * 0.30)
    d.rectangle([px, py, px + int(s * 0.16), by - 6], fill=(255, 255, 255), outline=INK, width=2)
    d.line([(px + 6, py + int(s * 0.10)), (px + int(s * 0.06), py + int(s * 0.14)),
            (px + int(s * 0.15), py + 4)], fill=RED, width=5)


def draw_taiwan(d, x, y, s):
    """Stylised Taiwan island + ballot check."""
    d.rectangle([x, y, x + s, y + s], fill=(232, 244, 232), outline=INK, width=3)
    pts = [(0.42, 0.08), (0.60, 0.12), (0.66, 0.30), (0.58, 0.52),
           (0.50, 0.72), (0.40, 0.90), (0.30, 0.78), (0.28, 0.55),
           (0.34, 0.32), (0.32, 0.16)]
    poly = [(x + int(px * s), y + int(py * s)) for px, py in pts]
    d.polygon(poly, fill=(46, 139, 87), outline=INK, width=3)
    # referendum check badge
    cx, cy, r = x + int(s * 0.68), y + int(s * 0.68), int(s * 0.22)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=4)
    d.line([(cx - int(r * 0.45), cy), (cx - int(r * 0.1), cy + int(r * 0.4)),
            (cx + int(r * 0.55), cy - int(r * 0.45))], fill=(255, 255, 255), width=7)


def draw_quake(d, x, y, s):
    """Seismograph zigzag over cracked ground."""
    d.rectangle([x, y, x + s, y + s], fill=(238, 240, 244), outline=INK, width=3)
    # ground crack
    d.polygon([(x, y + int(s * 0.72)), (x + int(s * 0.3), y + int(s * 0.62)),
               (x + int(s * 0.45), y + int(s * 0.78)), (x + int(s * 0.6), y + int(s * 0.64)),
               (x + s, y + int(s * 0.76)), (x + s, y + s), (x, y + s)],
              fill=(120, 110, 96))
    # seismograph trace
    pts = []
    import math
    n = 26
    for i in range(n + 1):
        px = x + int(i * s / n)
        amp = [0, 0, 6, -8, 4, 0, 0, 26, -46, 62, -58, 40, -22, 10, 0, 0,
               12, -16, 8, 0, 0, 6, -6, 0, 0, 0, 0][i]
        pts.append((px, y + int(s * 0.42) + int(amp * s / 160)))
    d.line(pts, fill=RED, width=5, joint="curve")


def draw_kunar(d, x, y, s):
    """School building with a blast burst."""
    d.rectangle([x, y, x + s, y + s], fill=(244, 238, 226), outline=INK, width=3)
    # school
    bx, by = x + int(s * 0.14), y + int(s * 0.48)
    bw, bh = int(s * 0.72), int(s * 0.40)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(210, 180, 140), outline=INK, width=3)
    d.polygon([(bx - 8, by), (bx + bw // 2, by - int(s * 0.16)), (bx + bw + 8, by)],
              fill=RED, outline=INK, width=2)
    for i in range(3):
        wx = bx + int(bw * (0.14 + i * 0.32))
        d.rectangle([wx, by + int(bh * 0.28), wx + int(bw * 0.16), by + int(bh * 0.62)],
                    fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([bx + int(bw * 0.44), by + int(bh * 0.55), bx + int(bw * 0.56), by + bh],
                fill=NAVY, outline=INK, width=2)
    # blast burst
    cx, cy = x + int(s * 0.5), y + int(s * 0.24)
    import math
    outer, inner = [], []
    for i in range(12):
        a = math.pi * i / 6
        r = int(s * 0.17) if i % 2 == 0 else int(s * 0.08)
        outer.append((cx + int(r * math.cos(a)), cy + int(r * math.sin(a))))
    d.polygon(outer, fill=GOLD, outline=RED, width=3)
    d.ellipse([cx - int(s * 0.05), cy - int(s * 0.05), cx + int(s * 0.05), cy + int(s * 0.05)],
              fill=RED)


def draw_spacex(d, x, y, s):
    """Satellite on an orbit ring, starfield."""
    d.rectangle([x, y, x + s, y + s], fill=(16, 24, 48), outline=INK, width=3)
    import random
    rnd = random.Random(42)
    for _ in range(26):
        sx = x + rnd.randint(6, s - 6)
        sy = y + rnd.randint(6, s - 6)
        r = rnd.choice([1, 1, 2])
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    cx, cy = x + s // 2, y + s // 2
    d.ellipse([cx - int(s * 0.46), cy - int(s * 0.30), cx + int(s * 0.46), cy + int(s * 0.30)],
              outline=(120, 180, 220), width=3)
    # solar panels
    d.rectangle([cx - int(s * 0.34), cy - int(s * 0.07), cx - int(s * 0.10), cy + int(s * 0.07)],
                fill=(40, 90, 180), outline=(200, 220, 255), width=2)
    d.rectangle([cx + int(s * 0.10), cy - int(s * 0.07), cx + int(s * 0.34), cy + int(s * 0.07)],
                fill=(40, 90, 180), outline=(200, 220, 255), width=2)
    d.rectangle([cx - int(s * 0.10), cy - int(s * 0.12), cx + int(s * 0.10), cy + int(s * 0.12)],
                fill=GOLD, outline=(255, 255, 255), width=2)
    d.line([(cx, cy - int(s * 0.12)), (cx, cy - int(s * 0.22))], fill=(255, 255, 255), width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # outer frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- masthead ----
    d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF, 74),
           fill=INK, anchor="ma")
    d.rectangle([M, 122, W - M, 128], fill=RED)
    d.text((W // 2, 138), "SUNDAY, 29 NOVEMBER 2026  •  WORLD NEWS IN ONE PAGE",
           font=font(SANS_B, 26), fill=RED, anchor="ma")
    d.line([(M, 178), (W - M, 178)], fill=INK, width=2)

    # ---- hero: Spain election ----
    hy = 192
    hh = 252
    d.rectangle([M, hy, W - M, hy + hh], outline=INK, width=2)
    draw_spain(d, M + 14, hy + 14, hh - 28)
    tx = M + 14 + (hh - 28) + 22
    tw = W - M - tx - 14
    d.text((tx, hy + 12), "SPAIN VOTES TODAY", font=font(SERIF, 44), fill=INK)
    d.text((tx, hy + 66), "Snap election: 38.7m go to the polls",
           font=font(SANS_B, 25), fill=NAVY)
    para(d, tx, hy + 106,
         "Spaniards elect all 350 seats of Congress "
         "(176 for a majority) after PM Pedro Sánchez "
         "called a snap vote amid a housing crisis "
         "and migration rows. Polls open 09:00–20:00 "
         "CET; polls favour the conservative "
         "People's Party.",
         font(SANS, 22), tw, INK, leading=4)

    # ---- 2x2 grid ----
    gy = hy + hh + 16
    gh = 228
    gw = (W - 2 * M - 16) // 2
    cells = [
        ("TAIWAN", TEAL, draw_taiwan,
         "KMT wins local polls; nuclear vote passes",
         "The opposition KMT takes 11 of 22 mayor and "
         "county posts. Voters back restarting nuclear "
         "power: 62% yes (7.43m) to 38% no."),
        ("CALIFORNIA QUAKE", RED, draw_quake,
         "Magnitude 5.0 shakes Los Angeles",
         "A quake strikes off Manhattan Beach, felt "
         "across LA, followed by 40+ aftershocks "
         "including a 4.5. No major damage reported."),
        ("AFGHANISTAN", NAVY, draw_kunar,
         "School blast kills 10, wounds 110",
         "An explosion at a mining-explosives depot "
         "beside a school in Asadabad, Kunar, kills "
         "10 and injures 110 — most of them children."),
        ("SPACE", (90, 60, 140), draw_spacex,
         "FCC clears SpaceX orbital AI network",
         "The US regulator approves up to one million "
         "satellites for 'Starmind', a space-based AI "
         "data-centre network led by Elon Musk."),
    ]
    for i, (tag, color, drawfn, head, body) in enumerate(cells):
        cx = M + (i % 2) * (gw + 16)
        cy = gy + (i // 2) * (gh + 16)
        d.rectangle([cx, cy, cx + gw, cy + gh], outline=INK, width=2)
        d.rectangle([cx, cy, cx + gw, cy + 34], fill=color)
        d.text((cx + 12, cy + 5), tag, font=font(SANS_B, 20), fill=(255, 255, 255))
        isz = 108
        drawfn(d, cx + 12, cy + 46, isz)
        tx2 = cx + 12 + isz + 14
        tw2 = cx + gw - tx2 - 12
        y = para(d, tx2, cy + 46, head, font(SANS_B, 21), tw2, INK, leading=2)
        para(d, tx2, y + 4, body, font(SANS, 19), tw2, (40, 40, 40), leading=3)

    # ---- footer ----
    fy = gy + 2 * gh + 16 + 14
    d.line([(M, fy), (W - M, fy)], fill=INK, width=2)
    d.text((W // 2, fy + 10),
           "Sources: Reuters · ANI · Ungated · The Hindu — reported 29 Nov 2026",
           font=font(SANS, 19), fill=GREY, anchor="ma")
    d.text((W // 2, fy + 36),
           "Spain votes today · Taiwan decides · California shakes · Kunar mourns · SpaceX looks up",
           font=font(SERIF_R, 19), fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
