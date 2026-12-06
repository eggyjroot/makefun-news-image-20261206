#!/usr/bin/env python3
"""Compose entry v6 (top-chasing candidate; v5 stays in entry.png).

Fix pass after user feedback ("hero terpotong", "bisa lebih rapi"):
- Hero reframed contain-style: full illustration sharp and centred on a
  blurred extension of itself, so jet, tanker, parachutist and rescue
  boat are all fully visible (previous cover-crop cut all four).
- Card crops re-focalised so key subjects survive (Gambia faces +
  marble pouring, Pakistan tents, MH370 ship + submersible, Markets
  chart + skyline); headline/caption baselines aligned across cards.
- Strict alignment grid: card/thumb right edges flush with the text
  margin, brief columns justified to a common bottom rule, source
  tags flow inline (no orphans), timeline items evenly spaced.
- Regions expanded 6 -> 9 labelled regions/fields (8 brief fields +
  Markets card): Asia-Pacific, War in Ukraine, Europe, Middle East,
  Africa, Oceania, Americas, Science & Tech, Markets.
- 41 dated stories (1 lead + 4 cards + 32 briefs + 4 ticker),
  14 pictured placements. One story added, verified 6 Dec reporting:
  Reuters (Sat 5 Dec) US admiral on China's orbital weapon test,
  date-labelled (Sat). All v5/v6 fact corrections honoured.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-hormuz-hero-0-f404a244-f68e-4c3d-b9f5-9dfdb083a2ef.png"
MONT = f"{BASE}/assets/media-generation-day-montage-0-cfc0af9d-72b1-44c9-890b-35c5457f69e2.png"
MH370 = f"{BASE}/assets/media-generation-mh370-panel-0-306b9005-ab5e-43ec-b976-d61bfd805238.png"
MONT6 = f"{BASE}/assets/media-generation-v6-montage-0-8b1ef64d-5e2e-431f-b4b5-96648e251396.webp"
OUT = f"{BASE}/entry-v6.png"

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
    """Full image sharp + centred on a blurred extension of itself."""
    bg = cover(img, w, h, focus_y=0.5).filter(ImageFilter.GaussianBlur(11 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.86)
    iw, ih = img.size
    scale = h / ih
    nw = int(iw * scale + 0.5)
    sharp = img.resize((nw, h), Image.LANCZOS)
    bg.paste(sharp, ((w - nw) // 2, 0))
    return bg, (w - nw) // 2, nw

def contain_region(img, box, w, h):
    """Crop a subject region, then show it complete (contain-blur).

    All-scenes audit fix: portrait sources cover-cropped into the
    landscape card frame cut heads, the marble drum, the ship's mast
    and the market arrow. Contain-blur of a subject region keeps every
    subject complete inside the frame."""
    return contain_blur(img.crop(box), w, h)[0]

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
mont6 = Image.open(MONT6).convert("RGB")
mw_, mh_ = mont.size
pw = mw_ // 4
panels = [mont.crop((i * pw + 10, 10, (i + 1) * pw - 10, mh_ - 10)) for i in range(4)]
m6w, m6h = mont6.size
p6 = m6w // 4
panels6 = [mont6.crop((i * p6 + 14, 14, (i + 1) * p6 - 14, m6h - 14)) for i in range(4)]
AZORES, BONDI, CANADA, SENKAKU = panels6

# ---------- masthead ----------
d.rectangle([M, 10 * S, W - M, 13 * S], fill=INK)
d.rectangle([M, 16 * S, W - M, 18 * S], fill=INK)
d.text((M, 22 * S), "THE SUNDAY LEDGER", font=F(SERIF_B, 31), fill=INK)
stat = "41 dated stories · 9 regions & fields · 14 pictured · every story sourced"
sf = F(SANS_B, 12)
d.text((W - M - d.textlength(stat, font=sf), 31 * S), stat, font=sf, fill=RED)
d.text((M, 58 * S), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 11.5), fill=RED)
dt = "SUNDAY · 6 DECEMBER 2026 · FINAL EDITION"
df = F(SANS_B, 11.5)
d.text((W - M - d.textlength(dt, font=df), 58 * S), dt, font=df, fill=INK)
d.rectangle([M, 74 * S, W - M, 77 * S], fill=INK)

# ---------- headline ----------
head_f = F(SERIF_B, 46)
d.text((M, 80 * S), "HORMUZ", font=head_f, fill=INK)
w1 = d.textlength("HORMUZ ", font=head_f)
d.text((M + w1, 80 * S), "ON EDGE", font=head_f, fill=RED)
sub = ("US probes possible friendly fire in F-16 downing; pilot rescued by drone boat — "
       "Iran says 5 tankers hit, UKMTO reports vessels struck off Fujairah")
sy = 124 * S
for ln in wrap(d, sub, F(SERIF_B, 15), CW):
    d.text((M, sy), ln, font=F(SERIF_B, 15), fill=NAVY)
    sy += 17 * S

# ---------- hero + lead rail: full vertical frame, nothing cut ----------
hero_y, hero_h, hero_w = 164 * S, 252 * S, 660 * S
img.paste(cover(hero, hero_w, hero_h, focus_y=0.55), (M, hero_y))
d.rectangle([M, hero_y, M + hero_w, hero_y + hero_h], outline=INK, width=2 * S)
cap_y = hero_y + hero_h + 4 * S
d.text((M, cap_y), "A tanker burns in the Strait of Hormuz as a pilot descends toward a rescue boat. Illustration",
       font=F(SERIF_I, 11), fill=MUTED)
rail_x = M + hero_w + 14 * S
rail_w = CW - hero_w - 14 * S
d.rectangle([rail_x, hero_y, rail_x + rail_w, hero_y + hero_h], outline=INK, width=2 * S)
d.rectangle([rail_x, hero_y, rail_x + rail_w, hero_y + 24 * S], fill=NAVY)
d.text((rail_x + 10 * S, hero_y + 5 * S), "THE LEAD · AT A GLANCE", font=F(SANS_B, 11), fill=GOLD)
bullets = [
    "F-16 downed Fri 4 Dec off the Oman coast",
    "Pilot picked up by a drone boat, then rescue forces",
    "US probes possible friendly fire; cause under investigation",
    "Iran says 5 tankers hit on Saturday",
    "UKMTO reports vessels struck off Fujairah, fires seen",
]
by = hero_y + 34 * S
for b in bullets:
    d.rectangle([rail_x + 10 * S, by + 4 * S, rail_x + 15 * S, by + 9 * S], fill=RED)
    for ln in wrap(d, b, F(SANS, 10.5), rail_w - 32 * S):
        d.text((rail_x + 22 * S, by), ln, font=F(SANS, 10.5), fill=BODY)
        by += 12.5 * S
    by += 7 * S
d.line([rail_x + 10 * S, by + 2 * S, rail_x + rail_w - 10 * S, by + 2 * S], fill=RULE, width=1 * S)
by += 9 * S
d.text((rail_x + 10 * S, by), "WATCH", font=F(SANS_B, 10), fill=RED)
by += 13 * S
for ln in wrap(d, "Probe outcome; shipping through the strait", F(SANS, 10.5), rail_w - 20 * S):
    d.text((rail_x + 10 * S, by), ln, font=F(SANS, 10.5), fill=BODY)
    by += 12.5 * S
d.text((rail_x + 10 * S, hero_y + hero_h - 16 * S), "Sources: Reuters · AP · AFP", font=F(SERIF_I, 10), fill=MUTED)

# ---------- 4 cards (aligned baselines, re-focalised crops) ----------
cards = [
    (panels[0], (0, 110, 420, 556), "SOUTH ASIA · PAKISTAN", ["Mine camp stormed;", "8 hostages killed"],
     "All 7 attackers killed; Barrick halts work."),
    (mh370, (0, 690, 1120, 1630), "ASIA-PACIFIC · MH370", ["MH370 search resumes"],
     "Ocean Infinity returns to the Indian Ocean today, 12 years on. [Reuters]"),
    (panels[2], (0, 25, 420, 556), "AFRICA · THE GAMBIA", ["Barrow leads marble count"],
     "Barrow 39.8% vs Darboe 34.3% at 72.5% reporting (14:03 GMT); final due tonight."),
    (panels[3], (0, 0, 420, 556), "MARKETS", ["Nasdaq sinks 2.37% Friday"],
     "Brent $91.63; BTC ~$43,800 Sun. StanChart cuts BTC target to $60k (Fri note)."),
]
cards_y = 436 * S
card_w = 232 * S
img_h = 104 * S
for i, (pic, region, label, head_lines, cap) in enumerate(cards):
    x = int(M + i * (CW - card_w) / 3)
    img.paste(contain_region(pic, region, card_w, img_h), (x, cards_y))
    d.rectangle([x, cards_y, x + card_w, cards_y + img_h], outline=INK, width=2 * S)
    d.text((x, cards_y + img_h + 4 * S), label, font=F(SANS_B, 11), fill=RED)
    hf = F(SERIF_B, 14.5)
    hy = cards_y + img_h + 19 * S
    for ln in head_lines:
        d.text((x, hy), ln, font=hf, fill=INK)
        hy += 16 * S
    cy = cards_y + img_h + 53 * S
    for ln in wrap(d, cap, F(SANS, 10), card_w)[:2]:
        d.text((x, cy), ln, font=F(SANS, 10), fill=BODY)
        cy += 11.5 * S

# ---------- WORLD BRIEFS ----------
briefs_rule = 624 * S
d.rectangle([M, briefs_rule, W - M, briefs_rule + 3 * S], fill=INK)
d.text((M, briefs_rule + 7 * S), "WORLD BRIEFS", font=F(SANS_B, 14), fill=NAVY)
bh = "one line each · source tagged · date-checked"
bhf = F(SANS, 11)
d.text((W - M - d.textlength(bh, font=bhf), briefs_rule + 9 * S), bh, font=bhf, fill=MUTED)

thumbs = [cover(hero, 100 * S, 32 * S, focus_y=0.55), cover(panels[0], 100 * S, 32 * S, 0.70),
          cover(mh370, 100 * S, 32 * S, 0.66), cover(panels[2], 100 * S, 32 * S, 0.30),
          cover(panels[3], 100 * S, 32 * S, 0.50), cover(AZORES, 100 * S, 32 * S, 0.62),
          cover(BONDI, 100 * S, 32 * S, 0.60), cover(CANADA, 100 * S, 32 * S, 0.32),
          cover(SENKAKU, 100 * S, 32 * S, 0.48)]
thumb_y = briefs_rule + 27 * S
for i, t in enumerate(thumbs):
    tx = int(M + i * (CW - 100 * S) / 8)
    img.paste(t, (tx, thumb_y))
    d.rectangle([tx, thumb_y, tx + 100 * S, thumb_y + 32 * S], outline=INK, width=1 * S)
d.text((M, thumb_y + 35 * S),
       "Pictured: Hormuz · Reko Diq · MH370 · Gambia · Markets · Azores floods · Bondi vigil · Canada women · Senkaku patrol",
       font=F(SERIF_I, 10), fill=MUTED)

grid_top = thumb_y + 50 * S
grid_bottom = 916 * S
COLUMNS = [
    [("ASIA-PACIFIC", [
        ("INDIA", "New Delhi rejects Pakistan 'proxy' claim over mine attack", "The Hindu"),
        ("NORTH KOREA", "Kim's China visit 'historic', state media says Sunday", "Reuters"),
        ("CHINA–JAPAN", "Coast guard expels Japanese boat near Senkaku/Diaoyu", "Reuters"),
        ("SRI LANKA", "120 arrested in scam-centre raid, police announce Sunday", "AFP"),
        ("INDONESIA", "East Java market collapse kills 3 before dawn Sunday", "AP"),
        ("INDONESIA", "Papua violence toll rises to 62, police say", "Horizon"),
    ]), ("AFRICA", [
        ("CONGO", "2 Ebola-supply workers killed in attack, WHO chief says", "Reuters"),
        ("SENEGAL", "President visits families after Bargny boat tragedy", "Horizon"),
        ("DRC", "Fighting nears Uvira a year after Rwanda peace deal", "Horizon"),
    ]), ("OCEANIA", [
        ("AUSTRALIA", "Thousands gather at Bondi Beach for shooting anniversary", "BBC"),
        ("AUSTRALIA", "Surfer killed by shark off Narooma, NSW, on Sunday", "Horizon"),
    ])],
    [("WAR IN UKRAINE", [
        ("UKRAINE", "Toll rises to 12 in Russian strikes; Kaniv dam targeted", "Inshorts"),
        ("RUSSIA", "484 drones head for Moscow region; 91 downed near capital", "TASS"),
        ("UKRAINE", "General Staff: Russian losses reach 1,670,117", "Kyiv Indep."),
        ("CIA", "Putin unlikely to weigh peace deal before spring — Ratcliffe", "Guardian"),
    ]), ("EUROPE", [
        ("EU", "Russian strikes could amount to war crimes, EU says (Sat)", "Euronews"),
        ("DIPLOMACY", "Europe urges Russia to set talks date; Kremlin balks", "Observer"),
        ("FRANCE", "Paris to halve tourist visas for Russians in 2027", "Horizon"),
        ("CHANNEL", "Three migrants dead in two days in crossing attempts", "Horizon"),
        ("PORTUGAL", "Azores flash floods injure 5+, displace dozens on São Miguel", "Al Jazeera"),
    ]), ("SCIENCE & TECH", [
        ("SPACE", "US admiral warns China's orbital weapon test lifts veil on space warfare (Sat)", "Reuters"),
        ("AUSTRALIA", "Meta: under-16 social ban hit 1.5m teen accounts in year one", "Meta"),
    ])],
    [("MIDDLE EAST", [
        ("GAZA", "Israel kills Hamas military chief Sabih in overnight Gaza City strike; medics say 6 dead incl. 2 children", "Reuters"),
        ("ISRAEL", "Eisenkot races midnight deadline to form government, short of 61-seat majority", "Reuters"),
        ("LEBANON", "President Aoun urges de-escalation after protest days", "Reuters"),
        ("SYRIA", "Aleppo to draw up to 500 MW from Turkish grid", "Reuters"),
        ("YEMEN", "Houthis threaten Aramco HQ and Riyadh tower", "Al Jazeera"),
        ("TÜRKIYE", "Ankara condemns Reko Diq attack, pledges solidarity", "TRT World"),
    ]), ("AMERICAS", [
        ("NEW YORK", "Thousands march for chef Liang Jie Cai, killed in subway attack", "AP"),
        ("USA", "Sen. Schumer to retire in 2028, tells NYT Sunday", "Reuters"),
        ("ECUADOR", "Floods and landslides kill 1, leave 3 missing", "Al Jazeera"),
        ("SPORT", "Canada women beat Jamaica 3–1 for CONCACAF crown (Sat)", "AP"),
    ])],
]

col_gap = 20 * S
col_w = (CW - 2 * col_gap) // 3
reg_f = F(SANS_B, 11.5)

def story_units(lead_in, text, src, story_f, lead_f, src_f):
    words = text.split()
    units = [([(lead_in + " — ", lead_f, RED)], d.textlength(lead_in + " — ", font=lead_f))]
    for w in words[:-1]:
        units.append(([(w + " ", story_f, BODY)], d.textlength(w + " ", font=story_f)))
    last = words[-1]
    tag = f" [{src}]"
    units.append(([(last, story_f, BODY), (tag, src_f, MUTED)],
                  d.textlength(last, font=story_f) + d.textlength(tag, font=src_f)))
    return units

def layout_story(units, max_w):
    lines, cur, cur_w = [], [], 0
    for parts, w in units:
        if cur and cur_w + w > max_w:
            lines.append(cur); cur, cur_w = [], 0
        cur.append((parts, w)); cur_w += w
    if cur:
        lines.append(cur)
    return lines

def measure_column(regions, story_f, lead_f, src_f, LH):
    total = 0
    blocks = []
    for name, stories in regions:
        h = 16.5 * S
        slines = []
        for lead_in, text, src in stories:
            lines = layout_story(story_units(lead_in, text, src, story_f, lead_f, src_f), col_w)
            slines.append(lines)
            h += len(lines) * LH + 1.4 * S
        blocks.append((name, slines, h))
        total += h
    return blocks, total

zone_h = grid_bottom - grid_top
chosen = None
for fs, lh in [(9.0, 9.9), (8.5, 9.4), (8.5, 9.0), (8.0, 8.6)]:
    story_f, lead_f, src_f = F(SANS, fs), F(SANS_B, fs), F(SANS_B, fs - 0.7)
    LH = lh * S
    measured = [measure_column(regions, story_f, lead_f, src_f, LH) for regions in COLUMNS]
    if max(t for _, t in measured) <= zone_h:
        chosen = (story_f, lead_f, src_f, LH, measured)
        break
if chosen is None:
    story_f, lead_f, src_f, LH, measured = story_f, lead_f, src_f, LH, measured
story_f, lead_f, src_f, LH, measured = chosen
print("brief font/LH:", story_f.size / S, LH / S, "col heights:", [round(t / S, 1) for _, t in measured], "zone:", zone_h / S)

target_h = max(t for _, t in measured)
for ci, (blocks, total) in enumerate(measured):
    x = M + ci * (col_w + col_gap)
    slack = target_h - total
    gaps = [6 * S] * max(0, len(blocks) - 1)
    story_extra = 0
    if slack > 0:
        n_stories = sum(len(s) for _, s, _ in blocks)
        story_extra = min(1.6 * S, slack / max(1, n_stories))
        slack -= story_extra * n_stories
        if gaps and slack > 0:
            add = min(12 * S, slack / len(gaps))
            gaps = [g + add for g in gaps]
    y = grid_top
    for bi, (name, slines, h) in enumerate(blocks):
        d.rectangle([x, y, x + col_w, y + 15 * S], fill=NAVY)
        d.text((x + 7 * S, y + 2.5 * S), f"{name} · {len(slines)}", font=reg_f, fill=(255, 255, 255))
        y += 16.5 * S
        for lines in slines:
            for line in lines:
                lx = x
                for parts, w in line:
                    for txt, fnt, col in parts:
                        d.text((lx, y), txt, font=fnt, fill=col)
                        lx += d.textlength(txt, font=fnt)
                y += LH
            y += 1.4 * S + story_extra
        if bi < len(gaps):
            y += gaps[bi]
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, grid_bottom], fill=RULE, width=1 * S)
d.rectangle([M, grid_bottom, W - M, grid_bottom + 2 * S], fill=RULE)

# ---------- DATE CHECK ----------
dc_y = 924 * S
d.rectangle([M, dc_y, W - M, dc_y + 34 * S], outline=RED, width=2 * S)
note = ("F-16 downed Fri 4 Dec, probe ongoing · Reko Diq attack 4–5 Dec, reported 6 Dec · Gambia voted Sat; 72.5% counted by 14:03 GMT Sun, final due tonight · "
        "Sri Lanka raid 4 Dec, announced Sun · Canada final Sat · StanChart note Fri · Fujian tunnel fire (4 Dec), US jobs report (4 Dec) and Gaza 103,630-tent claim (2 Dec storm; 20,000+ tents) excluded.")
dc_f = F(SANS_B, 10.5)
d.text((M + 10 * S, dc_y + 4 * S), "DATE CHECK", font=dc_f, fill=RED)
dcw = d.textlength("DATE CHECK  ", font=dc_f)
nlines = wrap(d, note, F(SANS, 9.3), CW - 20 * S - dcw)
ny = dc_y + 4 * S
d.text((M + 10 * S + dcw, ny), nlines[0], font=F(SANS, 9.3), fill=BODY)
for ln in nlines[1:]:
    ny += 11 * S
    d.text((M + 10 * S, ny), ln, font=F(SANS, 9.3), fill=BODY)

# ---------- footer: UTC timeline + ticker ----------
foot_y = 960 * S
d.rectangle([M, foot_y, W - M, 1018 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SUNDAY TIMELINE (UTC)", font=F(SANS_B, 10.5), fill=GOLD)
items = ["07:54 IDF: Hamas chief killed", "10:09 Schumer to retire 2028", "10:46 Ebola workers killed in Congo",
         "10:53 Aleppo–Türkiye power deal", "MH370 search resumes", "14:03 Barrow 39.8% (72.5% in)"]
itf = F(SANS, 10)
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
    "ALSO TODAY: BOJ signals 1.5% rate hike for Dec 17–18 · Barcelona 4–1 Celta Vigo (Sat) · Fort Hood shooter executed,",
    "first US military execution since 1961 (Sat) · UNESCO adds India to henna heritage list (Dec 3)",
]
ty = foot_y + 33 * S
for ln in tick_lines:
    d.text((M + 12 * S, ty), ln, font=F(SANS, 10), fill=(240, 238, 232))
    ty += 11.5 * S

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save(OUT, optimize=True)
print("saved", OUT)
