# G0t: the eighteenth sharpening (P-GRD18, the recovery's factor split between T and the rotations, at p and on the faces) on top of P-GRD17 and round 16, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0t/` and ran
under `nice -n 19`, at most two at a time.
- While the reference solver's post-processing ran (from 19:15, read from `bsolv/s1A_r/post.status`), the scheduler ran
  one job at a time.
- After the container restart at about 19:48, PIDs 11454 and 22140 no longer existed. The coordinator then set the limit
  at two nice-19 jobs while B-SOLV post-processes.
- No background command ran past 100 minutes. I touched no process except my own jobs, and killed none.

I read nothing under method/, drive/, extracted/ or recovered/. G0s (`g0s/G0s.md`) is the baseline throughout; `g0s/` and
`g0r/` are left as they were.

**What I evaluated.** P-GRD18: sec:tl5-hfr, Section 57.33 of chapter 87, merged at 863593e7 (branch
ccr-af9edcf6-9a60sz), from the reader's fixed copy `g0t/P-GRD18_5b706dc5.md` (md5 3954982c), with the writer's report
notes/reports/P-GRD18.md and the reader's review notes/reviews/R-P-GRD18.md (copied to `g0t/`). I applied it on top of
G0s's code: P-GRD17 at level 6, round 16 (thm:tl5-hfk) at level 4, G0r's refined ω grid, P-GRD15 at both levels.

@IMPL@
