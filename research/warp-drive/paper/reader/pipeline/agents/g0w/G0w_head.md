# G0w: the twenty-second sharpening (P-GRD22, the nonlinear terms of the recovery at the orders of their factors) on top of P-GRD20, at both levels

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0w/` and ran
under `nice -n 19`, at most two at a time.
- Each queue ran under its own scheduler, which I started myself when the previous queue had started its last job; every
  scheduler ran under about 70 minutes, and every wait of mine was a short foreground or background loop on a file (none
  past 30 minutes). Every job wrote its record at its end (`levelV_*.json`, one line in `runs.done`).
- I touched no process except my own, and killed only one of my own schedulers, by its exact PID (§G0w.6). The
  reference solver under `bsolv/` (PID 15912, nice 5) and its test runs ran beside mine throughout and were not touched. I edited no script while a job that reads it was running
  (new settings went through the queue lines' environment, never through an edit of the runner).

I read nothing under method/, drive/, extracted/ or recovered/. G0v (`g0v/G0v.md`, also notes/reports/G0v.md) is the
baseline throughout; `g0v/`, `p21n/` and `p22n/` are left as they were (I read their records and rebuilt their programs in
`g0w/`).

**What I evaluated.** P-GRD22: sec:tl5-hfpsi, Section 57.36 of chapter 87, merged at 7400a468 (branch
ccr-af9edcf6-9a60sz, 87:9166–9468), from the reader's fixed copy `g0w/P-GRD22_38d2b36d.md` (md5 d2a98741) with its
Placement and Comparison, and `g0w/ch87_7400a468.md` (md5 77b847b8); with them the writer's report notes/reports/P-GRD22.md
and the reader's review notes/reviews/R-P-GRD22.md (CONFIRMED WITH THE FIXED COPY; its n6–n8 are taken up in §G0w.5). The
baseline is P-GRD20 as G0v measured it (thm:tl5-hfj4, thm:tl5-hfj: one family of forms per face for each order of step, L
per face, the face density, 𝔫 per point by the rule w = ½, G0u's weights). P-GRD21 (sec:tl5-hfchi) is held unmerged and
is off in every run.
