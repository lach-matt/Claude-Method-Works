# G0u: the nineteenth sharpening (P-GRD19, the transport along the curves through the product and the two parts of the face densities) on top of P-GRD18, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0u/` and ran
under `nice -n 19`, at most two at a time.
- No background command ran past 100 minutes; each queue was its own background command, and every job wrote its record
  at its end (`levelV_*.json`, one line in `runs.done`).
- I touched no process except my own jobs, and killed none. The certification jobs under `bsolv/` (nice 5) ran beside mine
  throughout and were not touched.

I read nothing under method/, drive/, extracted/ or recovered/. G0t (`g0t/G0t.md`, also notes/reports/G0t.md) is the
baseline throughout; `g0t/`, `p19n/` and `rp19r/` are left as they were.

**What I evaluated.** P-GRD19: sec:tl5-hfa, Section 57.34 of chapter 87, merged at 08e8d425 (branch ccr-af9edcf6-9a60sz):
`g0u/ch87_08e8d425.md` lines 8592 to the end, which are identical to lines 1–312 of the reader's fixed copy
`g0u/P-GRD19_5fb82fee.md` (md5 2026865d; checked by diff, computed). With it, the writer's report notes/reports/P-GRD19.md
and the reader's review notes/reviews/R-P-GRD19.md (its n3–n8 for the Comparison's figures). I applied it on top of
G0t's code: P-GRD18 at both levels (both switches on, υ per point by G0t's rule), and everything G0t kept.

@IMPL@
