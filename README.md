# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v7, final edition) is a 1024x1024 numbered news grid ("The Sunday
Ledger") dated **Sunday 6 December 2026** with **48 dated stories across
6 continents and 13 pictured scenes**, every story source-tagged and
confidence-tagged (CONFIRMED / REPORTED / CLAIM / OFFICIAL / SCHEDULED):

- **Top cards:** 1 Gaza — Israel kills Hamas military chief Nafez Sbeih
  in an overnight Gaza City strike; Hamas confirms; medics say 6 dead
  incl. 2 children (Reuters/AP) · 2 Hormuz — Iran says 5 tankers hit;
  UKMTO reports vessels struck off Fujairah; US probes possible
  friendly fire in the Friday F-16 downing (Reuters/AP/AFP) · 3 Israel —
  Eisenkot races a midnight deadline, still short of 61 seats, with a
  drawn seat chart (Reuters/AP). Each top card carries a WHY IT
  MATTERS line.
- **Map:** schematic world map with numbered pins matching story
  numbers, plus a Middle East zoom (Gaza, Jerusalem, Cyprus, Doha,
  Abu Dhabi, Hormuz).
- **Big-number strip:** 5 tankers Iran says hit · 61 seats Eisenkot
  needs · 39.8% Barrow's Gambia lead · 227,642 Cyprus voters · 58 laps
  in the F1 finale · 12 killed in Ukraine strikes.
- **Cards 4–12:** Ukraine strikes (12 killed, Kaniv dam) · The Gambia
  (Barrow 39.8% vs Darboe 34.3% at 72.5% reporting, 14:03 GMT) ·
  Pakistan Reko Diq (8 hostages killed, all 7 attackers killed) · F1
  finale (Verstappen passes Piastri on the penultimate lap to win;
  Antonelli 3rd) · Chess Game 10 (Sindarov leads Gukesh 5.5–3.5) ·
  Northern Cyprus double vote (227,642 voters, 998 ballot boxes, 50
  seats) · Ladakh (Congress 50 seats, BJP 20) · Wall Street 23/5
  trading opens Mon 02:00 UTC · South China Sea water-cannon clash
  condemned by the US.
- **Numbered briefs 13–44:** 32 one-liners (MH370 search resumes,
  Friday market closes, Azores floods, Bondi anniversary, Canada
  CONCACAF crown, Senkaku/Diaoyu, Doha Forum, Australia heatwave,
  Lebanon, Syria, Yemen, Türkiye, Congo, DRC, Senegal, Russia,
  Ukraine losses, CIA, EU, diplomacy, France, Channel crossings,
  India, North Korea, Sri Lanka, Indonesia x2, space, Meta, Schumer,
  Ecuador, New York), each with source + confidence tag; six are
  pictured in a numbered thumbnail strip.
- **Timeline (UTC):** 07:54 IDF announces Hamas chief killed · 10:46
  Ebola workers killed · 14:00 Chess Game 10 · 14:03 Gambia 72.5% in ·
  14:29 Verstappen wins F1 · 16:00 Cyprus polls close · 22:00 Eisenkot
  deadline · Mon 02:00 Wall St 23/5 opens.
- **Ticker 45–48:** BOJ signals 1.5% hike for Dec 17–18 · Barcelona
  4–1 Celta Vigo (Sat) · Fort Hood shooter executed, first US military
  execution since 1961 (Sat) · UNESCO adds India to henna heritage
  list (Dec 3).
- **DATE CHECK box** on the page: F-16 downed Fri 4 Dec, probe ongoing
  (not a Sunday event) · Reko Diq attack Fri night–Sat, reported Sun ·
  SCS water-cannon incident Sat, US condemnation Sun · Ladakh voted
  Fri, counted Sun · Canada final + F1 pole Sat, race Sun · Markets =
  Friday closes · Gaza 103,630-tent claim excluded (2 Dec storm;
  20,000+ tents) · Fujian tunnel fire + US jobs report (4 Dec)
  excluded.

`compose_v7.py` rebuilds `entry-v7.png` from the bundled illustrations
in `assets/` (AI-generated, no copied photos); `entry.png` is a byte
copy of `entry-v7.png`. All text is rendered with Pillow, never
overlaid on people; card images use contain-blur framing so no subject
or face is cut by the frame. Output is deterministic: two runs are
byte-identical (1024x1024 PNG, under 1 MiB).

License: MIT (see LICENSE).
