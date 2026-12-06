# R-PHI-G: an independent reading of PHI-G (production's ĝ as the background of the 𝒢^Φ code)

Reader: R-PHI-G, 2026-12-06. Branch ccr-af9edcf6-9a60sz at 34d24ea8 (3c31e3f5 at the end; none of the files read here
changed). S = `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited
no repository file and committed nothing. All work is in `S/rphig/`, with a running log in `S/rphig/NOTES.md`. The author
of PHI-G is referred to as they.

**What I read.** The report `S/reader/reports/PHI-G.md` (md5 06200aa7, 392 lines; the repository's
`notes/reports/PHI-G.md`, md5 47ef93ff, is the same text rewrapped: equal after whitespace normalisation). Line numbers
below are the original's. The code in `S/phig/` (read only): `prodbg.py` a55e57a0 (every md5 of the report's file table
matches), `prodfl.py`, `elements.py`, `elemfile.py`, `realcheck.py`, `gres_prod.py`, the tests and their logs, and
`code/` (`phic.py` 22124672, `eng/` identical to `S/rphic/code_fix/eng/`). PHI-C's report and R-PHI-C's review
(`notes/reports/PHI-C.md` 86566a5b, `notes/reviews/R-PHI-C.md` 967635c4). `reader/rule/rule.cpp` (f262af7d),
`README.md` (f7352d40), `cfg/tB2.cfg` (c7d91299). `S/prodprep/run_s1A/s1A.cfg` (19fcb095) and `out/elem_00.bin` with
its `.sha256` (memory-mapped read only, never copied). `proofs/P-APPC2.md` (443c510e): eq:appc-seedform (110–113),
def:appc-pou, def:appc-layouts, the rule's output (750–900), the overlap and the targets (1140–1300).
`chapters/87-ten-l5.md` (6a21e38a): lem:tl5-seed, def:tl5-wg-domains (2108–2118), prop:tl5-xt-seed (3218–3250).

**What I ran** (one job at a time, nice 19, autogroup 10, oom_score_adj 800, one thread, under 2.5 GB, more than 4,000 MB
available at each start, on a copy `S/rphig/code_fix/` of `S/phig/`): my own build of `rule` (reproducing tB2
byte-for-byte and the s1A digest); tests (a), (b), (c) and (b)'s negative control on PHI-G's final module; an
independent evaluator of ĝ and two tests of the enclosures against it, on thin cells and on the production's own cover
cells, each with its negative control; my own reader of
segment 0's element file; the checkpoint guard on tB2 under nine mismatches, and the command line under one; the printed
line and the binding of case.txt end to end; a paired trace of phic's own stages, provisional against production-size
background, and the recipe's worst batch on three sets of blocks; which cells the pilot reaches; and, on the fixed module, the checkpoint and command-line tests again.

## Verdict

⟦VERDICT⟧

## Findings

⟦FINDINGS⟧

## 1. ĝ derived independently (check 1)

⟦S1⟧

## 2. Rigour of each piece (check 2)

⟦S2⟧

## 3. The tests re-run (check 3)

⟦S3⟧

## 4. The checkpoint guard (check 4)

⟦S4⟧

## 5. The elements that need targets (check 5)

⟦S5⟧

## 6. Costs (check 6)

⟦S6⟧

## 7. Files

⟦S7⟧
