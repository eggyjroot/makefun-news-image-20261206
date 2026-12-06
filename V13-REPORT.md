# News 6 Dec v13 — density restoration + finals refresh

Hypothesis (v12 dev 91.8237% < v10 95.3062%): v12 lost evidence density
by cutting 48->44 stories and pillarbox-shrinking the filmstrip. v13
restores both while keeping v12's fixes.

## Changes vs v12
- Stories 44 -> 48: briefs 13-44 restored (UKRAINE losses CLAIM, CIA
  Putin REPORTED, DIPLOMACY REPORTED, NORTH KOREA CLAIM back in).
- Filmstrip 50px -> 62px with tight whole-subject framing (subjects
  fill cell height; per-scene whole-subject asserts kept, fill assert
  strengthened). Card rows trimmed 118->110 / 78->72 to fund it.
- Kept: coastline map + separated pins, ME-zoom label asserts, clean
  chart labels (values outside bars), whole-subject Gambia card.

## Finals verified (Reuters/AP/official)
- Gambia: IEC chairman Joseph Colley announced results all 53
  constituencies; Barrow 309,774 (39.3%) vs Darboe 272,222 (34.5%),
  margin 37,552; IEC declares Barrow duly elected (Xinhua/NAMPA;
  Reuters provisional-results story). Card tag -> OFFICIAL.
- Eisenkot: Reuters — informed President Herzog Sunday he has formed
  a government (four change parties, 47-seat base); confidence vote
  expected within days; seeks to widen coalition.
- N. Cyprus: YSK provisional 874/998 boxes (20:30 GMT): CTP 40.18%
  25 seats, UBP 31.65% 18, TDP 3, YDP 3, DP 1; 26 = majority, CTP one
  short. Printed provisional.
- Chess: FIDE — Game 10 drawn 0.5-0.5; Sindarov leads 6-4.

## QC
- 1024x1024, two runs byte-identical (md5 42b3fa03...).
- Per-scene 5x crops in qc-v13/ (lead, map, cardsA/B, card3,
  filmstrip, briefs, footer, 300px, side-by-side v10/v12/v13).
- Fixed during QC: chart bottom clipping (Eisenkot/Gambia), viz
  overlaps on cards 8/9, tertiary body clipping (10/11/12), ticker
  numbering (41-44 double count).

## Submit sequence (per user-approved plan)
Submit v13 -> read dev signal -> if <= 95.31%, resubmit v10 commit
8d9a208 before Tue 06:00 WIB buffer. v10 restore already counted
(submission 01a24ca1-4298-72c4-8f0c-c8a6c1f363de, dev 95.3062%).
