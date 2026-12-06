# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v10, late edition, updated Sunday 16:30 UTC) is a 1024x1024 front-page
news grid ("The Sunday Ledger") dated **Sunday 6 December 2026** with **48 dated
stories across 6 continents and 17 pictured scenes**, every story
source-tagged and confidence-tagged (CONFIRMED / REPORTED / CLAIM /
OFFICIAL / SCHEDULED):

- **Top cards:** 1 Gaza — Israel kills Hamas military chief Nafez Sbeih
  in an overnight Gaza City strike; Hamas confirms; medics say 6 dead
  incl. 2 children (Reuters/AP), with toll chip · 2 Hormuz — Iran says 5
  tankers hit; UKMTO reports vessels struck off Fujairah; US probes
  possible friendly fire in the Friday F-16 downing (Reuters/AP/AFP),
  with world-oil share bar · 3 Israel — Eisenkot races a midnight
  deadline (verdict due 22:00 UTC), still short of 61 seats, with a drawn
  seat chart (Reuters/AP). Each top card carries a WHY IT MATTERS line.
- **Map:** schematic world map with numbered pins matching story
  numbers, plus a Middle East zoom (Gaza, Jerusalem, Cyprus, Doha,
  Abu Dhabi, Hormuz).
- **Day-in-Numbers rail:** 25,521 Barrow lead in votes · 47 seats
  Eisenkot holds · 5 tankers Iran says hit · 12 killed in Ukraine
  strikes · +1.672s F1 winning margin · 26 seats = N. Cyprus majority.
- **Cards 4–12 (all pictured):** Ukraine strikes (12 killed, Kaniv dam)
  · The Gambia (Barrow 39.0% leads by 25,521 votes, 45 of 53 counted;
  no IEC declaration yet — share bars drawn) · Pakistan Reko
  Diq (8 hostages killed, 7 attackers killed) · F1 finale (official:
  Verstappen 1:27:36.635 beats Piastri by 1.672s after a lap-57 pass;
  champion Antonelli 3rd — Formula1.com/Reuters) · Chess Game 10 LIVE in
  Geneva (Petrov's Defence; Sindarov leads Gukesh 5.5–3.5) · Northern
  Cyprus (polls closed 16:00 UTC; 227,642 voters, 998 boxes; count under
  way, CTP needs 26 of 50 seats) · Ladakh (Congress 50 seats, BJP 20) ·
  Wall Street 23/5 trading opens Mon 02:00 UTC · South China Sea
  water-cannon clash condemned by the US.
- **Numbered briefs 13–44:** 32 one-liners (MH370 search resumes,
  Friday market closes, Azores floods, Bondi anniversary, Canada
  CONCACAF crown, Senkaku/Diaoyu, Doha Forum, Australia heatwave,
  Lebanon, Syria, Yemen, Türkiye, Congo, DRC, Senegal, Russia,
  Ukraine losses, CIA, EU, diplomacy, France, Channel crossings,
  India, North Korea, Sri Lanka, Indonesia x2, space, Meta, Schumer,
  Ecuador, New York), each with source + confidence tag; six are
  pictured in a numbered thumbnail strip.
- **Timeline (UTC):** 07:54 IDF announces Hamas chief killed · 10:46
  Ebola workers killed · 14:00 Chess Game 10 live · 14:29 Verstappen
  wins F1 · 16:30 Gambia 45 of 53 counted · 16:00 Cyprus polls close ·
  22:00 Eisenkot deadline · Mon 02:00 Wall St 23/5 opens.
- **Ticker 45–48:** BOJ signals 1.5% hike for Dec 17–18 · Barcelona
  4–1 Celta Vigo (Sat) · Fort Hood shooter executed, first US military
  execution since 1961 (Sat) · UNESCO adds India to henna heritage
  list (Dec 3).
- **DATE CHECK box** on the page: Gambia no IEC declaration by 16:30
  UTC · Cyprus count under way, no seats declared · Chess Game 10 live
  at press time · F-16 downed Fri 4 Dec, probe ongoing (not a Sunday
  event) · Reko Diq attack Fri night–Sat, reported Sun · SCS
  water-cannon incident Sat, US condemnation Sun · Ladakh voted Fri,
  counted Sun · Canada final + F1 pole Sat, race Sun · Markets =
  Friday closes · Gaza 103,630-tent claim excluded (2 Dec storm;
  20,000+ tents) · Fujian tunnel fire + US jobs report (4 Dec)
  excluded.

`compose_v10.py` rebuilds `entry-v10.png` from the bundled illustrations
in `assets/` (AI-generated, no copied photos); `entry.png` is a byte
copy of `entry-v10.png`. All text is rendered with Pillow, never
overlaid on people; card images use contain-blur framing with captions
below the frame so no subject or face is cut. Output is deterministic:
two runs are byte-identical (1024x1024 PNG, under 1 MiB).

License: MIT (see LICENSE).
