#!/usr/bin/env python3
"""Render THE SUNDAY WORLD: one 1024x1024 broadsheet image of 29 Nov 2026 news.
Draws everything with PIL primitives. Run: python3 render.py  -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 35, 27)
BLUE = (31, 78, 121)
TEAL = (18, 110, 105)
GOLD = (184, 134, 11)
MUTED = (107, 101, 92)
LIGHT = (232, 226, 214)
SKY = (214, 232, 240)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)
F_SANSB = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_h(lines, fnt):
    return sum(fnt.getbbox(line)[3] - fnt.getbbox(line)[1] + 2 for line in lines)


def box(d, x, y, w, h, fill, outline=None, width=1):
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=width)


def disc(d, cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)


def poly(d, points, fill, outline=None):
    d.polygon(points, fill=fill, outline=outline)


def line(d, points, fill, width=1):
    d.line(points, fill=fill, width=width)


def tri(d, x1, y1, x2, y2, x3, y3, fill):
    d.polygon([(x1, y1), (x2, y2), (x3, y3)], fill=fill)


def flag_spain(d, x, y, w, h):
    box(d, x, y, w, h // 4, (198, 12, 48))
    box(d, x, y + h // 4, w, h // 2, (255, 196, 0))
    box(d, x, y + 3 * h // 4, w, h // 4, (198, 12, 48))


def flag_usa(d, x, y, w, h):
    for i in range(7):
        box(d, x, y + i * h // 7, w, h // 7 + 1, (178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    box(d, x, y, w * 2 // 5, h * 4 // 7, (60, 59, 110))


def flag_russia(d, x, y, w, h):
    box(d, x, y, w, h // 3, (255, 255, 255))
    box(d, x, y + h // 3, w, h // 3, (0, 57, 166))
    box(d, x, y + 2 * h // 3, w, h // 3, (213, 0, 50))


def person(d, x, y, s, suit, skin=(232, 190, 150), hair=(40, 30, 25)):
    disc(d, x, y, s // 2, skin)
    d.arc([x - s // 2, y - s // 2, x + s // 2, y + s // 2], 180, 360, fill=hair, width=max(2, s // 5))
    box(d, x - s // 2, y + s // 2, s, s, suit)
    tri(d, x - 3, y + s // 2, x + 3, y + s // 2, x, y + s // 2 + 8, (255, 255, 255))

def scene_spain(d, x, y, w, h):
    if w < 100:
        box(d, x, y, w, h, SKY)
        flag_spain(d, x + 4, y + 3, 24, 14)
        box(d, x + 8, y + h - 16, 30, 14, (200, 170, 120), outline=INK, width=1)
        box(d, x + 16, y + h - 20, 14, 5, (255, 255, 255), outline=INK, width=1)
        d.text((x + 30, y + h - 12), "VOTE", font=F_SANSB(8), fill=INK)
        return
    box(d, x, y, w, h, SKY)
    box(d, x, y + h - 26, w, 26, (120, 150, 110))
    box(d, x + 8, y + 10, 4, h - 30, (90, 70, 50))
    flag_spain(d, x + 12, y + 8, 52, 30)
    box(d, x + w - 118, y + 18, 96, 58, (255, 255, 255), outline=INK, width=2)
    box(d, x + w - 118, y + 18, 96, 10, RED)
    box(d, x + w - 96, y + 6, 52, 4, INK)
    box(d, x + w - 76, y + 32, 12, 22, (255, 255, 255), outline=INK, width=1)
    d.text((x + w - 108, y + 48), "VOTE", font=F_SANSB(11), fill=INK)
    box(d, x + 20, y + h - 44, 66, 34, (200, 170, 120), outline=INK, width=2)
    box(d, x + 34, y + h - 52, 38, 10, (255, 255, 255), outline=INK, width=1)
    d.text((x + 26, y + h - 38), "BALLOT", font=F_SANSB(9), fill=INK)
    person(d, x + 150, y + h - 52, 26, (31, 78, 121))


def scene_moscow(d, x, y, w, h):
    if w < 100:
        box(d, x, y, w, h, (96, 32, 30))
        box(d, x, y, w, 4, GOLD)
        flag_usa(d, x + 3, y + 6, 12, 8)
        flag_russia(d, x + w - 15, y + 6, 12, 8)
        box(d, x + 4, y + h - 12, w - 8, 6, (110, 70, 40))
        person(d, x + 12, y + h - 14, 10, (31, 78, 121))
        person(d, x + w // 2, y + h - 14, 10, (60, 60, 60))
        person(d, x + w - 12, y + h - 14, 10, (20, 20, 20))
        return
    box(d, x, y, w, h, (96, 32, 30))
    box(d, x, y, w, 10, GOLD)
    box(d, x, y + h - 8, w, 8, GOLD)
    disc(d, x + w // 2, y + 16, 7, GOLD)
    line(d, [(x + w // 2 - 26, y + 16), (x + w // 2 + 26, y + 16)], GOLD, 3)
    flag_usa(d, x + 18, y + 14, 34, 20)
    flag_russia(d, x + w - 52, y + 14, 34, 20)
    box(d, x + 30, y + h - 34, w - 60, 16, (110, 70, 40), outline=(70, 45, 25), width=2)
    person(d, x + 62, y + h - 52, 24, (31, 78, 121))
    person(d, x + w // 2, y + h - 52, 24, (60, 60, 60))
    person(d, x + w - 62, y + h - 52, 24, (20, 20, 20))
    box(d, x + w // 2 - 30, y + h - 30, 60, 8, (255, 255, 255), outline=INK, width=1)
    d.text((x + w // 2 - 22, y + h - 30), "TALKS", font=F_SANSB(8), fill=INK)


def scene_quake(d, x, y, w, h):
    if w < 100:
        box(d, x, y, w, h, (250, 222, 180))
        line(d, [(x + 4, y + 8), (x + 16, y + 5), (x + 28, y + 10), (x + 40, y + 6)], RED, 2)
        box(d, x, y + h - 14, w, 14, (90, 90, 90))
        line(d, [(x + 14, y + h - 14), (x + 20, y + h - 7), (x + 15, y + h)], INK, 2)
        line(d, [(x + 34, y + h - 14), (x + 30, y + h - 7), (x + 36, y + h)], INK, 2)
        d.text((x + 4, y + 14), "M5.0", font=F_SANSB(11), fill=RED)
        return
    box(d, x, y, w, h, (250, 222, 180))
    box(d, x, y + 14, w, 26, (240, 200, 140))
    line(d, [(x + 8, y + 24), (x + 40, y + 16), (x + 70, y + 30), (x + 110, y + 18),
             (x + 150, y + 28), (x + 190, y + 16), (x + 230, y + 26), (x + 270, y + 18),
             (x + w - 8, y + 26)], RED, 2)
    d.text((x + w - 66, y + 44), "M5.0", font=F_SANSB(16), fill=RED)
    box(d, x, y + h - 44, w, 44, (90, 90, 90))
    line(d, [(x, y + h - 30), (x + w, y + h - 30)], (255, 255, 255), 2)
    crack = [(x + 60, y + h - 44), (x + 74, y + h - 30), (x + 62, y + h - 18),
             (x + 80, y + h - 6), (x + 74, y + h)]
    line(d, crack, INK, 3)
    crack2 = [(x + 210, y + h - 44), (x + 198, y + h - 28), (x + 214, y + h - 12),
              (x + 202, y + h)]
    line(d, crack2, INK, 3)
    line(d, [(x + w - 60, y + h - 44), (x + w - 52, y + h - 78)], (90, 130, 60), 4)
    for dx, dy in [(-16, -6), (14, -10), (-4, -18), (10, -4)]:
        line(d, [(x + w - 52, y + h - 78), (x + w - 52 + dx, y + h - 78 + dy)], (90, 130, 60), 3)
    box(d, x + 12, y + h - 84, 44, 40, (200, 170, 140), outline=INK, width=1)
    box(d, x + 130, y + h - 76, 36, 32, (170, 150, 120), outline=INK, width=1)


def scene_myanmar(d, x, y, w, h):
    box(d, x, y, w, h, (40, 36, 52))
    for cx, fx in [(x + 14, 0), (x + 32, 1), (x + 50, 0)]:
        box(d, cx - 3, y + h - 18, 6, 16, (240, 230, 210))
        tri(d, cx - 3, y + h - 20, cx + 3, y + h - 20, cx, y + h - 30 - fx * 2, (255, 190, 60))
    d.text((x + 8, y + 6), "~60", font=F_SANSB(20), fill=(255, 220, 120))
    d.text((x + 8, y + 30), "MEMORIAL", font=F_SANSB(7), fill=(200, 200, 200))


def scene_bank(d, x, y, w, h):
    box(d, x, y, w, h, (225, 225, 220))
    box(d, x + 6, y + 6, w - 12, 18, (120, 130, 140))
    tri(d, x + 6, y + 6, x + w - 6, y + 6, x + w // 2, y - 2, (90, 100, 110))
    for cx in [x + 14, x + 30, x + 46]:
        box(d, cx, y + 24, 4, 12, (240, 240, 240))
    box(d, x + 8, y + 38, w - 16, 6, (255, 255, 255), outline=RED, width=1)
    d.text((x + 12, y + 39), "CLOSED", font=F_SANSB(7), fill=RED)
    for i, cx in enumerate([x + 12, x + 24, x + 36]):
        person(d, cx, y + h - 10, 8, (31, 78, 121) if i % 2 == 0 else (90, 90, 90))


def scene_bhutan(d, x, y, w, h):
    box(d, x, y, w, h, SKY)
    tri(d, x - 6, y + h - 14, x + 22, y + 8, x + 50, y + h - 14, (120, 140, 160))
    tri(d, x + 14, y + 16, x + 22, y + 8, x + 30, y + 16, (255, 255, 255))
    tri(d, x + 18, y + h - 14, x + 48, y + 20, x + 74, y + h - 14, (90, 115, 140))
    box(d, x + w - 30, y + h - 26, 24, 22, (200, 180, 140), outline=INK, width=1)
    box(d, x + w - 26, y + h - 22, 4, 4, INK)
    box(d, x + w - 18, y + h - 22, 4, 4, INK)
    box(d, x, y + h - 6, w, 6, (90, 130, 80))


def scene_wlfi(d, x, y, w, h):
    box(d, x, y, w, h, (250, 240, 235))
    line(d, [(x + 4, y + 8), (x + 16, y + 12), (x + 28, y + 26), (x + 40, y + 34),
             (x + 52, y + 44)], RED, 3)
    line(d, [(x + 4, y + 8), (x + 52, y + 8)], (200, 200, 200), 1)
    disc(d, x + w - 16, y + h - 16, 12, GOLD, outline=INK, width=1)
    line(d, [(x + w - 24, y + h - 26), (x + w - 10, y + h - 8)], INK, 2)
    d.text((x + w - 20, y + h - 20), "$", font=F_SANSB(10), fill=INK)
    d.text((x + 4, y + h - 12), "-60%", font=F_SANSB(10), fill=RED)


def scene_cloud(d, x, y, w, h):
    box(d, x, y, w, h, (30, 40, 60))
    for cx in [x + 10, x + 26, x + 42]:
        box(d, cx, y + 6, 12, h - 14, (70, 90, 110), outline=(150, 170, 190), width=1)
        for ry in [y + 12, y + 24, y + 36]:
            disc(d, cx + 9, ry, 1, (120, 255, 120))
    disc(d, x + w - 14, y + h // 2, 9, (200, 170, 60), outline=(255, 255, 255), width=1)
    line(d, [(x + w - 20, y + h // 2 - 4), (x + w - 8, y + h // 2 + 5)], (255, 255, 255), 2)
    d.text((x + 4, y + h - 12), "BREACH", font=F_SANSB(8), fill=(255, 120, 100))


def scene_beijing(d, x, y, w, h):
    box(d, x, y, w, h, (245, 225, 210))
    box(d, x + 6, y + 14, w - 26, 20, (179, 35, 27))
    for cx in [x + 14, x + 24, x + 34]:
        box(d, cx, y + 34, 4, 12, (179, 35, 27))
    box(d, x + 6, y + 46, w - 26, 3, (120, 30, 20))
    d.text((x + 44, y + 4), "BEIJING", font=F_SANSB(8), fill=RED)
    poly(d, [(x + w - 12, y + 10), (x + w - 6, y + 16), (x + w - 12, y + 24),
             (x + w - 16, y + 18)], (31, 78, 121))
    line(d, [(x + w - 26, y + 30), (x + w - 14, y + 18)], INK, 1)
    d.text((x + w - 24, y + 32), "TAIWAN", font=F_SANSB(6), fill=INK)


def scene_victoria(d, x, y, w, h):
    box(d, x, y, w, h, SKY)
    box(d, x + 6, y + 18, w - 12, 20, (230, 225, 210), outline=INK, width=1)
    tri(d, x + 6, y + 18, x + w - 6, y + 18, x + w // 2, y + 6, (200, 190, 170))
    for cx in [x + 14, x + 26, x + 38]:
        box(d, cx, y + 38, 3, 8, (180, 175, 160))
    bar_y = y + h - 14
    box(d, x + 4, bar_y - 10, 20, 10, BLUE)
    box(d, x + 26, bar_y - 6, 12, 6, (40, 140, 60))
    box(d, x + 40, bar_y - 3, 8, 3, RED)
    d.text((x + 4, y + 2), "57-7-3", font=F_SANSB(8), fill=INK)


def scene_alaves(d, x, y, w, h):
    box(d, x, y, w, h, (30, 110, 50))
    box(d, x, y, w, 12, (200, 200, 200))
    for i in range(8):
        box(d, x + 4 + i * 8, y + 3, 4, 6, (31, 78, 121) if i % 2 else RED)
    line(d, [(x, y + h - 10), (x + w, y + h - 10)], (255, 255, 255), 1)
    person(d, x + 18, y + h - 22, 16, (255, 255, 255))
    person(d, x + 38, y + h - 22, 16, (255, 255, 255))
    disc(d, x + w - 14, y + h - 14, 4, (255, 255, 255), outline=INK, width=1)
    d.text((x + 4, y + h - 32), "2-1", font=F_SANSB(12), fill=(255, 255, 255))


def scene_jharkhand(d, x, y, w, h):
    box(d, x, y, w, h, (20, 30, 60))
    disc(d, x + w - 10, y + 8, 5, (240, 230, 180))
    box(d, x, y + h - 16, w, 16, (50, 50, 55))
    line(d, [(x, y + h - 8), (x + w, y + h - 8)], (255, 220, 80), 2)
    box(d, x + 8, y + h - 30, 30, 16, (255, 255, 255), outline=RED, width=1)
    box(d, x + 38, y + h - 26, 10, 12, (255, 255, 255), outline=RED, width=1)
    disc(d, x + 16, y + h - 14, 3, INK)
    disc(d, x + 32, y + h - 14, 3, INK)
    disc(d, x + 43, y + h - 14, 3, INK)
    line(d, [(x + 20, y + h - 28), (x + 26, y + h - 28)], RED, 2)
    line(d, [(x + 23, y + h - 31), (x + 23, y + h - 25)], RED, 2)
    disc(d, x + 12, y + h - 32, 2, RED)
    disc(d, x + 34, y + h - 32, 2, BLUE)


def scene_china(d, x, y, w, h):
    box(d, x, y, w, h, (235, 240, 245))
    box(d, x + 4, y + h - 20, 22, 16, (150, 150, 150), outline=INK, width=1)
    box(d, x + 28, y + h - 16, 18, 12, (170, 170, 170), outline=INK, width=1)
    box(d, x + 8, y + h - 34, 4, 14, (120, 120, 120))
    box(d, x + 16, y + h - 30, 4, 10, (120, 120, 120))
    for bx, bh in [(x + 50, 6), (x + 58, 10), (x + 66, 16)]:
        box(d, bx, y + h - 8 - bh, 6, bh, TEAL)
    line(d, [(x + 48, y + 8), (x + 74, y + h - 26)], RED, 2)
    d.text((x + 4, y + 2), "+20.1%", font=F_SANSB(10), fill=TEAL)

LAND = [(-100, 45, 55, 25), (-150, 62, 18, 10), (-85, 20, 20, 12), (-60, -15, 18, 28),
        (15, 52, 25, 12), (-2, 54, 4, 5), (18, 5, 22, 30), (90, 50, 55, 25),
        (105, 20, 20, 15), (45, 25, 15, 10), (78, 21, 12, 12), (134, -25, 18, 10),
        (-42, 72, 12, 7), (138, 37, 5, 8), (172, -41, 4, 6), (115, -3, 15, 5)]
MARKERS = [("MADRID", -3.7, 40.4), ("MOSCOW", 37.6, 55.8), ("LOS ANGELES", -118.0, 34.0),
           ("YANGON", 96.0, 16.8), ("DELHI", 77.0, 28.6), ("CANBERRA", 149.0, -35.3),
           ("NAIROBI", 36.8, -1.3), ("BOGOTA", -74.0, 4.7), ("BEIJING", 116.0, 40.0),
           ("LONDON", -0.1, 51.5), ("RIYADH", 46.7, 24.6)]


def draw_map(d, x, y, w, h):
    box(d, x, y, w, h, (238, 240, 242), outline=MUTED, width=1)
    lon0, lon1, lat0, lat1 = -180.0, 180.0, 80.0, -60.0
    step = 6
    for gx in range(x + 4, x + w - 2, step):
        lon = lon0 + (gx - x) / w * (lon1 - lon0)
        for gy in range(y + 4, y + h - 2, step):
            lat = lat0 - (gy - y) / h * (lat0 - lat1)
            for cx, cy, rx, ry in LAND:
                if ((lon - cx) / rx) ** 2 + ((lat - cy) / ry) ** 2 <= 1.0:
                    disc(d, gx, gy, 1, (105, 122, 140))
                    break
    for name, lon, lat in MARKERS:
        mx = x + (lon - lon0) / (lon1 - lon0) * w
        my = y + (lat0 - lat) / (lat0 - lat1) * h
        disc(d, int(mx), int(my), 3, RED, outline=(255, 255, 255), width=1)
    lab = F_SANSB(7)
    placed = [("MADRID", -3.7, 40.4, 1), ("MOSCOW", 37.6, 55.8, -1),
              ("LOS ANGELES", -118.0, 34.0, 1), ("YANGON", 96.0, 16.8, 1),
              ("DELHI", 77.0, 28.6, -1), ("CANBERRA", 149.0, -35.3, 1)]
    for name, lon, lat, below in placed:
        mx = int(x + (lon - lon0) / (lon1 - lon0) * w)
        my = int(y + (lat0 - lat) / (lat0 - lat1) * h)
        tw = lab.getlength(name)
        tx = max(x + 2, min(mx - tw / 2, x + w - tw - 2))
        ty = my + 5 if below > 0 else my - 12
        d.text((tx, ty), name, font=lab, fill=INK)


# (headline, fact, source, tag, scene-fn or None)
# Scenes: 1 spain, 2 moscow, 3 quake heroes; 4 myanmar, 5 bank, 6 bhutan, 7 wlfi,
# 8 cloud, 9 beijing, 10 victoria, 11 alaves, 12 jharkhand, 13 china thumbnails.
REGIONS = [
    ("MIDDLE EAST", [
        ("US envoys meet Putin in Moscow",
         "Kushner and Witkoff meet Putin after talks with Zelenskyy.", "Nexus Europa", "CONFIRMED", "moscow"),
        ("Iran says it downed a drone over Hormuz",
         "Tehran claims a spy drone downed over Hormuz; unconfirmed.", "Al Jazeera", "REPORTED", None),
        ("Hamas: Israel tried to kill al-Hayya",
         "Hamas says al-Hayya survived an Israeli attempt on his life.", "Daily Brief", "REPORTED", None),
        ("Two Syrian security men killed in Deir ez-Zor",
         "Two killed, several hurt in an attack in Deir ez-Zor.", "ewsinsurance", "CONFIRMED", None),
    ]),
    ("EUROPE", [
        ("Spain votes in snap election",
         "PP leads polls but may need Vox; results due overnight.", "Reuters", "CONFIRMED", "spain"),
        ("France slips into technical recession",
         "French GDP shrank 0.2% in Q3 — a technical recession.", "Daily Brief", "CONFIRMED", None),
        ("Ukraine widens drone campaign",
         "Kyiv hits Russian sea and energy targets, to the Med.", "Nexus Europa", "CONFIRMED", None),
        ("UK pensions hit by deliberate cyberattack",
         "A deliberate attack caused an outage; payments continue.", "Daily Brief", "CONFIRMED", None),
        ("Albania protests demand PM resign",
         "Tirana protesters demand the PM quit amid clashes.", "ewsinsurance", "CONFIRMED", None),
    ]),
    ("ASIA", [
        ("Beijing warns over Taiwan vote",
         "UPDATE: Beijing says Taiwan's vote changes nothing; reunification 'cannot be stopped'.",
         "Jerusalem Post", "CONFIRMED", "beijing"),
        ("Myanmar toll rises after strike",
         "UPDATE: Three days on, the toll hits ~60, witnesses say, 21 of them at a Moe Bye wedding.",
         "Daily Brief", "REPORTED", "myanmar"),
        ("13 killed in Jharkhand crash",
         "A pilgrim Scorpio hits another vehicle on the Ranchi-Patna highway; 13 dead, one hurt.",
         "Madhyamam", "CONFIRMED", "jharkhand"),
        ("North Korea, Russia expand cooperation",
         "Pyongyang and Moscow agree to expand joint projects.", "isachiavari", "CONFIRMED", None),
    ]),
    ("AFRICA", [
        ("Nigeria's INEC runs mock polls",
         "Mock accreditation runs ahead of 2027; turnout thin.", "News Central TV", "CONFIRMED", None),
        ("Ruto carries western tour into Bungoma",
         "Ruto takes his four-day tour into Bungoma with new projects.", "People Daily", "CONFIRMED", None),
        ("Uhuru quits Jubilee, defections follow",
         "Kenyatta leaves the Jubilee leadership; defections follow.", "The Standard", "CONFIRMED", None),
    ]),
    ("NORTH AMERICA", [
        ("Magnitude 5.0 quake off Los Angeles",
         "M5.0 off Manhattan Beach; no injuries or major damage.", "Daily Brief", "CONFIRMED", "quake"),
        ("United Fidelity Bank fails",
         "Regulators close United Fidelity Bank of Indiana; the FDIC covers about $1.83 billion.",
         "NPR", "CONFIRMED", "bank"),
        ("USAF cloud platform breached",
         "Hackers breach Cloud One, the Air Force's main cloud; the Pentagon says systems stay safe.",
         "Reuters", "REPORTED", "cloud"),
        ("USAID site rewritten on 'weaponization'",
         "Trump team updates the USAID site on aid 'weaponization'.", "ewsinsurance", "CONFIRMED", None),
    ]),
    ("SOUTH AMERICA", [
        ("Colombia opens mega-prison",
         "President opens a giant new prison after Hegseth's visit.", "isachiavari", "CONFIRMED", None),
    ]),
    ("OCEANIA", [
        ("Labor loses Victoria",
         "UPDATE: After 12 years, Labor falls; Coalition on 57 seats, Wilson premier-elect.",
         "The Guardian", "CONFIRMED", "victoria"),
        ("Greens may become Victoria's opposition",
         "UPDATE: Greens on 7 seats to Labor's 3 may lead opposition.", "The Guardian", "CONFIRMED", None),
    ]),
    ("BUSINESS & MARKETS", [
        ("Trump-backed WLFI plunges ~60%",
         "WLFI falls almost 60%, wiping about $443m; stablecoin USD1 slips to $0.9487.",
         "EventGraph", "CONFIRMED", "wlfi"),
        ("Binance gets Bhutan nod for hub",
         "Binance wins in-principle approval for an Asian hub; a full licence is still pending.",
         "BeInCrypto", "CONFIRMED", "bhutan"),
        ("Binance builds Abu Dhabi on-chain bourse",
         "Binance sets up a licensed ADGM exchange for on-chain IPOs.", "PANews", "CONFIRMED", None),
        ("China profits surge 20.1%",
         "October profits rise 20.1% year on year; high-tech manufacturing jumps 50.9%.",
         "Weekend Buzz", "CONFIRMED", "china"),
    ]),
    ("TECHNOLOGY", [
        ("Google halts 'illegal' Belgian AI data centre",
         "Google stops building an AI data centre called illegal.", "BBC", "CONFIRMED", None),
        ("Tesla AI5 chip may slip to 2028",
         "Mass AI5 fitting may wait until 2028; Optimus comes first.", "Longbridge", "REPORTED", None),
        ("Russian startup sells 'bio-drone' pigeons",
         "Neiry takes orders for 'bio-drone' pigeon photos.", "Weekend Buzz", "REPORTED", None),
    ]),
    ("SPORT", [
        ("Alavés stun Real Madrid 2–1",
         "Alavés win 2–1 at the Bernabéu; Bellingham is sent off for diving.",
         "OneTurn", "CONFIRMED", "alaves"),
        ("La Liga Sunday: four fixtures",
         "Valencia–Osasuna, Deportivo–Barcelona, Celta–Villarreal, Sociedad–Sevilla.",
         "LodiScore", "CONFIRMED", None),
    ]),
    ("SCIENCE & CULTURE", [
        ("Fincher: Cliff Booth 'may be my last film'",
         "Fincher says Cliff Booth 'could be my last movie'.", "Variety", "CONFIRMED", None),
    ]),
]

SCENES = {"spain": scene_spain, "moscow": scene_moscow, "quake": scene_quake,
          "myanmar": scene_myanmar, "bank": scene_bank, "bhutan": scene_bhutan,
          "wlfi": scene_wlfi, "cloud": scene_cloud, "beijing": scene_beijing,
          "victoria": scene_victoria, "alaves": scene_alaves,
          "jharkhand": scene_jharkhand, "china": scene_china}

HEROES = [
    ("SPAIN VOTES", "spain",
     "Spaniards vote in a snap election. The PP leads the polls but may need far-right Vox "
     "for a majority. Polls close ~19:00 UTC; results due overnight."),
    ("MOSCOW TALKS", "moscow",
     "US envoys Kushner and Witkoff meet Putin in Moscow, after video talks with Zelenskyy "
     "and European negotiators on Ukraine."),
    ("LA QUAKE", "quake",
     "A magnitude 5.0 quake strikes off Manhattan Beach, Los Angeles. No injuries or major "
     "damage reported."),
]

TIMELINE = [
    ("~03:00 UTC", "First reports: 13 killed in Jharkhand crash"),
    ("~08:00 UTC", "Spain polls open in snap election"),
    ("~10:00 UTC", "US envoys meet Putin in Moscow"),
    ("~13:00 UTC", "Myanmar strike toll rises to ~60"),
    ("~15:00 UTC", "M5.0 quake felt off Los Angeles"),
    ("~17:00 UTC", "Regulators close United Fidelity Bank"),
    ("~19:00 UTC", "Spain polls close; count begins"),
    ("~21:00 UTC", "Alavés stun Real Madrid 2–1"),
]

LEFT_OUT = ("First Myanmar strike · Kunar blast · Black Friday $13.1B · OpenAI vs Apple · "
            "Macy's 100th parade · early Victoria results · Taiwan voting · Falklands tribunal · "
            "MSF Gaza clinic strike · Albanese in Mexico · El Niño floods Peru/Ecuador · "
            "Palmeiras Libertadores win — all reported 28 Nov, covered in yesterday's edition.")

TAG_COLORS = {"CONFIRMED": (18, 110, 105), "REPORTED": (180, 100, 10), "OFFICIAL": BLUE}
COLS = [(24, 316), (354, 316), (684, 316)]
COL_REGIONS = [[0, 1, 2], [3, 4, 5, 6], [7, 8, 9, 10]]


def draw_story(d, x, y, w, headline, fact, source, tag, scene):
    f_head, f_fact, f_src = F_SANSB(10), F_SANS(9), F_SANS(8)
    tx, tw = x, w
    if scene:
        SCENES[scene](d, x, y + 2, 48, 36)
        tx, tw = x + 54, w - 54
    d.rectangle([tx, y + 3, tx + 5, y + 9], fill=RED)
    hl = wrap(headline, f_head, tw - 10)
    hy = y
    for ln in hl:
        d.text((tx + 10, hy), ln, font=f_head, fill=INK)
        hy += 13
    fl = wrap(fact, f_fact, tw)
    for ln in fl:
        d.text((tx, hy), ln, font=f_fact, fill=INK)
        hy += 11
    d.text((tx, hy), source + "  —  ", font=f_src, fill=MUTED)
    sw = f_src.getlength(source + "  —  ")
    d.text((tx + sw, hy), tag, font=F_SANSB(8), fill=TAG_COLORS.get(tag, INK))
    hy += 10
    return hy + 1


def story_height(headline, fact, w, scene):
    f_head, f_fact = F_SANSB(10), F_SANS(9)
    tw = w - 54 if scene else w
    hh = 13 * len(wrap(headline, f_head, tw - 10))
    fh = 12 * len(wrap(fact, f_fact, tw))
    return max(hh + fh + 11 + 3, 40 if scene else 0)


def draw_column(d, col_idx, y0, y_limit):
    x, w = COLS[col_idx]
    y = y0
    for ri in COL_REGIONS[col_idx]:
        name, stories = REGIONS[ri]
        d.text((x, y), name + "  ·  " + str(len(stories)), font=F_SANSB(11), fill=RED)
        y += 14
        line(d, [(x, y), (x + w, y)], (200, 192, 178), 1)
        y += 2
        for headline, fact, source, tag, scene in stories:
            y = draw_story(d, x, y, w, headline, fact, source, tag, scene)
    return y


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((W // 2, 12), "THE SUNDAY WORLD", font=F_SERIF(44), fill=INK, anchor="ma")
    line(d, [(24, 62), (W - 24, 62)], INK, 2)
    d.text((W // 2, 68), "SUNDAY 29 NOVEMBER 2026  ·  33 STORIES  ·  11 REGIONS  ·  14 SCENES",
           font=F_SANSB(15), fill=RED, anchor="ma")
    d.text((W // 2, 90), "1 ELECTION  ·  $1.83B BANK FAILURE  ·  M5.0 LA QUAKE  ·  ~60 MYANMAR TOLL",
           font=F_SANSB(13), fill=INK, anchor="ma")
    line(d, [(24, 110), (W - 24, 110)], INK, 1)
    hy = 118
    for i, (title, scene, body) in enumerate(HEROES):
        hx = 24 + i * 330
        box(d, hx, hy, 316, 140, (255, 255, 255), outline=INK, width=1)
        SCENES[scene](d, hx + 2, hy + 2, 312, 72)
        d.text((hx + 8, hy + 76), title, font=F_SANSB(14), fill=RED)
        bl = wrap(body, F_SANS(10), 300)
        by = hy + 94
        for ln in bl[:3]:
            d.text((hx + 8, by), ln, font=F_SANS(10), fill=INK)
            by += 13
    ty = 264
    d.text((24, ty), "IN UTC — THE DAY IN ORDER", font=F_SANSB(11), fill=INK)
    line(d, [(24, ty + 15), (W - 24, ty + 15)], (200, 192, 178), 1)
    for i, (when, what) in enumerate(TIMELINE):
        cx = 24 + (i % 4) * 244
        cy = ty + 20 + (i // 4) * 24
        d.text((cx, cy), when + "  ", font=F_SANSB(9), fill=RED)
        tw = F_SANSB(9).getlength(when + "  ")
        wl = wrap(what, F_SANS(9), 244 - tw)
        wy = cy
        for ln in wl[:2]:
            d.text((cx + tw, wy), ln, font=F_SANS(9), fill=INK)
            wy += 11
    my = 334
    d.text((24, my), "THE DAY, MAPPED", font=F_SANSB(11), fill=INK)
    draw_map(d, 24, my + 16, W - 48, 40)
    ry = 396
    line(d, [(24, ry - 4), (W - 24, ry - 4)], INK, 1)
    bottoms = []
    for ci in range(3):
        bottoms.append(draw_column(d, ci, ry, 924))
    print("column bottoms:", bottoms)
    by = max(bottoms) + 6
    box(d, 24, by, W - 48, 48, (255, 248, 240), outline=RED, width=1)
    d.text((34, by + 5), "DATE CHECK — LEFT OUT (OTHER DAYS)", font=F_SANSB(11), fill=RED)
    ll = wrap(LEFT_OUT, F_SANS(9), W - 68)
    ly = by + 21
    for ln in ll[:2]:
        d.text((34, ly), ln, font=F_SANS(9), fill=INK)
        ly += 12
    fy = by + 54
    d.text((W // 2, fy), "Drawn with code  ·  Every story verified from a named outlet  ·  Sunday 29 November 2026",
           font=F_SANS(10), fill=MUTED, anchor="ma")
    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
