# B-SOLV handoff (state of 2026-11-28, ~20:05 UTC)

**Seed 1 D_A qd reference: finished.** `s1A_r/`: M = 124, p 28/30, 30 x 30 cells + side quadrants (961), qd with `incref`,
outer floor 1e-47; DONE 19:14 UTC (75,634 s cell time; ≈ 190 CPU-s per cell). `s1A.elem` and `s1A.coef` checked sound
(`ana/coefcheck.py`: sizes exact, finite, parts normalised, float64 inverse transform 1.5e-15, 80-digit spot 1e-66).
`s1A.ckpt` deleted (superseded). `rates.out`: element rates (t, σ, x) — (1,·) x 1.9–2.1, (2,1) x 1.62 / σ 2.2 (the
side-quadrant box), (2,2) x 2.1 / σ 3.0; t 3.7–6.4. Column-15 line state for S-RULE: `../irule/qdref/` (README there).

**Running / to do (keep to two cores; kill only by exact PID; no repository edits; no commits):**
1. `s1A_r/post/`: residual of the unquantized reference at 1960 points (post.py, RAWDROP=1e-50, evalres_qd 1 thread).
   Result goes to `s1A_r/post.out` ("unquantized: {...}").
2. Tables at p = 36, 37, 38: `s1A_r/tab/tab_{36,37,38}_z.pkl` (4.6k, 5.2k, 5.8k pages; degrees in the json).
3. Certification for B₃/q (P-APPC2 pending:computational-appc-parameters): `s1A_r/cert/`.
   - overlapK K = 3 at p = 37: `ovrun37.sh` → `ov37_IJ.json/log`.
   - majorant scans: `ms22.out` ((2,2): M = 1.8e11 at ρ = (2.5, 1.6, 1.4); larger ρ fail or explode).
   - next: cert3 K = 3 per element at p = 37 (N ≈ (100, 205, 295) for tail₃ ≲ 1e-16 at M ≈ 1e11; ≈ 6M nodes,
     ≈ 6 GB, ≈ 1 h; run one at a time), then p = 36, 38 for the scaling; certsum with CERTPREFIX=c37_ OVPREFIX=ov37_.
   - B₃/q := (own + Λ at |α| = 3, largest over the element) / 10^-p.
4. Optional: rule cell (0,0) (`../irule/PROD/seg_00/G_0_0.txt`, 2^320-scaled integers, f a b k value) against the
   reference's element (1,1) series at the rule's nodes (no rule segment-0 hand-off exists yet).

**Report draft:** `../reader/reports/B-SOLV.md` (§10 has the continuation).

## Update 20:55 UTC
- Unquantized reference residual (post.out): max 4.05e-36 (element (2,1), at ξ = −6.9078, i.e. u = −2, interior x), 2.7e-36
  (2,2); 2e-38 to 3.5e-38 for u < −3; median 1.1e-39. Growth toward u = −2 consistent with the x-truncation at M = 124.
- Overlap Λ at p = 37 (ov37_*.log, K = 3, order 0..3): (1,1) 4.5e-22 / 7.0e-19 / 1.1e-15 / 1.96e-12; (1,2) and (2,2)
  2.6e-21 / 3.6e-18 / 4.0e-15 / 3.91e-12; (2,1) 3.0e-22 / 6.4e-19 / 1.1e-15 / 1.96e-12. Λ₃/q = 2.0e25 / 3.9e25.
- Running: cert3 c37_22 (PID 3431, ρ (2.5,1.6,1.45), N (98,198,254), M 7.4e11), then certrun37.sh: c37_11, c37_12,
  c37_21 (N from ana/nchoose.py, tail₃ ≤ 1e-13); ovrun3638.sh: overlaps at p = 36, 38.
- Majorant scans: ms22.out, ms11/12/21.out ((2,1) only ρ = (2.5,1.5,1.3) works: M 4.8e7).

## Update 21:50 UTC
- c37_22 (certified): own |α| = 0..3: 1.97e-25, 7.7e-22, 2.8e-18, 2.43e-14 (interp parts 1.2e-25 .. 3.4e-16; tails
  dominate from order 2) — own₃ ≪ Λ₃ = 3.91e-12, so B₃ = 3.93e-12, B₃/q = 3.9e25 for (2,2) at p = 37.
- Overlaps Λ₃ (all four elements): p = 36: 1.62e-11 ((1,1),(2,1)) / 2.50e-11 ((1,2),(2,2)); p = 37: 1.96e-12 / 3.91e-12;
  p = 38: 2.42e-13 / 5.95e-13. Λ₃/q: 1.6, 2.0, 2.4e25 and 2.5, 3.9, 5.95e25 — grows ×1.2–1.55 per decade (degrees grow).
  max|dF| scales exactly with q (1.47e-30, 1.64e-31, 1.80e-32 on the dominant strip): quantization-dominated.
- Running: certrun37.sh (c37_11, then c37_12, c37_21); ovscan.sh (tables at p = 40, 42, 44, 46 and overlaps of (2,2), (1,1))
  to find where the mismatch stops scaling with q (the reference's own inter-element floor) and the trend of Λ₃/q.

## Update 23:15 UTC (after the 22:16 restart)
- All four p = 37 certificates done: certsum37.out (CERTPREFIX=c37_ OVPREFIX=ov37_). B₃/q = 1.99e25 (1,1), 3.93e25 (1,2),
  1.99e25 (2,1), 3.93e25 (2,2); overlap-dominated at every order (own₃ 2.4–3.1e-14, Λ₃ 2.0e-12 / 3.9e-12).
- Overlap trend, (2,2) ξ-strip Λ₃/q: p 36 2.5e25, 37 3.9e25, 38 5.95e25, 40 1.30e26, 42 2.35e26, 44 3.86e26; max|dF| ∝ q
  through p = 44. (1,1): 1.6e25, 2.0e25, 2.4e25, 3.5e25 (40), 9.3e25 (42).
- Rule cell (0,0) vs reference: ana/cellcmp.out (≤ 9.1e-47 absolute, R at the axis).
- Running: ovscan2.sh (p = 44 (1,1), p = 46), then ovscan3.sh (overlaps of (2,2) at p = 50, 56; tables precomputed).

## Final (01:55 UTC 2026-11-29)
- ov56_22: ξ-strip Λ₃ 2.06e-28 (mismatch floored at ~1e-48), v-strip with (2,1) 1.65e-19 (floored since p = 46), corner 1.0e-27.
- Report: ../reader/reports/B-SOLV.md §11. All my processes have finished; nothing is running.

## Follow-up task (from 01:55 UTC 2026-11-29): §12 against the current targets
Targets (G0t §G0t.5, thm:tl5-hfr4, "f/10; ϱ/10"): (1,D_A) ϱ_t = 10^−22.38 (unweighted, orders ≤ 3), f = 10^−22.49 (weighted
μ^(k/2), orders ≤ 4, μ = 3e-6); (2,D*) −26.10 / −26.54 (μ 3e-6); (1,D*) −29.17 / −29.38 (μ 1e-6).

**Layout B rerun (critical path)**: `s1B_r/`, PID 15912 (detached), started 01:59 UTC, nice 5, 2 threads; M 124, p 28/30,
quadrants 12, floor 1e-53, tol 1e-56; layout B boxes in `s1B_r/s1B.cfg`. Checkpoint: `s1B_r/s1B.ckpt` (every 20 min).
**Resume after a restart**: `cd scratchpad/bsolv/s1B_r && nohup nice -n 5 ../solver_qd s1B.cfg > run.out 2>&1 &` — check
the log says RESUME (not START). ~55 CPU-h.
**Layout A items 1, 2, 4** (nice 19, one job at a time): `s1A_r/cert/a52.sh`: tables p = 52, majorant scan (2,2) →
ms52_22.out, overlapK K = 4 (2,2) → ov52K4_22.log. Rerun a52.sh after a restart (it skips finished steps).
Layout B for certification: scratchpad copy of rep.py to be made (CASES 's1AB', boxes as s1B.cfg); not yet done.
- 02:50 UTC: a52 done: p = 52 (2,2) Λ₃ 1.16e-25 (ξ-strip), 1.65e-19 (v-strip floor), 1.22e-27 (corner); Λ₄ 1.37e-22 /
  1.84e-16 / 1.50e-24; μ²Λ₄ ≪ f. Majorant at p = 52 = p = 37's. Interim §12 written; handed back. Next: watch s1B_r; at
  column 16 analyse element (1,2)B from the checkpoint (ana/ckptspec.py-like); at the end: coef, tables p = 52 for s1AB
  (NAPP1=napp1B), cert3 K = 4 (N ≈ (126,256,326)), overlapK K = 3/4, the (2,2) tail comparison.

## 04:31 UTC: (2,2) own part at p = 52, cert3 K = 4 (coordinator's request)
`s1A_r/cert/c52_22.json/log`: cert3 s1A tab_52_z.pkl 2 2 126 256 326 2.5 1.6 1.45 prec 256 K 4, nice 19, PID 26096;
memory guard `memguard.sh` (PID 26099) kills it if MemAvailable < 2.5 GB (log memguard.log). If killed by a restart:
rerun the same command (it restarts from scratch, ~80–120 min). Targets now G0u §G0u.6: (1,D_A) ϱ/10 = −22.26,
f/10 = −22.37; (2,D*) −26.02 / −26.46; (1,D*) −29.09 / −29.29.
- 04:34 the full-box run was stopped by the guard at RSS 11.6 GB (MemAvailable 2.47 GB); the rerun was not affected.
  Now `s1A_r/cert/c52split.sh` (detached): (2,2) on the σ-halves of its use region (sc = ±9/20, sh = 9/20) via
  `ana/cert3split.py`, N (124,132,318), ρ (2.5,2.4,1.45), prec 192, K 4 → c52_22_hi.json, c52_22_lo.json; guard inside
  (memguard.now/.log). After a restart: rerun `nohup ./c52split.sh &` in s1A_r/cert (skips finished halves).
- 04:53 the σ-halves at (124,132,318) were also stopped by the guard: the memory is the exact derivative arrays of the
  p = 52 table (≈ 50M big integers, 277 digits after re-expansion to the 9/10 use box), not the nodes. Now: boxes
  t ∈ [−1, 1] (no re-expansion in t) × σ ∈ [0, 1] and [−1, 0] (sc = ±1/2, sh = 1/2; together the element box ⊇ U_22),
  N (140,136,328), ρ (2.3,2.4,1.45) (M 2.67e12; ρ_t = 2.5 explodes at the box edge), prec 192, K 4: RSS 4 GB at start.
  c52split.sh as edited; same resume.
- 06:47 c52_22 hi/lo done: B₃ own 3.58e-24 / 1.12e-23 (interp-dominated: reference's x-truncation residual), B₄ 1.19e-20 / 2.68e-20; §12 updated.
- 08:30 s1B_r at column 7 (2,835 s/column, 1.76 cores); column 17 (elements (1,1)B, (1,2)B complete) ≈ 16:20 UTC; end ≈ 03:30
  UTC 2026-11-30. Early check prepared: `ana/ckpt2elem.py s1B.ckpt out.elem 104 152 125 1,2` → coef_qd → tails vs s1A_r.
- 16:50 column-17 check (ana/slicespec.py, ana/c16/b12.elem): (1,2) σ-plateau identical with floor 1e-47 (A) and 1e-53 (B)
  → not the iteration floor (discretisation); (1,1)B x-content 8 decades lower than (1,1)A at k = 124 (side quadrant gone).
  Sent to the coordinator. Now `pxt/run3.sh` (nice 19, 2 threads, one at a time): first 6 columns × 7 rows, test element
  ξ [−9.05, −8.70] × v [0.55, 1.15] (60 × 100), p 28/30, 34/30, 28/36 → σ-plateau per p_ξ, p_v. After a restart: rerun
  `nohup ./run3.sh &` in pxt (skips finished runs; an interrupted one restarts from its own checkpoint).
- 22:00 p_ξ 34 vs 28: σ-plateau identical (not p_ξ). Found: solver.cpp's N1 Raychaudhuri sweeps stop at 1e-34 relative
  (a dd-era tolerance) — suspected source of R's σ-plateau (7e-48 near u = −10) and of the interior floor. Scratch build
  `solver_qd_n1` (srcn1/, key n1tol) runs the baseline test with n1tol 1e-62: `pxt/run_n1.sh` (waits for t_28_36),
  result `pxt/tails.out`. No repository edit made; the fix for solver.cpp is to make that tolerance follow the precision.
- 00:10 N1 test: tails.out — with n1tol 1e-62 the σ-plateau falls 5 (m, s) to 8 (R) decades; p_ξ, p_v changes do
  nothing. Sent to the coordinator; §12 updated. s1B_r continues (old tolerance), column 23/30.

## 00:30 UTC 2026-11-30 — coordinator: let s1B_r finish; n1tol fix committed (9d0b8ae8, default 1e-62 qd)
Targets now G0v §G0v.6 (thm:tl5-hfj4): (1,D_A) ϱ/10 −21.82, f/10 −21.96; (2,D*) −26.01, −25.95; (1,D*) −29.10, −29.16.
When s1B_r ends: coef_qd s1B.elem s1B.coef; NAPP1=napp1B tables.py s1AB s1B.coef tab_52 52×5 (in s1B_r/tab/);
overlapK (NAPP1=napp1B) s1AB K=4 for (2,2) and (2,1) at p = 52 (the (2,1)/(2,2) v-strip is the question); then the
own part of (2,1)B on σ-halves like c52split.sh if time; finish §12 (layout B, the N1 table, item 5, N_Ray, sizing of
(2,D*)/(1,D*)), hand back.

## SUCCESSOR STEPS (written 02:00 UTC 2026-11-30, budget pause). S = scratchpad dir, B = S/bsolv, SOL = repo solver/
State: s1B_r (layout B qd reference of seed 1 D_A, PID 15912, detached, nice 5, 2 threads) at column 25/30; ETA DONE
≈ 06:00–06:30 UTC (then 30 cheap Q2 cells; the log `B/s1B_r/s1B.log` ends "DONE: …"). Nothing else of mine runs; postB.sh
and the monitor loops were stopped.
0. **If the container restarted before DONE**: resume with the OLD binary (n1tol was 1e-34 then; the repository build
   now defaults to 1e-62 and must not be used mid-run): `cd B/s1B_r && nohup nice -n 5 ../solver_qd s1B.cfg > run.out
   2>&1 &` (B/solver_qd is the incref build from 2026-11-27). Check the log says RESUME. (Or the repository build with a
   line `n1tol 1e-34` added to s1B.cfg.)
1. **After DONE**: `cd B/s1B_r && nohup ./postB.sh > postB.log 2>&1 &` (resumable; each step skipped if done; nice 19):
   - `s1B.coef` (coef_qd, 2 threads, ≈ 30 min);
   - `tab/tab_52_z.pkl`: layout B tables at p = 52 (case `s1AB`, via NAPP1=B/napp1B: layout A with (1,·) from ξ = −9.105
     and (·,1) from v = ½), text files deleted to save disk;
   - `cert/ovB52K4_22.json/.log`, `cert/ovB52K4_21.json/.log`: overlapK to order 4 (320 bits) — **the (2,1)/(2,2)
     v-strip is the question** (layout A: Λ₃ = 1.65e-19 for p ≥ 46; target ϱ_t = 10^−21.82 = 1.5e-22);
   - `cert/msB52_21.out`: majorant scans for (2,1)B's σ-halves (box t ∈ [−1, 1], σ ∈ [0, 1] / [−1, 0]).
   Then delete `s1B_r/s1B.ckpt` (1.45 GB, superseded). Disk was 8.9 GB free.
2. **Own part of (2,1)B at p = 52** (cert3 K = 4 on the σ-halves, one at a time, nice 19, ≤ 8 GB each with a guard):
   choose ρ from msB52_21.out (the smallest M), N from `python3 B/ana/nchoose2.py s1AB 2 1 M ρ1,ρ2,ρ3 1e-24 3 1.0 0.5`
   (needs NAPP1=B/napp1B), then for h in 1/2, −1/2:
   `NAPP1=B/napp1B nice -n 19 python3 B/ana/cert3split.py s1AB ../tab/tab_52_z.pkl 2 1 0 1 h 1/2 N1 N2 N3 ρ1 ρ2 ρ3 192 4 cB52_21_{hi,lo}.json`
   in `B/s1B_r/cert/` (template with guard: `B/s1A_r/cert/c52split.sh`). Element (2,2)'s own part is certified already
   (`B/s1A_r/cert/c52_22_{hi,lo}.json`: B₃ 1.12e-23, B₄ 2.68e-20).
3. **Report**: B₃ = own + max Λ over the element's strips (orders ≤ 3, unweighted) against ϱ_t; weighted max over
   orders ≤ 4 with μ^(k/2), μ = 3e-6, against f = 10^−21.96. Write it into §12 of S/reader/reports/B-SOLV.md (the
   "pending on s1B_r" items) and hand back. Optional: (1,1)B/(1,2)B overlaps (same commands with i j = 1 1, 1 2).
4. For (2, D*) and (1, D*): short pilots with the fixed solver (§12 "How I would size"), not a full reference.

## 2026-11-30 16:20 UTC (coordinator): s1C_r, the reference rerun at M = 184 with the fixed solver
- Diagnosis of layout B's v-strip (2,1)/(2,2) at p = 52 (scratchpad/vdiag/diag.out): the elements' difference grows
  4–5 decades from the strip's left end to ξ = −6.91 (u ≈ −2), peaks at x ≈ −0.25..0, is flat in v, and its
  x-coefficients do not decay (≈ 2e-50 to the last degree): x under-resolved at M = 124 where ρ_x ≈ 2.1 (2.1^−124 ≈ 1e-40).
- Rerun: `B/s1C_r/s1C.cfg` = s1B.cfg with M 184, consts c_28_30_184.bin, out s1C, n1tol 1e-62; binary `B/solver_qd_fix`
  (the repository build of 9d0b8ae8). Resume after a restart: `cd B/s1C_r && setsid nohup nice -n 5 ../solver_qd_fix
  s1C.cfg > run.out 2>&1 < /dev/null &` and check s1C.log for RESUME. The container is reclaimed when the session is
  idle: keep a tracked background wait running while it computes.
- After DONE: the same post-processing as postB.sh with s1C (coef_qd, tables.py s1AB at p = 52, overlapK (2,2), (2,1),
  then (1,1), (1,2), and cert3split for the own parts), and compare the v-strip with 2.14e-22.
- Deleted to free disk: s1A_r's .elem/.coef/.jets and its tables other than tab_52_z.pkl; s1B_r/s1B.ckpt. postB2 (M = 124
  overlaps (1,1), (1,2) and (2,1)'s own part) stopped: superseded by s1C_r.
