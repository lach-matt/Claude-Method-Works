# G0x: P-GRD23 (the free step 𝔰₁, the recursion with 𝔵^ψ, the least factors) on top of P-GRD22, at both levels

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0x/` and ran
under `nice -n 19`, each job in its own session with `echo 10 > /proc/self/autogroup` (in `runX.sh`, `runX2.sh`), at
most two at a time.
- Each queue ran under its own scheduler (`schedX2.sh`), which starts no job after 60 or 70 minutes and leaves the rest of
  its queue to the next one, under `timeout 6000`, so that no background command of mine ran past about 100 minutes; my
  waits were loops on a file or the clock, none longer than about 35 minutes. Every job wrote its record at its end (`levelV_*.json`, one line in
  `runs.done`).
- I touched no process except my own. I stopped my own first scheduler and its two jobs by their exact PIDs (§G0x.6). The
  processes named in the brief (PID 360 `solver_qd_fix`, PID 375 the prodprep `rule run`, `p24n/levelI.py`, `gres3.py`)
  ran beside mine throughout and were not touched. I edited no script while a job that reads it was running (new
  programs and runners went into new files).

I read nothing under method/, drive/, extracted/ or recovered/. G0w (`g0w/G0w.md`, also notes/reports/G0w.md) is the
baseline throughout; `g0w/`, `p23n/`, `p22n/` and `p21n/` are left as they were (I read their records and rebuilt the
writer's program in `g0x/`).

**What I evaluated.** P-GRD23: sec:tl5-hftheta, Section 57.37 of chapter 87, merged at 50f7165b (branch
ccr-af9edcf6-9a60sz, 87:9644–9895), from the reader's fixed copy `g0x/P-GRD23_81eb5f91.md` (md5 f1ecd35c) and
`g0x/ch87_50f7165b.md` (md5 bd58f9c6); with them the writer's report notes/reports/P-GRD23.md and the reader's review
notes/reviews/R-P-GRD23.md (CONFIRMED WITH THE FIXED COPY; its n6–n9 are taken up in §G0x.5). Section 57.38
(sec:tl5-hfxi) changes no constant and is not measured. The baseline is P-GRD22 as G0w measured it (thm:tl5-hfpsi4,
thm:tl5-hfpsi; G0w's headline `_vH_w5`). P-GRD21 (sec:tl5-hfchi) is held unmerged and is off in every run.

**HEAD moved during the runs.** It is now f8a585ae. P-GRD23's text is unchanged there, and two sections follow it:
57.39 (sec:tl5-hfphi, P-RES2) and 57.40 (sec:tl5-hfpi, round 24), with Appendix C's per-element targets
(proofs/P-APPC2.md). I measured neither; §G0x.8 says which of my figures and prices each changes.
