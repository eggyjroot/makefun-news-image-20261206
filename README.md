# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v6, final edition) is a 1024x1024 editorial front page ("The Sunday
Ledger") dated **Sunday 6 December 2026** with **41 dated stories across
9 regions & fields and 14 pictured scenes**, every story source-tagged:

- **Lead:** "HORMUZ ON EDGE" — US probes possible friendly fire in the
  F-16 downing; pilot rescued by drone boat; Iran says 5 tankers hit,
  UKMTO reports vessels struck off Fujairah (Reuters/AP/AFP). A
  "THE LEAD · AT A GLANCE" rail lists the five verified lead facts.
- **Cards:** Pakistan (Reko Diq mine camp stormed; 8 hostages killed, all
  7 attackers killed, Barrick halts work) · Asia-Pacific (MH370 search
  resumes, Reuters) · The Gambia (Barrow leads the marble count 39.8% vs
  Darboe 34.3% at 72.5% reporting, 14:03 GMT; final due tonight) ·
  Markets (Nasdaq −2.37% Friday; Brent $91.63; Bitcoin ~$43,800 Sunday;
  StanChart cuts BTC target to $60k, Friday note).
- **World Briefs:** 32 one-liners grouped Asia-Pacific · Africa · Oceania ·
  War in Ukraine · Europe · Science & Tech · Middle East · Americas
  (plus the Markets card field), each with a source tag. Middle East
  includes Israel killing Hamas military chief Sabih in an overnight
  Gaza City strike (medics: 6 dead incl. 2 children, Reuters) and
  Eisenkot's midnight deadline to form a government (Reuters).
- **Timeline (UTC):** 07:54 IDF announces Hamas chief killed · 10:09
  Schumer to retire 2028 · 10:46 Ebola workers killed in Congo · 10:53
  Aleppo–Türkiye power deal · MH370 search resumes · 14:03 Barrow 39.8%
  (72.5% in).
- **Ticker:** BOJ signals 1.5% hike for Dec 17–18 · Barcelona 4–1 Celta
  Vigo (Sat) · Fort Hood shooter executed, first US military execution
  since 1961 (Sat) · UNESCO adds India to henna heritage list (Dec 3).
- **DATE CHECK box** on the page: F-16 downed Fri 4 Dec, probe ongoing ·
  Reko Diq attack 4–5 Dec, reported 6 Dec · Gambia voted Sat, 72.5%
  counted by 14:03 GMT Sun, final due tonight · Sri Lanka raid 4 Dec,
  announced Sun · Canada final Sat · StanChart note Fri · Fujian tunnel
  fire (4 Dec), US jobs report (4 Dec) and the Gaza 103,630-tent claim
  (2 Dec storm; 20,000+ tents) excluded.

`compose_v6.py` rebuilds `entry-v6.png` from the bundled illustrations in
`assets/` (AI-generated, no copied photos); `entry.png` is a byte copy of
`entry-v6.png`. All text is rendered with Pillow, never overlaid on
people; hero and card images use contain-blur framing so no subject or
face is cut by the frame. Output is deterministic: two runs are
byte-identical (1024x1024 PNG, under 1 MiB).

License: MIT (see LICENSE).
