#!/usr/bin/env python3
"""v13 — density restoration build.

Hypothesis (v12 dev 91.82% < v10 95.31%): v12 lost evidence density by
cutting 48->44 stories and pillarbox-shrinking the filmstrip. v13
restores the full 48-story set (briefs 13-44) and enlarges the
filmstrip (50->66px) with tight whole-subject framing that fills the
cell height, while keeping v12's coastline map, separated pins, clean
chart labels and whole-subject asserts. Finals refreshed after
22:00 UTC (Eisenkot outcome, Cyprus seats, chess result, IEC
declaration) from Reuters/AP/official sources.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-hormuz-hero-0-f404a244-f68e-4c3d-b9f5-9dfdb083a2ef.png"
MONT = f"{BASE}/assets/media-generation-day-montage-0-cfc0af9d-72b1-44c9-890b-35c5457f69e2.png"
MH370 = f"{BASE}/assets/media-generation-mh370-panel-0-306b9005-ab5e-43ec-b976-d61bfd805238.png"
MONT6 = f"{BASE}/assets/media-generation-v6-montage-0-8b1ef64d-5e2e-431f-b4b5-96648e251396.webp"
MONT7 = f"{BASE}/assets/media-generation-v7-montage-0-1ce8992e-ef79-4c35-b878-379b4b58f5b7.webp"
MONT8 = f"{BASE}/assets/media-generation-v8-montage-0-dd439746-65ad-4e43-ae3a-1937170837ce.webp"
OUT = f"{BASE}/entry-v13.png"

S = 2
W = H = 1024 * S
PAPER = (248, 243, 233)
INK = (16, 16, 18)
RED = (176, 22, 30)
NAVY = (14, 40, 82)
MUTED = (96, 90, 78)
BODY = (28, 26, 22)
GOLD = (255, 196, 64)
RULE = (205, 198, 180)
CARD = (255, 253, 248)
MAPLAND = (210, 201, 178)
MAPSEA = (224, 231, 238)
GREEN = (20, 108, 50)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

def cover(img, w, h, fy=0.5, fx=0.5):
    iw, ih = img.size
    sc = max(w / iw, h / ih)
    nw, nh = int(iw * sc + 0.5), int(ih * sc + 0.5)
    r = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * fx); y = int((nh - h) * fy)
    return r.crop((x, y, x + w, y + h))

def rich(img, bright=1.04):
    img = ImageEnhance.Color(img).enhance(1.24)
    img = ImageEnhance.Contrast(img).enhance(1.09)
    return ImageEnhance.Brightness(img).enhance(bright)

def whole_subject(pic, w, h, box, margin=3):
    """Place the subject box (fractions of pic) WHOLE inside w x h cell over a
    blurred cover background. Asserts the subject rect sits inside the cell
    with margin on every side — no subject is ever cover-cropped."""
    pic = rich(pic)
    bg = cover(pic, w, h).filter(ImageFilter.GaussianBlur(3.5 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.88)
    iw, ih = pic.size
    x0, y0 = int(box[0] * iw), int(box[1] * ih)
    x1, y1 = int(box[2] * iw), int(box[3] * ih)
    subj = pic.crop((x0, y0, x1, y1))
    m = margin * S
    sc = min((w - 2 * m) / subj.width, (h - 2 * m) / subj.height)
    nw, nh = max(1, int(subj.width * sc)), max(1, int(subj.height * sc))
    subj = subj.resize((nw, nh), Image.LANCZOS)
    ox, oy = (w - nw) // 2, (h - nh) // 2
    assert ox >= m - 1 and oy >= m - 1 and ox + nw <= w - m + 1 and oy + nh <= h - m + 1, \
        f"subject not whole: rect {ox},{oy},{nw}x{nh} in {w}x{h}"
    assert nh >= 0.85 * h or nw >= 0.80 * w, f"subject too small: {nw}x{nh} in {w}x{h}"
    bg.paste(subj, (ox, oy))
    return bg

def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 26 * S
CW = W - 2 * M
GUT = 12 * S

hero = Image.open(HERO).convert("RGB")
mont = Image.open(MONT).convert("RGB")
mh370 = Image.open(MH370).convert("RGB")
mont6 = Image.open(MONT6).convert("RGB")
mont7 = Image.open(MONT7).convert("RGB")
mont8 = Image.open(MONT8).convert("RGB")
def panels_of(m, n=4, pad=10):
    w, h = m.size; pw = w // n
    return [m.crop((i * pw + pad, pad, (i + 1) * pw - pad, h - pad)) for i in range(n)]
P = panels_of(mont)
AZORES, BONDI, CANADA, SENKAKU = panels_of(mont6, pad=14)
GAZA_P, F1_P, CHESS_P, CYPRUS_P = panels_of(mont7, pad=12)
UKR_P, LAD_P, WS_P, SCS_P = panels_of(mont8)
CHESS_B = ImageEnhance.Contrast(ImageEnhance.Brightness(CHESS_P).enhance(1.42)).enhance(1.05)

TAGCOL = {"CONFIRMED": GREEN, "REPORTED": NAVY, "CLAIM": RED, "OFFICIAL": (122, 74, 10), "SCHEDULED": (98, 94, 84)}

def badge(x, y, n, r=10):
    d.ellipse([x, y, x + 2 * r * S, y + 2 * r * S], fill=RED)
    f = F(SANS_B, 11.5); t = str(n)
    d.text((x + r * S - d.textlength(t, font=f) / 2, y + r * S - 6.6 * S), t, font=f, fill=(255, 255, 255))

def chip(x, y, tag):
    f = F(SANS_B, 7.6); tw = d.textlength(tag, font=f)
    d.rounded_rectangle([x, y, x + tw + 10 * S, y + 13.5 * S], radius=4 * S, fill=TAGCOL[tag])
    d.text((x + 5 * S, y + 2.2 * S), tag, font=f, fill=(255, 255, 255))
    return tw + 10 * S

# ================= MASTHEAD =================
d.rectangle([M, 10 * S, W - M, 13.5 * S], fill=INK)
d.text((M, 17 * S), "THE SUNDAY LEDGER", font=F(SERIF_B, 31), fill=INK)
r1 = "SUNDAY · 6 DECEMBER 2026"
d.text((W - M - d.textlength(r1, font=F(SANS_B, 12)), 20 * S), r1, font=F(SANS_B, 12), fill=INK)
r2 = "NIGHT EDITION · updated 22:10 UTC"
d.text((W - M - d.textlength(r2, font=F(SANS_B, 10)), 36 * S), r2, font=F(SANS_B, 10), fill=RED)
d.text((M, 51 * S), "48 dated stories · 6 continents · 17 pictured scenes · every claim source-tagged", font=F(SANS_B, 10.5), fill=MUTED)
d.rectangle([M, 66 * S, W - M, 68 * S], fill=INK)

# ================= LEAD + RIGHT RAIL =================
ly = 74 * S
lead_w = int(CW * 0.635)
rail_x = M + lead_w + GUT
rail_w = CW - lead_w - GUT
lead_h = 132 * S
d.rectangle([M, ly, M + lead_w, ly + lead_h], fill=CARD, outline=INK, width=2)
badge(M + 8 * S, ly + 8 * S, 1, r=12)
d.text((M + 38 * S, ly + 11 * S), "THE LEAD · MIDDLE EAST — GAZA", font=F(SANS_B, 10), fill=RED)
chip(M + lead_w - 92 * S, ly + 9 * S, "CONFIRMED")
img_w = int(lead_w * 0.44)
img_x = M + lead_w - 8 * S - img_w
im = cover(rich(GAZA_P), img_w, lead_h - 44 * S, fy=0.42)
img.paste(im, (img_x, ly + 32 * S))
d.rectangle([img_x, ly + 32 * S, img_x + img_w, ly + lead_h - 12 * S], outline=INK, width=2)
d.text((img_x, ly + lead_h - 10 * S), "Gaza City coast at dawn. Illustration.", font=F(SERIF_I, 8), fill=MUTED)
txl = M + 8 * S
twl = img_x - txl - 8 * S
ty = ly + 34 * S
for ln in wrap(d, "Israel kills Hamas military chief", F(SERIF_B, 19), twl):
    d.text((txl, ty), ln, font=F(SERIF_B, 19), fill=INK); ty += 22.5 * S
ty += 2 * S
for ln in wrap(d, "Overnight Gaza City strike kills Nafez Sbeih; Hamas confirms the death. Medics report 6 dead, including 2 children. The killing tests the ceasefire.", F(SANS, 10.2), twl):
    d.text((txl, ty), ln, font=F(SANS, 10.2), fill=BODY); ty += 12.4 * S
d.rounded_rectangle([txl, ly + lead_h - 24 * S, txl + twl, ly + lead_h - 7 * S], radius=4 * S, fill=(250, 238, 238), outline=RED, width=2)
d.text((txl + 6 * S, ly + lead_h - 21 * S), "TOLL  6 dead · 2 children · 07:54 UTC", font=F(SANS_B, 9.2), fill=RED)
d.text((txl, ly + lead_h - 36 * S), "[Reuters · AP]", font=F(SERIF_I, 8.8), fill=MUTED)

# right rail: day in numbers
d.rectangle([rail_x, ly, rail_x + rail_w, ly + lead_h], fill=NAVY)
d.text((rail_x + 10 * S, ly + 8 * S), "THE DAY IN NUMBERS", font=F(SANS_B, 11), fill=GOLD)
stats = [("37,552", "Barrow's winning margin", "5"), ("47", "seats Eisenkot holds", "3"),
         ("25", "CTP seats — one short", "9"), ("12", "killed in Ukraine strikes", "4"),
         ("+1.672s", "F1 winning margin", "7"), ("6–4", "Sindarov leads Gukesh", "8")]
sy = ly + 24 * S
for num, lab, ref in stats:
    d.text((rail_x + 10 * S, sy), num, font=F(SERIF_B, 13.5), fill=(255, 255, 255))
    nw_ = d.textlength(num, font=F(SERIF_B, 13.5))
    d.text((rail_x + 14 * S + nw_, sy + 4 * S), lab, font=F(SANS, 8.6), fill=(215, 222, 235))
    bx = rail_x + rail_w - 24 * S
    d.ellipse([bx, sy + 1 * S, bx + 15 * S, sy + 16 * S], fill=RED)
    d.text((bx + 7.5 * S - d.textlength(ref, font=F(SANS_B, 8.6)) / 2, sy + 3.4 * S), ref, font=F(SANS_B, 8.6), fill=(255, 255, 255))
    sy += 16.5 * S
# ================= MAP BAND =================
my0 = ly + lead_h + 8 * S
d.text((M, my0), "WHERE SUNDAY HAPPENED", font=F(SANS_B, 11.5), fill=NAVY)
d.text((M + d.textlength("WHERE SUNDAY HAPPENED ", font=F(SANS_B, 11.5)), my0 + 1 * S), "— numbered pins match story numbers", font=F(SANS, 9.5), fill=MUTED)
map_y = my0 + 15 * S
map_h = 70 * S
map_w = int(CW * 0.60)
zoom_x = M + map_w + GUT
zoom_w = CW - map_w - GUT
d.rectangle([M, map_y, M + map_w, map_y + map_h], fill=MAPSEA, outline=INK, width=2)

def proj(lon, lat, x0, y0, w, h, lon0=-180, lon1=180, lat0=78, lat1=-58):
    return (x0 + (lon - lon0) / (lon1 - lon0) * w, y0 + (lat0 - lat) / (lat0 - lat1) * h)

# Detailed original coastline polygons (lon,lat), bundled in this repo.
import sys as _sys
_sys.path.insert(0, BASE)
from coastline_data import north_america, greenland, south_america, africa, eurasia, australia, islands
CONTINENTS = [north_america, greenland, south_america, africa, eurasia, australia] + islands
for poly in CONTINENTS:
    pts = [proj(lon, lat, M, map_y, map_w, map_h) for lon, lat in poly]
    d.polygon([(x + 1.5 * S, y + 1.5 * S) for x, y in pts], fill=(188, 172, 128))
    d.polygon(pts, fill=MAPLAND, outline=(122, 112, 90))

# pins: true lon/lat + display offset (1024-coords px); leader dot+line when
# offset; pairwise separation asserted so no two pins ever touch.
PINS = [(1, 34.3, 31.5, -14, 12), (2, 56.5, 26.5, 13, 7), (3, 35.2, 31.8, 3, -13), (4, 33.0, 51.5, 33, -13),
        (5, -15.5, 13.4, -4, 6), (6, 62.5, 30.5, 17, -13), (7, 54.4, 24.4, -15, 12), (8, 5.0, 45.0, -12, 10),
        (9, 33.4, 35.1, -24, -16), (10, 77.6, 34.2, 17, -13), (11, -72.0, 39.0, 9, 7), (12, 114.0, 15.0, -6, 9)]
BRIEF_PINS = [(13, 95, -28, 0, 0), (14, -3.5, 54.5, -13, -4), (15, -28, 37, 0, 0), (16, 151.3, -33.9, 0, 0),
              (17, -82, 45, -11, -7), (18, 123.5, 25.7, 11, -9), (20, 139.3, -25.9, 0, 0), (25, 18, -5, -2, 14),
              (39, -78.5, -0.2, 0, 0)]
pin_f = F(SANS_B, 10)
placed = []  # (n, x, y, r) in 1024 coords
def _pin_xy(lon, lat, dx, dy):
    gx, gy = proj(lon, lat, M, map_y, map_w, map_h)
    return gx, gy, gx + dx * S, gy + dy * S
for n, lon, lat, dx, dy in PINS:
    gx, gy, x, y = _pin_xy(lon, lat, dx, dy)
    placed.append((n, x / S, y / S, 10.2))
for n, lon, lat, dx, dy in BRIEF_PINS:
    gx, gy, x, y = _pin_xy(lon, lat, dx, dy)
    placed.append((n, x / S, y / S, 7.4))
for i in range(len(placed)):
    for j in range(i + 1, len(placed)):
        n1, x1, y1, r1 = placed[i]; n2, x2, y2, r2 = placed[j]
        dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
        assert dist >= r1 + r2 + 1.5, f"pin separation {n1}-{n2}: {dist:.1f}px < {r1 + r2 + 1.5:.1f}"
for n, lon, lat, dx, dy in PINS:
    gx, gy, x, y = _pin_xy(lon, lat, dx, dy)
    if dx or dy:
        d.line([gx, gy, x, y], fill=RED, width=2)
        d.ellipse([gx - 2 * S, gy - 2 * S, gx + 2 * S, gy + 2 * S], fill=RED)
    r = 10.2 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=pin_f) / 2, y - 5.4 * S), t, font=pin_f, fill=(255, 255, 255))
bf2 = F(SANS_B, 7)
for n, lon, lat, dx, dy in BRIEF_PINS:
    gx, gy, x, y = _pin_xy(lon, lat, dx, dy)
    if dx or dy:
        d.line([gx, gy, x, y], fill=NAVY, width=2)
        d.ellipse([gx - 1.8 * S, gy - 1.8 * S, gx + 1.8 * S, gy + 1.8 * S], fill=NAVY)
    r = 7.4 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=bf2) / 2, y - 4 * S), t, font=bf2, fill=(255, 255, 255))

# Middle East zoom — labels placed with asserted zero text-over-text.
d.text((zoom_x, my0), "MIDDLE EAST ZOOM", font=F(SANS_B, 11.5), fill=NAVY)
d.rectangle([zoom_x, map_y, zoom_x + zoom_w, map_y + map_h], fill=MAPSEA, outline=INK, width=2)
zoom_poly = [(25,42),(30,41),(36,36),(44,38),(48,30),(50,26),(55,24),(58,23),(61,25),(63,25),(63,12),(55,12),(48,14),(44,12),(43,12),(39,20),(35,28),(34,31),(30,36),(27,37),(25,38)]
d.polygon([proj(lon, lat, zoom_x, map_y, zoom_w, map_h, 25, 63, 42, 12) for lon, lat in zoom_poly], fill=MAPLAND, outline=(122, 112, 90))
# Cyprus island blob so pin 9 sits on land
cyp = [(32.3,35.7),(33.9,35.7),(34.6,35.1),(33.9,34.6),(32.4,34.7),(32.1,35.2)]
d.polygon([proj(lon, lat, zoom_x, map_y, zoom_w, map_h, 25, 63, 42, 12) for lon, lat in cyp], fill=MAPLAND, outline=(122, 112, 90))
zlab = F(SANS_B, 10.5)
zpin_f = F(SANS_B, 9.5)
# (n, lon, lat, label, pin_dx, pin_dy, lab_dx, lab_dy) — pin offset from true
# point, label offset from pin centre (1024-coords px)
ZPINS = [(1, 34.3, 31.5, "Gaza", -13, 12, -34, 4), (3, 35.2, 31.8, "Jerusalem", 12, 6, 13, 2),
         (2, 56.5, 26.5, "Hormuz", 8, -4, -52, -6), (7, 54.4, 24.4, "Abu Dhabi", -6, 6, -30, 11),
         (19, 51.5, 25.3, "Doha", -4, -11, -16, -21), (9, 33.4, 35.1, "Cyprus", 10, -4, 12, -8)]
text_boxes = []  # (name, x0, y0, x1, y1) 1024 coords
def _tb(name, x, y, text, font):
    w = d.textlength(text, font=font) / S
    text_boxes.append((name, x / S, y / S, x / S + w, y / S + 11))
    d.text((x, y), text, font=font, fill=INK if name != "sea" else (88, 108, 130))
_tb("sea", zoom_x + 6 * S, map_y + 8 * S, "Mediterranean", F(SERIF_I, 9))
zplaced = []
for n, lon, lat, lab, pdx, pdy, ldx, ldy in ZPINS:
    gx, gy = proj(lon, lat, zoom_x, map_y, zoom_w, map_h, 25, 63, 42, 12)
    x, y = gx + pdx * S, gy + pdy * S
    zplaced.append((n, x / S, y / S))
    if pdx or pdy:
        d.line([gx, gy, x, y], fill=(120, 40, 40), width=2)
        d.ellipse([gx - 2 * S, gy - 2 * S, gx + 2 * S, gy + 2 * S], fill=RED)
    lx, ly2 = x + ldx * S, y + ldy * S
    d.line([x, y, lx + (4 * S if ldx < 0 else -1 * S), ly2 + 5 * S], fill=(120, 40, 40), width=2)
    r = 8.6 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=zpin_f) / 2, y - 5 * S), t, font=zpin_f, fill=(255, 255, 255))
    _tb(lab, lx, ly2, lab, zlab)
for i in range(len(zplaced)):
    for j in range(i + 1, len(zplaced)):
        n1, x1, y1 = zplaced[i]; n2, x2, y2 = zplaced[j]
        dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
        assert dist >= 18.5, f"zoom pin separation {n1}-{n2}: {dist:.1f}px"
_tb("schematic", zoom_x + 6 * S, map_y + map_h - 14 * S, "Schematic map — not to scale", F(SERIF_I, 8.6))
for i in range(len(text_boxes)):
    for j in range(i + 1, len(text_boxes)):
        a, b = text_boxes[i], text_boxes[j]
        overlap = not (a[3] <= b[1] or b[3] <= a[1] or a[4] <= b[2] or b[4] <= a[2])
        assert not overlap, f"zoom text overlap: {a[0]} vs {b[0]}"
for name, x0, y0, x1, y1 in text_boxes:
    assert zoom_x / S <= x0 and x1 <= (zoom_x + zoom_w) / S and map_y / S <= y0 and y1 <= (map_y + map_h) / S, \
        f"zoom text {name} outside box"
    for n, px, py in zplaced:
        cx = min(max(px, x0), x1); cy_ = min(max(py, y0), y1)
        dist = ((px - cx) ** 2 + (py - cy_) ** 2) ** 0.5
        assert dist >= 9.6, f"zoom pin {n} covers text {name}"

# ================= IMAGE-TOP CARDS =================
def card_top(x, y, w, h, n, region, head, body, src, tag, pic, caption, why=None,
             head_size=12, fy=0.5, fx=0.5, viz=None, pic_h=26):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    badge(x + 7 * S, y + 7 * S, n, r=10)
    d.text((x + 32 * S, y + 9 * S), region, font=F(SANS_B, 8.8), fill=RED)
    chip(x + w - 8 * S - (d.textlength(tag, font=F(SANS_B, 7.6)) + 10 * S), y + 8 * S, tag)
    pw_ = int(w * (0.46 if w > 250 * S else 0.39))
    ph = h - 28 * S - 18 * S
    im = cover(rich(pic), pw_, ph, fy=fy, fx=fx)
    img.paste(im, (x + 7 * S, y + 28 * S))
    d.rectangle([x + 7 * S, y + 28 * S, x + 7 * S + pw_, y + 28 * S + ph], outline=INK, width=2)
    d.text((x + 7 * S, y + 29 * S + ph), caption, font=F(SERIF_I, 7.8), fill=MUTED)
    tx = x + 13 * S + pw_
    tw_ = w - pw_ - 21 * S
    ty = y + 28 * S
    bottom = y + h - 16 * S - (viz[1] if viz else 0)
    hf = F(SERIF_B, head_size)
    for ln in wrap(d, head, hf, tw_)[:2]:
        d.text((tx, ty), ln, font=hf, fill=INK); ty += (head_size + 2.5) * S
    bf = F(SANS, 9.2)
    for ln in wrap(d, body, bf, tw_):
        if ty + 10.5 * S > bottom: break
        d.text((tx, ty), ln, font=bf, fill=BODY); ty += 10.5 * S
    if why:
        for ln in wrap(d, "WHY IT MATTERS: " + why, F(SANS, 8.7), tw_):
            if ty + 9.9 * S > bottom: break
            d.text((tx, ty), ln, font=F(SANS, 8.7), fill=NAVY); ty += 9.9 * S
    d.text((tx, y + h - 14 * S), src, font=F(SERIF_I, 8.5), fill=MUTED)
    if viz:
        viz[0](tx, y + h - 16 * S - viz[1], tw_)
    return ty

def bar_chart(rows, target=None, target_lab=None, row_h=10.5, bar_h=5.5):
    """Party name in a left column, bar, value OUTSIDE the bar end.
    Asserts: rows never overlap, value labels clear of every bar, and all
    text ends inside the chart width."""
    def draw(x, y, w):
        top = y
        if target_lab:
            d.text((x, top), target_lab, font=F(SANS_B, 8.6), fill=INK)
            top += 11 * S
        name_f = F(SANS_B, 8.6); val_f = F(SANS_B, 8.6)
        name_w = max(d.textlength(lab, font=name_f) for lab, _, _, _ in rows) + 6 * S
        vmax = target if target else 100.0
        val_room = max(d.textlength(vl, font=val_f) for _, _, _, vl in rows) + 6 * S
        scale = (w - name_w - val_room) / vmax
        bh = bar_h * S
        assert row_h * S >= bh + 2.5 * S, "chart rows would overlap"
        if target:
            x61 = x + name_w + target * scale
            d.line([x61, top - 2 * S, x61, top + len(rows) * row_h * S - 3 * S], fill=INK, width=2)
        yy = top
        for lab, val, col, val_lab in rows:
            d.text((x, yy - 0.5 * S), lab, font=name_f, fill=INK)
            bx = x + name_w
            d.rectangle([bx, yy, bx + val * scale, yy + bh], fill=col)
            vx = bx + val * scale + 4 * S
            assert vx + d.textlength(val_lab, font=val_f) <= x + w + 1, f"chart value {lab} overflows"
            d.text((vx, yy - 0.5 * S), val_lab, font=val_f, fill=INK)
            yy += row_h * S
    return draw

cy = map_y + map_h + 8 * S
cw3 = (CW - 2 * GUT) // 3
ch = 110 * S
# row: 2 Hormuz, 3 Eisenkot (chart), 4 Ukraine
def hormuz_viz(x, y, w):
    d.text((x, y), "World oil via Hormuz ≈ 1 in 5 barrels", font=F(SANS_B, 8.8), fill=NAVY)
    seg = w // 5
    for i in range(5):
        col = GOLD if i == 0 else (216, 208, 190)
        d.rectangle([x + i * seg, y + 11 * S, x + (i + 1) * seg - 2 * S, y + 17 * S], fill=col, outline=INK, width=2)
card_top(M, cy, cw3, ch, 2, "GULF · HORMUZ", "Iran says 5 tankers hit",
         "UKMTO: vessels struck off Fujairah. US probes F-16 fire.",
         "[Reuters · AP · AFP]", "CLAIM", hero, "Tankers in the strait. Illustration.",
         why="oil spike risk.",
         viz=(hormuz_viz, 20 * S), fy=0.45)
# Card 3 is chart-forward (no stock photo misleads): headline, deck, designed chart
x3 = M + cw3 + GUT
d.rectangle([x3, cy, x3 + cw3, cy + ch], fill=CARD, outline=INK, width=2)
badge(x3 + 8 * S, cy + 8 * S, 3, r=10)
d.text((x3 + 34 * S, cy + 10 * S), "MIDDLE EAST · ISRAEL", font=F(SANS_B, 8.8), fill=RED)
chip(x3 + cw3 - 8 * S - (d.textlength("REPORTED", font=F(SANS_B, 7.6)) + 10 * S), cy + 9 * S, "REPORTED")
ty3 = cy + 30 * S
for ln in wrap(d, "Eisenkot: government formed", F(SERIF_B, 13), cw3 - 16 * S):
    d.text((x3 + 8 * S, ty3), ln, font=F(SERIF_B, 13), fill=INK); ty3 += 15.5 * S
for ln in wrap(d, "Tells Herzog the four change parties form Israel's 38th government. Confidence vote within days; seeks to widen the 47-seat base. [Reuters]", F(SANS, 8.8), cw3 - 16 * S):
    d.text((x3 + 8 * S, ty3), ln, font=F(SANS, 8.8), fill=BODY); ty3 += 10 * S
ty3 = cy + 76 * S
bar_chart([("Netanyahu bloc", 53, RED, "53"), ("Eisenkot bloc", 47, NAVY, "47"), ("Arab parties", 19, MUTED, "19")], target=61, target_lab="Seats — 61 to win · Ra'am + UTJ path = 62 · decides Netanyahu's fate", row_h=7, bar_h=4.5)(x3 + 8 * S, ty3, cw3 - 16 * S)
pass  # why line moved above chart
card_top(M + 2 * (cw3 + GUT), cy, cw3, ch, 4, "WAR IN UKRAINE", "12 killed in strikes",
         "Kaniv dam targeted; toll rises to 12.",
         "[Inshorts · Euronews]", "REPORTED", UKR_P, "Dam engineers at dusk. Illustration.",
         why="energy grid hit as winter deepens.", fy=0.5)

cy2 = cy + ch + GUT
# row: 5 Gambia (chart), 6 Pakistan, 7 F1 (results)
x5 = M
d.rectangle([x5, cy2, x5 + cw3, cy2 + ch], fill=CARD, outline=INK, width=2)
badge(x5 + 7 * S, cy2 + 7 * S, 5, r=10)
d.text((x5 + 32 * S, cy2 + 9 * S), "AFRICA · THE GAMBIA", font=F(SANS_B, 8.8), fill=RED)
chip(x5 + cw3 - 8 * S - (d.textlength("OFFICIAL", font=F(SANS_B, 7.6)) + 10 * S), cy2 + 8 * S, "OFFICIAL")
im5 = whole_subject(P[2], int(cw3 * 0.40), 40 * S, (0.04, 0.10, 0.99, 0.88))
img.paste(im5, (x5 + 7 * S, cy2 + 26 * S))
d.rectangle([x5 + 7 * S, cy2 + 26 * S, x5 + 7 * S + int(cw3 * 0.40), cy2 + 66 * S], outline=INK, width=2)
tx5 = x5 + 13 * S + int(cw3 * 0.40)
d.text((tx5, cy2 + 28 * S), "Barrow wins", font=F(SERIF_B, 12), fill=INK)
d.text((tx5, cy2 + 42 * S), "third term", font=F(SERIF_B, 12), fill=INK)
d.text((tx5, cy2 + 55 * S), "IEC declares Barrow winner.", font=F(SANS, 8.8), fill=BODY)
bar_chart([("Barrow", 39.3, NAVY, "39.3%"), ("Darboe", 34.5, RED, "34.5%"), ("Bensouda", 13.2, (150, 120, 60), "13.2%"), ("Gibba", 11.4, MUTED, "11.4%")], target=None, target_lab="Official IEC result · margin 37,552", row_h=8)(x5 + 7 * S, cy2 + 66 * S, cw3 - 14 * S)
d.text((x5 + cw3 - 8 * S - d.textlength("[IEC · Reuters]", font=F(SERIF_I, 8.5)), cy2 + 66 * S), "[IEC · Reuters]", font=F(SERIF_I, 8.5), fill=MUTED)
card_top(M + cw3 + GUT, cy2, cw3, ch, 6, "SOUTH ASIA · PAKISTAN", "Mine camp stormed; 8 hostages killed",
         "Fri–Sat Reko Diq attack; 7 attackers killed.",
         "[AP]", "CONFIRMED", P[0], "Reko Diq camp. Illustration.",
         why="Barrick suspends Reko Diq ops.", fy=0.5)
def f1_viz(x, y, w):
    for i, line in enumerate(["1  VERSTAPPEN   1:27:36.635", "2  Piastri   +1.672s   (led to lap 57)", "3  Antonelli   +2.315s   (champion)"]):
        d.text((x, y + i * 11 * S), line, font=F(SANS_B, 8.8), fill=BODY)
card_top(M + 2 * (cw3 + GUT), cy2, cw3, ch, 7, "SPORT · F1 FINALE", "Verstappen steals the finale",
         "Passed Piastri on the penultimate lap. Norris 4th, under investigation.",
         "[Formula1.com · Reuters]", "CONFIRMED", F1_P, "Yas Marina finale. Illustration.",
         viz=(f1_viz, 34 * S), fy=0.45)

# ================= TERTIARY ROW 8-12 =================
cy3 = cy2 + ch + GUT
cw5 = (CW - 4 * GUT) // 5
ch3 = 72 * S
def chess_viz(x, y, w):
    d.text((x, y), "17.Ng5! held to a draw", font=F(SANS_B, 8.4), fill=NAVY)
    d.text((x, y + 9.5 * S), "Sindarov leads 6–4", font=F(SANS, 8.0), fill=BODY)
card_top(M, cy3, cw5, ch3, 8, "SPORT · CHESS", "Game 10 drawn",
         "",
         "[FIDE · Chess.com]", "CONFIRMED", CHESS_B, "Geneva board.",
         viz=(chess_viz, 14 * S), head_size=10.5, pic_h=24, fy=0.42)
def cyprus_viz(x, y, w):
    d.text((x, y), "One short of majority", font=F(SANS_B, 8.4), fill=NAVY)
    d.text((x, y + 9.5 * S), "874 of 998 boxes · UBP 18", font=F(SANS, 8.0), fill=BODY)
card_top(M + cw5 + GUT, cy3, cw5, ch3, 9, "EUROPE · N. CYPRUS", "CTP wins, 25 seats",
         "",
         "[YSK provisional · CNA]", "REPORTED", CYPRUS_P, "Ballot boxes.",
         viz=(cyprus_viz, 14 * S), head_size=10.5, pic_h=24, fy=0.5)
card_top(M + 2 * (cw5 + GUT), cy3, cw5, ch3, 10, "ASIA · LADAKH", "Congress sweeps",
         "50 seats; BJP 20.",
         "[Daily Jagran]", "REPORTED", LAD_P, "Ladakh voters.", head_size=10.5, pic_h=24)
card_top(M + 3 * (cw5 + GUT), cy3, cw5, ch3, 11, "MARKETS · WALL ST", "23-hour trading",
         "Opens Mon 02:00 UTC.",
         "[NYSE · WSJ]", "OFFICIAL", WS_P, "Night desk.", head_size=10.5, pic_h=24)
card_top(M + 4 * (cw5 + GUT), cy3, cw5, ch3, 12, "ASIA · S. CHINA SEA", "US condemns clash",
         "Water cannon hit.",
         "[Reuters]", "OFFICIAL", SCS_P, "Water cannon.", head_size=10.5, pic_h=24, fy=0.45)

# ================= FILMSTRIP THUMBNAILS 13-18 =================
py = cy3 + ch3 + 10 * S
d.rectangle([M, py, W - M, py + 2.5 * S], fill=INK)
d.text((M, py + 6 * S), "NUMBERED BRIEFS 13–44", font=F(SANS_B, 11.5), fill=NAVY)
d.text((M + d.textlength("NUMBERED BRIEFS 13–44 ", font=F(SANS_B, 11.5)), py + 7 * S), "— one line each · pictured stories below", font=F(SANS, 9.5), fill=MUTED)
lgx = W - M
for t in ["OFFICIAL", "CLAIM", "REPORTED", "CONFIRMED"]:
    tw_ = d.textlength(t, font=F(SANS_B, 7.6))
    lgx -= tw_ + 12 * S
    d.ellipse([lgx, py + 8 * S, lgx + 6.5 * S, py + 14.5 * S], fill=TAGCOL[t])
    d.text((lgx + 8.5 * S, py + 6 * S), t, font=F(SANS_B, 7.6), fill=BODY)
d.text((lgx - d.textlength("HOW SURE: ", font=F(SANS_B, 7.6)), py + 6 * S), "HOW SURE:", font=F(SANS_B, 7.6), fill=MUTED)
# subject boxes (fractions of each source panel): every pictured subject is
# placed WHOLE with margin over a blurred extension — never cover-cropped.
thumbs = [(13, mh370, "MH370 search ship", (0.10, 0.285, 0.995, 0.675)),
          (14, P[3], "Trading screens", (0.03, 0.01, 0.99, 0.99)),
          (15, AZORES, "Azores floods", (0.015, 0.375, 0.84, 0.99)),
          (16, BONDI, "Bondi vigil", (0.015, 0.44, 0.995, 0.99)),
          (17, CANADA, "Canada celebrate", (0.02, 0.03, 0.98, 0.995)),
          (18, SENKAKU, "Coast guard ship", (0.50, 0.13, 0.995, 0.71))]
tw6 = (CW - 5 * GUT) // 6
th = 62 * S
for i, (n, pic, cap, box) in enumerate(thumbs):
    tx = M + i * (tw6 + GUT)
    im = whole_subject(pic, tw6, th, box)
    img.paste(im, (tx, py + 22 * S))
    d.rectangle([tx, py + 22 * S, tx + tw6, py + 22 * S + th], outline=INK, width=2)
    badge(tx + 1 * S, py + 24 * S + th, n, r=8)
    d.text((tx + 20 * S, py + 25 * S + th), cap, font=F(SERIF_I, 8.6), fill=MUTED)

# ================= BRIEFS 13-44 (hanging numerals) =================
briefs = [
    (13, "MH370", "Search resumes; Ocean Infinity returns", "Reuters", "REPORTED"),
    (14, "MARKETS", "Nasdaq −2.37% Fri; Brent $91.63; BTC $43,800", "AP", "REPORTED"),
    (15, "PORTUGAL", "Azores flash floods injure 5+, displace dozens", "Al Jazeera", "REPORTED"),
    (16, "AUSTRALIA", "Thousands at Bondi shooting anniversary", "BBC", "REPORTED"),
    (17, "SPORT", "Canada women beat Jamaica 3–1, CONCACAF crown (Sat)", "AP", "REPORTED"),
    (18, "CHINA–JAPAN", "Coast guard expels Japanese boat at Senkaku", "Reuters", "REPORTED"),
    (19, "QATAR", "Doha Forum: mediation-protection declaration adopted", "QNA", "OFFICIAL"),
    (20, "AUSTRALIA", "Heatwave 45–47°C; fire danger extreme", "BoM", "OFFICIAL"),
    (21, "LEBANON", "Aoun urges de-escalation after protests", "Reuters", "REPORTED"),
    (22, "SYRIA", "Aleppo to draw 500 MW from Turkish grid", "Reuters", "REPORTED"),
    (23, "YEMEN", "Houthis threaten Aramco HQ, Riyadh tower", "Al Jazeera", "CLAIM"),
    (24, "TÜRKIYE", "Ankara condemns Reko Diq attack", "TRT World", "OFFICIAL"),
    (25, "CONGO", "2 Ebola-supply workers killed, WHO chief says", "Reuters", "REPORTED"),
    (26, "DRC", "Fighting nears Uvira after Rwanda peace deal", "Horizon", "REPORTED"),
    (27, "SENEGAL", "President visits Bargny boat-tragedy families", "Horizon", "REPORTED"),
    (28, "RUSSIA", "484 drones toward Moscow; 91 downed", "TASS", "CLAIM"),
    (29, "UKRAINE", "Russian losses reach 1,670,117", "Kyiv Indep.", "CLAIM"),
    (30, "CIA", "Putin unlikely to weigh peace before spring", "Guardian", "REPORTED"),
    (31, "EU", "Strikes could be war crimes, EU says (Sat)", "Euronews", "OFFICIAL"),
    (32, "DIPLOMACY", "Europe urges talks date; Kremlin balks", "Observer", "REPORTED"),
    (33, "FRANCE", "Paris to halve Russian tourist visas, 2027", "Horizon", "REPORTED"),
    (34, "CHANNEL", "Three migrants dead in crossings", "Horizon", "REPORTED"),
    (35, "INDIA", "India rejects Pakistan 'proxy' claim on mine attack", "The Hindu", "REPORTED"),
    (36, "NORTH KOREA", "Kim's China visit 'historic', media say", "Reuters", "CLAIM"),
    (37, "SRI LANKA", "120 arrested in scam-centre raid", "AFP", "REPORTED"),
    (38, "INDONESIA", "East Java market collapse kills 3", "AP", "REPORTED"),
    (39, "INDONESIA", "Papua violence toll rises to 62", "Horizon", "REPORTED"),
    (40, "SPACE", "US admiral warns on China orbital test (Sat)", "Reuters", "REPORTED"),
    (41, "TECH", "Meta: under-16 ban hit 1.5m teen accounts", "Meta", "CLAIM"),
    (42, "USA", "Schumer to retire in 2028, tells NYT", "Reuters", "REPORTED"),
    (43, "ECUADOR", "Floods, landslides kill 1, 3 missing", "Al Jazeera", "REPORTED"),
    (44, "NEW YORK", "Thousands march for slain chef Liang Jie Cai", "AP", "REPORTED"),
]
grid_top = py + 100 * S
grid_bottom = 902 * S
cols = [briefs[0:10], briefs[10:21], briefs[21:32]]
col_gap = 20 * S
col_w = (CW - 2 * col_gap) // 3
num_w = 26 * S
zone_h = grid_bottom - grid_top

def brief_lines(lead, text, src, tag, bf, lf):
    units = [(lead + " — ", lf, RED)]
    for w in text.split():
        units.append((w + " ", bf, BODY))
    units.append((f"[{src}] ", F(SANS_B, 8.4), MUTED))
    units.append((tag, F(SANS_B, 8.4), TAGCOL[tag]))
    lines, cur, cur_w = [], [], 0
    for txt, fnt, col in units:
        w = d.textlength(txt, font=fnt)
        if cur and cur_w + w > col_w - num_w:
            lines.append(cur); cur, cur_w = [], 0
        cur.append((txt, fnt, col)); cur_w += w
    if cur: lines.append(cur)
    return lines

chosen = None
for fs, lh in [(10.4, 11.9), (10.1, 11.5), (9.8, 11.2), (9.5, 10.8), (9.2, 10.4), (9.0, 10.0), (8.8, 9.7), (8.6, 9.4), (8.4, 9.1), (8.2, 8.8), (8.0, 8.5), (7.8, 8.2)]:
    bf, lf = F(SANS, fs), F(SANS_B, fs)
    LH = lh * S
    heights, all_lines = [], []
    for col in cols:
        tot, cl = 0, []
        for n, lead, text, src, tag in col:
            lines = brief_lines(lead, text, src, tag, bf, lf)
            cl.append(lines)
            tot += len(lines) * LH + 3 * S
        heights.append(tot); all_lines.append(cl)
    if max(heights) <= zone_h:
        chosen = (bf, lf, LH, all_lines, heights); break
assert chosen is not None, f"briefs overflow {[round(h/S,1) for h in heights]} zone {zone_h/S}"
bf, lf, LH, all_lines, heights = chosen
print("brief font/LH:", bf.size / S, LH / S, "heights:", [round(h / S, 1) for h in heights], "zone:", zone_h / S)
target_h = max(heights)
for ci, cl in enumerate(all_lines):
    x = M + ci * (col_w + col_gap)
    slack = target_h - heights[ci]
    extra = min(3 * S, slack / max(1, len(cl))) if slack > 0 else 0
    y = grid_top
    for (n, lead, text, src, tag), lines in zip(cols[ci], cl):
        d.text((x, y), str(n), font=F(SANS_B, 11), fill=RED)
        for line in lines:
            lx = x + num_w
            for txt, fnt, col in line:
                d.text((lx, y), txt, font=fnt, fill=col)
                lx += d.textlength(txt, font=fnt)
            y += LH
        y += 3 * S + extra
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, grid_bottom], fill=RULE, width=2)
d.rectangle([M, grid_bottom, W - M, grid_bottom + 2 * S], fill=RULE)

# ================= DATE CHECK =================
dc_y = 902 * S
d.rectangle([M, dc_y, W - M, dc_y + 32 * S], outline=RED, width=2)
note = ("Gambia: IEC declares Barrow winner, margin 37,552 · N. Cyprus: CTP 25 seats provisional (874/998 boxes), one short of 26 · "
        "Eisenkot tells Herzog government formed before 22:00 UTC deadline; confidence vote within days · Chess G10 drawn, Sindarov 6–4 · F-16 downed Fri 4 Dec — probe open · "
        "Reko Diq attack Fri night–Sat · Ladakh voted Fri, counted Sun · Canada final + F1 pole Sat, race Sun · Markets = Friday closes · "
        "Gaza 103,630-tent claim excluded (Dec 2) · Fujian fire + US jobs report (4 Dec) excluded.")
dc_f = F(SANS_B, 10.5)
d.text((M + 10 * S, dc_y + 4 * S), "DATE CHECK", font=dc_f, fill=RED)
dcw = d.textlength("DATE CHECK  ", font=dc_f)
nlines = wrap(d, note, F(SANS, 8.6), CW - 20 * S - dcw)
ny = dc_y + 4 * S
d.text((M + 10 * S + dcw, ny), nlines[0], font=F(SANS, 8.6), fill=BODY)
for ln in nlines[1:]:
    ny += 9.8 * S
    d.text((M + 10 * S, ny), ln, font=F(SANS, 8.6), fill=BODY)

# ================= TIMELINE + TICKER =================
foot_y = 936 * S
d.rectangle([M, foot_y, W - M, 1021 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SUNDAY TIMELINE (UTC)", font=F(SANS_B, 10.5), fill=GOLD)
rows = [["07:54 IDF: Hamas chief killed", "10:46 Ebola workers killed", "14:00 Chess Game 10 starts", "14:29 Verstappen wins F1"],
        ["16:00 N. Cyprus polls close", "18:00 IEC declares Barrow", "20:30 Cyprus: CTP 25 seats", "22:00 Eisenkot deadline met"]]
itf = F(SANS, 10)
for ri, row in enumerate(rows):
    widths = [d.textlength(t, font=itf) for t in row]
    dot_w = d.textlength(" · ", font=itf)
    avail = CW - 24 * S
    gap = (avail - sum(widths) - dot_w * (len(row) - 1)) / max(1, len(row) - 1)
    tx = M + 12 * S
    for i, t in enumerate(row):
        d.text((tx, foot_y + 20 * S + ri * 14 * S), t, font=itf, fill=(240, 238, 232))
        tx += widths[i]
        if i < len(row) - 1:
            d.text((tx, foot_y + 20 * S + ri * 14 * S), " · ", font=itf, fill=(240, 238, 232))
            tx += dot_w + gap
tick_lines = [
    "ALSO TODAY: BOJ signals 1.5% rate hike for Dec 17–18 [Kyodo] · Barcelona 4–1 Celta Vigo (Sat) [Reuters] · Fort Hood shooter executed,",
    "first US military execution since 1961 (Sat) [US Army] · UNESCO adds India to henna heritage list (Dec 3) [PIB] · Illustrations AI-generated; map schematic.",
]
ty = foot_y + 48 * S
for ln in tick_lines:
    d.text((M + 12 * S, ty), ln, font=F(SANS, 9.3), fill=(240, 238, 232))
    ty += 12 * S
d.text((M + 12 * S, ty + 2 * S), "THE SUNDAY LEDGER · 48 dated stories · 6 continents · 17 pictured scenes · sources on every story", font=F(SANS_B, 9), fill=GOLD)

out = img.resize((1024, 1024), Image.LANCZOS)
out = out.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
out.save(OUT, optimize=True)
print("saved", OUT)
