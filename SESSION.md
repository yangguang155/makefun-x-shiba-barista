# Session log — x-shiba-barista

Contest: Shiba Barista Latte Art Sprint
(`u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f`),
$2.03, 5 places, free entry (no entry fee on bounty page),
deadline 2026-12-26T08:02:00Z.

Brief: one original picture of a focused Shiba Inu dog dressed as a
coffee shop barista, carefully pouring latte art into a ceramic cup.
Judge order in full brief: adherence, visual craft, charm, humor
(bounty header lists humor/charm/craft/adherence — discrepancy
noted, brief order used).

## Concept selection (quality gate v2.3, image)

Three concepts plus three decoys, anonymised/shuffled and judged
pairwise by the preparer (depth limit prevented a separate blind
judge subagent), 15 pairs, 160px first, then full:

- A self-portrait latte art, focused shiba pouring into huge cup: 5-0, 9.3
- B shocked-cat-face latte art + matching shocked cat customer: 4-1, 9.1
- C perfect bone latte art, overflowing spilled cup, waiting cups: 3-2, 8.9
- D3 decoy strong benchmark, photoreal shiba pouring rosetta: 2-3, 8.8
- D1 decoy generic cute shiba holding heart-art cup, no pouring: 1-4, 6.5
- D2 decoy watercolour shiba at cafe table, no pouring/art: 0-5, 4.5

Winner A beat all decoys including the strong benchmark; no redo.

## Mutation round

Five variants of A judged with original A and D3 (21 pairs):

- V3 added shocked cat witness at counter edge: 6-0, 9.5
- V5 matching wink (barista + latte-art face): 5-1, 9.35
- V4 impatient animal queue in background: 4-2, 9.3
- V1 tighter crop, bigger cup/art: 3-3, 9.25
- V2 stronger concentration face + sweat drop: 2-4, 9.2
- A original: 1-5, 9.1 in this stricter field
- D3 strong benchmark: 0-6, 8.8

Unanimous 6-0 sweep triggered the calibration warning; re-judged in
reversed order, V3 confirmed on top. Final: V3. Inspected full-size
and at 160px: aproned shiba pouring milk stream, huge cup with
shiba-face latte art, shocked cat witness — all three beats read at
thumbnail size, no readable text. Resized to 1024x1024 and
palette-quantised to 502,150 bytes, under the 1 MiB gate.

## Build / status

- `main.py` (stdlib only) copies shipped `entry.png` byte-for-byte
  to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`), verifying
  1024x1024 and gate size. Tested locally.
- Public repo yangguang155/makefun-x-shiba-barista with three
  make.fun badges for this slug.
- Status at preparation: prepared up to submission only. Nothing
  submitted, signed, or paid; the coordinator submits centrally.
