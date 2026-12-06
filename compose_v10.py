#!/usr/bin/env python3
"""v10 — full redesign. New layout system (front-page hierarchy):
dominant lead story (card 1, wide, big image + deck), right rail with
day-in-numbers + confidence legend, taller map band with respread pins,
image-top modular cards (image full-width, headline below), designed
charts (axis + labels), filmstrip thumbnails with captions, 3-column
briefs with hanging numerals, two-row timeline. Facts verified
2026-12-06 16:30 UTC: Gambia 45/53 counted Barrow 39.0% +25,521 no IEC
declaration (QTV/IEC sheets); Eisenkot expected to notify Herzog by
22:00 UTC, 47 committed (AP); N. Cyprus polls closed 16:00 UTC, seats
due tonight; Chess Game 10 live, Petrov's Defence, Sindarov 5.5-3.5.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-hormuz-hero-0-f404a244-f68e-4c3d-b9f5-9dfdb083a2ef.png"
MONT = f"{BASE}/assets/media-generation-day-montage-0-cfc0af9d-72b1-44c9-890b-35c5457f69e2.png"
MH370 = f"{BASE}/assets/media-generation-mh370-panel-0-306b9005-ab5e-43ec-b976-d61bfd805238.png"
MONT6 = f"{BASE}/assets/media-generation-v6-montage-0-8b1ef64d-5e2e-431f-b4b5-96648e251396.webp"
MONT7 = f"{BASE}/assets/media-generation-v7-montage-0-1ce8992e-ef79-4c35-b878-379b4b58f5b7.webp"
MONT8 = f"{BASE}/assets/media-generation-v8-montage-0-dd439746-65ad-4e43-ae3a-1937170837ce.webp"
OUT = f"{BASE}/entry-v10.png"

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

def rich(img, bright=1.03):
    img = ImageEnhance.Color(img).enhance(1.15)
    img = ImageEnhance.Contrast(img).enhance(1.05)
    return ImageEnhance.Brightness(img).enhance(bright)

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
r2 = "LATE EDITION · updated 16:30 UTC"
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
stats = [("25,521", "Barrow's lead, votes", "5"), ("47", "seats Eisenkot holds", "3"),
         ("5", "tankers Iran says hit", "2"), ("12", "killed in Ukraine strikes", "4"),
         ("+1.672s", "F1 winning margin", "7"), ("26", "seats = N. Cyprus majority", "9")]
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
map_h = 64 * S
map_w = int(CW * 0.60)
zoom_x = M + map_w + GUT
zoom_w = CW - map_w - GUT
d.rectangle([M, map_y, M + map_w, map_y + map_h], fill=MAPSEA, outline=INK, width=2)

def proj(lon, lat, x0, y0, w, h, lon0=-180, lon1=180, lat0=78, lat1=-58):
    return (x0 + (lon - lon0) / (lon1 - lon0) * w, y0 + (lat0 - lat) / (lat0 - lat1) * h)

CONTINENTS = [
    [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-87,15),(-83,9),(-79,9),(-77,7),(-83,15),(-87,21),(-90,21),(-97,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,54),(-140,60),(-152,60),(-162,58)],
    [(-58,64),(-45,60),(-40,63),(-32,68),(-22,70),(-20,76),(-30,82),(-50,80),(-58,76),(-55,70)],
    [(-77,7),(-72,12),(-64,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-67,-46),(-68,-50),(-69,-54),(-71,-54),(-73,-46),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
    [(-6,35),(10,37),(20,32),(30,31),(34,28),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-18),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-8),(9,-1),(9,4),(-8,5),(-13,8),(-17,15),(-17,21),(-16,27),(-10,31)],
    [(-9,37),(-9,43),(-2,44),(0,46),(-4,48),(0,50),(3,52),(7,54),(8,57),(12,56),(18,56),(21,55),(24,59),(30,60),(31,64),(28,68),(24,71),(17,69),(11,64),(5,60),(5,58),(1,53),(-2,50),(-5,48),(-2,44),(-9,43),(-9,37),(0,39),(3,42),(7,44),(10,44),(12,42),(14,42),(16,40),(18,40),(16,38),(15,40),(12,42),(8,44),(3,43),(0,39)],
    [(-5,50),(-3,53),(-5,56),(-3,58),(0,54),(1,51)],
    [(30,36),(36,36),(44,38),(48,30),(50,26),(55,24),(58,23),(61,25),(66,25),(72,20),(76,10),(80,13),(84,19),(88,22),(92,16),(94,17),(97,10),(100,6),(103,2),(104,8),(107,12),(109,15),(106,20),(110,20),(114,22),(118,25),(121,28),(122,31),(120,34),(122,37),(126,38),(127,40),(130,42),(132,44),(135,45),(138,46),(140,48),(142,52),(142,56),(140,60),(137,64),(130,65),(120,66),(110,66),(100,68),(90,68),(80,68),(70,67),(60,66),(50,65),(42,64),(36,60),(32,55),(30,50),(28,45),(30,41)],
    [(95,5),(105,0),(110,-2),(105,-5),(97,2)],
    [(110,-3),(120,-3),(125,-1),(118,1),(112,-1)],
    [(131,-1),(141,-3),(146,-6),(140,-8),(132,-4)],
    [(114,-22),(114,-28),(115,-34),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(141,-13),(140,-18),(136,-15),(136,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20)],
    [(130,31),(133,34),(137,35),(140,36),(141,40),(141,43),(143,43),(142,45),(140,42),(139,38),(135,34),(131,33)],
    [(167,-45),(172,-41),(174,-37),(176,-38),(174,-41),(169,-46),(167,-46)],
]
for poly in CONTINENTS:
    d.polygon([proj(lon, lat, M, map_y, map_w, map_h) for lon, lat in poly], fill=MAPLAND, outline=(122, 112, 90))

# pins 1-12 large; brief pins smaller dots with numbers where space allows
PINS = [(1, 34.3, 31.5, 0, 0), (2, 56.5, 26.5, 0, 0), (3, 35.2, 31.8, 10, 7), (4, 33.0, 51.5, 9, -5),
        (5, -15.5, 13.4, 0, 0), (6, 62.5, 30.5, 0, 0), (7, 54.4, 24.4, 0, 0), (8, 5.0, 45.0, -11, 9),
        (9, 33.4, 35.1, -11, -4), (10, 77.6, 34.2, 0, 0), (11, -72.0, 39.0, 0, 0), (12, 114.0, 15.0, 0, 0)]
pin_f = F(SANS_B, 9)
for n, lon, lat, dx, dy in PINS:
    gx, gy = proj(lon, lat, M, map_y, map_w, map_h)
    x, y = gx + dx * S, gy + dy * S
    if dx or dy:
        d.line([gx, gy, x, y], fill=RED, width=2)
        d.ellipse([gx - 2 * S, gy - 2 * S, gx + 2 * S, gy + 2 * S], fill=RED)
    r = 8.8 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=pin_f) / 2, y - 5.4 * S), t, font=pin_f, fill=(255, 255, 255))
BRIEF_PINS = [(13, 95, -28), (14, -3.5, 54.5), (15, -28, 37), (16, 151.3, -33.9), (17, -82, 45), (18, 123.5, 25.7), (20, 139.3, -25.9), (25, 23, -2), (43, -78.5, -0.2)]
bf2 = F(SANS_B, 7)
for n, lon, lat in BRIEF_PINS:
    x, y = proj(lon, lat, M, map_y, map_w, map_h)
    r = 6.4 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=bf2) / 2, y - 4 * S), t, font=bf2, fill=(255, 255, 255))

# Middle East zoom
d.text((zoom_x, my0), "MIDDLE EAST ZOOM", font=F(SANS_B, 11.5), fill=NAVY)
d.rectangle([zoom_x, map_y, zoom_x + zoom_w, map_y + map_h], fill=MAPSEA, outline=INK, width=2)
zoom_poly = [(25,42),(30,41),(36,36),(44,38),(48,30),(50,26),(55,24),(58,23),(61,25),(63,25),(63,12),(55,12),(48,14),(44,12),(43,12),(39,20),(35,28),(34,31),(30,36),(27,37),(25,38)]
d.polygon([proj(lon, lat, zoom_x, map_y, zoom_w, map_h, 25, 63, 42, 12) for lon, lat in zoom_poly], fill=MAPLAND, outline=(122, 112, 90))
d.text((zoom_x + 7 * S, map_y + 6 * S), "Mediterranean Sea", font=F(SERIF_I, 9), fill=(88, 108, 130))
ZPINS = [(1, 34.3, 31.5, "Gaza", -54, 18), (3, 35.2, 31.8, "Jerusalem", 16, 10), (2, 56.5, 26.5, "Hormuz", 13, -9),
         (7, 54.4, 24.4, "Abu Dhabi", -64, 12), (19, 51.5, 25.3, "Doha", -38, -18), (9, 33.4, 35.1, "Cyprus", 18, -20)]
zlab = F(SANS_B, 10.5)
for n, lon, lat, lab, dx, dy in ZPINS:
    x, y = proj(lon, lat, zoom_x, map_y, zoom_w, map_h, 25, 63, 42, 12)
    lx, ly2 = x + dx * S, y + dy * S
    d.line([x, y, lx + (5 * S if dx < 0 else -2 * S), ly2 + 5 * S], fill=(120, 40, 40), width=2)
    r = 9 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(n)
    d.text((x - d.textlength(t, font=pin_f) / 2, y - 5.4 * S), t, font=pin_f, fill=(255, 255, 255))
    d.text((lx, ly2), lab, font=zlab, fill=INK)
d.text((zoom_x + 7 * S, map_y + map_h - 16 * S), "Schematic map — not to scale", font=F(SERIF_I, 8.6), fill=MUTED)

# ================= IMAGE-TOP CARDS =================
def card_top(x, y, w, h, n, region, head, body, src, tag, pic, caption, why=None,
             head_size=12, fy=0.5, fx=0.5, viz=None, pic_h=26):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    badge(x + 7 * S, y + 7 * S, n, r=10)
    d.text((x + 32 * S, y + 9 * S), region, font=F(SANS_B, 8.8), fill=RED)
    chip(x + w - 8 * S - (d.textlength(tag, font=F(SANS_B, 7.6)) + 10 * S), y + 8 * S, tag)
    pw_ = int(w * 0.42)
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
        if ty + 10.8 * S > bottom: break
        d.text((tx, ty), ln, font=bf, fill=BODY); ty += 10.8 * S
    if why:
        for ln in wrap(d, "WHY IT MATTERS: " + why, F(SANS, 8.7), tw_):
            if ty + 10.2 * S > bottom: break
            d.text((tx, ty), ln, font=F(SANS, 8.7), fill=NAVY); ty += 10.2 * S
    d.text((tx, y + h - 14 * S), src, font=F(SERIF_I, 8.5), fill=MUTED)
    if viz:
        viz[0](tx, y + h - 16 * S - viz[1], tw_)
    return ty

def bar_chart(rows, target=None, target_lab=None, row_h=11.5, lab_w=0):
    def draw(x, y, w):
        top = y
        if target_lab:
            d.text((x, top), target_lab, font=F(SANS_B, 8.6), fill=INK)
            top += 11 * S
        scale = (w - 52 * S) / (target if target else 100.0)
        yy = top
        for lab, val, col, val_lab in rows:
            d.rectangle([x, yy, x + val * scale, yy + 7.5 * S], fill=col)
            d.text((x + val * scale + 4 * S, yy - 1 * S), f"{lab} {val_lab}", font=F(SANS_B, 8.6), fill=INK)
            yy += row_h * S
        if target:
            x61 = x + target * scale
            d.line([x61, top - 2 * S, x61, yy - 3 * S], fill=INK, width=2)
    return draw

cy = map_y + map_h + 8 * S
cw3 = (CW - 2 * GUT) // 3
ch = 116 * S
# row: 2 Hormuz, 3 Eisenkot (chart), 4 Ukraine
def hormuz_viz(x, y, w):
    d.text((x, y), "World oil via Hormuz ≈ 1 in 5 barrels", font=F(SANS_B, 8.8), fill=NAVY)
    seg = w // 5
    for i in range(5):
        col = GOLD if i == 0 else (216, 208, 190)
        d.rectangle([x + i * seg, y + 11 * S, x + (i + 1) * seg - 2 * S, y + 17 * S], fill=col, outline=INK, width=2)
card_top(M, cy, cw3, ch, 2, "GULF · HORMUZ", "Iran says 5 tankers hit",
         "UKMTO: vessels struck off Fujairah. US probes F-16 friendly fire.",
         "[Reuters · AP · AFP]", "CLAIM", hero, "Tankers in the strait. Illustration.",
         viz=(hormuz_viz, 20 * S), fy=0.45)
# Card 3 is chart-forward (no stock photo misleads): headline, deck, designed chart
x3 = M + cw3 + GUT
d.rectangle([x3, cy, x3 + cw3, cy + ch], fill=CARD, outline=INK, width=2)
badge(x3 + 8 * S, cy + 8 * S, 3, r=10)
d.text((x3 + 34 * S, cy + 10 * S), "MIDDLE EAST · ISRAEL", font=F(SANS_B, 8.8), fill=RED)
chip(x3 + cw3 - 8 * S - (d.textlength("REPORTED", font=F(SANS_B, 7.6)) + 10 * S), cy + 9 * S, "REPORTED")
ty3 = cy + 30 * S
for ln in wrap(d, "Eisenkot to tell Herzog tonight", F(SERIF_B, 14.5), cw3 - 16 * S):
    d.text((x3 + 8 * S, ty3), ln, font=F(SERIF_B, 14.5), fill=INK); ty3 += 17.5 * S
for ln in wrap(d, "Israeli media: he will say he has formed a government by 22:00 UTC. Knesset vote this week. Decides if Netanyahu stays or falls.", F(SANS, 9.4), cw3 - 16 * S):
    d.text((x3 + 8 * S, ty3), ln, font=F(SANS, 9.4), fill=BODY); ty3 += 11 * S
ty3 = cy + 80 * S
bar_chart([("Netanyahu bloc", 53, RED, "53"), ("Eisenkot bloc", 47, NAVY, "47"), ("Arab parties", 19, MUTED, "19")], target=61, target_lab="Seats in the 120-seat Knesset — 61 to win", row_h=8)(x3 + 8 * S, ty3, cw3 - 16 * S)
d.text((x3 + cw3 - 8 * S - d.textlength("[AP · Times of Israel]", font=F(SERIF_I, 8.4)), cy + 80 * S), "[AP · Times of Israel]", font=F(SERIF_I, 8.4), fill=MUTED)
card_top(M + 2 * (cw3 + GUT), cy, cw3, ch, 4, "WAR IN UKRAINE", "12 killed in strikes",
         "Kaniv dam targeted; toll rises to 12. EU said Saturday strikes could amount to war crimes.",
         "[Inshorts · Euronews]", "REPORTED", UKR_P, "Dam engineers at dusk. Illustration.", fy=0.5)

cy2 = cy + ch + GUT
# row: 5 Gambia (chart), 6 Pakistan, 7 F1 (results)
x5 = M
d.rectangle([x5, cy2, x5 + cw3, cy2 + ch], fill=CARD, outline=INK, width=2)
badge(x5 + 7 * S, cy2 + 7 * S, 5, r=10)
d.text((x5 + 32 * S, cy2 + 9 * S), "AFRICA · THE GAMBIA", font=F(SANS_B, 8.8), fill=RED)
chip(x5 + cw3 - 8 * S - (d.textlength("REPORTED", font=F(SANS_B, 7.6)) + 10 * S), cy2 + 8 * S, "REPORTED")
im5 = cover(rich(P[2]), int(cw3 * 0.40), 34 * S, fy=0.42)
img.paste(im5, (x5 + 7 * S, cy2 + 28 * S))
d.rectangle([x5 + 7 * S, cy2 + 28 * S, x5 + 7 * S + int(cw3 * 0.40), cy2 + 62 * S], outline=INK, width=2)
tx5 = x5 + 13 * S + int(cw3 * 0.40)
d.text((tx5, cy2 + 28 * S), "Barrow leads by", font=F(SERIF_B, 12), fill=INK)
d.text((tx5, cy2 + 42 * S), "25,521 votes", font=F(SERIF_B, 12), fill=INK)
d.text((tx5, cy2 + 55 * S), "45 of 53 counted; 8 to come.", font=F(SANS, 8.8), fill=BODY)
d.text((tx5, cy2 + 62 * S), "No IEC declaration yet.", font=F(SANS, 8.8), fill=BODY)
bar_chart([("Barrow", 39.0, NAVY, "39.0%"), ("Darboe", 35.2, RED, "35.2%"), ("Gibba", 12.4, MUTED, "12.4%"), ("Bensouda", 11.8, (150, 120, 60), "11.8%")], target=None, target_lab="Vote share · 85% reporting", row_h=8.2)(x5 + 7 * S, cy2 + 72 * S, cw3 - 14 * S)
d.text((x5 + cw3 - 8 * S - d.textlength("[IEC sheets via QTV]", font=F(SERIF_I, 8.5)), cy2 + 72 * S), "[IEC sheets via QTV]", font=F(SERIF_I, 8.5), fill=MUTED)
card_top(M + cw3 + GUT, cy2, cw3, ch, 6, "SOUTH ASIA · PAKISTAN", "Mine camp stormed; 8 hostages killed",
         "Fri–Sat attack on Reko Diq camp. Seven attackers killed.",
         "[AP]", "CONFIRMED", P[0], "Reko Diq camp. Illustration.", fy=0.5)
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
ch3 = 80 * S
def chess_viz(x, y, w):
    d.text((x, y), "Sindarov 5.5–3.5 Gukesh", font=F(SANS_B, 8.6), fill=NAVY)
    d.text((x, y + 10.5 * S), "First to 7.5 · Game 10 live", font=F(SANS, 8.2), fill=BODY)
card_top(M, cy3, cw5, ch3, 8, "SPORT · CHESS · LIVE", "Gukesh fights back",
         "",
         "[FIDE · Chess.com]", "REPORTED", CHESS_B, "Geneva board. Illustration.",
         viz=(chess_viz, 20 * S), head_size=10.5, pic_h=24, fy=0.42)
def cyprus_viz(x, y, w):
    d.text((x, y), "227,642 voters · 998 boxes", font=F(SANS_B, 8.6), fill=NAVY)
    d.text((x, y + 10.5 * S), "26 of 50 seats = majority", font=F(SANS, 8.2), fill=BODY)
card_top(M + cw5 + GUT, cy3, cw5, ch3, 9, "EUROPE · N. CYPRUS", "Polls closed",
         "",
         "[YSK via Anadolu · CNA]", "REPORTED", CYPRUS_P, "Ballot boxes. Illustration.",
         viz=(cyprus_viz, 20 * S), head_size=10.5, pic_h=24, fy=0.5)
card_top(M + 2 * (cw5 + GUT), cy3, cw5, ch3, 10, "ASIA · LADAKH", "Congress sweeps",
         "Hill councils: 50 seats; BJP 20.",
         "[Daily Jagran]", "REPORTED", LAD_P, "Ladakh voters. Illustration.", head_size=10.5, pic_h=24)
card_top(M + 3 * (cw5 + GUT), cy3, cw5, ch3, 11, "MARKETS · WALL ST", "23-hour trading",
         "Starts tonight; opens Mon 02:00 UTC.",
         "[NYSE · WSJ]", "OFFICIAL", WS_P, "Night desk. Illustration.", head_size=10.5, pic_h=24)
card_top(M + 4 * (cw5 + GUT), cy3, cw5, ch3, 12, "ASIA · S. CHINA SEA", "US condemns clash",
         "Water cannon fired at Philippine ship.",
         "[Reuters]", "OFFICIAL", SCS_P, "Water cannon. Illustration.", head_size=10.5, pic_h=24, fy=0.45)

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
thumbs = [(13, mh370, "MH370 search ship", 0.55), (14, P[3], "Trading screens", 0.5), (15, AZORES, "Azores floods", 0.55),
          (16, BONDI, "Bondi vigil", 0.52), (17, CANADA, "Canada celebrate", 0.34), (18, SENKAKU, "Coast guard ship", 0.5)]
tw6 = (CW - 5 * GUT) // 6
th = 24 * S
for i, (n, pic, cap, fy) in enumerate(thumbs):
    tx = M + i * (tw6 + GUT)
    im = cover(rich(pic), tw6, th, fy=fy)
    img.paste(im, (tx, py + 22 * S))
    d.rectangle([tx, py + 22 * S, tx + tw6, py + 22 * S + th], outline=INK, width=2)
    badge(tx + 4 * S, py + 25 * S, n, r=9)
    d.text((tx + 2 * S, py + 24 * S + th), cap, font=F(SERIF_I, 8), fill=MUTED)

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
grid_top = py + 60 * S
grid_bottom = 898 * S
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
for fs, lh in [(9.8, 11.2), (9.5, 10.8), (9.2, 10.4), (9.0, 10.0), (8.8, 9.7), (8.6, 9.4)]:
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
d.rectangle([M, dc_y, W - M, dc_y + 22 * S], outline=RED, width=2)
note = ("Gambia: 45 of 53 counted by 16:30 UTC, no IEC declaration yet · N. Cyprus double vote: polls closed 16:00 UTC, seats due tonight · "
        "Chess Game 10 live at press time (Petrov's Defence) · F-16 downed Fri 4 Dec — probe ongoing, not a Sunday event · Reko Diq attack Fri night–Sat, reported Sun · "
        "SCS water-cannon Sat, US condemnation Sun · Ladakh voted Fri, counted Sun · Canada final + F1 pole Sat, race Sun · Markets = Friday closes · "
        "Gaza 103,630-tent claim excluded (2 Dec storm; 20,000+ tents) · Fujian tunnel fire + US jobs report (4 Dec) excluded.")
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
foot_y = 926 * S
d.rectangle([M, foot_y, W - M, 1016 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SUNDAY TIMELINE (UTC)", font=F(SANS_B, 10.5), fill=GOLD)
rows = [["07:54 IDF: Hamas chief killed", "10:46 Ebola workers killed", "14:00 Chess Game 10 live", "14:29 Verstappen wins F1"],
        ["16:00 N. Cyprus polls close", "16:30 Gambia: 45 of 53 counted", "22:00 Eisenkot deadline", "Mon 02:00 Wall St 23/5 opens"]]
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
    "ALSO TODAY 45–48: BOJ signals 1.5% rate hike for Dec 17–18 [Kyodo] · Barcelona 4–1 Celta Vigo (Sat) [Reuters] · Fort Hood shooter executed,",
    "first US military execution since 1961 (Sat) [US Army] · UNESCO adds India to henna heritage list (Dec 3) [PIB] · Illustrations AI-generated; map schematic.",
]
ty = foot_y + 50 * S
for ln in tick_lines:
    d.text((M + 12 * S, ty), ln, font=F(SANS, 9.3), fill=(240, 238, 232))
    ty += 12 * S
d.text((M + 12 * S, ty + 2 * S), "THE SUNDAY LEDGER · 48 dated stories · 6 continents · 17 pictured scenes · sources on every story", font=F(SANS_B, 9), fill=GOLD)

out = img.resize((1024, 1024), Image.LANCZOS)
out = out.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
out.save(OUT, optimize=True)
print("saved", OUT)
