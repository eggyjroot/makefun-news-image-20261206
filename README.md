# Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/eggyjroot/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)


Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v5, hybrid) is a 1024x1024 editorial front page ("The Sunday Ledger")
dated **Sunday 6 December 2026** with **28 dated stories across 6 regions
and 11 pictured scenes**, every story source-tagged:

- **Lead:** "HORMUZ ON EDGE" — US probes possible friendly fire in the
  F-16 downing; pilot rescued by drone boat; Iran says 5 tankers hit,
  UKMTO reports vessels struck off Fujairah (AP/AFP).
- **Cards:** Pakistan (Reko Diq mine camp stormed; 8 hostages killed, all
  7 attackers killed, Barrick halts work) · Asia (MH370 search resumes,
  Reuters) · The Gambia (marble-vote counting; result due today) ·
  Markets (Nasdaq −2.37% Friday; Brent $91.63; Bitcoin ~$43,800 Sunday).
- **World Briefs:** 19 one-liners grouped Asia · Africa · Europe ·
  Middle East · Americas & Oceania, each with a source tag.
- **Ticker:** BOJ signals 1.5% hike for Dec 17–18 · Barcelona 4–1 Celta
  Vigo (Sat) · Fort Hood shooter executed, first US military execution
  since 1961 (Sat) · UNESCO adds India to henna heritage list (Dec 3).
- **DATE CHECK box** on the page: F-16 downed Fri 4 Dec, probe ongoing ·
  Reko Diq attack 4–5 Dec, reported 6 Dec · Gambia voted Sat, counting
  Sun · Fujian tunnel fire (4 Dec), US jobs report (4 Dec) and the Gaza
  103,630-tent claim (2 Dec storm; 20,000+ tents) excluded.

`compose.py` rebuilds `entry.png` from the bundled illustrations in
`assets/` (AI-generated, no copied photos); all text is rendered with
Pillow, never overlaid on people. Output is deterministic: two runs of
`main.py` are byte-identical (1024x1024 PNG, under 1 MiB).

License: MIT (see LICENSE).
