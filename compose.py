#!/usr/bin/env python3
"""Compose entry v5 (hybrid): user-chosen front-page design + winner traits.

Layout: compact masthead with stat line, HORMUZ ON EDGE headline with
fact-checked subhead, hero ~26% height, 4 story cards, then a WORLD
BRIEFS grid (3 columns, region headers with counts, source tag per line,
small thumbnails), DATE CHECK box, UTC timeline + ticker footer.

Fact-check (print-safe claims only):
- Subhead attributes tanker count to Iran/IRGC; F-16 downed Fri 4 Dec,
  probe ongoing (see DATE CHECK box).
- Pakistan: 8 hostages killed, all 7 attackers killed, Barrick halts work
  (attack 4-5 Dec, reported 6 Dec).
- MH370 search resumes Sun 6 Dec (Reuters) - true Dec 6.
- Gambia voted Sat 5 Dec; counting Sun, result due today.
- Markets: Nasdaq -2.37% Friday close; Brent $91.63; BTC ~$43,800 Sun.
- Ticker dates labelled: Barcelona (Sat), Hasan execution (Sat),
  UNESCO henna (Dec 3). Gaza 103,630-tent figure dropped (2 Dec storm;
  20,000+ tents) - mentioned only in DATE CHECK box.
- Fujian tunnel fire (4 Dec) and US jobs report (4 Dec) excluded.

People rule: no text overlaid on images; hero keeps pilot + rescue boat,
Gambia card keeps voters' faces; captions in bands below pictures.
"""
from PIL import Image, ImageDraw, ImageFont

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-hormuz-hero-0-f404a244-f68e-4c3d-b9f5-9dfdb083a2ef.png"
MONT = f"{BASE}/assets/media-generation-day-montage-0-cfc0af9d-72b1-44c9-890b-35c5457f69e2.png"
MH370 = f"{BASE}/assets/media-generation-mh370-panel-0-306b9005-ab5e-43ec-b976-d61bfd805238.png"
OUT = f"{BASE}/entry.png"

S = 2
W = H = 1024 * S
PAPER = (247, 242, 231)
INK = (18, 18, 20)
RED = (178, 24, 32)
NAVY = (16, 42, 84)
MUTED = (96, 92, 82)
BODY = (38, 36, 32)
GOLD = (255, 196, 64)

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
M = 28 * S
CW = W - 2 * M

hero = Image.open(HERO).convert("RGB")
mont = Image.open(MONT).convert("RGB")
mh370 = Image.open(MH370).convert("RGB")
mw_, mh_ = mont.size
pw = mw_ // 4
panels = [mont.crop((i * pw + 10, 10, (i + 1) * pw - 10, mh_ - 10)) for i in range(4)]

# ---------- masthead (compact) ----------
d.rectangle([M, 12 * S, W - M, 16 * S], fill=INK)
d.rectangle([M, 19 * S, W - M, 21 * S], fill=INK)
mast = F(SERIF_B, 34)
d.text((M, 26 * S), "THE SUNDAY LEDGER", font=mast, fill=INK)
stat = "28 dated stories · 6 regions · 11 pictured · every story sourced"
sf = F(SANS_B, 12.5)
d.text((W - M - d.textlength(stat, font=sf), 38 * S), stat, font=sf, fill=RED)
d.text((M, 66 * S), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 12), fill=RED)
dt = "SUNDAY · 6 DECEMBER 2026"
df = F(SANS_B, 12)
d.text((W - M - d.textlength(dt, font=df), 66 * S), dt, font=df, fill=INK)
d.rectangle([M, 82 * S, W - M, 85 * S], fill=INK)

# ---------- headline + fact-checked subhead ----------
head_f = F(SERIF_B, 56)
d.text((M, 90 * S), "HORMUZ", font=head_f, fill=INK)
w1 = d.textlength("HORMUZ ", font=head_f)
d.text((M + w1, 90 * S), "ON EDGE", font=head_f, fill=RED)
sub = ("US probes possible friendly fire in F-16 downing; pilot rescued by drone boat — "
       "Iran says 5 tankers hit, UKMTO reports vessels struck off Fujairah")
sy = 152 * S
for ln in wrap(d, sub, F(SERIF_B, 16), CW):
    d.text((M, sy), ln, font=F(SERIF_B, 16), fill=NAVY)
    sy += 19 * S

# ---------- hero (~26% height) ----------
hero_y, hero_h = 196 * S, 232 * S
img.paste(cover(hero, CW, hero_h, focus_y=0.82), (M, hero_y))
d.rectangle([M, hero_y, M + CW, hero_y + hero_h], outline=INK, width=2 * S)
cap_y = hero_y + hero_h + 5 * S
d.text((M, cap_y), "A tanker burns in the Strait of Hormuz as a pilot descends toward a rescue boat. Illustration",
       font=F(SERIF_I, 11.5), fill=MUTED)
src = "Sources: Reuters · AP · AFP"
sf2 = F(SERIF_I, 11.5)
d.text((W - M - d.textlength(src, font=sf2), cap_y), src, font=sf2, fill=MUTED)

# ---------- 4 cards ----------
cards = [
    (panels[0], 0.5, "PAKISTAN", "Mine camp stormed; 8 hostages killed",
     "Militants hit Reko Diq; all 7 attackers killed, Barrick halts work."),
    (mh370, 0.62, "ASIA", "MH370 search resumes",
     "Ocean Infinity returns to the Indian Ocean today, 12 years on. [Reuters]"),
    (panels[2], 0.30, "THE GAMBIA", "A presidency by marbles",
     "Gambia counts the drums; result due today."),
    (panels[3], 0.5, "MARKETS", "Nasdaq sinks 2.37% Friday",
     "Brent $91.63; Bitcoin ~$43,800 Sunday, down 27% in a week."),
]
cards_y = 452 * S
gap = 14 * S
card_w = (CW - 3 * gap) // 4
img_h = 96 * S
for i, (pic, fy, label, head, cap) in enumerate(cards):
    x = M + i * (card_w + gap)
    img.paste(cover(pic, card_w, img_h, focus_y=fy), (x, cards_y))
    d.rectangle([x, cards_y, x + card_w, cards_y + img_h], outline=INK, width=2 * S)
    ty = cards_y + img_h + 6 * S
    d.text((x, ty), label, font=F(SANS_B, 12), fill=RED)
    ty += 16 * S
    hf = F(SERIF_B, 16)
    for ln in wrap(d, head, hf, card_w):
        d.text((x, ty), ln, font=hf, fill=INK)
        ty += 18 * S
    for ln in wrap(d, cap, F(SANS, 11.5), card_w):
        d.text((x, ty), ln, font=F(SANS, 11.5), fill=BODY)
        ty += 13.5 * S

# ---------- WORLD BRIEFS ----------
briefs_top = 662 * S
d.rectangle([M, briefs_top - 22 * S, W - M, briefs_top - 19 * S], fill=INK)
d.text((M, briefs_top - 16 * S), "WORLD BRIEFS", font=F(SANS_B, 15), fill=NAVY)
bh = "one line each · source tagged · date-checked"
bhf = F(SANS, 11.5)
d.text((W - M - d.textlength(bh, font=bhf), briefs_top - 14 * S), bh, font=bhf, fill=MUTED)

# thumbnail strip (5 pictured thumbs)
thumbs = [cover(hero, 100 * S, 36 * S, focus_y=0.75), cover(hero, 100 * S, 36 * S, focus_y=0.9, focus_x=0.65),
          cover(panels[0], 100 * S, 36 * S, 0.5), cover(mh370, 100 * S, 36 * S, 0.6),
          cover(panels[2], 100 * S, 36 * S, 0.25), cover(panels[3], 100 * S, 36 * S, 0.5)]
tx = M
for t in thumbs:
    img.paste(t, (tx, briefs_top))
    d.rectangle([tx, briefs_top, tx + 100 * S, briefs_top + 36 * S], outline=INK, width=1 * S)
    tx += 100 * S + 8 * S
d.text((tx + 2 * S, briefs_top + 14 * S), "Hormuz · Reko Diq · MH370 · Gambia · Wall St", font=F(SERIF_I, 11), fill=MUTED)

grid_top = briefs_top + 42 * S
COLUMNS = [
    [("ASIA", [
        ("INDIA", "New Delhi rejects Pakistan 'proxy' claim over mine attack", "The Hindu"),
        ("NORTH KOREA", "Kim's China visit 'historic', state media says Sunday", "Reuters"),
        ("INDONESIA", "East Java market collapse kills 3 before dawn Sunday", "AP"),
        ("INDONESIA", "Papua violence toll rises to 62, police say", "Horizon"),
    ]), ("AFRICA", [
        ("SENEGAL", "President visits families after Bargny boat tragedy", "Horizon"),
        ("DRC", "Fighting nears Uvira a year after Rwanda peace deal", "Horizon"),
    ])],
    [("EUROPE", [
        ("UKRAINE", "Toll rises to 12 in Russian strikes; Kaniv dam targeted", "Inshorts"),
        ("RUSSIA", "484 drones head for Moscow region; 91 downed near capital", "TASS"),
        ("UKRAINE", "General Staff: Russian losses reach 1,670,117", "Kyiv Indep."),
        ("DIPLOMACY", "Europe urges Russia to set talks date; Kremlin balks", "Observer"),
        ("CIA", "Putin unlikely to weigh peace deal before spring — Ratcliffe", "Guardian"),
        ("FRANCE", "Paris to halve tourist visas for Russians in 2027", "Horizon"),
        ("CHANNEL", "Three migrants dead in two days in crossing attempts", "Horizon"),
    ])],
    [("MIDDLE EAST", [
        ("GAZA", "Israel says strike killed Hamas military chief Sabih overnight", "BBC"),
        ("ISRAEL", "Eisenkot races Sunday-midnight deadline to form government", "France 24"),
        ("YEMEN", "Houthis threaten Aramco HQ and Riyadh tower", "Al Jazeera"),
    ]), ("AMERICAS & OCEANIA", [
        ("NEW YORK", "Thousands march for chef Liang Jie Cai, killed in subway attack", "AP"),
        ("ECUADOR", "Floods and landslides kill 1, leave 3 missing", "Al Jazeera"),
        ("AUSTRALIA", "Surfer killed by shark off Narooma, NSW, on Sunday", "Horizon"),
    ])],
]

col_gap = 16 * S
col_w = (CW - 2 * col_gap) // 3
reg_f = F(SANS_B, 12.5)
story_f = F(SANS, 10)
lead_f = F(SANS_B, 10)
src_f = F(SANS_B, 9)
LH = int(11 * S)

for ci, regions in enumerate(COLUMNS):
    x = M + ci * (col_w + col_gap)
    y = grid_top
    for name, stories in regions:
        d.rectangle([x, y, x + col_w, y + 19 * S], fill=NAVY)
        d.text((x + 7 * S, y + 3.5 * S), f"{name} · {len(stories)}", font=reg_f, fill=(255, 255, 255))
        y += 23 * S
        for lead_in, text, src in stories:
            li = f"{lead_in} — "
            full = li + text
            lines = wrap(d, full, story_f, col_w)
            d.text((x, y), li, font=lead_f, fill=RED)
            liw = d.textlength(li, font=lead_f)
            first_rest = lines[0][len(li):] if lines[0].startswith(li) else lines[0]
            d.text((x + liw, y), first_rest, font=story_f, fill=BODY)
            y += LH
            for ln in lines[1:]:
                d.text((x, y), ln, font=story_f, fill=BODY)
                y += LH
            last = lines[-1]
            lw = d.textlength(last, font=story_f)
            tag = f"[{src}]"
            if lw + d.textlength(" " + tag, font=src_f) <= col_w:
                d.text((x + lw + 3 * S, y - LH + 1.5 * S), tag, font=src_f, fill=MUTED)
            else:
                d.text((x, y), tag, font=src_f, fill=MUTED)
                y += 10 * S
            y += 2.5 * S
        y += 4 * S
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, 942 * S], fill=(200, 194, 178), width=1 * S)


# ---------- DATE CHECK strip (full width, border fully visible) ----------
dc_y = 900 * S
d.rectangle([M, dc_y, W - M, dc_y + 46 * S], outline=RED, width=2 * S)
d.text((M + 10 * S, dc_y + 5 * S), "DATE CHECK", font=F(SANS_B, 11), fill=RED)
note = ("F-16 downed Fri 4 Dec, probe ongoing · Reko Diq attack 4–5 Dec, reported 6 Dec · Gambia voted Sat, counting Sun · "
        "Fujian tunnel fire (4 Dec), US jobs report (4 Dec) and Gaza 103,630-tent claim (2 Dec storm; 20,000+ tents) excluded.")
ny = dc_y + 19 * S
for ln in wrap(d, note, F(SANS, 10), CW - 20 * S):
    d.text((M + 10 * S, ny), ln, font=F(SANS, 10), fill=BODY)
    ny += 11.5 * S

# ---------- footer: UTC timeline + ticker ----------
foot_y = 948 * S
d.rectangle([M, foot_y, W - M, 1014 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SUNDAY TIMELINE", font=F(SANS_B, 11), fill=GOLD)
tl = "06:26 UTC Ukraine toll update · Sunday MH370 search resumes · Sunday Gambia counting · 21:00 New York Nasdaq 23-hour era begins"
d.text((M + 12 * S, foot_y + 20 * S), tl, font=F(SANS, 11), fill=(240, 238, 232))
tick = ("ALSO TODAY: BOJ signals 1.5% rate hike for Dec 17–18 · Barcelona 4–1 Celta Vigo (Sat) · "
        "Fort Hood shooter executed, first US military execution since 1961 (Sat) · UNESCO adds India to henna heritage list (Dec 3)")
ty = foot_y + 36 * S
for ln in wrap(d, tick, F(SANS, 11), CW - 24 * S):
    d.text((M + 12 * S, ty), ln, font=F(SANS, 11), fill=(240, 238, 232))
    ty += 13 * S

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save(OUT, optimize=True)
print("saved", OUT)
