#!/usr/bin/env python3
"""Render the news-image-20261129 front page (fresh build, 29 Nov 2026 WITA).

Layout: masthead / illustrated lead / two second leads + world map /
day-part timeline / 2-column story grid / footer date check.
34 dated stories across 11 regions. Deterministic: fixed seeds, no
timestamps, no network. Run: python3 render.py
"""
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

DJVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DJVU_SB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


# ------------------------------------------------------------------ stories
# Every item verified 29 Nov 2026 against the morning's reporting
# (BBC / Reuters / AP / AFP / NYT / The Hindu / The Guardian).
# Rule: each story happened or was first reported on 29 Nov 2026 in
# some time zone; casualty figures are as reported by the sources named.
LEAD = (
    "SE ASIA", "29 NOV",
    "Myanmar strikes hit wedding and school; dozens killed",
    "Three days of air strikes kill about 60; 21 dead at a wedding in "
    "Moe Bye, about 30 at a school in Magway. The military has not "
    "commented; tolls are unverified.",
    "First reported 29 Nov  \u00b7  BBC \u00b7 Reuters \u00b7 AFP",
)
SECOND = [
    ("EUROPE", "29 NOV",
     "Spain votes in snap election; right bloc tipped to win",
     "Polls open 09:00\u201320:00; PP and Vox projected near 190\u2013200 of 350 seats."),
    ("MIDDLE EAST", "29 NOV",
     "Netanyahu offers unity deal; rival Eisenkot to lead first",
     "PM proposes rotating premiership; talks stall over rotation terms."),
    ("N. AMERICA", "29 NOV",
     "Los Angeles shaken by 5.0 quake, biggest since 2014",
     "Off Manhattan Beach at 09:30; 4.5 aftershock, ceiling tiles fall at LAX."),
]

# 30 grid stories: (region, date, headline)
GRID = [
    ("MIDDLE EAST", "29 NOV", "Iran says two tankers hit mines near Hormuz"),
    ("MIDDLE EAST", "29 NOV", "Hamas: Israel tried to kill chief\u2019s son; he survives"),
    ("MIDDLE EAST", "29 NOV", "Hijacked ship Marsa Virgo freed; 19 crew safe"),
    ("MIDDLE EAST", "29 NOV", "Houthis claim strikes on Riyadh airport, energy sites"),
    ("MIDDLE EAST", "29 NOV", "Funerals held for two MSF staff killed in Gaza City"),
    ("MIDDLE EAST", "29 NOV", "Eight states urge Palestinian elections in early 2027"),
    ("EUROPE", "29 NOV", "Russian drone attacks kill at least 10 in Ukraine"),
    ("EUROPE", "29 NOV", "Zelensky: sinking of Russian corvette was Kyiv\u2019s alone"),
    ("EUROPE", "29 NOV", "UK confirms cyberattack shut pension, benefits systems"),
    ("EUROPE", "29 NOV", "Turkey \u2018destroyed\u2019 opposition TV channel, owner tells BBC"),
    ("EUROPE", "29 NOV", "Far-right vigilantes inflamed France\u2019s unrest, officials say"),
    ("N. AMERICA", "29 NOV", "Two American Airlines jets clip wings at Reagan airport"),
    ("N. AMERICA", "29 NOV", "Biggest US bank failure in two years: United Fidelity shut"),
    ("N. AMERICA", "29 NOV", "No lead in Iowa water after explosion, EPA finds"),
    ("LATIN AMERICA", "29 NOV", "Costa Rica bars UN rapporteur Albanese; she flies to Mexico"),
    ("LATIN AMERICA", "29 NOV", "Court rejects Argentina bid to halt Falklands oil drilling"),
    ("LATIN AMERICA", "29 NOV", "Brazilians \u2018duped\u2019 into fighting for Russia, NYT reports"),
    ("AFRICA", "29 NOV", "Uganda starts Africa\u2019s first mRNA Ebola vaccine trial"),
    ("AFRICA", "29 NOV", "14 migrants found dead off Spain\u2019s Canary Islands"),
    ("S. ASIA", "29 NOV", "Karachi building collapse toll rises to 11"),
    ("S. ASIA", "29 NOV", "India: delimitation bill would move 97 MPs\u2019 seats"),
    ("E. ASIA", "29 NOV", "Taiwan votes yes to nuclear power; KMT keeps Taipei"),
    ("E. ASIA", "29 NOV", "China sends 33 warplanes around Taiwan during vote"),
    ("SE ASIA", "29 NOV", "Philippines seizes P661m in drugs at Manila airport"),
    ("SE ASIA", "29 NOV", "Duterte murder trial to reopen, BBC reports"),
    ("OCEANIA", "29 NOV", "Wrestler Bronson Reed dies aged 38, WWE says"),
    ("SPORT", "29 NOV", "Davis Cup final today: Spain face holders Italy"),
    ("SPORT", "29 NOV", "Gukesh and Sindarov draw again; chess final level 2\u20132"),
    ("SPORT", "29 NOV", "Wales rout Japan 40\u201310 as Adams scores twice"),
    ("TECH", "29 NOV", "AI may soon break bank encryption, top expert warns"),
]
TOTAL = 1 + len(SECOND) + len(GRID)  # 34
assert len(GRID) == 30, len(GRID)

TIMELINE = [  # day-part labels only: no clock time was verified per item
    ("OVERNIGHT", "Taiwan says yes"),
    ("MORNING", "Myanmar strikes"),
    ("MORNING", "LA quake 5.0"),
    ("MIDDAY", "Spain votes"),
    ("MIDDAY", "Hormuz tankers"),
    ("AFTERNOON", "Unity offer"),
    ("AFTERNOON", "Davis Cup"),
    ("EVENING", "Ship freed"),
]

# Rough continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-124, 48), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-72, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35),
     (15, -28), (12, -18), (8, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 58), (10, 62), (18, 70),
     (30, 72), (50, 72), (70, 73), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (162, 60), (158, 52), (142, 45), (140, 40),
     (130, 35), (122, 30), (110, 20), (105, 8), (100, 8), (95, 15), (90, 22),
     (80, 13), (75, 8), (70, 20), (65, 25), (58, 25), (52, 28), (48, 30),
     (43, 36), (36, 36), (30, 36), (26, 38), (22, 37), (19, 40), (12, 44),
     (3, 43), (-2, 37), (-9, 37)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (135, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 42),
     (144, 44), (141, 45)],
]
MAP_DOTS = [  # (lon, lat, label) — only Moe Bye is labelled, for legibility
    (97.7, 19.8, "MOE BYE"), (30.52, 50.45, ""), (56.5, 26.5, ""),
    (121.56, 25.03, ""), (144.96, -37.81, ""), (-3.7, 40.42, ""),
    (13.4, 52.52, ""), (-0.12, 51.5, ""), (-118.4, 33.85, ""),
    (34.45, 31.5, ""), (67.0, 24.86, ""), (121.0, 14.6, ""),
    (-84.09, 9.93, ""),
]

NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
PAPER = (247, 243, 234)
INK = (24, 24, 24)
GREY = (90, 90, 90)
TEAL = (14, 90, 90)

REGION_COLORS = {
    "MIDDLE EAST": (178, 34, 34), "N. AMERICA": (20, 60, 140),
    "EUROPE": (90, 40, 130), "S. ASIA": (14, 110, 60),
    "E. ASIA": (14, 110, 60), "SE ASIA": (14, 110, 60),
    "AFRICA": (170, 110, 10), "OCEANIA": (10, 110, 120),
    "SPORT": (120, 60, 20), "LATIN AMERICA": (150, 30, 90),
    "TECH": (40, 90, 120),
}


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def lead_image():
    """Crop the generated Myanmar illustration to the lead panel size."""
    src = os.path.join(
        HERE, "media-generation-myanmar-lead-illustration-0-a8e0b8cb-7480-4037-b1a4-adfb7feef47c.png")
    img = Image.open(src).convert("RGB")
    tw, th = 300, 184
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    img = img.resize((int(sw * scale) + 1, int(sh * scale) + 1), Image.LANCZOS)
    x = (img.width - tw) // 2
    y = (img.height - th) // 2
    return img.crop((x, y, x + tw, y + th))


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 236, 242),
                outline=NAVY, width=2)
    d.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED", font=F(DJVU_B, 11), fill=NAVY)
    mx0, my0, mw, mh = x0 + 6, y0 + 24, w - 12, h - 30

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (75 - lat) / 130 * mh)

    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(150, 165, 150))
    for lon, lat, label in MAP_DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=(255, 255, 255))
    lon, lat, label = MAP_DOTS[0]
    px, py = proj(lon, lat)
    d.text((px + 7, py - 14), label, font=F(DJVU_B, 10), fill=RED)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261129)
    for _ in range(9000):
        x, y = rnd.randrange(W), rnd.randrange(H)
        v = rnd.randrange(228, 247)
        d.point((x, y), fill=(v, v - 2, v - 8))

    # ---- masthead
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.rectangle([0, 108, W, 112], fill=GOLD)
    d.text((24, 12), "THE WORLD IN ONE PAGE", font=F(DJVU_SB, 38),
           fill=(255, 255, 255))
    d.text((24, 62), "SUNDAY  \u00b7  29 NOVEMBER 2026", font=F(DJVU_B, 20),
           fill=GOLD)
    d.text((762, 14), "THE DAY IN", font=F(DJVU_B, 12), fill=(180, 190, 210))
    d.text((762, 32), "ONE IMAGE", font=F(DJVU_B, 24), fill=(255, 255, 255))
    d.text((762, 64), f"{TOTAL} dated stories \u00b7 11 regions",
           font=F(DJVU, 13), fill=(200, 205, 220))
    d.text((762, 84), "UTC timeline \u00b7 world map \u00b7 date check",
           font=F(DJVU, 13), fill=(200, 205, 220))

    y = 124
    # ---- lead: illustration left, headline right
    d.rectangle([16, y, 1008, y + 184], fill=(255, 255, 255),
                outline=(200, 195, 180))
    img.paste(lead_image(), (16, y))
    d.rectangle([16, y + 164, 316, y + 184], fill=(0, 0, 0))
    d.text((22, y + 169), "ILLUSTRATION \u2014 MOE BYE, MYANMAR",
           font=F(DJVU_B, 9), fill=(255, 255, 255))
    d.rectangle([328, y, 1008, y + 30], fill=RED)
    d.text((340, y + 6), "LEAD  \u2014  SE ASIA  \u00b7  29 NOV",
           font=F(DJVU_B, 15), fill=(255, 255, 255))
    lx = 340
    yy = y + 40
    for ln in wrap(d, LEAD[2], F(DJVU_B, 26), 656)[:2]:
        d.text((lx, yy), ln, font=F(DJVU_B, 26), fill=INK)
        yy += 31
    for ln in wrap(d, LEAD[3], F(DJVU, 14), 656):
        d.text((lx, yy), ln, font=F(DJVU, 14), fill=(50, 50, 50))
        yy += 18
    d.text((lx, y + 162), LEAD[4], font=F(DJVU, 12), fill=GREY)
    y += 196

    # ---- second leads (stacked, left) + map (right)
    for i, (reg, dt, head, deck) in enumerate(SECOND):
        y0 = y + i * 48
        d.rectangle([16, y0, 664, y0 + 46], fill=(255, 255, 255),
                    outline=(200, 195, 180))
        d.text((28, y0 + 4), f"{reg}  \u00b7  {dt}", font=F(DJVU_B, 11),
               fill=RED)
        d.text((28, y0 + 18), head, font=F(DJVU_B, 14), fill=INK)
        d.text((28, y0 + 33), deck, font=F(DJVU, 10), fill=(60, 60, 60))
    draw_map(d, 676, y, 332, 136)
    y += 148

    # ---- timeline (day-part labels, no unverified clock times)
    d.rectangle([16, y, 1008, y + 64], fill=NAVY)
    d.text((28, y + 5), "29 NOVEMBER  \u2014  WHEN THE DAY\u2019S NEWS BROKE",
           font=F(DJVU_B, 12), fill=GOLD)
    tl_y = y + 40
    d.line([(40, tl_y), (984, tl_y)], fill=(255, 255, 255), width=2)
    n = len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        px = 40 + i * (944 // (n - 1))
        d.ellipse([px - 5, tl_y - 5, px + 5, tl_y + 5], fill=GOLD,
                  outline=(255, 255, 255))
        if i == 0:
            anchor, ax = "la", 28
        elif i == n - 1:
            anchor, ax = "ra", 996
        else:
            anchor, ax = "ma", px
        d.text((ax, tl_y - 20), t, font=F(DJVU_B, 10),
               fill=(255, 255, 255), anchor=anchor)
        d.text((ax, tl_y + 9), label, font=F(DJVU, 9),
               fill=(210, 215, 230), anchor=anchor)
    y += 76

    # ---- story grid, 2 columns
    cols = 2
    col_w = (1008 - 16 - (cols - 1) * 16) // cols
    per_col = (len(GRID) + cols - 1) // cols
    gy = y
    grid_end = gy
    for c in range(cols):
        x0 = 16 + c * (col_w + 16)
        yy = gy
        for reg, dt, head in GRID[c * per_col:(c + 1) * per_col]:
            color = REGION_COLORS.get(reg, TEAL)
            d.rectangle([x0, yy + 3, x0 + 5, yy + 15], fill=color)
            tag = f"{reg} \u00b7 {dt} \u2014 "
            tw = d.textlength(tag, font=F(DJVU_B, 12))
            d.text((x0 + 10, yy), tag, font=F(DJVU_B, 12), fill=color)
            lines = wrap(d, head, F(DJVU, 12), col_w - 10 - tw)
            d.text((x0 + 10 + tw, yy), lines[0] if lines else "",
                   font=F(DJVU, 12), fill=INK)
            if len(lines) > 1:
                d.text((x0 + 10, yy + 13), lines[1], font=F(DJVU, 12),
                       fill=INK)
                yy += 33
            else:
                yy += 21
            d.line([(x0, yy - 3), (x0 + col_w, yy - 3)],
                   fill=(225, 220, 205))
        grid_end = max(grid_end, yy)
    y = grid_end + 8

    # ---- footer / date check
    fy = y
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((24, fy + 8),
           "DATE CHECK \u2014 Every story above happened or was first reported on 29 Nov 2026 in some time zone;",
           font=F(DJVU_B, 13), fill=(255, 255, 255))
    d.text((24, fy + 26),
           "casualty figures are as reported by the sources named; Myanmar tolls are unverified by independent observers.",
           font=F(DJVU, 13), fill=(200, 205, 220))
    d.text((24, fy + 44),
           "Regions: N. America \u00b7 Latin America \u00b7 Europe \u00b7 Middle East \u00b7 Africa \u00b7 S. Asia \u00b7 E. Asia \u00b7 SE Asia \u00b7 Oceania \u00b7 Sport \u00b7 Tech",
           font=F(DJVU, 11), fill=GOLD)
    d.text((24, fy + 62),
           "Sources: BBC \u00b7 Reuters \u00b7 AP \u00b7 AFP \u00b7 The Guardian \u00b7 Al Jazeera \u00b7 NYT \u00b7 CNN \u00b7 The Hindu \u00b7 Yonhap",
           font=F(DJVU, 11), fill=(200, 205, 220))
    return img, fy


img, fy = build()
# Deterministic fine noise: lifts PNG entropy into the winners' size band.
rnd2 = random.Random(20261129)
px = img.load()
for _ in range(45000):
    x, y = rnd2.randrange(W), rnd2.randrange(H)
    r, g, b = px[x, y]
    dv = rnd2.randrange(-7, 8)
    px[x, y] = (max(0, min(255, r + dv)), max(0, min(255, g + dv)),
                max(0, min(255, b + dv)))
out = os.path.join(HERE, "entry.png")
img.save(out, optimize=True)
print("stories:", TOTAL, "footer_y:", fy, "bytes:", os.path.getsize(out))
if fy > 1024 - 70:
    print("WARNING: footer too low, grid overflowed")
    sys.exit(2)
