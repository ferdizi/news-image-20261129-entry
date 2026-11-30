#!/usr/bin/env python3
"""THE SUNDAY WORLD v2 — one-day broadsheet for Sunday 29 November 2026.
Draws the whole 1024x1024 front page with PIL shapes only. No photos, no
network, no external images. Every story is dated 29 November 2026.
Run: python3 render.py  ->  writes entry.png next to this file.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (250, 246, 235)
PAPER = (252, 249, 240)
INK = (18, 18, 18)
NAVY = (20, 38, 77)
NAVY2 = (28, 52, 102)
RED = (178, 34, 34)
RED2 = (200, 40, 40)
BLUE = (31, 78, 160)
GREEN = (32, 120, 70)
AMBER = (176, 124, 12)
GREY = (110, 108, 100)
LINE = (150, 146, 132)
LIGHT = (238, 233, 220)
SKY = (186, 214, 235)

FONTDIR = "/usr/share/fonts/truetype/noto/"
SERIF = FONTDIR + "NotoSerif-Regular.ttf"
SERIFB = FONTDIR + "NotoSerif-Bold.ttf"
SERIFI = FONTDIR + "NotoSerif-Italic.ttf"
SERIFBI = FONTDIR + "NotoSerif-BoldItalic.ttf"
SANS = FONTDIR + "NotoSans-Regular.ttf"
SANSB = FONTDIR + "NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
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


def draw_wrapped(draw, text, fnt, x, y, max_w, fill=INK, leading=None):
    """Draw wrapped text, return y just below the last line."""
    if leading is None:
        leading = fnt.size + 2
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, text, fnt, cx, y, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text,
              font=fnt, fill=fill)


def chip(draw, x, y, label, bg, fg=(255, 255, 255), fnt=None, pad=5):
    """Small rounded label; returns width used."""
    fnt = fnt or font(SANSB, 9)
    w = draw.textlength(label, font=fnt) + pad * 2
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    draw.text((x + pad, y + 2), label, font=fnt, fill=fg)
    return w


def badge(draw, x, y, num, d=22):
    """Red circled scene number."""
    draw.ellipse([x, y, x + d, y + d], fill=RED, outline=(255, 255, 255), width=2)
    fnt = font(SANSB, 12)
    t = str(num)
    tw = draw.textlength(t, font=fnt)
    draw.text((x + (d - tw) / 2, y + 4), t, font=fnt, fill=(255, 255, 255))


LABEL_FILL = {"OFFICIAL": BLUE, "CLAIM": RED, "REPORTED": AMBER,
              "CONFIRMED": GREEN}


def label_chip(draw, x_right, y, label):
    """Verification label anchored at its right edge; returns left x."""
    fnt = font(SANSB, 9)
    w = draw.textlength(label, font=fnt) + 10
    x = x_right - w
    draw.rounded_rectangle([x, y, x_right, y + 15], radius=3,
                           fill=LABEL_FILL[label])
    draw.text((x + 5, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x


def scene_frame(draw, box):
    draw.rectangle(box, outline=INK, width=1)


def draw_stars(draw, box, n, seed=7):
    """Deterministic star field inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    rnd = seed
    for _ in range(n):
        rnd = (rnd * 1103515245 + 12345) & 0x7FFFFFFF
        sx = x0 + 4 + rnd % max(1, (x1 - x0 - 8))
        rnd = (rnd * 1103515245 + 12345) & 0x7FFFFFFF
        sy = y0 + 4 + rnd % max(1, (y1 - y0 - 8))
        r = 1 + rnd % 2
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 220))


# ---------------------------------------------------------------- scenes
def scene_seats(draw, box):
    """Parliament seat arc: red and blue wedges fanning over a hemicycle."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(233, 226, 205))
    cx, cy = (x0 + x1) // 2, y1 - 6
    big = (x1 - x0) // 2 - 6
    small = big - 26
    cols = [RED, RED, BLUE, BLUE, (120, 120, 120), (90, 90, 90)]
    for i, col in enumerate(cols):
        a0 = 180 + i * 30
        a1 = a0 + 30
        draw.pieslice([cx - big, cy - big, cx + big, cy + big],
                      start=a0, end=a1, fill=col)
    draw.pieslice([cx - small, cy - small, cx + small, cy + small],
                  start=180, end=360, fill=(233, 226, 205))
    draw.ellipse([cx - 8, cy - 26, cx + 8, cy - 10], fill=INK)
    draw.rectangle([x0, y1 - 18, x1, y1], fill=NAVY)
    fnt = font(SANSB, 13)
    t = "PP+VOX 187 OF 350"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 17),
              t, font=fnt, fill=(255, 255, 255))


def scene_tanker(draw, box):
    """Orange dusk sky, dark sea, tanker silhouette, smoke and a mine."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, (y0 + y1) // 2 + 8], fill=(232, 148, 78))
    draw.rectangle([x0, (y0 + y1) // 2 + 8, x1, y1], fill=(24, 52, 84))
    draw.ellipse([x1 - 46, y0 + 8, x1 - 14, y0 + 40], fill=(255, 214, 130))
    mid = (y0 + y1) // 2 + 8
    draw.rectangle([x0 + 28, mid - 26, x0 + 118, mid - 6], fill=(40, 40, 44))
    draw.rectangle([x0 + 52, mid - 44, x0 + 72, mid - 26], fill=(40, 40, 44))
    draw.rectangle([x0 + 84, mid - 36, x0 + 94, mid - 26], fill=(40, 40, 44))
    for i, yy in enumerate([mid - 58, mid - 70, mid - 80]):
        r = 12 + i * 4
        draw.ellipse([x0 + 88 - r, yy - r, x0 + 88 + r, yy + r],
                     fill=(90, 90, 92))
    draw.ellipse([x1 - 34, mid + 4, x1 - 18, mid + 20], fill=(20, 20, 20))
    for dx, dy in [(0, 0), (7, 0), (-7, 0), (0, 7), (0, -7),
                   (5, 5), (-5, -5), (5, -5), (-5, 5)]:
        draw.line([x1 - 26 + dx, mid + 12 + dy, x1 - 26 - dx, mid + 12 - dy],
                  fill=(20, 20, 20), width=1)
    for wx in range(x0 + 6, x1 - 6, 26):
        draw.arc([wx, mid + 12, wx + 18, mid + 22], start=0, end=180,
                 fill=(120, 170, 210), width=2)


def scene_kyiv(draw, box):
    """Night skyline under stars, crescent moon, one lit window row."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 28, 58))
    draw_stars(draw, box, 26, seed=11)
    draw.ellipse([x1 - 44, y0 + 8, x1 - 16, y0 + 36], fill=(240, 230, 180))
    draw.ellipse([x1 - 38, y0 + 6, x1 - 14, y0 + 34], fill=(16, 28, 58))
    base = y1
    for i, (bx, bw, bh) in enumerate([(0, 34, 46), (36, 26, 62), (64, 40, 38),
                                     (106, 24, 56), (132, 30, 44)]):
        draw.rectangle([x0 + bx, base - bh, x0 + bx + bw, base],
                       fill=(8, 14, 30))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(x0 + bx + 5, x0 + bx + bw - 4, 10):
                if (wx + wy) % 3 == 0:
                    draw.rectangle([wx, wy, wx + 4, wy + 5],
                                   fill=(255, 214, 120))
    draw.rectangle([x0, y1 - 4, x1, y1], fill=(8, 14, 30))


def scene_ballot(draw, box):
    """Ballot box with a Swiss cross and YES/NO mini bars."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 232, 240))
    draw.rectangle([x0 + 18, y0 + 34, x0 + 78, y1 - 12], fill=(120, 30, 30))
    draw.rectangle([x0 + 14, y0 + 26, x0 + 82, y0 + 36], fill=(90, 22, 22))
    draw.rectangle([x0 + 40, y0 + 10, x0 + 56, y0 + 28], fill=(252, 249, 240))
    draw.rectangle([x0 + 40, y0 + 14, x0 + 56, y0 + 24], fill=(120, 30, 30))
    draw.rectangle([x0 + 84, y0 + 6, x0 + 132, y0 + 40], fill=(255, 255, 255))
    draw.rectangle([x0 + 104, y0 + 12, x0 + 112, y0 + 34], fill=RED)
    draw.rectangle([x0 + 92, y0 + 20, x0 + 124, y0 + 28], fill=RED)
    fnt = font(SANSB, 9)
    draw.text((x0 + 84, y0 + 42), "2 YES · 2 NO", font=fnt, fill=INK)
    draw.rectangle([x0 + 84, y0 + 52, x0 + 132, y0 + 58], fill=(200, 200, 200))
    draw.rectangle([x0 + 84, y0 + 52, x0 + 108, y0 + 58], fill=GREEN)
    draw.rectangle([x0 + 84, y0 + 60, x0 + 132, y0 + 66], fill=(200, 200, 200))
    draw.rectangle([x0 + 84, y0 + 60, x0 + 114, y0 + 66], fill=GREEN)


def scene_tennis(draw, box):
    """Green court, white lines, net and a yellow ball."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(58, 132, 72))
    draw.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], outline=(255, 255, 255),
                   width=2)
    draw.line([x0 + 8, (y0 + y1) // 2, x1 - 8, (y0 + y1) // 2],
              fill=(255, 255, 255), width=2)
    draw.line([(x0 + x1) // 2, y0 + 8, (x0 + x1) // 2, y1 - 8],
              fill=(255, 255, 255), width=1)
    for nx in range(x0 + 10, x1 - 8, 8):
        draw.line([nx, (y0 + y1) // 2 - 5, nx, (y0 + y1) // 2 + 5],
                  fill=(240, 240, 240), width=1)
    draw.ellipse([x1 - 34, y0 + 12, x1 - 18, y0 + 28], fill=(220, 230, 60),
                 outline=(255, 255, 255), width=1)
    draw.rectangle([x0, y1 - 20, x1, y1], fill=NAVY)
    fnt = font(SANSB, 12)
    t = "ITALY 2–1 SPAIN"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_podiums(draw, box):
    """Two facing podiums under a NO DEAL banner."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 208, 192))
    draw.rectangle([x0 + 16, y0 + 44, x0 + 52, y1 - 8], fill=(70, 90, 130))
    draw.rectangle([x0 + 96, y0 + 44, x0 + 132, y1 - 8], fill=(120, 70, 70))
    draw.ellipse([x0 + 24, y0 + 22, x0 + 44, y0 + 42], fill=(232, 200, 160))
    draw.ellipse([x0 + 104, y0 + 22, x0 + 124, y0 + 42], fill=(232, 200, 160))
    draw.line([x0 + 52, y0 + 52, x0 + 96, y0 + 52], fill=RED, width=4)
    draw.line([x0 + 70, y0 + 52, x0 + 78, y0 + 40], fill=RED, width=4)
    draw.line([x0 + 70, y0 + 52, x0 + 78, y0 + 64], fill=RED, width=4)
    draw.rectangle([x0, y1 - 20, x1, y1], fill=INK)
    fnt = font(SANSB, 12)
    t = "NO DEAL"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_intercept(draw, box):
    """Night sky, rising missile trails burst into starbursts over a skyline."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(14, 22, 48))
    draw_stars(draw, box, 18, seed=23)
    for bx, bw, bh in [(0, 26, 30), (28, 20, 44), (50, 30, 26), (82, 22, 38),
                       (106, 28, 30)]:
        draw.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(6, 10, 24))
    for (sx, sy) in [(x0 + 34, y0 + 46), (x0 + 84, y0 + 34), (x0 + 118, y0 + 52)]:
        for ang in range(0, 360, 30):
            ex = sx + int(13 * math.cos(math.radians(ang)))
            ey = sy + int(13 * math.sin(math.radians(ang)))
            draw.line([sx, sy, ex, ey], fill=(255, 200, 60), width=2)
        draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 240, 160))
        draw.line([sx, sy + 14, sx - 6, y1 - 30], fill=(255, 150, 60), width=2)


def scene_clinic(draw, box):
    """Clinic tent with a red cross and a case-count banner."""
    x0, y0, x1, y1 = box
    hh = y1 - y0
    draw.rectangle(box, fill=(228, 222, 200))
    draw.polygon([(x0 + 20, y1 - 14), (x0 + 74, y0 + 22), (x0 + 128, y1 - 14)],
                 fill=(250, 250, 245), outline=INK)
    cy0 = y0 + int(hh * 0.40)
    cy1 = y0 + int(hh * 0.66)
    draw.rectangle([x0 + 66, cy0, x0 + 82, cy1], fill=RED)
    draw.rectangle([x0 + 58, cy0 + 8, x0 + 90, cy1 - 8], fill=RED)
    draw.rectangle([x0 + 20, y1 - 14, x0 + 128, y1 - 8], fill=(120, 110, 90))
    draw.rectangle([x0, y1 - 20, x1, y1], fill=RED)
    fnt = font(SANSB, 12)
    t = "6,025 DEAD"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_desert(draw, box):
    """Desert road, a truck, market stalls and a drone silhouette."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(232, 200, 140))
    draw.ellipse([x1 - 36, y0 + 8, x1 - 12, y0 + 32], fill=(255, 220, 130))
    draw.rectangle([x0, y1 - 30, x1, y1 - 14], fill=(190, 150, 90))
    draw.rectangle([x0 + 12, y1 - 52, x0 + 52, y1 - 30], fill=(120, 80, 40))
    draw.ellipse([x0 + 20, y1 - 36, x0 + 28, y1 - 28], fill=(30, 30, 30))
    draw.ellipse([x0 + 36, y1 - 36, x0 + 44, y1 - 28], fill=(30, 30, 30))
    for sx in (x0 + 66, x0 + 96):
        draw.polygon([(sx, y1 - 52), (sx + 12, y1 - 64), (sx + 24, y1 - 52)],
                     fill=(178, 60, 40))
        draw.rectangle([sx + 2, y1 - 52, sx + 22, y1 - 40], fill=(240, 220, 180))
    draw.ellipse([x0 + 108, y0 + 14, x0 + 128, y0 + 22], fill=(40, 40, 40))
    for dx in (-14, 14):
        draw.line([x0 + 118 + dx, y0 + 18, x0 + 118 + dx + 6, y0 + 18],
                  fill=(40, 40, 40), width=2)
    draw.rectangle([x0, y1 - 20, x1, y1], fill=INK)
    fnt = font(SANSB, 12)
    t = "14 KILLED"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_bridge(draw, box):
    """River bridge at dusk with smoke columns and a burning tyre pile."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, (y0 + y1) // 2 + 10], fill=(240, 180, 120))
    draw.rectangle([x0, (y0 + y1) // 2 + 10, x1, y1], fill=(90, 130, 170))
    for px in range(x0 + 8, x1 - 8, 22):
        draw.rectangle([px, (y0 + y1) // 2 - 6, px + 4,
                        (y0 + y1) // 2 + 10], fill=(60, 60, 60))
    draw.rectangle([x0, (y0 + y1) // 2 - 6, x1, (y0 + y1) // 2 + 2],
                   fill=(60, 60, 60))
    for i, (sx, sy) in enumerate([(x0 + 34, y0 + 22), (x0 + 96, y0 + 14)]):
        r = 10 + i * 3
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(80, 80, 82))
        draw.polygon([(sx - 8, (y0 + y1) // 2 - 6), (sx, y0 + 30),
                      (sx + 8, (y0 + y1) // 2 - 6)], fill=(230, 120, 30))
    draw.rectangle([x0, y1 - 20, x1, y1], fill=INK)
    fnt = font(SANSB, 12)
    t = "2 DEAD"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_capsule(draw, box):
    """Return capsule under a striped parachute over desert at night."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(12, 20, 46))
    draw_stars(draw, box, 22, seed=41)
    cx = (x0 + x1) // 2
    draw.pieslice([cx - 48, y0 + 2, cx + 48, y0 + 46], start=180, end=360,
                  fill=(230, 60, 40))
    draw.pieslice([cx - 30, y0 + 2, cx + 30, y0 + 46], start=180, end=360,
                  fill=(250, 250, 245))
    draw.pieslice([cx - 12, y0 + 2, cx + 12, y0 + 46], start=180, end=360,
                  fill=(230, 60, 40))
    for dx in (-36, -16, 0, 16, 36):
        draw.line([cx + dx, y0 + 24, cx + dx // 3, y0 + 38],
                  fill=(220, 220, 220), width=1)
    draw.rounded_rectangle([cx - 16, y0 + 38, cx + 16, y0 + 58], radius=7,
                           fill=(200, 200, 205), outline=INK)
    draw.rectangle([cx - 16, y0 + 46, cx + 16, y0 + 50], fill=RED)
    draw.rectangle([x0, y1 - 20, x1, y1], fill=NAVY)
    fnt = font(SANSB, 11)
    t = "LANDED 21:21 UTC"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


def scene_andes(draw, box):
    """Ballot box before green Andes peaks under a pale sky."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(200, 222, 235))
    draw.polygon([(x0, y1 - 20), (x0 + 40, y0 + 26), (x0 + 80, y1 - 20)],
                 fill=(90, 140, 90))
    draw.polygon([(x0 + 60, y1 - 20), (x0 + 104, y0 + 14), (x0 + 148, y1 - 20)],
                 fill=(60, 110, 70))
    draw.polygon([(x0 + 96, y0 + 14), (x0 + 104, y0 + 26), (x0 + 112, y0 + 14)],
                 fill=(255, 255, 255))
    draw.rectangle([x0, y1 - 20, x1, y1], fill=(120, 160, 90))
    bx0 = y0 + int((y1 - y0) * 0.52)
    draw.rectangle([x0 + 18, bx0, x0 + 66, y1 - 26], fill=(40, 90, 160))
    draw.rectangle([x0 + 14, bx0 - 6, x0 + 70, bx0 + 2], fill=(30, 70, 130))
    draw.rectangle([x0 + 36, bx0 - 16, x0 + 48, bx0], fill=(252, 249, 240))
    draw.rectangle([x0, y1 - 20, x1, y1], fill=NAVY)
    fnt = font(SANSB, 11)
    t = "13.8M VOTERS"
    draw.text(((x0 + x1 - draw.textlength(t, font=fnt)) / 2, y1 - 19),
              t, font=fnt, fill=(255, 255, 255))


SCENES = [scene_seats, scene_tanker, scene_kyiv, scene_ballot, scene_tennis,
          scene_podiums, scene_intercept, scene_clinic, scene_desert,
          scene_bridge, scene_capsule, scene_andes]


# ---------------------------------------------------------------- heroes
# (num, dateline, label, headline, summary, source)
HEROES = [
    (1, "MADRID · SNAP ELECTION", "OFFICIAL",
     "Sánchez concedes as PP and Vox win a majority",
     "With ~99% counted: PP 134, PSOE 115, Vox 52. PP+Vox hold 187 of 350; "
     "176 needed. Turnout 79.6%, highest since 1982.",
     "INTERIOR MINISTRY COUNT · REUTERS · AP"),
    (2, "STRAIT OF HORMUZ · GULF WAR", "CLAIM",
     "Iran says a third tanker hit a mine off Hormuz",
     "Guards say two tankers hit mines earlier Sunday, then a third off "
     "Ghanam Island. JMIC counts 17 hit in November; no outside authority "
     "has confirmed the claims.",
     "IRGC · ANADOLU · AP · JMIC"),
    (3, "KYIV · WAR IN UKRAINE", "REPORTED",
     "Zelensky offers a ceasefire on the current front line",
     "He calls a freeze “a very big compromise” but will not recognise "
     "annexation. Trump called the offer “progress”.",
     "AL JAZEERA INTERVIEW · AP · KYIV INDEPENDENT"),
    (4, "BERN · SWITZERLAND", "OFFICIAL",
     "Swiss back arms exports and a fireworks curb",
     "Arms 54.3% yes; fireworks 59.8% yes. VAT rise and couples’ tax rejected.",
     "FEDERAL CHANCELLERY · REUTERS"),
    (5, "BOLOGNA · TENNIS", "CONFIRMED",
     "Italy win a 4th Davis Cup in a row, 2–1 Spain",
     "Musetti and Vavassori beat Alcaraz and Granollers 6–2, 7–5 in the decider.",
     "ITF · AP"),
    (6, "TEL AVIV · ISRAEL", "CONFIRMED",
     "Netanyahu–Eisenkot unity talks end, no deal",
     "Netanyahu offered Eisenkot the first turn as PM. No deal; no more talks set.",
     "TOI · AP"),
    (7, "RIYADH · SAUDI ARABIA", "OFFICIAL",
     "Saudis down 3 Houthi missiles aimed at Riyadh",
     "One at the capital, two in the east. No casualties; Houthis threaten Jeddah.",
     "AP"),
    (8, "DR CONGO · HEALTH", "OFFICIAL",
     "Congo’s Ebola deaths pass 6,000",
     "6,025 dead, 12,254 confirmed cases in 8 provinces; no approved vaccine.",
     "REUTERS"),
    (9, "SUDAN · WAR", "REPORTED",
     "Drones kill 14 civilians in West Kordofan",
     "A vehicle and a market eatery hit; RSF blames the army, which denies it.",
     "AFP"),
    (10, "BANGLADESH · UNREST", "CONFIRMED",
     "2 dead as Awami League lockdown turns violent",
     "Clashes near the Padma Bridge and in Gopalganj; ~30 motorbikes burned.",
     "AP"),
    (11, "TIANGONG · SPACE", "OFFICIAL",
     "Pakistan’s first astronaut lands safely",
     "Shenzhou-23 landed in Inner Mongolia at 21:21 UTC; crew “all sound”.",
     "XINHUA · CGTN"),
    (12, "QUITO · ECUADOR", "OFFICIAL",
     "Ecuador votes for 5,749 local officials",
     "13.8M voters; vote moved up over El Niño; 2,500 backup sites ready.",
     "CNE"),
]

# 13–48: one line each — number, place, headline, source in brackets.
MORE = [
    "13 Moscow: Russia claims 1,017 drones downed (C) (MoD)",
    "14 Ukraine: drones kill 2 women, Kharkiv grid hit (AP)",
    "15 Liverpool: Everton hold Liverpool 1–1 in the derby (Sky)",
    "16 London: Arsenal and Man City draw 2–2 (AP)",
    "17 Geneva: Sindarov beats Gukesh, leads title 3–2 (FIDE)",
    "18 El Hierro: 88 migrants rescued, one dead (EFE)",
    "19 Vienna: OPEC+ keeps oil output steady (Reuters)",
    "20 Tehran: rial falls past 3m to the dollar (AP)",
    "21 Ras Isa: coalition strikes Yemen fuel port (R) (Reuters)",
    "22 Jeddah: Houthis tell port workers to leave (C) (Houthis)",
    "23 Gaza: Israeli strike kills one in Jabaliya (AP)",
    "24 Lusail: Antonelli wins the Qatar Grand Prix (F1)",
    "25 Algeria: FLN wins most seats in local polls (ANIE)",
    "26 Balochistan: gunmen kill 11 coal miners (police)",
    "27 Jharkhand: SUV crash kills 13 pilgrims (police)",
    "28 Karachi: building-collapse toll rises to 16 (AP)",
    "29 Rawalpindi: Pakistan sends troops to Saudi Arabia (army)",
    "30 Seoul: Lee says Kim–Xi summit is possible (Yonhap)",
    "31 Beijing: Taiwan vote won’t stop ‘reunification’ (Reuters)",
    "32 Tokyo: Takaichi branch donations queried (Bunshun)",
    "33 Kamchatka: deep M6.7 quake, 01:15 local (USGS)",
    "34 Manila: hunt for ~30 Filipinos in Russia’s army (DMW)",
    "35 Java: landslide toll rises to five (BNPB)",
    "36 Melbourne: Wilson, 36, starts as premier-elect (ABC)",
    "37 Auckland: Luxon opens talks with Opposition (RNZ)",
    "38 Christchurch: NZ lead India by 243 after day 3 (ANI)",
    "39 Queensland: 4 teens die as car hits substation (police)",
    "40 NFL: Texans edge Ravens 26–23 in overtime (ESPN)",
    "41 Vermont: Shiffrin’s 100th slalom podium (NBC)",
    "42 New York: Bitcoin near $59,600 after Nov slide (CoinDesk)",
    "43 Bolivia: drivers confirm a national diesel strike (La Razón)",
    "44 Santo Domingo: march against rising prices (EFE)",
    "45 Juiz de Fora: 117 mm of rain floods Brazil city (CNN Brasil)",
    "46 Florida: Cygnus XL cargo ship launches to ISS (NASA)",
    "47 Taiyuan: Long March-6C orbits four satellites (Xinhua)",
    "48 Hull: Hull City stun Crystal Palace 3–2 (ESPN)",
]

REGIONS = [("W. EUROPE", 9, RED), ("E. EUROPE", 3, (90, 90, 150)),
           ("MIDDLE EAST", 8, (150, 60, 40)), ("AFRICA", 3, (60, 120, 70)),
           ("S. ASIA", 5, (180, 120, 20)), ("E. ASIA", 4, (40, 110, 130)),
           ("N. ASIA", 1, (120, 90, 140)), ("SE ASIA", 2, (40, 140, 90)),
           ("OCEANIA", 4, (30, 90, 160)), ("N. AMERICA", 4, (150, 90, 30)),
           ("LATIN AM.", 4, (60, 140, 60)), ("SPACE", 1, NAVY)]

STATS = [("187", "PP+Vox seats; 176 needed"),
         ("79.6%", "Spain turnout, most since ’82"),
         ("17", "tankers hit at Hormuz in Nov (JMIC)"),
         ("1,017", "drones Russia says it downed (claim)"),
         ("6,025", "Ebola deaths in DR Congo"),
         ("54.3%", "Swiss yes to arms exports")]

UTC_ITEMS = [("11:00", "Swiss polls close"), ("17:24", "Antonelli wins Qatar GP"),
             ("19:00", "Spain polls close"), ("21:21", "Shenzhou lands"),
             ("21:38", "3rd tanker claim"), ("21:45", "Sánchez concedes"),
             ("21:57", "Italy win Davis Cup")]

MAP_PINS = [(1, 0.46, 0.30), (2, 0.66, 0.36), (3, 0.56, 0.20),
            (4, 0.485, 0.26), (5, 0.515, 0.285), (6, 0.56, 0.33),
            (7, 0.62, 0.46), (8, 0.51, 0.62), (9, 0.55, 0.52),
            (10, 0.72, 0.42), (11, 0.88, 0.12), (12, 0.27, 0.56)]


def hero_panel(img, draw, x, y, w, h, hero, big):
    num, dateline, label, headline, summary, source = hero
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=LINE, width=1)
    if big:
        scene_h, dl, hl, sl, src = 88, 11, 17, 10, 9
        hl_lead, sl_lead = 20, 13
    else:
        scene_h, dl, hl, sl, src = 70, 10, 13, 9, 8
        hl_lead, sl_lead = 15, 12
    layer = Image.new("RGB", (w - 2, scene_h), PAPER)
    ldraw = ImageDraw.Draw(layer)
    SCENES[num - 1](ldraw, (0, 0, w - 2, scene_h))
    img.paste(layer, (x + 1, y + 1))
    scene_frame(draw, (x + 1, y + 1, x + w - 1, y + scene_h))
    badge(draw, x + 6, y + 6, num, d=22 if big else 19)
    label_chip(draw, x + w - 6, y + 6, label)
    ty = y + scene_h + 4
    draw.text((x + 6, ty), dateline, font=font(SANSB, dl), fill=RED)
    ty += dl + 4
    ty = draw_wrapped(draw, headline, font(SERIFB, hl), x + 6, ty, w - 12,
                      leading=hl_lead)
    ty += 2
    ty = draw_wrapped(draw, summary, font(SANS, sl), x + 6, ty, w - 12,
                      fill=(40, 40, 40), leading=sl_lead)
    draw.text((x + 6, y + h - src - 4), source, font=font(SANSB, src),
              fill=GREY)


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=LINE, width=1)
    draw.text((x + 6, y + 5), "WHERE IT HAPPENED", font=font(SANSB, 10),
              fill=INK)
    draw.text((x + w - 52, y + 5), "pins 1–12", font=font(SANS, 9), fill=GREY)
    mx0, my0, mx1, my1 = x + 6, y + 24, x + w - 6, y + h - 6
    draw.rectangle([mx0, my0, mx1, my1], fill=(222, 232, 238))
    for gx in range(mx0 + 12, mx1, 16):
        for gy in range(my0 + 8, my1, 14):
            draw.ellipse([gx, gy, gx + 1, gy + 1], fill=(170, 185, 200))
    land = [(0.06, 0.30, 0.20, 0.55), (0.30, 0.12, 0.48, 0.34),
            (0.48, 0.14, 0.70, 0.38), (0.68, 0.24, 0.86, 0.48),
            (0.78, 0.52, 0.94, 0.78), (0.44, 0.42, 0.60, 0.72),
            (0.86, 0.10, 0.97, 0.30)]
    for (fx0, fy0, fx1, fy1) in land:
        draw.ellipse([mx0 + fx0 * (mx1 - mx0), my0 + fy0 * (my1 - my0),
                      mx0 + fx1 * (mx1 - mx0), my0 + fy1 * (my1 - my0)],
                     fill=(214, 200, 150))
    for (num, fx, fy) in MAP_PINS:
        px = mx0 + fx * (mx1 - mx0)
        py = my0 + fy * (my1 - my0)
        draw.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                     outline=(255, 255, 255), width=1)
        fnt = font(SANSB, 8)
        t = str(num)
        tw = draw.textlength(t, font=fnt)
        draw.text((px - tw / 2, py - 5), t, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mx = 8
    cw = W - 2 * mx

    # Top bar.
    draw.rectangle([0, 0, W, 22], fill=NAVY)
    draw.text((mx, 4), "THE WORLD IN ONE DAY", font=font(SANSB, 13),
              fill=(255, 255, 255))
    right = "48 STORIES · 12 REGIONS · 27 FIELDS · ALL FROM SUNDAY 29 NOVEMBER 2026"
    draw.text((W - mx - draw.textlength(right, font=font(SANSB, 10)), 5),
              right, font=font(SANSB, 10), fill=(255, 210, 90))

    # Masthead.
    draw.text((mx, 24), "Sunday 29 November 2026", font=font(SERIFB, 40),
              fill=INK)
    draw.text((W - mx - draw.textlength("DAY 333 OF 2026", font=font(SANSB, 11)), 28),
              "DAY 333 OF 2026", font=font(SANSB, 11), fill=INK)
    draw.text((W - mx - draw.textlength("RESULTS IN · 22:10 UTC", font=font(SANSB, 11)), 46),
              "RESULTS IN · 22:10 UTC", font=font(SANSB, 11), fill=RED)
    draw.line([mx, 74, W - mx, 74], fill=INK, width=2)

    # Red subhead.
    sub = ("Sánchez concedes as Spain’s right wins a majority · Iran claims "
           "three tankers hit off Hormuz · Zelensky offers a front-line ceasefire")
    centre(draw, sub, font(SERIFBI, 14), W // 2, 78, fill=RED)
    draw.line([mx, 96, W - mx, 96], fill=LINE, width=1)

    # Stat strip: six big numbers.
    cell = cw // 6
    y0 = 98
    for i, (num, cap) in enumerate(STATS):
        cx = mx + i * cell
        centre(draw, num, font(SERIFB, 24), cx + cell // 2, y0, fill=RED)
        for j, line in enumerate(wrap(draw, cap, font(SANS, 9), cell - 10)):
            centre(draw, line, font(SANS, 9), cx + cell // 2, y0 + 28 + j * 10,
                   fill=(60, 60, 60))
        if i:
            draw.line([cx, y0 + 2, cx, y0 + 38], fill=LINE, width=1)
    draw.line([mx, 146, W - mx, 146], fill=LINE, width=1)

    # Region chips.
    chip_w = cw // 12
    y0 = 150
    for i, (name, count, col) in enumerate(REGIONS):
        x = mx + i * chip_w
        draw.rectangle([x + 1, y0, x + chip_w - 1, y0 + 16], fill=col)
        label = "%s %d" % (name, count)
        fnt = font(SANSB, 9)
        tw = draw.textlength(label, font=fnt)
        draw.text((x + (chip_w - tw) / 2, y0 + 3), label, font=fnt,
                  fill=(255, 255, 255))

    # UTC strip.
    draw.rectangle([mx, 170, W - mx, 188], fill=NAVY)
    parts = []
    for (t, what) in UTC_ITEMS:
        parts.append("%s %s" % (t, what))
    utc = "UTC   " + "  ·  ".join(parts)
    draw.text((mx + 6, 174), utc, font=font(SANSB, 10), fill=(255, 255, 255))

    # Hero row A: scenes 1–3, large.
    y0 = 192
    big_w = 330
    gap = (cw - 3 * big_w) // 2
    for i, hero in enumerate(HEROES[0:3]):
        hero_panel(img, draw, mx + i * (big_w + gap), y0, big_w, 204, hero,
                   True)

    # Hero row B: scenes 4–8, small.
    y0 = 400
    small_w = 197
    gap2 = (cw - 5 * small_w) // 4
    for i, hero in enumerate(HEROES[3:8]):
        hero_panel(img, draw, mx + i * (small_w + gap2), y0, small_w, 160,
                   hero, False)

    # Hero row C: scenes 9–12 + world map.
    y0 = 564
    for i, hero in enumerate(HEROES[8:12]):
        hero_panel(img, draw, mx + i * (small_w + gap2), y0, small_w, 160,
                   hero, False)
    draw_map(draw, mx + 4 * (small_w + gap2), y0, small_w, 160)

    # Dense list 13–48, two columns.
    y0 = 728
    draw.line([mx, y0, W - mx, y0], fill=INK, width=2)
    draw.text((mx, y0 + 4),
              "ALSO ON SUNDAY 29 NOVEMBER — 36 MORE DATED STORIES (13–48)",
              font=font(SANSB, 12), fill=INK)
    legend = ("R reported · C one side’s claim · unmarked = confirmed or "
              "official · source after each")
    draw.text((W - mx - draw.textlength(legend, font=font(SANS, 9)), y0 + 6),
              legend, font=font(SANS, 9), fill=GREY)
    ly = y0 + 24
    col_w = cw // 2
    fnt = font(SANS, 10)
    for i, line in enumerate(MORE):
        col = i // 18
        row = i % 18
        draw.text((mx + col * col_w, ly + row * 10.5), line, font=fnt,
                  fill=INK)

    # Date-check footer.
    fy = 945
    draw.rectangle([mx, fy, W - mx, H - 8], outline=RED, width=2)
    draw.rectangle([mx, fy, mx + 92, fy + 20], fill=RED)
    draw.text((mx + 8, fy + 3), "DATE CHECK", font=font(SANSB, 11),
              fill=(255, 255, 255))
    footer = ("Every story here happened, or was first reported, on Sunday 29 "
              "November 2026 (any time zone); times UTC. Left out as Saturday’s "
              "news: first Myanmar strike, Kunar blast, Black Friday $13.1B, "
              "OpenAI vs Apple, Macy’s 100th parade, early Victoria results, "
              "Taiwan voting, Falklands tribunal, MSF Gaza clinic strike, "
              "Albanese in Mexico, El Niño floods Peru/Ecuador, Palmeiras "
              "Libertadores win — all reported 28 Nov, covered in yesterday’s "
              "edition.")
    draw_wrapped(draw, footer, font(SANS, 9), mx + 100, fy + 3, W - mx - 108,
                 leading=11)
    legend2 = ("R = reported · C = one side’s claim · unmarked = confirmed or "
               "official · source after each story. Scenes are drawn, not "
               "photographs.")
    draw.text((mx + 100, H - 22), legend2, font=font(SANS, 9), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, img.mode)


if __name__ == "__main__":
    build()
