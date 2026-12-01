# BUILD-LOG — V3 resubmit (2026-12-01, built ~12:15 WIB)

## Why V3 exists
- V1 (55 chars): EXCLUDED from R1 as a verbatim duplicate — another account's
  earlier entry held the same text. Cause: generic premise (standup/sprint).
- V2 (73 chars): R2 #1,002/2,472, judge 42.0% — far from paid places.
  Cause (aturan 24): a generic premise scores mid-field. V2's line is a mild
  observation — the logs parroting a useless error message only repeats the
  same vagueness; the turn never flips the meaning, there is no reversal, no
  self-own, no absurd consequence. It reads as "isn't that relatable" rather
  than a punchline.
- V3 fixes V2's weakness with a genuine reversal: "I fixed the bug by deleting
  the feature, and the users thanked me for the performance boost." The last
  words flip "fixed" from repair to sabotage-praised — destruction rewarded
  as a performance win. The premise is specific and invented (no known
  circulating version), so verbatim-collision risk is very low.

## Candidates (all original, written for this entry — 2026-12-01)
- A (83 chars): "I renamed the variable to something meaningful; now even I don't know what it does."
- B (81 chars): "The fix was one line, but the commit message took three meetings and a thesaurus."
- C (92 chars): "I fixed the bug by deleting the feature, and the users thanked me for the performance boost."
Rival proxies (cliches, judging only, NEVER candidates):
- P1 (23 chars): "It works on my machine."
- P2 (83 chars): "There are only 10 kinds of people: those who understand binary and those who don't."

## Blind self-judge V3 (pairwise, both orders, no ties, margin 1-5, kit criteria in order)
| Pair | Order A/B | Order B/A | Winner | Margin |
|---|---|---|---|---|
| A vs B | A | A | A | 1 |
| A vs C | C | C | C | 1 |
| B vs C | C | C | C | 2 |
| A vs P1 | A | A | A | 4 |
| A vs P2 | A | A | A | 3 |
| B vs P1 | B | B | B | 4 |
| B vs P2 | B | B | B | 3 |
| C vs P1 | C | C | C | 4 |
| C vs P2 | C | C | C | 3 |
| P1 vs P2 | P2 | P2 | P2 | 2 |

Win rates (8 games each): C 8/8 = 100%, A 6/8 = 75%, B 4/8 = 50%,
P2 2/8 = 25%, P1 0/8 = 0%.
WINNER: C — wins >=60% vs every rival (100% vs each). Deciding notes: C's
last words ("thanked me for the performance boost") reframe the whole line —
the "fix" was sabotage and it got praised. A's self-own is sharp but its
reversal is smaller (renaming hurts only the author); B's "thesaurus" punch
is charming but the bureaucracy setup telegraphs it. P2 needs a parsing beat
and reads like a written riddle (criterion 4); P1 has no setup/turn at all.
C is the longest candidate (92 bytes) but still well under the <=100 target
and inside the 140-char gate, so the byte tie-break cost is small.

## Gate verification (local, 2026-12-01)
- main.py pure stdlib (import os only), py_compile OK.
- Ran main.py 2x: /output/entry.txt identical sha256
  d5464f0b315295664f18022b33bb952b3b304901f931bcf1828b0ed9a7fddb17
- Output: 92 chars, 92 bytes, 1 line, not whitespace-only — gate 1-140 OK.

## Status
- Committed locally only. NOT pushed to GitHub, NOT bundled, NOT kit-checked,
  NOT submitted — parent worker does that before the 19:05 WIB final cutoff.
