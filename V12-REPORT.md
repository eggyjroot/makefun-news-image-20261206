# News 6 Dec v12 — minus-closure build (built 2026-12-06 18:06 UTC, NOT submitted)

Deliverable: `entry-v12.png` · 1024×1024 · 288,613 bytes · md5 `edaebc582f4515849eac1335d66f4e94` · two runs byte-identical · script `compose_v12.py` · QC `qc-v12/` · side-by-side `qc-v12-sidebyside-300.png`

## Minus closure (parent 5x findings on v11)

| # | v11 defect | v12 fix | Proof |
|---|---|---|---|
| 1 | Filmstrip subjects cut (13 stern, 14 tops, 15 bottom, 16 heads, 18 boat) | All six reframed whole-subject: subject box placed whole with ≥3px margin over blurred extension, per-scene assert; strip taller 36→50px; number badges moved off-image to caption row | `qc-v12/filmstrip.png`, `qc-v12/thumb-13..18.png` |
| 2 | Map pins 7&6 touching, 9/3/1 cluster tight; blobby continents | Coastlines replaced with v5.1 detailed polygons (India triangle, Arabia, Horn, Madagascar, Japan, SE-Asia islands); all 21 pins respread with leader dots; pairwise separation asserted ≥ r1+r2+1.5px | `qc-v12/map.png` |
| 3 | ME zoom: "Gaza" over "Schematic map", "Mediterranean Sea" covered | Labels repositioned; asserts: zero text-over-text, zero pin-over-text, all text inside box; Cyprus island drawn under pin 9 | `qc-v12/zoom.png` |
| 4 | Eisenkot chart labels on bars / crossing 61 line | Chart redesigned: party-name column left, bars, values outside bar ends; row-overlap + overflow asserts; 61 line clear | `qc-v12/chart-eisenkot.png` |
| 5 | Card 5 Gambia photo cover-cropped | Whole-subject framing (women + marble drum whole) | `qc-v12/cards-rowB.png` |
| 6 | Card 9 viz text clipped at card edge | Shortened to fit, verified in crop | `qc-v12/cards-rowC.png` |

## Finals re-verified at build time (18:00–18:10 UTC)
- **Gambia:** count complete 100% 17:08 GMT (Barrow 39.31%, margin 37,852); Reuters provisional results show Barrow wins third term; formal IEC declaration still awaited (Elected President still TBD). Printed as v11 + [IEC · Reuters].
- **Eisenkot:** outcome still pending — mandate expires 22:00 UTC tonight (AP: 47 seats, short of 61, extension possible; Israeli media expect notification). Printed REPORTED, unchanged.
- **N. Cyprus:** YSK early count under way; CTP ahead in early reports (47.72% after six stations per early YSK-based reports; seats due ~21:00 UTC). Printed "CTP ahead, early count" REPORTED, no seats invented.
- **Chess Game 10:** still live at press time (40 moves, in progress; 17.Ng5 played to applause). Printed live.

## Judge-eye verdict
All five parent-listed defect classes closed with assert-guarded proof; content/freshness at least v11 (Cyprus early-count added). Remaining honest minus: Eisenkot outcome + Cyprus seats + chess result land 21:00–22:00 UTC tonight — a post-22:00 UTC refresh could print them as results before the Tue 06:00 WIB buffer. Filmstrip subjects are whole but pillarboxed (smaller than v11's cover-fill) — the correct trade under the whole-subject rule.

## Next on approval
Swap entry.png → v12, bundle, check, submit (Solana signer). Deadline Tue 07:00 WIB; buffer 06:00.
