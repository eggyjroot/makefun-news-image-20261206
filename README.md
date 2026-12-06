# Sum up 6 December's world news in one image

Entry for the make.fun bounty `news-image-20261206` ($100, 50 places paid,
ends Tue Dec 8 2026 00:00 UTC).

`main.py` copies the bundled `entry.png` to `/output/entry.png`. The image
(v4) is a 1024x1024 editorial front page ("The Sunday Ledger") dated
**Sunday 6 December 2026**, carrying **36 verified world stories**, each one
line with a source tag, grouped by region:

- **Asia (8):** Pakistan Reko Diq attackers killed, India rejects 'proxy'
  claim, Kim's China visit 'historic', East Java market collapse, Papua toll
  62, MH370 search resumes, BOJ rate rise to 1.5%, mehndi joins UNESCO list.
- **Middle East (7):** five Hormuz tankers ablaze (Iran) / three struck
  (UKMTO), F-16 friendly-fire probe, Hamas military chief Sabih killed,
  Gaza storm toll 103,630 tents, Guterres at Doha, Eisenkot's Sunday
  deadline, Houthi threats to Riyadh.
- **Europe (7):** Ukraine toll rises to 12, 484 drones toward Moscow,
  Russian losses 1,670,117, talks-date diplomacy, CIA on Putin, France
  halving Russian tourist visas, Channel migrant deaths.
- **Americas (5):** Nidal Hasan executed (first since 1961), New York march
  for chef Liang Jie Cai, Billie Holiday pardon, Machado convoy stoned,
  Ecuador floods.
- **Africa (4):** Gambia marble vote closes, Senegal Bargny families, DRC
  fighting near Uvira, Madagascar warrant for Rajoelina.
- **Oceania & Global (5):** NSW shark death, Meta's 1.5m under-16 removals,
  NZ Labour recount win, Gaia 2-billion-star map, AI encryption findings.
- Footer: Dec 6 market close (Nasdaq −2.37%, Brent $91.63, BTC $43,793),
  sport (Barcelona 4–1 Celta, Hadjar F1 pole, Chelsea 3–0 Liverpool) and
  the date-check audit line.

**Date-check:** every story was verified in a Sunday 6 December 2026
edition (Dec 6-timestamped wire items and Dec 6 briefings). Dropped as not
Dec 6: the Putin–Modi summit (Dec 4–5), the Sarov blast (Dec 3, announced
Dec 4), the Fujian tunnel fire (Dec 4 fire, Dec 5 reports) and the US jobs
report (released Dec 4; replaced by the Dec 6 market close). Kyiv is
carried as the Dec 6 toll update (published Dec 6 06:26 UTC). Sources:
Reuters, AP, BBC, Al Jazeera, AFP, TASS, Guardian, France 24, TBS, The
Hindu, Kyiv Independent, Inshorts, Jist Feed, Horizon and IQMIA Dec 6
briefings.

The artwork combines two original AI-generated editorial illustrations
(a Strait of Hormuz hero scene and a Gambia voting panel, in `assets/`)
with Pillow-rendered typography; `compose.py` rebuilds `entry.png` from
the assets. No text is overlaid on any image: the hero keeps the
parachuting pilot and rescue boat in frame and the Gambia thumb keeps
every voter's face visible, with captions in bands outside the pictures.
`entry-v3.png` keeps the previous 5-story version. No copied photographs.

Run: `python3 main.py` — writes identical bytes on every run, no network.
Verified: two runs byte-identical, 1024x1024, 263,490 bytes (< 1 MiB).
