#!/usr/bin/env python3
"""Compose entry v7 — numbered infographic grid (gap-analysis build).

Top 1-5 live are all numbered grids with a world map + pins; v7 adopts
those benchmark traits in an original layout: numbered story cards
1..48, schematic world map with numbered pins + Middle East zoom,
confidence tags with legend, WHY IT MATTERS on top cards, big-number
strip, full-day UTC timeline, DATE CHECK. Lead card 1 = Gaza (Sunday
event); F-16 (Friday) sits in DATE CHECK. Fresh Sunday results
verified 6 Dec: Gambia 72.5% reported 14:03 GMT (Barrow 39.8% vs
Darboe 34.3%), F1 finale (Hadjar maiden pole Sat, race Sun 13:00 UTC),
chess Game 10, Northern Cyprus double election (227,642 voters),
Ladakh Sunday count (Congress 50 seats, 71.85% Fri turnout), Wall St
23/5 trading from Mon 02:00 UTC, Doha Forum close, Australia heatwave,
US condemnation of Sat SCS water-cannon clash. 13 distinct pictured
scenes (7 card images + 6 numbered thumbnails). All v6 fact
corrections honoured; no rival text/design copied.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-hormuz-hero-0-f404a244-f68e-4c3d-b9f5-9dfdb083a2ef.png"
MONT = f"{BASE}/assets/media-generation-day-montage-0-cfc0af9d-72b1-44c9-890b-35c5457f69e2.png"
MH370 = f"{BASE}/assets/media-generation-mh370-panel-0-306b9005-ab5e-43ec-b976-d61bfd805238.png"
MONT6 = f"{BASE}/assets/media-generation-v6-montage-0-8b1ef64d-5e2e-431f-b4b5-96648e251396.webp"
MONT7 = f"{BASE}/assets/media-generation-v7-montage-0-1ce8992e-ef79-4c35-b878-379b4b58f5b7.webp"
OUT = f"{BASE}/entry-v7.png"

S = 2
W = H = 1024 * S
PAPER = (247, 242, 231)
INK = (18, 18, 20)
RED = (178, 24, 32)
NAVY = (16, 42, 84)
MUTED = (96, 92, 82)
BODY = (38, 36, 32)
GOLD = (255, 196, 64)
RULE = (200, 194, 178)
CARD = (255, 253, 247)
MAPLAND = (206, 198, 176)
MAPSEA = (222, 229, 236)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

def cover(img, w, h, focus_y=0.5, focus_x=0.5):
    iw, ih = img.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    r = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus_x)
    y = int((nh - h) * focus_y)
    return r.crop((x, y, x + w, y + h))

def contain_blur(img, w, h):
    bg = cover(img, w, h, focus_y=0.5).filter(ImageFilter.GaussianBlur(11 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.86)
    iw, ih = img.size
    scale = h / ih
    nw = int(iw * scale + 0.5)
    if nw > w:
        scale = w / iw
        nh = int(ih * scale + 0.5)
        sharp = img.resize((w, nh), Image.LANCZOS)
        bg.paste(sharp, (0, (h - nh) // 2))
    else:
        sharp = img.resize((nw, h), Image.LANCZOS)
        bg.paste(sharp, ((w - nw) // 2, 0))
    return bg

def contain_region(img, box, w, h):
    return contain_blur(img.crop(box), w, h)

def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24 * S
CW = W - 2 * M

hero = Image.open(HERO).convert("RGB")
mont = Image.open(MONT).convert("RGB")
mh370 = Image.open(MH370).convert("RGB")
mont6 = Image.open(MONT6).convert("RGB")
mont7 = Image.open(MONT7).convert("RGB")
mw_, mh_ = mont.size
pw = mw_ // 4
panels = [mont.crop((i * pw + 10, 10, (i + 1) * pw - 10, mh_ - 10)) for i in range(4)]
m6w, m6h = mont6.size
p6 = m6w // 4
panels6 = [mont6.crop((i * p6 + 14, 14, (i + 1) * p6 - 14, m6h - 14)) for i in range(4)]
AZORES, BONDI, CANADA, SENKAKU = panels6
m7w, m7h = mont7.size
p7 = m7w // 4
panels7 = [mont7.crop((i * p7 + 12, 12, (i + 1) * p7 - 12, m7h - 12)) for i in range(4)]
GAZA_P, F1_P, CHESS_P, CYPRUS_P = panels7

TAGCOL = {"CONFIRMED": (22, 110, 52), "REPORTED": (16, 42, 84), "CLAIM": (178, 24, 32),
          "OFFICIAL": (120, 74, 10), "SCHEDULED": (96, 92, 82)}

# ---------- masthead ----------
d.rectangle([M, 8 * S, W - M, 11 * S], fill=INK)
d.text((M, 14 * S), "THE SUNDAY LEDGER", font=F(SERIF_B, 29), fill=INK)
dt = "SUNDAY · 6 DECEMBER 2026 · FINAL EDITION"
df = F(SANS_B, 11.5)
d.text((W - M - d.textlength(dt, font=df), 22 * S), dt, font=df, fill=INK)
stat = "48 dated stories · 6 continents · 13 pictured scenes · every story sourced"
sf = F(SANS_B, 11.5)
d.text((M, 47 * S), stat, font=sf, fill=RED)
# confidence legend (right, same baseline row)
lx = W - M
lgf = F(SANS_B, 8.5)
items_lg = ["CONFIRMED", "REPORTED", "CLAIM", "OFFICIAL", "SCHEDULED"]
total_lg = sum(d.textlength(t, font=lgf) + 13 * S for t in items_lg) - 4 * S
lx = W - M - total_lg
d.text((lx - d.textlength("HOW SURE: ", font=lgf) - 2 * S, 49 * S), "HOW SURE:", font=lgf, fill=MUTED)
for t in items_lg:
    d.ellipse([lx, 50.5 * S, lx + 7 * S, 57.5 * S], fill=TAGCOL[t])
    d.text((lx + 10 * S, 49 * S), t, font=lgf, fill=BODY)
    lx += d.textlength(t, font=lgf) + 13 * S
d.rectangle([M, 63 * S, W - M, 65.5 * S], fill=INK)

# ---------- big-number strip ----------
strip = [("5", "tankers Iran says hit", "2"), ("61", "seats Eisenkot needs", "3"),
         ("39.8%", "Barrow leads Gambia count", "5"), ("227,642", "Cyprus voters today", "9"),
         ("58", "laps in F1 finale", "7"), ("12", "killed in Ukraine strikes", "4")]
sy = 69 * S
bw = CW // 6
for i, (num, lab, ref) in enumerate(strip):
    x = M + i * bw
    d.rectangle([x, sy, x + bw - 6 * S, sy + 40 * S], fill=NAVY)
    nf = F(SERIF_B, 17)
    d.text((x + 8 * S, sy + 3 * S), num, font=nf, fill=GOLD)
    d.text((x + 8 * S, sy + 23 * S), lab, font=F(SANS, 8.2), fill=(240, 238, 232))
    rf = F(SANS_B, 9)
    d.ellipse([x + bw - 6 * S - 16 * S, sy + 4 * S, x + bw - 6 * S - 4 * S, sy + 16 * S], fill=RED)
    tw = d.textlength(ref, font=rf)
    d.text((x + bw - 6 * S - 10 * S - tw / 2, sy + 5.5 * S), ref, font=rf, fill=(255, 255, 255))

# ---------- map band ----------
map_y, map_h = 114 * S, 120 * S
map_w = int(CW * 0.63)
zoom_w = CW - map_w - 10 * S
d.text((M, map_y - 0 * S), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
d.text((M + d.textlength("WHERE IT HAPPENED ", font=F(SANS_B, 11)), map_y), "— pins match story numbers", font=F(SANS, 9.5), fill=MUTED)
my = map_y + 15 * S
mh = map_h - 15 * S
d.rectangle([M, my, M + map_w, my + mh], fill=MAPSEA, outline=INK, width=2 * S)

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
    pts = [proj(lon, lat, M, my, map_w, mh) for lon, lat in poly]
    d.polygon(pts, fill=MAPLAND, outline=(120, 110, 88))

PINS = [(1, 32.8, 30.2), (2, 57.5, 27.5), (3, 37.5, 33.5), (4, 31.5, 49.8), (5, -15.5, 13.4),
        (6, 62.5, 30.5), (7, 52.0, 21.0), (8, 6.1, 46.2), (9, 29.5, 37.5), (10, 77.6, 34.2),
        (11, -74.0, 40.7), (12, 114.0, 15.0), (13, 95.0, -28.0), (14, -2.5, 53.5),
        (15, -28.0, 38.5), (16, 151.3, -33.9), (17, -79.4, 43.7), (18, 123.5, 25.7),
        (20, 139.3, -25.9), (25, 23.0, -2.0), (43, -78.5, -0.2)]
pin_f = F(SANS_B, 8)
for n, lon, lat in PINS:
    x, y = proj(lon, lat, M, my, map_w, mh)
    r = 7 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=1 * S)
    t = str(n)
    tw = d.textlength(t, font=pin_f)
    d.text((x - tw / 2, y - 4.5 * S), t, font=pin_f, fill=(255, 255, 255))

# Middle East zoom
zx = M + map_w + 10 * S
d.text((zx, map_y), "MIDDLE EAST ZOOM", font=F(SANS_B, 11), fill=NAVY)
d.rectangle([zx, my, zx + zoom_w, my + mh], fill=MAPSEA, outline=INK, width=2 * S)
# schematic landmass for zoom (lon 25..63, lat 12..42)
zoom_poly = [(25,42),(30,41),(36,36),(44,38),(48,30),(50,26),(55,24),(58,23),(61,25),(63,25),(63,12),(55,12),(48,14),(44,12),(43,12),(39,20),(35,28),(34,31),(30,36),(27,37),(25,38)]
pts = [proj(lon, lat, zx, my, zoom_w, mh, 25, 63, 42, 12) for lon, lat in zoom_poly]
d.polygon(pts, fill=MAPLAND, outline=(120, 110, 88))
# Mediterranean hint
d.text((zx + 6 * S, my + 6 * S), "Mediterranean", font=F(SERIF_I, 8.5), fill=(90, 110, 130))
ZPINS = [(1, 33.0, 30.6, "Gaza", -32, 8), (3, 35.6, 32.4, "Jerusalem", 11, -4), (2, 56.5, 26.5, "Hormuz", 11, -10),
         (7, 54.6, 24.5, "Abu Dhabi", -52, 8), (19, 51.5, 25.3, "Doha", -34, -12), (9, 33.0, 35.2, "Cyprus", 11, -6)]
for n, lon, lat, lab, dx, dy in ZPINS:
    x, y = proj(lon, lat, zx, my, zoom_w, mh, 25, 63, 42, 12)
    r = 8 * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=1 * S)
    t = str(n)
    tw = d.textlength(t, font=pin_f)
    d.text((x - tw / 2, y - 4.5 * S), t, font=pin_f, fill=(255, 255, 255))
    d.text((x + dx * S, y + dy * S), lab, font=F(SANS_B, 9), fill=INK)
d.text((zx + 6 * S, my + mh - 15 * S), "Schematic map — not to scale", font=F(SERIF_I, 8.5), fill=MUTED)

# ---------- cards (horizontal: image left, text right) ----------
def num_badge(x, y, n, r=11):
    d.ellipse([x, y, x + 2 * r * S, y + 2 * r * S], fill=RED)
    f = F(SANS_B, 12)
    t = str(n)
    tw = d.textlength(t, font=f)
    d.text((x + r * S - tw / 2, y + r * S - 7 * S), t, font=f, fill=(255, 255, 255))

def tag_chip(x, y, tag):
    f = F(SANS_B, 7.5)
    tw = d.textlength(tag, font=f)
    d.rounded_rectangle([x, y, x + tw + 10 * S, y + 13 * S], radius=4 * S, fill=TAGCOL[tag])
    d.text((x + 5 * S, y + 2 * S), tag, font=f, fill=(255, 255, 255))
    return tw + 10 * S

def card(x, y, w, h, n, region, head, body, src, tag, pic=None, pic_region=None, why=None, big=None):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2 * S)
    num_badge(x + 6 * S, y + 6 * S, n)
    d.text((x + 32 * S, y + 7 * S), region, font=F(SANS_B, 9), fill=RED)
    tag_chip(x + w - (d.textlength(tag, font=F(SANS_B, 7.5)) + 10 * S) - 6 * S, y + 6 * S, tag)
    tx = x + 8 * S
    tw_ = w - 16 * S
    if pic is not None:
        pw_ = int(w * 0.40)
        im = contain_region(pic, pic_region, pw_, h - 34 * S) if pic_region else contain_blur(pic, pw_, h - 34 * S)
        img.paste(im, (x + 6 * S, y + 27 * S))
        d.rectangle([x + 6 * S, y + 27 * S, x + 6 * S + pw_, y + h - 7 * S], outline=INK, width=1 * S)
        tx = x + 12 * S + pw_
        tw_ = w - pw_ - 20 * S
    ty = y + 26 * S
    if big is not None:
        d.text((tx, ty), big, font=F(SERIF_B, 26), fill=NAVY)
        ty += 30 * S
    hf = F(SERIF_B, 12.5)
    for ln in wrap(d, head, hf, tw_)[:2]:
        d.text((tx, ty), ln, font=hf, fill=INK)
        ty += 14.5 * S
    bf = F(SANS, 9.0)
    for ln in wrap(d, body, bf, tw_)[:3]:
        d.text((tx, ty), ln, font=bf, fill=BODY)
        ty += 10.5 * S
    if why:
        wf = F(SANS, 8.5)
        for ln in wrap(d, "WHY IT MATTERS: " + why, wf, tw_)[:2]:
            d.text((tx, ty), ln, font=wf, fill=NAVY)
            ty += 10 * S
    d.text((tx, y + h - 14 * S), src, font=F(SERIF_I, 8.5), fill=MUTED)
    return ty

cy = 240 * S
rw = (CW - 16 * S) // 3
card(M, cy, rw, 126 * S, 1, "MIDDLE EAST · GAZA", "Israel kills Hamas military chief",
     "Overnight Gaza City strike kills Nafez Sbeih; Hamas confirms. Medics: 6 dead incl. 2 children.",
     "[Reuters · AP]", "CONFIRMED", pic=GAZA_P,
     why="Fifth Hamas commander killed since Oct 2023; tests the ceasefire.")
card(M + rw + 8 * S, cy, rw, 126 * S, 2, "GULF · HORMUZ", "Iran says 5 tankers hit",
     "UKMTO reports vessels struck off Fujairah. US probes possible friendly fire in Fri F-16 downing; pilot rescued by drone boat.",
     "[Reuters · AP · AFP]", "CLAIM", pic=hero,
     why="A fifth of world oil sails through this strait.")
ex = M + 2 * (rw + 8 * S)
card(ex, cy, rw, 126 * S, 3, "MIDDLE EAST · ISRAEL", "Eisenkot races midnight deadline",
     "Gains 6 MKs from Bennett's party, still short of 61.",
     "[Reuters · AP]", "REPORTED",
     why="Decides whether Netanyahu stays or falls.")
bx = ex + 10 * S
byy = cy + 84 * S
for lab, val, col in [("Netanyahu bloc", 53, RED), ("Eisenkot bloc", 48, NAVY), ("Arab parties", 19, MUTED)]:
    d.text((bx, byy), lab, font=F(SANS, 7.8), fill=BODY)
    d.rectangle([bx + 76 * S, byy + 1 * S, bx + 76 * S + val * 2.1 * S, byy + 8 * S], fill=col)
    d.text((bx + 80 * S + val * 2.1 * S, byy), str(val), font=F(SANS_B, 7.8), fill=INK)
    byy += 9.0 * S

cy2 = cy + 132 * S
rw4 = (CW - 24 * S) // 4
card(M, cy2, rw4, 104 * S, 4, "WAR IN UKRAINE", "12 killed in Russian strikes",
     "Kaniv dam targeted; toll rises to 12. EU said Sat strikes could amount to war crimes.",
     "[Inshorts · Euronews]", "REPORTED",
     why="Dam strikes threaten power + flood risk.")
card(M + rw4 + 8 * S, cy2, rw4, 104 * S, 5, "AFRICA · THE GAMBIA", "Barrow leads marble count",
     "39.8% vs Darboe 34.3% at 72.5% reporting (14:03 GMT). Final due tonight.",
     "[IEC via Alkamba Times]", "REPORTED", pic=panels[2], pic_region=(0, 25, 420, 556))
card(M + 2 * (rw4 + 8 * S), cy2, rw4, 104 * S, 6, "SOUTH ASIA · PAKISTAN", "Mine camp stormed; 8 hostages killed",
     "Reko Diq attack Fri night–Sat, reported Sun. All 7 attackers killed; Barrick halts work.",
     "[AP]", "CONFIRMED", pic=panels[0], pic_region=(0, 110, 420, 556))
card(M + 3 * (rw4 + 8 * S), cy2, rw4, 104 * S, 7, "SPORT · F1 FINALE", "Verstappen steals finale",
     "Passes Piastri on penultimate lap to win; Antonelli 3rd.",
     "[Crash.net · PlanetF1]", "REPORTED", pic=F1_P)

cy3 = cy2 + 110 * S
rw5 = (CW - 32 * S) // 5
card(M, cy3, rw5, 92 * S, 8, "SPORT · CHESS", "Gukesh must win Game 10",
     "Sindarov leads 5.5–3.5.",
     "[FIDE · Chess.com]", "SCHEDULED", pic=CHESS_P)
card(M + rw5 + 8 * S, cy3, rw5, 92 * S, 9, "EUROPE · CYPRUS", "Cyprus votes twice in a day",
     "227,642 voters · 998 boxes · 50 seats.",
     "[YSK via Anadolu]", "OFFICIAL", pic=CYPRUS_P)
card(M + 2 * (rw5 + 8 * S), cy3, rw5, 92 * S, 10, "ASIA · LADAKH", "Congress sweeps hill councils",
     "50 seats in Sunday count; BJP 20. Turnout 71.85% Fri.",
     "[Daily Jagran]", "REPORTED")
card(M + 3 * (rw5 + 8 * S), cy3, rw5, 92 * S, 11, "MARKETS · WALL ST", "23-hour trading starts tonight",
     "NYSE Arca + Nasdaq overnight session opens Mon 02:00 UTC.",
     "[NYSE · WSJ]", "OFFICIAL")
card(M + 4 * (rw5 + 8 * S), cy3, rw5, 92 * S, 12, "ASIA · S. CHINA SEA", "US condemns water-cannon clash",
     "China fired water cannon at Philippine ship Sat; Manila condemns.",
     "[Reuters]", "OFFICIAL")

# ---------- pictured strip + briefs header ----------
py = cy3 + 98 * S
d.rectangle([M, py, W - M, py + 2.5 * S], fill=INK)
d.text((M, py + 6 * S), "NUMBERED BRIEFS 13–44", font=F(SANS_B, 11), fill=NAVY)
d.text((M, py + 21 * S), "PICTURED:", font=F(SANS_B, 8.5), fill=RED)
thumbs = [(13, mh370, 0.66), (14, panels[3], 0.50), (15, AZORES, 0.62), (16, BONDI, 0.60), (17, CANADA, 0.32), (18, SENKAKU, 0.48)]
tw = 92 * S
for i, (n, pic, fy) in enumerate(thumbs):
    tx = int(M + 62 * S + i * (CW - 62 * S - tw) / 5)
    img.paste(cover(pic, tw, 26 * S, fy), (tx, py + 16 * S))
    d.rectangle([tx, py + 16 * S, tx + tw, py + 42 * S], outline=INK, width=1 * S)
    d.ellipse([tx + 2 * S, py + 18 * S, tx + 16 * S, py + 32 * S], fill=RED)
    t = str(n)
    d.text((tx + 9 * S - d.textlength(t, font=F(SANS_B, 8)) / 2, py + 20 * S), t, font=F(SANS_B, 8), fill=(255, 255, 255))
bh = "one line each · source + confidence tagged"
d.text((M + 196 * S, py + 7 * S), bh, font=F(SANS, 9.5), fill=MUTED)

# ---------- numbered briefs 13..44 ----------
briefs = [
    (13, "MH370", "Search resumes today; Ocean Infinity returns 12 years on", "Reuters", "REPORTED"),
    (14, "MARKETS", "Nasdaq −2.37% Fri; Brent $91.63; BTC ~$43,800 Sun", "AP", "REPORTED"),
    (15, "PORTUGAL", "Azores flash floods injure 5+, displace dozens", "Al Jazeera", "REPORTED"),
    (16, "AUSTRALIA", "Thousands gather at Bondi for shooting anniversary", "BBC", "REPORTED"),
    (17, "SPORT", "Canada women beat Jamaica 3–1 for CONCACAF crown (Sat)", "AP", "REPORTED"),
    (18, "CHINA–JAPAN", "Coast guard expels Japanese boat near Senkaku/Diaoyu", "Reuters", "REPORTED"),
    (19, "QATAR", "Doha Forum closes: mediation-protection declaration adopted", "QNA", "OFFICIAL"),
    (20, "AUSTRALIA", "Heatwave: 45°C Birdsville, 47°C Maree forecast; fire danger extreme", "BoM", "OFFICIAL"),
    (21, "LEBANON", "President Aoun urges de-escalation after protest days", "Reuters", "REPORTED"),
    (22, "SYRIA", "Aleppo to draw up to 500 MW from Turkish grid", "Reuters", "REPORTED"),
    (23, "YEMEN", "Houthis threaten Aramco HQ and Riyadh tower", "Al Jazeera", "CLAIM"),
    (24, "TÜRKIYE", "Ankara condemns Reko Diq attack, pledges solidarity", "TRT World", "OFFICIAL"),
    (25, "CONGO", "2 Ebola-supply workers killed in attack, WHO chief says", "Reuters", "REPORTED"),
    (26, "DRC", "Fighting nears Uvira a year after Rwanda peace deal", "Horizon", "REPORTED"),
    (27, "SENEGAL", "President visits families after Bargny boat tragedy", "Horizon", "REPORTED"),
    (28, "RUSSIA", "484 drones head for Moscow region; 91 downed near capital", "TASS", "CLAIM"),
    (29, "UKRAINE", "General Staff: Russian losses reach 1,670,117", "Kyiv Indep.", "CLAIM"),
    (30, "CIA", "Putin unlikely to weigh peace deal before spring — Ratcliffe", "Guardian", "REPORTED"),
    (31, "EU", "Russian strikes could amount to war crimes, EU says (Sat)", "Euronews", "OFFICIAL"),
    (32, "DIPLOMACY", "Europe urges Russia to set talks date; Kremlin balks", "Observer", "REPORTED"),
    (33, "FRANCE", "Paris to halve tourist visas for Russians in 2027", "Horizon", "REPORTED"),
    (34, "CHANNEL", "Three migrants dead in two days in crossing attempts", "Horizon", "REPORTED"),
    (35, "INDIA", "New Delhi rejects Pakistan 'proxy' claim over mine attack", "The Hindu", "REPORTED"),
    (36, "NORTH KOREA", "Kim's China visit 'historic', state media says Sunday", "Reuters", "CLAIM"),
    (37, "SRI LANKA", "120 arrested in scam-centre raid, police announce Sunday", "AFP", "REPORTED"),
    (38, "INDONESIA", "East Java market collapse kills 3 before dawn Sunday", "AP", "REPORTED"),
    (39, "INDONESIA", "Papua violence toll rises to 62, police say", "Horizon", "REPORTED"),
    (40, "SPACE", "US admiral warns China's orbital weapon test lifts veil on space warfare (Sat)", "Reuters", "REPORTED"),
    (41, "TECH", "Meta: under-16 social ban hit 1.5m teen accounts in year one", "Meta", "CLAIM"),
    (42, "USA", "Sen. Schumer to retire in 2028, tells NYT Sunday", "Reuters", "REPORTED"),
    (43, "ECUADOR", "Floods and landslides kill 1, leave 3 missing", "Al Jazeera", "REPORTED"),
    (44, "NEW YORK", "Thousands march for chef Liang Jie Cai, killed in subway attack", "AP", "REPORTED"),
]
grid_top = py + 52 * S
grid_bottom = 884 * S
cols = [briefs[0:11], briefs[11:22], briefs[22:32]]
col_gap = 18 * S
col_w = (CW - 2 * col_gap) // 3
zone_h = grid_bottom - grid_top

def brief_lines(n, lead, text, src, tag, bf, lf):
    head = f"{n} {lead} — "
    units = [(head, lf, RED)]
    for w in text.split():
        units.append((w + " ", bf, BODY))
    units.append((f"[{src}] ", F(SANS_B, 8.2), MUTED))
    units.append((tag, F(SANS_B, 8.2), TAGCOL[tag]))
    lines, cur, cur_w = [], [], 0
    for txt, fnt, col in units:
        w = d.textlength(txt, font=fnt)
        if cur and cur_w + w > col_w:
            lines.append(cur); cur, cur_w = [], 0
        cur.append((txt, fnt, col)); cur_w += w
    if cur:
        lines.append(cur)
    return lines

chosen = None
for fs, lh in [(9.3, 10.2), (9.0, 9.8), (8.7, 9.4), (8.4, 9.0)]:
    bf, lf = F(SANS, fs), F(SANS_B, fs)
    LH = lh * S
    heights = []
    all_lines = []
    for col in cols:
        tot = 0
        cl = []
        for n, lead, text, src, tag in col:
            lines = brief_lines(n, lead, text, src, tag, bf, lf)
            cl.append(lines)
            tot += len(lines) * LH + 2.2 * S
        heights.append(tot)
        all_lines.append(cl)
    if max(heights) <= zone_h:
        chosen = (bf, lf, LH, all_lines, heights)
        break
assert chosen is not None, f"briefs overflow: heights={[round(h/S,1) for h in heights]} zone={zone_h/S}"
bf, lf, LH, all_lines, heights = chosen
print("brief font/LH:", bf.size / S, LH / S, "col heights:", [round(h / S, 1) for h in heights], "zone:", zone_h / S)
target_h = max(heights)
for ci, cl in enumerate(all_lines):
    x = M + ci * (col_w + col_gap)
    slack = target_h - heights[ci]
    extra = min(2.0 * S, slack / max(1, len(cl))) if slack > 0 else 0
    y = grid_top
    for lines in cl:
        for line in lines:
            lx = x
            for txt, fnt, col in line:
                d.text((lx, y), txt, font=fnt, fill=col)
                lx += d.textlength(txt, font=fnt)
            y += LH
        y += 2.2 * S + extra
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, grid_bottom], fill=RULE, width=1 * S)
d.rectangle([M, grid_bottom, W - M, grid_bottom + 2 * S], fill=RULE)

# ---------- DATE CHECK ----------
dc_y = 890 * S
d.rectangle([M, dc_y, W - M, dc_y + 34 * S], outline=RED, width=2 * S)
note = ("F-16 downed Fri 4 Dec — probe ongoing, not a Sunday event · Reko Diq attack Fri night–Sat, reported Sun · "
        "SCS water-cannon incident Sat, US condemnation Sun · Ladakh voted Fri, counted Sun · Canada final + F1 pole Sat, race Sun · "
        "Markets = Friday closes · Gaza 103,630-tent claim excluded (2 Dec storm; 20,000+ tents) · Fujian tunnel fire + US jobs report (4 Dec) excluded.")
dc_f = F(SANS_B, 10.5)
d.text((M + 10 * S, dc_y + 4 * S), "DATE CHECK", font=dc_f, fill=RED)
dcw = d.textlength("DATE CHECK  ", font=dc_f)
nlines = wrap(d, note, F(SANS, 9.0), CW - 20 * S - dcw)
ny = dc_y + 4 * S
d.text((M + 10 * S + dcw, ny), nlines[0], font=F(SANS, 9.0), fill=BODY)
for ln in nlines[1:]:
    ny += 10.5 * S
    d.text((M + 10 * S, ny), ln, font=F(SANS, 9.0), fill=BODY)

# ---------- timeline + ticker ----------
foot_y = 928 * S
d.rectangle([M, foot_y, W - M, 1016 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SUNDAY TIMELINE (UTC)", font=F(SANS_B, 10.5), fill=GOLD)
items = ["07:54 IDF: Hamas chief killed", "10:46 Ebola workers killed", "14:00 Chess Game 10",
         "14:03 Gambia 72.5% in", "14:29 Verstappen wins F1", "16:00 Cyprus polls close",
         "22:00 Eisenkot deadline", "Mon 02:00 Wall St 23/5 opens"]
itf = F(SANS, 9.3)
widths = [d.textlength(t, font=itf) for t in items]
dot_w = d.textlength(" · ", font=itf)
avail = CW - 24 * S
gap = (avail - sum(widths) - dot_w * (len(items) - 1)) / max(1, len(items) - 1)
tx = M + 12 * S
for i, t in enumerate(items):
    d.text((tx, foot_y + 20 * S), t, font=itf, fill=(240, 238, 232))
    tx += widths[i]
    if i < len(items) - 1:
        d.text((tx, foot_y + 20 * S), " · ", font=itf, fill=(240, 238, 232))
        tx += dot_w + gap
tick_lines = [
    "ALSO TODAY 45–48: BOJ signals 1.5% rate hike for Dec 17–18 [Kyodo] · Barcelona 4–1 Celta Vigo (Sat) [Reuters] · Fort Hood shooter executed,",
    "first US military execution since 1961 (Sat) [US Army] · UNESCO adds India to henna heritage list (Dec 3) [PIB] · Illustrations AI-generated; map schematic.",
]
ty = foot_y + 36 * S
for ln in tick_lines:
    d.text((M + 12 * S, ty), ln, font=F(SANS, 9.3), fill=(240, 238, 232))
    ty += 12 * S
d.text((M + 12 * S, ty + 2 * S), "THE SUNDAY LEDGER · 48 dated stories · 6 continents · 13 pictured scenes · sources on every story", font=F(SANS_B, 9), fill=GOLD)

out = img.resize((1024, 1024), Image.LANCZOS)
out = out.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
out.save(OUT, optimize=True)
print("saved", OUT)
