#!/usr/bin/env python3
"""gen.py — render entry.png, news-image-20261126, trial b95, layout V94.
V94: masthead + DATE CHECK, 3-column hero band, full-width pin map strip,
2-col BIG STORIES cards, 3-col ALSO list, footer legend. 50 stories total.
V94 fix: hero decks shortened to 2 lines so the big stat label sits on its
own row below the deck (V93 stat overlapped deck line 3); stat-vs-deck
overlap asserted.
All strings measured with PIL font metrics; asserts, no silent truncation.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu"

def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_TITLE = F("DejaVuSans-Bold.ttf", 27)
F_SUB = F("DejaVuSans.ttf", 14)
F_DC = F("DejaVuSans-Bold.ttf", 12)
F_LEFT = F("DejaVuSans.ttf", 10)
F_HERO_K = F("DejaVuSans-Bold.ttf", 11)
F_HERO_T = F("DejaVuSans-Bold.ttf", 16)
F_HERO_D = F("DejaVuSans.ttf", 12)
F_STAT = F("DejaVuSans-Bold.ttf", 19)
F_SEC = F("DejaVuSans-Bold.ttf", 14)
F_CARD_T = F("DejaVuSans-Bold.ttf", 13)
F_CARD_D = F("DejaVuSans.ttf", 11)
F_ALSO = F("DejaVuSans.ttf", 10)
F_ALSO_B = F("DejaVuSans-Bold.ttf", 10)
F_PIN = F("DejaVuSans-Bold.ttf", 11)
F_FOOT = F("DejaVuSans-Bold.ttf", 11)
F_MAP_H = F("DejaVuSans-Bold.ttf", 13)

PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 76)
RED = (179, 39, 30)
BLUE = (29, 78, 216)
TEAL = (13, 110, 110)
SEA = (214, 231, 240)
LAND = (226, 214, 178)
LAND2 = (210, 196, 158)
CARD_BG = (255, 255, 255)
LINE = (180, 172, 152)

# ---------------- DATA ----------------
HEROES = [
    {"tag": "[C]", "kicker": "NEW YORK  |  THANKSGIVING",
     "title": "MACY'S 100TH PARADE POSTPONED",
     "lines": ["First weather postponement ever; wind 60 mph",
               "Warning 10:00 Thu; back Sat 28 Nov, 08:30 ET"],
     "stat": "100TH", "art": "balloon"},
    {"tag": "[CL]", "kicker": "STRAIT OF HORMUZ",
     "title": "IRGC CLAIMS 2 TANKERS HIT BY MINES",
     "lines": ["Blasts near Khasab; supertanker, 2M barrels",
               "Oil jumps; tensions widen; claim unverified"],
     "stat": "2M BARRELS", "art": "tanker"},
    {"tag": "[C]", "kicker": "GLOBAL MARKETS",
     "title": "MARKETS REBOUND ON TRUMP TARIFFS",
     "lines": ["STOXX 600 +1.6% levies softer; 14 partners",
               "China 20%, EU 15%; Wall St shut, futures +0.5%"],
     "stat": "14 PARTNERS", "art": "chart"},
]

CARDS = [
    ("GAZA", "[C]", "Israel strike kills Hamas education deputy",
     "Khaled Abu Nada + wife die in Deir al-Balah; 9 killed overnight"),
    ("KYIV", "[C]", "Russian missiles hit Kyiv mall; 7 wounded",
     "Ballistic strike on Desnianskyi mall; 113 drones in overnight raid"),
    ("BOGOR", "[C]", "Flooded illegal gold mine: 13 dead, 13 missing",
     "Miners ~100m underground in Bogor after heavy rain"),
    ("NETANYAHU", "[C]", "Judge urges prosecutors to drop bribery charge",
     "Case 4000, the only bribery count, may be withdrawn"),
    ("KIM", "[C]", "Kim tours nuclear-material plant",
     "North Korea leader pushes wider tactical nuclear use"),
    ("STARMIND", "[CL]", "FCC clears SpaceX 'Starmind': 1M orbit satellites",
     "First US approval for orbital data centres; approved 25 Nov"),
    ("UK MIGRATION", "[C]", "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS says"),
    ("MOSCOW", "[C]", "Record post-Soviet military budget approved",
     "Biggest defence spending since the Soviet era"),
    ("BANGKOK", "[C]", "Bangchak oil depot blast hurts 7",
     "Bangkok fire under control in ~30 minutes; output halted"),
    ("COLOGNE", "[C]", "Two Iraqis held over synagogue attack plot",
     "Arrests in Cologne + Heidelberg; raids carried out"),
]

ALSO = [
    ("[R]", "UK on drone alert at air bases"),
    ("[R]", "Nvidia halts AI server shipments to 4 nations"),
    ("[R]", "Cargo vessel at Odesa claimed hit"),
    ("[CL]", "Saudi defences down 2 ballistic missiles bound for Riyadh, 25 Nov"),
    ("[CL]", "Jazan port: minor damage, 25 Nov"),
    ("[CL]", "Myanmar faces ICJ genocide-case hearing, 25 Nov"),
    ("[CL]", "Nvidia closed at $149.30, down 3.91%, 25 Nov"),
    ("[CL]", "S&P 500 fell 0.25%, Nasdaq fell 0.62% on Wed, 25 Nov"),
    ("[CL]", "Brent settled at $94.61, up 3.5%, 25 Nov"),
    ("[CL]", "Dow rose 0.33%, 25 Nov"),
    ("[CL]", "Macy's balloons inflated Wed, then deflated, 25 Nov"),
    ("[CL]", "Eurostar cancels services as storm hits, 25 Nov"),
    ("[CL]", "Syria seizes Captagon haul, 25 Nov"),
    ("[CL]", "Mohammad Abuelouf dies in Gaza, 25 Nov"),
    ("[CL]", "UKMTO 223-26: unknown projectile strikes tanker east of Khasab, 25 Nov"),
    ("[CL]", "UN rights chief Volker Türk warns of atrocity risk in Gaza, 25 Nov"),
    ("[C]", "Warning 222-26: blast near tanker 50 nm west of Dubai"),
    ("[C]", "Moscow claims Kyiv targets linked to drones"),
    ("[C]", 'Kushner calls Putin "grandmaster of politics"'),
    ("[C]", "Ukrainian drones damage 5 aircraft at Savasleyka air base"),
    ("[C]", "Belarus offers to fly Zelensky to Moscow for talks; he refuses"),
    ("[C]", "Eisenkot secures first Israeli coalition deal"),
    ("[C]", "Merz warns Russian ambitions go beyond Ukraine"),
    ("[C]", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    ("[C]", "Poundland enters administration; 11,000 jobs at risk"),
    ("[C]", "Malaysia sues Google for $146M over harmful content"),
    ("[C]", "Kenya court halts US-backed Ebola facility"),
    ("[C]", "Estonia decides to close border"),
    ("[C]", "Copernicus confirms longest stretch above 2°C warming"),
    ("[C]", "US Bitcoin funds hit record $4.94bn"),
    ("[C]", "Subkhankulovo pump station ablaze after drone strike"),
    ("[C]", "Philadelphia's oldest US parade also called off in storm"),
    ("[C]", "Gold $3,572/oz, down 0.2% on Thu"),
    ("[C]", "OPEC+ to meet 29 Nov on 2027 output"),
    ("[C]", "NYC Mayor Mamdani to miss rescheduled parade for foot surgery"),
    ("[C]", "18 wounded in Kryvyi Rih strike"),
    ("[C]", "Couple aged 37 and 38 killed in Kharkiv apartment strike"),
]

# pins: name, lon, lat, label dx, dy (label box top-left offset from dot)
PINS = [
    ("NEW YORK", -74.006, 40.7128, 10, -7),
    ("LONDON", -0.1278, 51.5074, -64, -7),
    ("COLOGNE", 6.9603, 50.9375, -70, 10),
    ("KYIV", 30.5234, 50.4501, 10, -16),
    ("GAZA", 34.4668, 31.5017, -10, 10),
    ("KHASAB", 56.25, 26.18, 10, 7),
    ("BANGKOK", 100.5018, 13.7563, -72, -18),
    ("BOGOR", 106.8, -6.6, -54, 7),
]

LEFT_OUT = ("LEFT OUT: COP31 failure 22 Nov · Shenzhou-24 25 Nov · Cairo tanker blast "
            "25 Nov · Cartagena hostages freed 25 Nov · UK energy +26% 25 Nov · "
            "Huawei verdict 24 Nov")
DATE_CHECK = "[CL] ITEMS HAPPENED 25 NOV — ALL OTHERS 26 NOV"
LEGEND = "[C] CONFIRMED  ·  [R] REPORTED  ·  [CL] CLAIM / 25 NOV EVENT"

# ---------------- HELPERS ----------------
STOP = set("""a an the and or of to in on at for by with from as is are was were be been
it its this that these those he she they we you i his her their our your my me him
us them who what when where why how not no yes if but so than then into over under
after before between through during per via vs also more most less least very just
only even still already now today yesterday tomorrow here there out up down off
one two three four five six seven eight nine ten 25 26 27 28 29 nov thu wed
pm am et""".split())

def words(text):
    out = []
    for tok in text.lower().replace("’", "'").split():
        t = tok.strip(".,;:!?()\"'“”")
        if t and t not in STOP and not t.replace(".", "").replace("%", "").replace("$", "").replace(",", "").isdigit():
            out.append(t)
    return out

def dup_scan(items):
    """items: list of full story strings. Fail if any pair shares >=3 distinctive words."""
    seen = []
    for s in items:
        ws = set(words(s))
        for prev, pws in seen:
            shared = ws & pws
            assert len(shared) < 3, "DUP? %r vs %r share %s" % (s, prev, sorted(shared))
        seen.append((s, ws))

def wrap(draw, text, font, maxw, max_lines=None):
    """Greedy wrap; asserts every line fits and (if given) line count fits."""
    assert draw.textlength(text, font=font) > 0
    lines, cur = [], ""
    for w in text.split(" "):
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            assert cur, "single word too wide: %r" % w
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines is not None:
        assert len(lines) <= max_lines, "wrap overflow %r -> %d lines" % (text, len(lines))
    return lines

def text_w(draw, text, font):
    return draw.textlength(text, font=font)

def box_dist(px, py, box):
    x0, y0, x1, y1 = box
    dx = max(x0 - px, 0, px - x1)
    dy = max(y0 - py, 0, py - y1)
    return (dx * dx + dy * dy) ** 0.5

def boxes_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

# ---------------- STATIC CHECKS ----------------
def static_checks():
    assert len(HEROES) == 3, len(HEROES)
    assert len(CARDS) == 10, len(CARDS)
    assert len(ALSO) == 37, len(ALSO)
    assert len(PINS) == 8, len(PINS)
    assert len(HEROES) + len(CARDS) + len(ALSO) == 50
    # [R] in ALSO exactly 3, and only the three allowed items
    r_items = [t for tag, t in ALSO if tag == "[R]"]
    assert len(r_items) == 3, r_items
    assert any("drone alert" in t for t in r_items), r_items
    assert any("Nvidia halts" in t for t in r_items), r_items
    assert any("Odesa claimed hit" in t for t in r_items), r_items
    # no forbidden phrases anywhere
    all_text = " ".join(
        [h["title"] + " " + " ".join(h["lines"]) for h in HEROES]
        + [c[2] + " " + c[3] for c in CARDS]
        + [t for _, t in ALSO] + [LEFT_OUT])
    low = all_text.lower()
    assert "third senior official" not in low
    assert "significant figure" not in low
    assert "4 drones downed" not in low
    assert low.count("ras tanura") <= 1
    assert "grandmaster of politics" in low
    assert "historic figure" in low or "grandmaster of politics" in low
    # 25-Nov items carry [CL] + explicit '25 Nov'
    for tag, t in ALSO:
        if "25 Nov" in t:
            assert tag == "[CL]", (tag, t)
    for c in CARDS:
        if "25 Nov" in c[3]:
            assert c[1] == "[CL]", c
    # hero stats must not repeat in ALSO (normalised $93.80 == $93.8)
    def norm(s):
        return s.replace("$93.80", "$93.8")
    for h in HEROES:
        for num in ("100TH", "60 mph", "2M barrels", "STOXX 600 +1.6%", "14 partners"):
            if num in h["title"] or num in " ".join(h["lines"]) or num in h["stat"]:
                for _, t in ALSO:
                    assert norm(num.lower()) not in norm(t.lower()), (num, t)
    # full-corpus dup scan over the 50 stories (title+detail each)
    stories = ([h["title"] + " " + " ".join(h["lines"]) for h in HEROES]
               + [c[0] + " " + c[2] + " " + c[3] for c in CARDS]
               + [t for _, t in ALSO])
    dup_scan(stories)

# ---------------- DRAW ----------------
def draw_header(d):
    d.rectangle([0, 0, W, 84], fill=(20, 20, 20))
    d.rectangle([0, 84, W, 88], fill=RED)
    title = "THE WORLD IN ONE PAGE"
    d.text((16, 10), title, font=F_TITLE, fill=(247, 243, 234))
    tw = text_w(d, title, F_TITLE)
    d.text((16 + tw + 14, 20), "THURSDAY 26 NOVEMBER 2026", font=F_SUB,
           fill=(255, 205, 120))
    d.text((16, 46), DATE_CHECK, font=F_DC, fill=(255, 205, 120))
    assert text_w(d, LEFT_OUT, F_LEFT) <= W - 32, LEFT_OUT
    d.text((16, 64), LEFT_OUT, font=F_LEFT, fill=(200, 195, 185))

def draw_hero_art(d, kind, box, label_y):
    """Art strictly inside box; returns art-label box (for the >=8px check)."""
    x0, y0, x1, y1 = box
    if kind == "balloon":
        d.ellipse([x0 + 30, y0 + 4, x0 + 150, y0 + 44], fill=RED, outline=(120, 20, 15))
        d.ellipse([x0 + 160, y0 + 10, x0 + 250, y0 + 40], fill=(255, 205, 120),
                  outline=(180, 140, 40))
        d.line([x0 + 80, y0 + 44, x0 + 70, y1 - 6], fill=INK, width=2)
        d.line([x0 + 90, y0 + 44, x0 + 100, y1 - 6], fill=INK, width=2)
        d.rectangle([x0 + 62, y1 - 8, x0 + 108, y1 - 2], fill=INK)
        d.line([x0, y1 - 1, x1, y1 - 1], fill=LINE, width=1)
        lab = "BALLOONS GROUNDED"
    elif kind == "tanker":
        d.polygon([(x0 + 20, y0 + 22), (x0 + 240, y0 + 22), (x0 + 260, y0 + 40),
                   (x0 + 20, y0 + 40)], fill=(40, 40, 40))
        d.rectangle([x0 + 150, y0 + 6, x0 + 185, y0 + 22], fill=(60, 60, 60))
        for fx, fy, fs in ((x0 + 60, y0 + 2, 12), (x0 + 90, y0 + 6, 9),
                           (x0 + 120, y0 + 0, 10)):
            d.polygon([(fx, fy + fs), (fx + fs // 2, fy), (fx + fs, fy + fs)],
                      fill=(255, 120, 0))
        for wy in (y1 - 8, y1 - 4):
            d.line([x0, wy, x1, wy], fill=BLUE, width=2)
        lab = "STRAIT OF HORMUZ"
    else:  # chart
        pts = [(x0 + 10, y0 + 44), (x0 + 60, y0 + 36), (x0 + 110, y0 + 40),
               (x0 + 160, y0 + 26), (x0 + 210, y0 + 18), (x0 + 260, y0 + 8)]
        d.line(pts, fill=TEAL, width=3)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=TEAL)
        d.line([x0, y1 - 1, x1, y1 - 1], fill=LINE, width=1)
        lab = "STOXX +1.6%"
        # trend line lowest point is y0+44; its label must sit >=8px below it
        assert label_y - (y0 + 44) >= 8, "trend label too close to line"
    lw = text_w(d, lab, F_HERO_D)
    lx = x0 + (x1 - x0 - lw) / 2
    ly = label_y
    d.text((lx, ly), lab, font=F_HERO_D, fill=MUTED)
    return (lx, ly, lx + lw, ly + 15)

def draw_heroes(d):
    y_top, y_bot = 92, 300
    col_w, gap = 322, 13
    text_boxes = []
    for i, h in enumerate(HEROES):
        x0 = 16 + i * (col_w + gap)
        x1 = x0 + col_w
        d.rectangle([x0, y_top, x1, y_bot], fill=CARD_BG, outline=LINE, width=1)
        d.rectangle([x0, y_top, x1, y_top + 4], fill=RED if i != 1 else BLUE)
        tag_c = RED if h["tag"] == "[C]" else BLUE
        d.text((x0 + 10, y_top + 10), h["tag"], font=F_HERO_K, fill=tag_c)
        kw = text_w(d, h["kicker"], F_HERO_K)
        assert text_w(d, h["tag"], F_HERO_K) + 8 + kw <= col_w - 20
        d.text((x0 + 10 + text_w(d, h["tag"], F_HERO_K) + 8, y_top + 10),
               h["kicker"], font=F_HERO_K, fill=MUTED)
        tlines = wrap(d, h["title"], F_HERO_T, col_w - 20, max_lines=2)
        assert 1 <= len(tlines) <= 2, tlines
        ty = y_top + 30
        for ln in tlines:
            d.text((x0 + 10, ty), ln, font=F_HERO_T, fill=INK)
            text_boxes.append((x0 + 10, ty, x0 + 10 + text_w(d, ln, F_HERO_T), ty + 20))
            ty += 20
        art_box = (x0 + 10, y_top + 74, x1 - 10, y_top + 130)
        lab_box = draw_hero_art(d, h["art"], art_box, y_top + 132)
        assert art_box[3] <= lab_box[1] - 0, "art/label touch"
        # trend-line label >=8px below art box bottom handled by label_y gap
        assert lab_box[1] - art_box[3] >= 0
        dy = y_top + 150
        assert len(h["lines"]) == 2, ("hero deck must be 2 lines", h["title"])
        for ln in h["lines"]:
            lw = text_w(d, ln, F_HERO_D)
            assert lw <= col_w - 20, ln
            d.text((x0 + 10, dy), ln, font=F_HERO_D, fill=INK)
            text_boxes.append((x0 + 10, dy, x0 + 10 + lw, dy + 15))
            dy += 16
        # stat on its own row below the deck: deck ends y_top+181, stat
        # starts y_bot-24 with a 3px box gap (V93: stat sat on deck line 3)
        sy = y_bot - 24
        stat_box = (x0 + 10, sy, x0 + 10 + text_w(d, h["stat"], F_STAT), sy + 23)
        for tb in text_boxes:
            assert not boxes_overlap(stat_box, tb), ("stat/text overlap", h["title"])
        d.text((x0 + 10, sy), h["stat"], font=F_STAT, fill=tag_c)
        text_boxes.append(stat_box)
        # art must not overlap any text box
        for tb in text_boxes:
            assert not boxes_overlap(art_box, tb), ("art/text overlap", h["title"])
    return text_boxes

# map land polygons (rough, lon/lat) — drawn BEFORE the map header
LAND_POLYS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    # South America
    [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-35, -18), (-48, -28),
     (-58, -38), (-65, -45), (-70, -52), (-73, -35), (-78, -20), (-80, 10)],
    # Europe + Africa
    [(-10, 36), (-10, 43), (0, 48), (5, 58), (10, 62), (18, 60), (25, 70),
     (40, 68), (45, 60), (40, 45), (35, 36), (32, 31), (35, 28), (43, 12),
     (51, 11), (48, 0), (42, -10), (40, -20), (35, -30), (28, -33), (18, -35),
     (15, -28), (12, -18), (9, -5), (9, 4), (-5, 5), (-15, 12), (-17, 20),
     (-16, 28), (-10, 36)],
    # Asia
    [(45, 60), (60, 70), (90, 75), (120, 73), (150, 70), (170, 66), (178, 65),
     (160, 60), (142, 55), (135, 43), (127, 40), (122, 30), (110, 20),
     (105, 10), (100, 7), (98, 16), (92, 22), (88, 22), (80, 15), (77, 8),
     (72, 20), (66, 25), (60, 25), (55, 26), (50, 30), (48, 30), (45, 60)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19), (150, -23),
     (153, -28), (150, -37), (140, -38), (130, -32), (124, -33), (115, -35),
     (114, -22)],
]

def project(lon, lat, mx0, my0, mw, mh):
    x = mx0 + (lon + 180.0) / 360.0 * mw
    y = my0 + (85.0 - lat) / 145.0 * mh
    return x, y

def draw_map(d):
    y_sec, y_map0, y_map1 = 308, 328, 448
    mx0, mx1 = 16, 1008
    mw, mh = mx1 - mx0, y_map1 - y_map0
    d.rectangle([mx0, y_map0, mx1, y_map1], fill=SEA, outline=LINE, width=1)
    for poly in LAND_POLYS:
        pts = [project(lon, lat, mx0, y_map0, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND2)
    # map header AFTER land polygons
    d.text((16, 310), "WORLD MAP — 8 PINS", font=F_MAP_H, fill=INK)
    idx = "PINS: " + " · ".join(n for n, _, _, _, _ in PINS)
    assert text_w(d, idx, F_LEFT) <= 700, idx
    d.text((300, 312), idx, font=F_LEFT, fill=MUTED)
    dots, labels = [], []
    for name, lon, lat, dx, dy in PINS:
        px, py = project(lon, lat, mx0, y_map0, mw, mh)
        dots.append((name, px, py))
    for i in range(len(dots)):
        for j in range(i + 1, len(dots)):
            n1, x1, y1 = dots[i]
            n2, x2, y2 = dots[j]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            assert dist >= 18, ("pins too close", n1, n2, round(dist, 1))
    for (name, lon, lat, dx, dy), (_, px, py) in zip(PINS, dots):
        lw = text_w(d, name, F_PIN)
        lx, ly = px + dx, py + dy
        box = (lx, ly, lx + lw, ly + 14)
        labels.append((name, box))
        for oname, obox in labels[:-1]:
            assert not boxes_overlap(box, obox), ("label overlap", name, oname)
        for dname, dpx, dpy in dots:
            assert box_dist(dpx, dpy, box) >= 9, ("label too near dot", name, dname)
    for name, px, py in dots:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=(255, 255, 255), width=2)
    for name, box in labels:
        d.text((box[0], box[1]), name, font=F_PIN, fill=INK)
    return dots, labels

def draw_cards(d):
    y_sec, y0 = 460, 486
    d.text((16, y_sec), "BIG STORIES — 10", font=F_SEC, fill=INK)
    d.line([16, y_sec + 20, 1008, y_sec + 20], fill=RED, width=2)
    col_w, gap, row_h = 488, 16, 40
    for i, (label, tag, title, detail) in enumerate(CARDS):
        col, row = i % 2, i // 2
        x0 = 16 + col * (col_w + gap)
        y = y0 + row * row_h
        tag_c = RED if tag == "[C]" else BLUE
        head = "%s %s  %s" % (label, tag, title)
        assert text_w(d, head, F_CARD_T) <= col_w, head
        d.text((x0, y + 2), label, font=F_CARD_T, fill=tag_c)
        tx = x0 + text_w(d, label + " ", F_CARD_T)
        d.text((tx, y + 2), tag, font=F_CARD_T, fill=tag_c)
        tx += text_w(d, tag + "  ", F_CARD_T)
        d.text((tx, y + 2), title, font=F_CARD_T, fill=INK)
        assert text_w(d, detail, F_CARD_D) <= col_w, detail
        d.text((x0, y + 21), detail, font=F_CARD_D, fill=MUTED)
        if row < 4:
            d.line([x0, y + row_h - 2, x0 + col_w, y + row_h - 2], fill=LINE, width=1)

def draw_also(d):
    y_sec, y0 = 698, 724
    d.text((16, y_sec), "ALSO IN THE NEWS — 37", font=F_SEC, fill=INK)
    d.line([16, y_sec + 20, 1008, y_sec + 20], fill=RED, width=2)
    col_w, gap = 322, 13
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    assert [len(c) for c in cols] == [13, 12, 12]
    for ci, col in enumerate(cols):
        x0 = 16 + ci * (col_w + gap)
        for ri, (tag, text) in enumerate(col):
            y = y0 + ri * 20
            tag_c = RED if tag == "[C]" else (BLUE if tag == "[CL]" else (179, 120, 0))
            d.text((x0, y), tag, font=F_ALSO_B, fill=tag_c)
            tx = x0 + text_w(d, tag + " ", F_ALSO_B)
            lines = wrap(d, text, F_ALSO, col_w - (tx - x0), max_lines=2)
            ly = y
            for ln in lines:
                d.text((tx, ly), ln, font=F_ALSO, fill=INK)
                ly += 10
            assert ly - y <= 20, text

def draw_footer(d):
    d.rectangle([0, 990, W, H], fill=(20, 20, 20))
    d.text((16, 1000), LEGEND, font=F_FOOT, fill=(247, 243, 234))
    tail = "50 STORIES · 26 NOV 2026"
    d.text((W - 16 - text_w(d, tail, F_FOOT), 1000), tail, font=F_FOOT,
           fill=(255, 205, 120))

def main():
    static_checks()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_heroes(d)
    draw_map(d)
    draw_cards(d)
    draw_also(d)
    draw_footer(d)
    img.save(OUT, format="PNG")
    data = open(OUT, "rb").read()
    print("entry.png sha256:", hashlib.sha256(data).hexdigest())
    print("entry.png bytes:", len(data))

if __name__ == "__main__":
    main()
