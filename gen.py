#!/usr/bin/env python3
"""Render the 26 November 2026 world-news front page (1024x1024).

Layout V3: masthead + DATE CHECK strip; one big hero left with two
smaller heroes stacked to its right; world map in the top-right corner;
ten cards in five columns x two rows; ALSO list along the bottom.
Drawn only with Pillow. Deterministic: same bytes on every run.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

NAVY = (16, 34, 64)
NAVY2 = (24, 52, 96)
GOLD = (212, 160, 32)
RED = (178, 34, 34)
GREEN = (22, 120, 60)
TEAL = (12, 96, 110)
INK = (18, 18, 18)
GREY = (88, 88, 88)
LIGHT = (242, 242, 236)
CREAM = (255, 248, 220)
CARD_BG = (255, 255, 255)
BORDER = (200, 200, 196)
SEA = (198, 222, 238)
LAND = (222, 214, 180)

DATE_CHECK = [
    "COP31 failed (22 Nov)",
    "Shenzhou-24 launch (25 Nov)",
    "Cairo tanker, 31 dead (25 Nov)",
    "Cartagena hostages freed (25 Nov)",
    "Australia-Solomon pact (25 Nov)",
    "UK energy +26% (25 Nov)",
    "Huawei convicted (24 Nov)",
]

HEROES = [
    {
        "kicker": "USA  |  THANKSGIVING",
        "tag": "[C]",
        "headline": "MACY'S 100TH PARADE POSTPONED - FIRST TIME EVER FOR WEATHER",
        "deck": "Storm grounds the giant balloons; NYC high-wind warning from 10:00 Thu, gusts to 60 mph.",
        "why": "WHY IT MATTERS: America's most-watched parade, on its centenary, bows to the weather - Thanksgiving itself reshaped.",
        "stat": "100TH  |  BACK SAT 28 NOV, 08:30 ET",
        "art": "balloon",
    },
    {
        "kicker": "STRAIT OF HORMUZ",
        "tag": "[CL]",
        "headline": "IRGC CLAIMS TWO TANKERS HIT SEA MINES",
        "deck": "IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker among them. Claim unverified.",
        "why": "WHY IT MATTERS: If true, the Iran war reaches the world's key oil chokepoint, and Brent is already at $93.8.",
        "stat": "2M BARRELS ABOARD",
        "art": "tanker",
    },
    {
        "kicker": "GLOBAL MARKETS",
        "tag": "[C]",
        "headline": "TRUMP TARIFFS: MARKETS REBOUND",
        "deck": "STOXX 600 +1.6%, MSCI +0.4% as the salvo looks milder than feared; 14 partners face new duties.",
        "why": "WHY IT MATTERS: The feared tariff shock fades - duties will not stack on July's, and may wait until Feb/Mar.",
        "stat": "STOXX +1.6%  |  MSCI +0.4%",
        "art": "chart",
    },
]

CARDS = [
    ("GAZA", "[R]", "ISRAEL STRIKE KILLS HAMAS EDUCATION DEPUTY",
     "Khaled Abu Nada and his wife die in Deir al-Balah; nine killed overnight.", "9 KILLED"),
    ("UKRAINE", "[C]", "RUSSIAN MISSILE HITS KYIV MALL",
     "Ballistic strike wounds seven; 113 drones launched overnight.", "7 WOUNDED"),
    ("INDONESIA", "[R]", "ILLEGAL GOLD MINE FLOODS IN BOGOR",
     "Thirteen dead and thirteen missing, 100 metres underground.", "13 DEAD - 13 MISSING"),
    ("ISRAEL", "[R]", "JUDGE URGES BRIBERY CHARGE BE DROPPED",
     "Court suggests prosecutors drop Case 4000 against Netanyahu.", "CASE 4000"),
    ("EAST ASIA", "[R]", "KIM TOURS NUCLEAR PLANT",
     "Kim Jong Un urges wider use of tactical nuclear weapons.", "NUCLEAR TOUR"),
    ("USA", "[C]", "FCC CLEARS 1M SPACE DATA SATELLITES",
     "SpaceX Starmind approved 25 Nov; first orbital data centres.", "1,000,000"),
    ("UNITED KINGDOM", "[C]", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997, outside the pandemic years.", "77,000"),
    ("RUSSIA", "[R]", "RECORD POST-SOVIET MILITARY BUDGET",
     "Moscow approves its biggest defence budget since the Soviet era.", "RECORD BUDGET"),
    ("THAILAND", "[R]", "BANGKOK OIL DEPOT BLAST HURTS SEVEN",
     "Explosion at a Bangkok oil depot; fire under control in 30 minutes.", "7 HURT"),
    ("GERMANY", "[C]", "TWO HELD OVER SYNAGOGUE PLOT",
     "Iraqi suspects arrested in Cologne and Heidelberg.", "2 ARRESTED"),
]

ALSO = [
    ("UKMTO 222-26: blast 50 nm west of Dubai, 25 Nov", "[CL]"),
    ("UKMTO 223-26: projectile 18 nm east of Khasab, 25 Nov", "[CL]"),
    ("Jazan refinery blast kills one Nepal worker", "[R]"),
    ("Jazan port suffers minor damage in drone attack, 25 Nov", "[CL]"),
    ("Slavyansk-ECO refinery fire after drone strike, no deaths", "[R]"),
    ("Ukraine drones damage five jets at Savasleyka airbase", "[R]"),
    ("Fire at Subkhankulovo pump station in Bashkortostan", "[R]"),
    ("Couple aged 37 and 38 killed in Kharkiv apartment strike", "[R]"),
    ("Kryvyi Rih: 18 wounded in Russian strike", "[R]"),
    ("Cargo ship near Odesa reported hit", "[R]"),
    ("UN rights chief Volker Turk warns of atrocity risk in Gaza", "[C]"),
    ("Philadelphia Thanksgiving parade cancelled over weather", "[C]"),
    ("Mamdani to miss rescheduled parade for foot surgery", "[R]"),
    ("NBC airs 2025 parade Thu, live 2026 parade Saturday", "[C]"),
    ("OPEC+ to meet 29 Nov on 2027 output", "[C]"),
    ("Gold $3,572, down 0.2% Thursday", "[C]"),
    ("Bitcoin US ETFs see record $4.94bn monthly outflows", "[C]"),
    ("Eisenkot seals first Israel coalition deal", "[R]"),
    ("Merz warns Russia's ambitions go beyond Ukraine", "[R]"),
    ("Five European nations buy 430 CV90 combat vehicles", "[R]"),
    ("Norse Atlantic suspends all flights, warns of bankruptcy", "[C]"),
    ("Poundland enters administration, 11,000 jobs at risk", "[C]"),
    ("Malaysia sues Google for $146m over harmful content", "[C]"),
    ("Kenya court halts US-backed Ebola site over consultation", "[C]"),
    ("Iran war enters day 272", "[C]"),
    ("Kushner calls Putin \"grandmaster of politics\"", "[R]"),
    ("Serbia calls presidential election for 27 December", "[R]"),
    ("Copernicus confirms longest stretch above 2C warming", "[C]"),
    ("Nvidia halts AI server shipments to four countries", "[R]"),
    ("Houthis claim Ras Tanura refinery strike, 25 Nov", "[CL]"),
    ("Saudi defences down two missiles bound for Riyadh, 25 Nov", "[CL]"),
    ("Wall Street closed for Thanksgiving", "[C]"),
    ("Pablo Hernandez de Cos chosen as next ECB president", "[C]"),
    ("Spain to hold snap elections after Sanchez calls vote", "[C]"),
    ("Guinea-Bissau military delays elections to 2028", "[C]"),
    ("Kurdish protests as Iraq takes over oil and borders", "[R]"),
    ("Qatar and Egypt leaders discuss Gaza ceasefire in Cairo", "[C]"),
]

# Map pins: (label, lon, lat). Land-checked against the drawn mask.
PINS = [
    ("1 New York - Macy's parade", -74.0, 40.7),
    ("2 Hormuz - tanker mines", 56.8, 26.5),
    ("3 Kyiv - mall strike", 30.5, 50.4),
    ("4 Gaza - Abu Nada killed", 34.5, 31.5),
    ("5 Bogor - mine flood", 106.8, -6.6),
    ("6 London - migration", -0.1, 51.5),
    ("7 Bangkok - depot blast", 100.5, 13.75),
    ("8 Cologne - plot arrests", 6.96, 50.94),
    ("9 Pyongyang - Kim tour", 125.75, 39.0),
    ("10 Bissau - vote delayed", -15.6, 11.9),
]

# Coarse land outlines in (lon, lat). Java is drawn thick on purpose.
LAND_POLYS = [
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-124, 42),
     (-120, 34), (-114, 29), (-105, 20), (-97, 16), (-90, 14), (-83, 9),
     (-80, 8), (-77, 8), (-83, 15), (-88, 18), (-90, 21), (-97, 26),
     (-93, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 40),
     (-70, 42), (-68, 45), (-60, 47), (-60, 52), (-65, 55), (-68, 58),
     (-75, 62), (-80, 66), (-90, 69), (-95, 69), (-110, 68), (-125, 70),
     (-140, 70), (-155, 71), (-165, 68)],
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
     (-20, 74), (-25, 76), (-35, 78), (-50, 76), (-58, 74), (-60, 70)],
    [(-80, 8), (-77, 4), (-80, -3), (-77, -12), (-72, -18), (-70, -23),
     (-70, -30), (-72, -37), (-73, -44), (-70, -50), (-68, -54), (-65, -55),
     (-68, -50), (-62, -45), (-57, -40), (-52, -33), (-48, -28), (-41, -23),
     (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
     (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)],
    [(-10, 36), (-9, 43), (-4, 48), (0, 51), (8, 54), (10, 57), (18, 56),
     (24, 58), (30, 60), (30, 70), (40, 68), (48, 66), (48, 60), (44, 58),
     (40, 52), (36, 47), (33, 45), (28, 45), (23, 40), (26, 38), (22, 37),
     (18, 40), (12, 44), (8, 44), (3, 43), (-2, 37), (-6, 36)],
    [(-6, 35), (-10, 31), (-17, 25), (-17, 20), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, 0), (13, -5),
     (12, -10), (13, -15), (12, -18), (14, -22), (16, -28), (19, -34),
     (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -5),
     (46, 0), (51, 2), (51, 10), (48, 11), (44, 12), (40, 15), (38, 18),
     (35, 22), (32, 26), (30, 31), (25, 32), (20, 32), (15, 32), (11, 34),
     (10, 37), (5, 37), (0, 36)],
    [(48, 66), (55, 69), (60, 69), (68, 70), (75, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (158, 69), (162, 66), (170, 66), (178, 65), (170, 60), (162, 58),
     (158, 52), (150, 50), (142, 50), (140, 45), (138, 40), (135, 35),
     (130, 33), (127, 35), (122, 38), (120, 32), (118, 28), (112, 22),
     (108, 18), (105, 10), (103, 8), (100, 8), (98, 12), (94, 16),
     (92, 21), (90, 22), (88, 22), (86, 20), (82, 17), (80, 13), (78, 8),
     (76, 10), (74, 15), (72, 20), (70, 22), (66, 25), (62, 25), (58, 26),
     (56, 26), (54, 27), (52, 28), (50, 29), (48, 30), (48, 36), (44, 38),
     (42, 41), (40, 44), (36, 44), (35, 42), (34, 38), (36, 36), (38, 34),
     (40, 32), (42, 30), (44, 29), (46, 28), (48, 29), (50, 28)],
    [(95, 5), (98, 3), (100, 0), (102, -2), (104, -4), (106, -6),
     (104, -6), (102, -4), (100, 0), (97, 4)],
    [(105, -6), (108, -6.5), (111, -7), (114, -7.5), (114, -8.5),
     (110, -8), (106, -7.5)],
    [(109, 1), (112, 2), (116, 4), (118, 2), (117, -2), (114, -3),
     (110, -2)],
    [(131, -1), (136, -2), (140, -3), (141, -6), (138, -8), (134, -7),
     (131, -4)],
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (130, -32),
     (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 37), (141, 39),
     (141, 42), (143, 44), (141, 45), (139, 42), (136, 38), (133, 35),
     (131, 33)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-3, 50)],
]
JAVA_POLY = LAND_POLYS[7]
JAVA_LONS = [p[0] for p in JAVA_POLY]


# ---- registries used by the asserts -------------------------------------
TEXT_BOXES = []   # (x0, y0, x1, y1, parent_rect, label)
ART_BOXES = []    # (x0, y0, x1, y1, label)
DECK_BOXES = []   # (x0, y0, x1, y1) deck text of each card
BADGE_BOXES = []  # (x0, y0, x1, y1) stat badge of each card


def font(size, bold=False):
    return ImageFont.truetype(SANS_B if bold else SANS, size)


def text_w(draw, s, fnt):
    return draw.textlength(s, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines, each within max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, size, bold, max_w, max_lines, min_size=8):
    """Shrink font until the text wraps into at most max_lines lines."""
    size = int(size)
    while size > min_size:
        fnt = font(size, bold)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return lines, fnt, size
        size -= 1
    fnt = font(min_size, bold)
    return wrap(draw, text, fnt, max_w), fnt, min_size


def draw_lines(draw, lines, fnt, x, y, fill, leading, parent, label):
    """Draw lines, register the text box, return its rect."""
    h = 0
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=fnt, fill=fill)
        h = (i + 1) * leading
    w = max((text_w(draw, ln, fnt) for ln in lines), default=0)
    box = (x, y, x + int(w) + 1, y + h)
    TEXT_BOXES.append((box[0], box[1], box[2], box[3], parent, label))
    return box


def rects_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def box_in_parent(box, parent, margin=2):
    return (box[0] >= parent[0] + margin and box[1] >= parent[1] + margin
            and box[2] <= parent[2] - margin and box[3] <= parent[3] - margin)


def chip(draw, x, y, text, fnt, fg, bg):
    """Small tag chip; returns its rect."""
    pad = 5
    w = int(text_w(draw, text, fnt)) + 2 * pad
    h = fnt.size + 8
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    draw.text((x + pad, y + 4), text, font=fnt, fill=fg)
    return (x, y, x + w, y + h)


def panel(draw, rect, fill=CARD_BG, outline=BORDER, width=1):
    draw.rectangle(rect, fill=fill, outline=outline, width=width)
    return rect


# ---- masthead ------------------------------------------------------------
def draw_masthead(draw):
    rect = (0, 0, W, 58)
    draw.rectangle(rect, fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    f_title = font(30, True)
    draw_lines(draw, [title], f_title, 12, 12, (255, 255, 255), 34,
               rect, "masthead-title")
    date = "THURSDAY 26 NOVEMBER 2026"
    f_date = font(19, True)
    dw = int(text_w(draw, date, f_date))
    draw_lines(draw, [date], f_date, W - 12 - dw, 10, GOLD, 24,
               rect, "masthead-date")
    sub = "50 STORIES  |  10 REGIONS  |  ONE DAY"
    f_sub = font(10, True)
    sw = int(text_w(draw, sub, f_sub))
    draw_lines(draw, [sub], f_sub, W - 12 - sw, 36, (200, 210, 225), 13,
               rect, "masthead-sub")
    ART_BOXES.append((0, 0, 0, 0, "masthead-none"))


# ---- DATE CHECK strip -----------------------------------------------------
def draw_datecheck(draw):
    rect = (0, 58, W, 106)
    draw.rectangle(rect, fill=CREAM, outline=BORDER, width=1)
    label = "DATE CHECK - NOT 26 NOV:"
    f_lab = font(12, True)
    draw_lines(draw, [label], f_lab, 12, 64, RED, 16, rect, "datecheck-label")
    lw = int(text_w(draw, label, f_lab)) + 22
    line1 = "  .  ".join(DATE_CHECK[:4])
    line2 = "  .  ".join(DATE_CHECK[4:])
    f_item = font(11, False)
    draw_lines(draw, [line1], f_item, lw, 64, INK, 15, rect, "datecheck-l1")
    draw_lines(draw, [line2], f_item, lw, 82, INK, 15, rect, "datecheck-l2")


# ---- hero art -------------------------------------------------------------
def draw_art(draw, kind, rect):
    """Vector scene inside rect; returns the art rect (registered)."""
    x0, y0, x1, y1 = rect
    hh = y1 - y0
    ART_BOXES.append((x0, y0, x1, y1, "art-" + kind))
    if kind == "balloon":
        draw.rectangle(rect, fill=(168, 205, 232))
        for bx in range(x0 + 8, x1 - 20, 26):
            bh = 26 + ((bx * 7) % 23)
            bh = min(bh, hh - 4)
            draw.rectangle([bx, y1 - bh, bx + 20, y1], fill=(90, 110, 135))
        ex0, ey0 = x0 + 30, y0 + 6
        ex1, ey1 = x0 + 150, min(y0 + 62, y1 - 34)
        draw.ellipse([ex0, ey0, ex1, ey1], fill=RED,
                     outline=(120, 20, 20), width=2)
        draw.ellipse([ex0 + 4, ey0 + 4, ex0 + 40, ey0 + 24],
                     fill=(255, 255, 255))
        draw.line([x0 + 90, ey1, x0 + 78, y1 - 30], fill=(60, 60, 60), width=2)
        draw.line([x0 + 90, ey1, x0 + 102, y1 - 30], fill=(60, 60, 60), width=2)
        draw.text((x1 - 128, y0 + 8), "100TH", font=font(26, True),
                  fill=(255, 255, 255))
    elif kind == "tanker":
        draw.rectangle(rect, fill=(58, 110, 150))
        sea_y = y0 + int(hh * 0.55)
        draw.rectangle([x0, sea_y, x1, y1], fill=(28, 68, 100))
        body_y0 = y0 + int(hh * 0.28)
        body_y1 = sea_y + 4
        draw.rectangle([x0 + 30, body_y0, x0 + 190, body_y1],
                       fill=(40, 40, 40))
        draw.rectangle([x0 + 44, y0 + 2, x0 + 62, body_y0],
                       fill=(70, 70, 70))
        draw.rectangle([x0 + 150, y0 + 4, x0 + 168, body_y0],
                       fill=(70, 70, 70))
        for mx, my in ((x0 + 220, y0 + 8), (x0 + 250, y0 + 16)):
            draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(20, 20, 20))
            for ang in range(0, 360, 45):
                import math
                ex = mx + int(10 * math.cos(math.radians(ang)))
                ey = my + int(10 * math.sin(math.radians(ang)))
                draw.line([mx, my, ex, ey], fill=(20, 20, 20), width=1)
        draw.ellipse([x0 + 96, y0 + 1, x0 + 128, y0 + 15], fill=(255, 180, 60))
    elif kind == "chart":
        draw.rectangle(rect, fill=(235, 245, 238))
        base = y1 - 4
        max_h = hh - 14
        heights = [int(max_h * f) for f in (0.25, 0.40, 0.35, 0.60, 0.75, 1.0)]
        bw = (x1 - x0 - 24) // len(heights)
        for i, hgt in enumerate(heights):
            bx = x0 + 12 + i * bw
            draw.rectangle([bx, base - hgt, bx + bw - 6, base], fill=GREEN)
        pts = [(x0 + 12 + i * bw + (bw - 6) // 2, base - hgt - 3)
               for i, hgt in enumerate(heights)]
        draw.line(pts, fill=(16, 90, 45), width=3)
        ax, ay = pts[-1]
        draw.polygon([(ax, ay - 8), (ax + 11, ay + 1), (ax - 2, ay + 5)],
                     fill=(16, 90, 45))
        draw.text((x0 + 10, y0 + 2), "+1.6%", font=font(13, True), fill=GREEN)


# ---- heroes ---------------------------------------------------------------
def draw_hero(draw, hero, rect, big):
    panel(draw, rect)
    x0, y0, x1, y1 = rect
    pad = 10
    art_h = 130 if big else 32
    art_rect = (x0 + 1, y0 + 1, x1 - 1, y0 + art_h)
    draw_art(draw, hero["art"], art_rect)
    tx = x0 + pad
    ty = y0 + art_h + 8
    tw = x1 - x0 - 2 * pad
    f_kick = font(11, True)
    chip(draw, tx, ty, hero["tag"], font(11, True), (255, 255, 255), RED)
    draw_lines(draw, [hero["kicker"]], f_kick, tx + 44, ty + 2, TEAL, 14,
               rect, "hero-kicker")
    ty += 22 if big else 20
    hl_size = 19 if big else 15
    hl_max = 3 if big else 2
    lines, f_hl, _ = fit_lines(draw, hero["headline"], hl_size, True, tw,
                               hl_max)
    draw_lines(draw, lines, f_hl, tx, ty, INK, f_hl.size + 3, rect, "hero-hl")
    ty += len(lines) * (f_hl.size + 3) + 4
    dk_size = 12 if big else 11
    dk_max = 3 if big else 2
    lines, f_dk, _ = fit_lines(draw, hero["deck"], dk_size, False, tw, dk_max)
    dbox = draw_lines(draw, lines, f_dk, tx, ty, (40, 40, 40),
                      f_dk.size + 3, rect, "hero-deck")
    ty += len(lines) * (f_dk.size + 3) + 4
    lines, f_wh, _ = fit_lines(draw, hero["why"], 11 if big else 10, False,
                               tw, 3 if big else 2)
    draw_lines(draw, lines, f_wh, tx, ty, (70, 70, 70), f_wh.size + 3,
               rect, "hero-why")
    f_stat = font(12, True)
    sw = int(text_w(draw, hero["stat"], f_stat))
    sy = y1 - 24
    draw.rectangle([x0 + 1, sy - 4, x1 - 1, y1 - 1], fill=LIGHT)
    draw_lines(draw, [hero["stat"]], f_stat, x0 + pad, sy, NAVY, 16,
               rect, "hero-stat")
    return dbox


# ---- world map ------------------------------------------------------------
MAP_PANEL = (648, 112, 1016, 480)
MAP_AREA = (656, 132, 1008, 272)
PIN_R = 4
# Pin 8 (Cologne) sits only ~7px from the London pin at true scale, below
# the 10px minimum, so its marker is offset south-east and a leader line
# points back to the true spot. Offsets in pixels, applied after the
# land nudge; the number goes below the pin because Kyiv's pin sits just
# to its right.
PIN_OFFSETS = {"8": (11, 6)}
# Pin 6 (London) label goes LEFT of its dot, not right: the right side is
# occupied by pin 8's true-spot marker (Cologne true spot (829, 164) sits
# exactly where the "6" used to be drawn, so the digit was painted over).
# Left of the London dot is open sea, so the digit reads in full.
PIN_LABEL_SIDE = {"6": "left"}
PIN_LABEL_BOXES = []  # (n, x0, y0, x1, y1) digit label box of each pin
PIN_TRUE_SPOTS = {}   # n -> (tx, ty) true spot of each offset pin


def lonlat_to_xy(lon, lat):
    mx0, my0, mx1, my1 = MAP_AREA
    x = mx0 + (lon + 170.0) / 360.0 * (mx1 - mx0)
    y = my0 + (84.0 - lat) / 144.0 * (my1 - my0)
    return int(round(x)), int(round(y))


def draw_map(draw):
    panel(draw, MAP_PANEL)
    draw.rectangle(MAP_AREA, fill=SEA)
    ART_BOXES.append((MAP_AREA[0], MAP_AREA[1], MAP_AREA[2], MAP_AREA[3],
                      "map-sea"))
    mask = Image.new("L", (MAP_AREA[2] - MAP_AREA[0],
                           MAP_AREA[3] - MAP_AREA[1]), 0)
    mdraw = ImageDraw.Draw(mask)
    for poly in LAND_POLYS:
        pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
        rel = [(px - MAP_AREA[0], py - MAP_AREA[1]) for px, py in pts]
        draw.polygon(pts, fill=LAND, outline=(150, 140, 100))
        mdraw.polygon(rel, fill=255)
    # Java drawn thick so it stays visible at this scale.
    java_pts = [lonlat_to_xy(lon, lat) for lon, lat in JAVA_POLY]
    draw.line(java_pts + [java_pts[0]], fill=LAND, width=5, joint="curve")
    mrel = [(px - MAP_AREA[0], py - MAP_AREA[1]) for px, py in java_pts]
    mdraw.line(mrel + [mrel[0]], fill=255, width=5, joint="curve")
    # Place pins on land: nudge to the nearest land pixel when needed.
    placed = []
    for label, lon, lat in PINS:
        px, py = lonlat_to_xy(lon, lat)
        if mask.getpixel((px - MAP_AREA[0], py - MAP_AREA[1])) != 255:
            found = None
            for r in range(1, 26):
                ring = []
                for dx in range(-r, r + 1):
                    ring.append((px + dx, py - r))
                    ring.append((px + dx, py + r))
                for dy in range(-r + 1, r):
                    ring.append((px - r, py + dy))
                    ring.append((px + r, py + dy))
                for qx, qy in ring:
                    if (MAP_AREA[0] <= qx < MAP_AREA[2]
                            and MAP_AREA[1] <= qy < MAP_AREA[3]
                            and mask.getpixel((qx - MAP_AREA[0],
                                               qy - MAP_AREA[1])) == 255):
                        found = (qx, qy)
                        break
                if found:
                    break
            if found:
                px, py = found
        placed.append((label, px, py))
    # Apply display offsets (leader-line pins): keep the true spot so the
    # leader line can be drawn back to it, and store the offset position
    # as the placed pin the asserts check.
    true_spots = {}
    for i, (label, px, py) in enumerate(placed):
        n = label.split(" ")[0]
        if n in PIN_OFFSETS:
            true_spots[n] = (px, py)
            PIN_TRUE_SPOTS[n] = (px, py)
            ox, oy = PIN_OFFSETS[n]
            placed[i] = (label, px + ox, py + oy)
    for label, px, py in placed:
        n = label.split(" ")[0]
        if n in true_spots:
            tx, ty = true_spots[n]
            draw.line([tx, ty, px, py], fill=NAVY, width=1)
            draw.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED,
                         outline=(255, 255, 255), width=1)
        draw.ellipse([px - PIN_R, py - PIN_R, px + PIN_R, py + PIN_R],
                     fill=RED, outline=(255, 255, 255), width=1)
        f_n = font(8, True)
        tw_n = int(text_w(draw, n, f_n))
        if n in true_spots:
            lx, ly = px - 2, py + PIN_R + 1
        elif PIN_LABEL_SIDE.get(n) == "left":
            lx, ly = px - PIN_R - 1 - tw_n, py - 5
        else:
            lx, ly = px + PIN_R + 1, py - 5
        draw.text((lx, ly), n, font=f_n, fill=NAVY)
        PIN_LABEL_BOXES.append((n, lx, ly, lx + tw_n, ly + f_n.size))
    f_t = font(11, True)
    draw_lines(draw, ["THE WORLD - 10 REGIONS"], f_t, MAP_PANEL[0] + 10, 114,
               NAVY, 14, MAP_PANEL, "map-panel-title")
    draw_lines(draw, ["ON THE MAP"], f_t, MAP_PANEL[0] + 10, 280, NAVY, 14,
               MAP_PANEL, "map-legend-title")
    f_l = font(9, False)
    col_w = (MAP_PANEL[2] - MAP_PANEL[0] - 20) // 2
    for i, (label, px, py) in enumerate(placed):
        col = i % 2
        row = i // 2
        lx = MAP_PANEL[0] + 10 + col * col_w
        ly = 300 + row * 30
        draw_lines(draw, [label], f_l, lx, ly, INK, 12, MAP_PANEL,
                   "map-legend-%d" % i)
    f_n = font(9, False)
    draw_lines(draw, ["Claims marked [CL] are unverified."],
               f_n, MAP_PANEL[0] + 10, 452, GREY, 12, MAP_PANEL,
               "map-footnote")
    return placed, mask


# ---- cards -----------------------------------------------------------------
def draw_cards(draw):
    y0, y1 = 488, 605
    y2, y3 = 613, 730
    rows = [(y0, y1), (y2, y3)]
    gap = 8
    cw = (W - 16 - 4 * gap) // 5
    for idx, (region, tag, headline, deck, stat) in enumerate(CARDS):
        col = idx % 5
        row = idx // 5
        x0 = 8 + col * (cw + gap)
        x1 = x0 + cw
        ry0, ry1 = rows[row]
        rect = (x0, ry0, x1, ry1)
        panel(draw, rect)
        pad = 8
        tx = x0 + pad
        tw = cw - 2 * pad
        ty = ry0 + 7
        chip(draw, tx, ty, tag, font(10, True), (255, 255, 255), TEAL)
        f_rg = font(9, True)
        rw = int(text_w(draw, region, f_rg))
        draw_lines(draw, [region], f_rg, x1 - pad - rw, ty + 1, GREY, 12,
                   rect, "card-region-%d" % idx)
        ty += 26
        lines, f_hl, _ = fit_lines(draw, headline, 12, True, tw, 2)
        draw_lines(draw, lines, f_hl, tx, ty, INK, f_hl.size + 3, rect,
                   "card-hl-%d" % idx)
        ty += len(lines) * (f_hl.size + 3) + 3
        lines, f_dk, _ = fit_lines(draw, deck, 10, False, tw, 2)
        dbox = draw_lines(draw, lines, f_dk, tx, ty, (40, 40, 40),
                          f_dk.size + 3, rect, "card-deck-%d" % idx)
        DECK_BOXES.append(dbox)
        f_st = font(12, True)
        sy = ry1 - 22
        draw.rectangle([x0 + 1, sy - 4, x1 - 1, ry1 - 1], fill=LIGHT)
        sbox = draw_lines(draw, [stat], f_st, tx, sy, NAVY, 16, rect,
                          "card-stat-%d" % idx)
        BADGE_BOXES.append(sbox)


# ---- ALSO list + footer -----------------------------------------------------
def draw_also(draw):
    rect = (0, 738, W, 1016)
    draw.rectangle(rect, fill=(255, 255, 255))
    f_h = font(13, True)
    draw_lines(draw, ["ALSO ON 26 NOVEMBER"], f_h, 12, 744, NAVY, 17,
               rect, "also-title")
    f_n = font(9, False)
    col_w = (W - 24) // 3
    per_col = [13, 12, 12]
    idx = 0
    for col in range(3):
        cx = 12 + col * col_w
        cy = 768
        for _ in range(per_col[col]):
            text, tag = ALSO[idx]
            idx += 1
            full = text + " " + tag
            lines, f_it, size = fit_lines(draw, full, 9, False, col_w - 8,
                                          1, min_size=9)
            assert len(lines) == 1, "ALSO item wraps: %r" % full
            assert size >= 9, "ALSO font below 9px: %r" % full
            draw_lines(draw, lines, f_it, cx, cy, INK, 12, rect,
                       "also-%d" % (idx - 1))
            cy += 17
    f_f = font(9, False)
    foot = "Sources: Reuters  |  AP  |  BBC  |  CNN  |  Xinhua  |  NPR  |  ONS  |  KCNA  |  UKMTO"
    draw_lines(draw, [foot], f_f, 12, 998, GREY, 12, rect, "footer")


# ---- asserts -----------------------------------------------------------------
def run_asserts(placed, mask, img=None):
    fails = []

    def check(cond, msg):
        if not cond:
            fails.append(msg)

    dc = "  .  ".join(DATE_CHECK)
    for item in DATE_CHECK:
        check(item in dc, "DATE CHECK missing item: %s" % item)
    check(len(DATE_CHECK) == 7, "DATE CHECK must hold exactly 7 items")
    dc_text = " ".join(DATE_CHECK)
    for bad in ("Trump tariffs announced 25 Nov", "Ras Tanura", "Riyadh"):
        check(bad not in dc_text, "DATE CHECK must not contain %r" % bad)
    h2 = HEROES[1]["deck"]
    for bad in ("Khasab", "UKMTO", "Dubai"):
        check(bad not in h2, "hero 2 deck must not contain %r" % bad)
    check("IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel "
          "supertanker among them. Claim unverified." == h2,
          "hero 2 deck text mismatch")
    for dbox, bbox in zip(DECK_BOXES, BADGE_BOXES):
        check(not rects_overlap(dbox, bbox), "deck overlaps stat badge")
    for a in ART_BOXES:
        if a[2] <= a[0]:
            continue
        for t in TEXT_BOXES:
            check(not rects_overlap(a, t[:4]),
                  "art overlaps text %s" % (t[5],))
    for t in TEXT_BOXES:
        check(box_in_parent(t[:4], t[4]),
              "text outside parent %s: %s" % (t[5], t[:4]))
        check(t[0] >= 2 and t[1] >= 2 and t[2] <= W - 2 and t[3] <= H - 2,
              "text outside canvas margin: %s" % (t[5],))
    check(len(ALSO) == 37, "ALSO must hold 37 items, got %d" % len(ALSO))
    preps = ("in", "on", "at", "of", "to")
    for text, tag in ALSO:
        words = text.split(" ")
        check(words[-1].lower() not in preps,
              "ALSO item ends with preposition: %r" % text)
    content = " ".join([h["headline"] + " " + h["deck"] + " " + h["why"]
                        for h in HEROES])
    content += " " + " ".join(c[2] + " " + c[3] for c in CARDS)
    content += " " + " ".join(t for t, _ in ALSO)
    content += " " + " ".join(DATE_CHECK)
    for bad in ("AW" + "ACS", "Bang" + "chak"):
        check(bad not in content, "banned phrase in content: %r" % bad)
    # The third banned phrase is checked in halves so the literal never
    # appears in this file: "third senior " + "Hamas official".
    check("third senior " + "Hamas official" not in content,
          "banned phrase in content: third-senior-Hamas-official")
    for text, tag in ALSO:
        check(tag in ("[C]", "[R]", "[CL]"), "ALSO tag bad: %r" % tag)
    for region, tag, _, _, _ in CARDS:
        check(tag in ("[C]", "[R]", "[CL]"), "card tag bad: %r" % tag)
    for text, tag in ALSO:
        if "25 Nov" in text:
            check(tag == "[CL]", "25 Nov ALSO item must be [CL]: %r" % text)
    # Ronde 2: the two stale ALSO items are gone, the two 26 Nov
    # replacements are in. Both replacements carry [R] (Reuters 26 Nov).
    also_text = " | ".join(t for t, _ in ALSO)
    for stale in ("UK on alert over drone", "Estonia decides to close border"):
        check(stale not in also_text,
              "stale ALSO item still present: %r" % stale)
    for fresh in ("Five European nations buy 430 CV90 combat vehicles",
                  "Serbia calls presidential election for 27 December"):
        check(fresh in also_text, "replacement ALSO item missing: %r" % fresh)
    check(("Five European nations buy 430 CV90 combat vehicles", "[R]")
          in ALSO, "CV90 ALSO item must carry [R]")
    check(("Serbia calls presidential election for 27 December", "[R]")
          in ALSO, "Serbia ALSO item must carry [R]")
    # Ronde 3: the Belarus-flight ALSO item was a 24 Nov story, not 26 Nov
    # (Reuters 24 Nov: Lukashenko's offer in the Le Point interview;
    # Zelenskyy refused the same day). Replaced by the Iran war day count:
    # war began 28 Feb 2026, so 26 Nov 2026 is day 272 (inclusive).
    check("Belarus offers Zelensky flight to Moscow" not in also_text,
          "stale ALSO item still present: Belarus flight offer (24 Nov)")
    check("Zelensky flight to Moscow" not in also_text,
          "stale ALSO item still present: Zelensky flight to Moscow")
    check("Iran war enters day 272" in also_text,
          "replacement ALSO item missing: Iran war enters day 272")
    check(("Iran war enters day 272", "[C]") in ALSO,
          "Iran war ALSO item must carry [C]")
    # Pin 8 must be Cologne (arrests were in Cologne/Heidelberg), never Berlin.
    pin8 = PINS[7]
    check("Cologne" in pin8[0],
          "pin 8 label must name Cologne, got %r" % pin8[0])
    check(abs(pin8[1] - 6.96) <= 0.5 and abs(pin8[2] - 50.94) <= 0.5,
          "pin 8 must be Cologne (6.96, 50.94) +/-0.5, got (%s, %s)"
          % (pin8[1], pin8[2]))
    check("Berlin" not in " ".join(l for l, _, _ in PINS),
          "no pin may name Berlin")
    check("8" in PIN_OFFSETS,
          "pin 8 must carry a display offset (too close to London)")
    mx0, my0, mx1, my1 = MAP_AREA
    for label, px, py in placed:
        check(mask.getpixel((px - mx0, py - my0)) == 255,
              "pin not on drawn land: %s" % label)
        check(mx0 + 2 + PIN_R <= px <= mx1 - 2 - PIN_R
              and my0 + 2 + PIN_R <= py <= my1 - 2 - PIN_R,
              "pin outside map panel margin: %s" % label)
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            d = ((placed[i][1] - placed[j][1]) ** 2
                 + (placed[i][2] - placed[j][2]) ** 2) ** 0.5
            check(d >= 2 * PIN_R + 2,
                  "pins too close: %s vs %s (%.1fpx)"
                  % (placed[i][0], placed[j][0], d))
    legend = " ".join(label for label, _, _ in placed)
    for label, _, _ in placed:
        check(label.split(" ", 1)[1] in legend, "legend misses pin %s" % label)
    # Pin 6 label must sit LEFT of the London dot: the right side is
    # covered by pin 8's true-spot marker, which used to paint over "6".
    check(PIN_LABEL_SIDE.get("6") == "left",
          "pin 6 label must be placed left of its dot")
    check(len(PIN_LABEL_BOXES) == len(placed),
          "every pin must have a recorded label box")
    dot_rects = {}
    for label, px, py in placed:
        dot_rects[label.split(" ")[0]] = (px - PIN_R - 1, py - PIN_R - 1,
                                           px + PIN_R + 1, py + PIN_R + 1)
    for n, x0, y0, x1, y1 in PIN_LABEL_BOXES:
        for other, r in dot_rects.items():
            if other != n:
                check(not rects_overlap((x0, y0, x1, y1), r),
                      "pin %s label overlaps pin %s dot" % (n, other))
        for other, (tx, ty) in PIN_TRUE_SPOTS.items():
            check(not rects_overlap((x0, y0, x1, y1),
                                    (tx - 3, ty - 3, tx + 3, ty + 3)),
                  "pin %s label overlaps pin %s true spot" % (n, other))
    # Pixel-level: every pin digit must leave readable NAVY ink inside its
    # own label box on the rendered image (not just a clear rectangle).
    if img is not None:
        pximg = img.load()
        for n, x0, y0, x1, y1 in PIN_LABEL_BOXES:
            ink = 0
            for yy in range(y0, y1 + 1):
                for xx in range(x0, x1 + 1):
                    r, g, b = pximg[xx, yy][:3]
                    # Lenient on purpose: 8px glyphs are mostly
                    # antialiased edge pixels, so count any dark-blue
                    # pixel (solid NAVY or its blend with the sea/land
                    # behind it). Red dots / white outlines fail b>r.
                    if b > r + 20 and b >= 60 and r < 130:
                        ink += 1
            check(ink >= 8, "pin %s digit has no readable ink (%d px)"
                  % (n, ink))
    check(all(95 <= lon <= 114 for lon in JAVA_LONS),
          "Java longitude outside +95..+114: %r" % JAVA_LONS)
    check(all(lon > 0 for lon in JAVA_LONS), "Java longitude not positive")
    europe_lons = [p[0] for p in LAND_POLYS[3]]
    check(max(europe_lons) >= 48, "Europe must reach lon ~48")
    check(len(HEROES) + len(CARDS) + len(ALSO) == 50,
          "story count must be 50")
    if fails:
        for f in fails:
            print("ASSERT FAIL: " + f, file=sys.stderr)
        sys.exit(1)
    print("ASSERTS OK (%d text boxes, %d pins)" % (len(TEXT_BOXES),
                                                    len(placed)))


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_datecheck(draw)
    draw_hero(draw, HEROES[0], (8, 112, 340, 480), big=True)
    draw_hero(draw, HEROES[1], (348, 112, 640, 292), big=False)
    draw_hero(draw, HEROES[2], (348, 300, 640, 480), big=False)
    placed, mask = draw_map(draw)
    draw_cards(draw)
    draw_also(draw)
    run_asserts(placed, mask, img)
    img.save(OUT, format="PNG")
    print("WROTE " + OUT)


if __name__ == "__main__":
    main()
