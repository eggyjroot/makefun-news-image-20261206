# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v12, night edition, updated Sunday 18:10 UTC) is a 1024x1024 front-page
news grid ("The Sunday Ledger") dated **Sunday 6 December 2026** with **44 dated
stories across 6 continents and 17 pictured scenes**, every story
source-tagged and confidence-tagged (CONFIRMED / REPORTED / CLAIM /
OFFICIAL):

- **Top cards:** 1 Gaza — Israel kills Hamas military chief Nafez Sbeih
  in an overnight Gaza City strike; Hamas confirms; medics say 6 dead
  incl. 2 children (Reuters/AP), with toll chip · 2 Hormuz — Iran says 5
  tankers hit; UKMTO reports vessels struck off Fujairah; US probes
  possible friendly fire in the Friday F-16 downing (Reuters/AP/AFP),
  with world-oil share bar · 3 Israel — Eisenkot to claim government
  tonight; Yashar absorbs Bennett's 6 MKs to reach 27 seats, level with
  Likud, while his bloc holds 47 and needs 61 (AP/Times of Israel). The
  outcome is honestly tagged REPORTED because the Herzog deadline is
  22:00 UTC. Cards 2, 3, 4 and 6 carry WHY IT MATTERS lines.
- **Map:** redrawn detailed coastlines with 21 numbered pins matching
  story numbers. Pins are respread with leader dots where needed, and
  the layout asserts minimum pairwise separation. A Middle East zoom
  labels Gaza, Jerusalem, Cyprus, Doha, Abu Dhabi and Hormuz without
  text collisions.
- **Day-in-Numbers rail:** 37,852 Barrow winning margin · 47 seats
  Eisenkot holds · 62.26% N. Cyprus turnout · 12 killed in Ukraine
  strikes · +1.672s F1 winning margin · Sindarov leads Gukesh 5.5–3.5.
- **Cards 4–12 (all pictured):** Ukraine strikes (12 killed, Kaniv dam)
  · The Gambia (full count complete at 17:08 GMT: Barrow 39.3% beats
  Darboe 34.5% by 37,852 votes; IEC declaration still awaited) ·
  Pakistan Reko Diq (8 hostages killed, 7 attackers killed) · F1 finale
  (official: Verstappen 1:27:36.635 beats Piastri by 1.672s after a
  lap-57 pass; champion Antonelli 3rd — Formula1.com/Reuters) · Chess
  Game 10 LIVE in Geneva (Petrov's Defence; Sindarov leads Gukesh
  5.5–3.5; 17.Ng5 played) · Northern Cyprus (62.26% turnout; CTP ahead
  in the early count; seats due 21:00 UTC) · Ladakh (Congress 50 seats,
  BJP 20) · Wall Street 23-hour trading opens Mon 02:00 UTC · South
  China Sea water-cannon clash condemned by the US.
- **Numbered briefs 13–40:** 28 one-liners (MH370 search resumes,
  Friday market closes, Azores floods, Bondi anniversary, Canada
  CONCACAF crown, Senkaku/Diaoyu, Doha Forum, Australia heatwave,
  Lebanon, Syria, Yemen, Türkiye, Congo, DRC, Senegal, Russia, EU,
  France, Channel crossings, India, Sri Lanka, Indonesia x2, space,
  Meta, Schumer, Ecuador, New York), each with source + confidence tag.
  Briefs 13–18 are pictured in a taller whole-subject filmstrip; number
  badges sit in the caption row, not over the images.
- **Timeline (UTC):** 07:54 IDF announces Hamas chief killed · 10:46
  Ebola workers killed · 14:00 Chess Game 10 starts · 14:29 Verstappen
  wins F1 · 16:00 N. Cyprus polls close · 17:08 Gambia count complete ·
  21:00 Cyprus seats due · 22:00 Eisenkot deadline.
- **Ticker 41–44:** BOJ signals 1.5% hike for Dec 17–18 · Barcelona
  4–1 Celta Vigo (Sat) · Fort Hood shooter executed, first US military
  execution since 1961 (Sat) · UNESCO adds India to henna heritage
  list (Dec 3).
- **DATE CHECK box** on the page: Gambia count complete at 17:08 GMT,
  IEC declaration awaited · N. Cyprus turnout 62.26%, CTP ahead in the
  early count, seats due 21:00 UTC · Eisenkot Herzog deadline 22:00
  UTC, outcome pending · Chess Game 10 live · F-16 downed Fri 4 Dec,
  probe open · Reko Diq attack Fri night–Sat · Ladakh voted Fri,
  counted Sun · Canada final + F1 pole Sat, race Sun · Markets =
  Friday closes · Gaza 103,630-tent claim excluded (Dec 2) · Fujian
  fire + US jobs report (4 Dec) excluded.

`compose_v12.py` rebuilds `entry-v12.png` from the bundled illustrations
in `assets/` (AI-generated, no copied photos); `entry.png` is a byte
copy of `entry-v12.png`. V12 closes the v11 visual defects with
assert-guarded whole-subject filmstrip framing, redrawn coastlines and
separated map pins, collision-free zoom labels, and Eisenkot chart
labels placed outside the bars. All text is rendered with Pillow and
kept off pictured subjects. Output is deterministic: two runs are
byte-identical (1024x1024 PNG, 288,613 bytes).

License: MIT (see LICENSE).
