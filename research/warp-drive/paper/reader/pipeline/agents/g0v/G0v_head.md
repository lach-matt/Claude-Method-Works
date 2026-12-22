# G0v: the twentieth sharpening (P-GRD20, the forms of the leaves along the curves and the parts with |Ψ|² of both densities) on top of P-GRD19, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0v/` and ran
under `nice -n 19`, at most two at a time.
- Each queue ran under its own scheduler, and every job wrote its record at its end (`levelV_*.json`, one line in
  `runs.done`). Two of my chain shells, which only waited for the queue before and then started a scheduler, ran past 100
  minutes (about 110 and 112): I stopped the second's shell, and the two waiting behind it, by PID, and from then on started
  every scheduler myself; no job was cut and no record lost (§G0v.6).
- I touched no process except my own, and killed only my own, by exact PID: the first scheduler of queue A and its two jobs,
  after a bug in an array dump (the queue was rerun), three chain shells (above) and one of my own wait loops. The reference
  solver under `bsolv/` (PID 15912, nice 5) ran beside mine throughout and was not touched.

I read nothing under method/, drive/, extracted/ or recovered/. G0u (`g0u/G0u.md`, also notes/reports/G0u.md) is the
baseline throughout; `g0u/` and `p20n/` are left as they were (I read p20n's records and rebuilt its program in `g0v/`).

**What I evaluated.** P-GRD20: sec:tl5-hfj, Section 57.35 of chapter 87, merged at 59758337 (branch ccr-af9edcf6-9a60sz,
87:8906–9163), from the reader's fixed copy `g0v/P-GRD20_ff24220a.md` (md5 dba0dcfa) with its Placement and Comparison, and
`g0v/ch87_59758337.md` (md5 431c1a7b); with them the writer's report notes/reports/P-GRD20.md and the reader's review
notes/reviews/R-P-GRD20.md (CONFIRMED WITH THE FIXED COPY; its m1 is item 1 below). I applied it on top of G0u's code:
P-GRD19 at both levels (both routes, the rebalanced weights, υ per point by G0t's rule), and everything G0u kept.

@IMPL@
