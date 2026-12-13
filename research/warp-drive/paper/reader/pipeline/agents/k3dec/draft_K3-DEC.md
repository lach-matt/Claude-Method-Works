## 1. The incident (02:21–02:24 UTC, 13 Dec)

**What I did.** I ran tools/striptree.py, a pure-Python model of the refinement tree (no engine, no store), as
`timeout 600 nice -n 19 python3 …`. I left out the job rules' `oom_score_adj 800`, the free-memory check and any memory
cap. At T = 15,000 with retol to maxlev 8 the model's tree grew without bound, and the process (pid 9615,
oom_score_adj 0) reached 11.5 GB of anonymous memory.

**What the kernel did.** The memory cgroup filled, and the OOM killer took the processes with oom_score_adj 800 first,
then mine (dmesg at uptime 92,558–92,575 s):

| pid | process | owner | what it cost (from the owners' logs, read only) |
|---|---|---|---|
| 6595 | chunk L0/67 of p1A worker 1 | p1A | w1.log 02:21:45 "failed rc=137 (try 1)"; retried by the worker. About 420 s of CPU lost (started 02:14:45). |
| 31907 | 𝒢^Φ element (2,2) of p1A worker 0 | p1A | w0.log 02:21:58 "failed rc=137 (try 1): resuming"; resumed at batch 19 of 162, so batch 18's checkpoint held. About 80 CPU-s of a partial batch and 30 s of restart lost. |
| 18116 | WL2 stub run (wdrun2.py, started 01:10) | wpprov2 | killed at 864.7 CPU-s, level 18 of 21; partial record kept; the stub run is to be repeated (wpprov2 NOTES l.131). |
| 2332, 6158 | wpi's second scan (24 candidates, started 02:07) and wpe2's c27 selftest | wpi, wpe2 | both rerun by their agents (wpi NOTES l.64, wpe2 NOTES l.52). wpi's note guesses that pid 9615 was B-SOLV's cert3 post-processing: it was my script. |
| 2066 | my evaluator control (CTL) | K3-DEC | 15 minutes of wall time. |
| 9615 | tools/striptree.py | K3-DEC | killed last. |

p1A's workers (11211, 11213) and the reference rerun (14955) survived. I signalled nothing and touched nothing of theirs.
The cost to p1A is about 9 CPU-minutes (estimated from its logs); the larger cost fell on wpprov2.

**What changed.** Every later command of mine ran under tools/j.sh (md5 in §9): autogroup 10, oom_score_adj 800,
nice 19, one thread, a refusal to start below 4,000 MB available, `ulimit -v 2,500,000` KB and a timeout. The evaluator
scripts (eval/ctl.sh, eval/sc.sh) carry the same `ulimit`. striptree.py stops a branch at a budget of 300,000 cells
instead of building it. The peak of every later job is in §9.

## 2. K₃ census

### 2.1 What was read

p1A's store held 66 complete level-0 chunks (c00000–c00065) when I last copied it (02:08 UTC). I copied each with its
.sha256, checked the hash before and after the copy, and copied config.json, chunks.log and (absent) refine.log and
DONE.json (tools/copychunks.py). The copy holds 1,992 of the 2,880 level-0 cells:

- elements (1,1) and (1,2): all 720 cells each;
- element (2,1): 552 cells, that is all of side x ≤ 0 (c48–c59) and t rows 0–2 of side x ≥ 0 (c60–c65);
- element (2,2): none.

There is **no level 1**: refine.log does not exist, and levels/ holds only L00.npz. Level 1 is not expected before about
15:00 UTC on 13 Dec (estimated from p1A's chunk rate: 30 level-0 chunks left at about 9 minutes each on one or two
workers, then about 80 chunks of children).

**k3 reproduces from the letters.** k3 recomputed from the stored letters by wpd.k3_case at the run's constants
(θ 11/16, μ 10⁻⁵, s_b 10⁻⁴) equals the stored k3_1A at 1,992 of 1,992 cells, bit for bit (computed). Every cell has
may_1A (and sure_1A) true.

### 2.2 Distribution by element

All values are k3 upper ends at the run's constants, PROVED about p1A's background; the statistics are computed.

| element | leaves read | hot (≥ 21,332.03) | hot range | non-hot min / median / p90 / p99 / max | where the non-hot max is |
|---|---|---|---|---|---|
| (1,1) | 720 | 80 | 4.3·10⁴ – 1.38·10⁷ | 1,106.5 / 1,393.2 / 1,863.1 / 2,288.4 / **2,472.5** | cell 351: side x ≤ 0, t row 4, σ row 7 |
| (1,2) | 720 | 80 | – 1.85·10⁷ | 1,060.1 / 1,382.5 / 1,855.9 / 2,359.6 / **2,568.3** | cell 1023: t row 4, σ row 1 |
| (2,1) | 552 | 56 | – 1.85·10⁷ | 1,272.2 / 2,127.2 / 3,618.7 / 5,132.0 / **6,788.6** | cell 1791 (chunk 58): side x ≤ 0, t row 4, σ row 7; u ∈ [−2.26, −2.00], v ∈ [1.696, 1.867], x ∈ [−0.125, 0] |
| (2,2) | 0 | – | – | not read | – |

- **The hot leaves are exactly the blend-strip σ row** of each element (σ row 8 of (x,1), whose v-range [1.867, 2.038]
  holds the strip v ∈ [1.9625, 2.0375]; σ row 0 of (1,2)), 16 per t row, all x. Their k3 peaks at x = 0, about ten
  times its value at x = ±1. The largest sit at the ξ-seam: (1,1) t row 4 at 1.38·10⁷, (2,1) t row 0 at 1.85·10⁷. None
  is a residue cell (R-WP-GF §10 for (1,1) and (1,2)).
- **Every element's non-hot maximum sits at t row 4 (nearest u* = −2 in (2,x)) and next to the strip row.** (2,1)'s
  t row 4 by σ row, from x = −1 to x = 0 (computed): σ row 4 from 3,844 down to 3,679; σ row 5 from 4,849 to 4,735;
  σ row 6 5,254, 4,905, 5,858; σ row 7 rising from 4,150 at x = −1 to 6,789 at x = 0, beside the hot row.
- (2,1)'s side x ≥ 0 rows read so far (t rows 0–2) run at 0.97–0.98 of side x ≤ 0's at the same (t, σ) (computed), so
  the unread t rows 3–4 of side x ≥ 0 are likely to give values like side x ≤ 0's (estimated). (2,2) is unread; (1,2)
  reached only 2,568 against (1,1)'s 2,472, but (2,2) shares (2,1)'s ξ box, nearer u*, so a value like (2,1)'s is
  possible (estimated).

### 2.3 Leaves above each tolerance

Counts over non-hot leaves (the hot ones are above every tolerance, and their CPU is given below the table); CPU is the
letters' CPU of those cells (chunks.log's per-chunk CPU shared equally over the chunk's cells; computed).

| above | k3 > | (1,1) | (1,2) | (2,1), 552 read | (2,1) cells by (side, t row, σ row) |
|---|---|---|---|---|---|
| 1.08 L | 4,094.55 | 0 | 0 | **31**, 537 CPU-s | (0,3,6), (0,3,7), (0,4,5), (0,4,6), (0,4,7) |
| 1.25 L | 4,739.06 | 0 | 0 | **14**, 239 CPU-s | (0,3,7), (0,4,5), (0,4,6), (0,4,7) |
| 1.5 L | 5,686.88 | 0 | 0 | **2**, 34 CPU-s | (0,4,6), (0,4,7) |
| 1.8 L | 6,824.25 | 0 | 0 | 0 | – |
| 2 L | 7,582.50 | 0 | 0 | 0 | – |
| hot (thr) | 21,332.03 | 80, 2,131 CPU-s | 80, 1,829 CPU-s | 56, 1,246 CPU-s | the strip row, every t row and x |

L = 3,791.25 is p1A's lref (the proved floor). Every non-hot leaf above 1.08 L is in (2,1)'s side x ≤ 0, at t rows
3–4 and σ rows 5–7, that is next to u* and next to the strip. **No interior leaf read is above 1.8 L**: L0/1791's
6,788.56 is 1.7906 L.

**R-SCOPE-P's "34 above 1.08 L" is not reproduced.** I count 31 at s_b = 10⁻⁴ and also 31 at 3·10⁻⁴ (tools/check34.py;
computed) on the same 42 cells above L. 34 is the count above any threshold in (3,938.9, 4,018.4], for instance
1.05 L = 3,980.8. Recorded, not repaired.

### 2.4 What the proved floor samples

PREFLIGHT's L table (S/pflt/k3scan/L_1A.json, md5 1ea52d1b; L = 3,791.25 at θ 11/16, s_b 10⁻⁴) is the maximum of k3's
proved lower ends over points **on the boundary u_b(v) of D^κ**, on RIG-LIE2's provisional background: the glob scan
takes σ from −1 to 1 in steps of 0.02 **at x = ±1 only**, and the fine scan x = −1 and −0.999 (k3scan/chain1.sh and
scan.py, read). ⟨SCANPROF⟩

## 3. What 'thr' leaves at DONE.json

**The rule.** Under 'thr' a leaf refines while its k3 at the run's constants is at least 21,332.03 (`is_hot`); children
carry min(own, parent's) letters, so a child's k3 never exceeds its parent's at any (θ, s_b) (k3 is nondecreasing in
every letter). DONE.json is written when no leaf is hot, or at maxlev 5 with `complete: false` (wpd.py l.720–725, read).

**Where it acts.** Only the strip rows are hot at level 0: about 320 leaves over the four elements (80 per element read in
three; estimated for the rest of (2,1) and for (2,2)), with k3 from about 4·10⁴ to 1.85·10⁷, that is 2 to 870 times the
threshold. Their descendants are refined until each falls below 21,332.03, and not further.

**K₃ at DONE is likely within a few per cent below 21,332 (estimated).** The hot parents' values are spread over two and
a half decades. Whatever the contraction per level, some children of some parents land just under the threshold and
stay there, and with thousands of strip leaves the largest of them sits close to it. The strip-tree model
(tools/striptree.py; §4.3) gives a largest leaf of 21,295–21,332 in every case in which 'thr' completes. The non-strip
leaves are untouched by 'thr', so their largest, 6,788.56 so far (L0/1791), stays as it is (PROVED, as stored). So the
K₃ that 'thr' leaves is set by the strip descendants, not by L0/1791, and it is about 5.6 L at the run's constants. I
call this scenario **Bhigh** below; **Blow** is the cover's own maximum (6,788.56 at the run's constants), which is what
'thr' would leave if the strip descendants ended far below the threshold, and is also, to within 0.5 %, what retol 0.8
leaves (§4).

**Whether 'thr' completes by maxlev 5 (estimated).** In the model it completes when the excess over the strip's true
value contracts by a factor of 8 or more per level; with a factor of 4 it does not complete by level 5 when the strip's
true value is 5,000 or more. The recorded contraction factors of the excess from level 0 to 1 are 4.7 at a tight interior
cell (WP-GF §3.5, cell 1000: 3.7 % to 0.8 %), 17 to 87 for the pilot's couplings (R-WP-PROV §5: 88× to 2–6× over the
point value) and about 360 at WP-D's 1S point cell in the u* column (472× to 1.12–2.31×); the loosest level-0 enclosures
contract fastest, and the strip's are the loosest there are (10³–10⁴ times the interior's). So completion by level 5 is
likely, but not measured. If DONE.json says `complete: false`, R-WP-PROV step 1a applies as written (§7).

**What 'thr' itself costs (estimated).** The model adds 10,184–11,240 cells at a contraction of 16 and 22,784–25,784 at
8 (T from 2,000 to 5,000), against WP-D's 9,100–13,000 cells in all. So 'thr' alone may run up to twice WP-D's figure if
the strip contracts as slowly as 8 per level. That moves DONE.json, not this decision.

## 4. The cost of A and of intermediate tolerances

### 4.1 Unit costs

| item | per new cell | source and label |
|---|---|---|
| letters | 20.5 CPU-s | WP-AX's measurement as R-WP-PROV §5 gives it; p1A's own chunks.log: median about 21 CPU-s per cell on 32-cell chunks (16–25; the recent chunks c64–c66 16.0–17.5), about 54 on 8-cell chunks, i.e. about 350 CPU-s per chunk plus 10 per cell (computed) |
| couplings (cpl addq) | 12.7 CPU-s | R-WP-PROV §5 (measured by WP-AX) |
| ℱ (cpf2 addq) | 45.5 CPU-s (155.4 at MMAX 3) | the same |
| ax addq | about 0.002 CPU-s | the same |
| L4 | 0 | 042da6c7 (read): with `enable --l4 0` Λ₄ is computed on level 0 only; every other level takes the parent's values |
| 𝒞_f (CF), 𝒢^ρ, 𝒢^Φ | 0 | per element, not per cell (read) |
| all, per new cell | **78.7 CPU-s** (189 at MMAX 3) | sum; 8 children = 630 CPU-s, R-WP-PROV's figure for a refined leaf |
| disk | about 15 KB | 1 KB of letters (WP-D, computed; 28 KB per 32-cell chunk here) plus about 14 KB of sidecars (the rwpax pilot's cpl, cplb, cplc, cpf2 and ax files, 111 KB per 8-cell chunk; computed, an upper figure) |

Every addq walks every level present, so a post-pass costs the same per cell whether the cell is a leaf or a refined
parent, and the passes on the 'thr' cells are owed under every option. Only the cells a retol adds are the option's cost.

**Wall time is set by the serial passes.** cpl and cpf2 run as addq, one serial process each with no claims, and the
reader-confirmed recipes require each to run alone after DONE.json, with no retol, enable or other addq beside it
(R-SCOPE-W m8; R-WP-CPL M3: an addq during a retol can lose one of two config.json writes). So per new cell the wall time
is 10.25 s of letters (two workers) plus 58.2 s of addq on one core: 1,262 new cells a day, whatever cores are free.
(The same arithmetic puts the post-passes on the 'thr' cells at about 8.8 days for 13,000 cells, against SCOPE-W's
2.6–5 days, which divides 125–240 CPU-h by two cores; estimated, outside this decision.)

### 4.2 Contraction, levels and leaves refining per level

No level 1 exists, so the child/parent contraction is **not measured** here. tools/contraction.py is ready for it
(child/parent own-k3 ratio by element, level and kind: strip, beside the strip, interior; selftest on synthetic
children passed); it reads the census and exits with "level 0 only" today. From the records (read): the excess over the
true value contracts by 4.7 per level at a tight interior cell, 17–87 for the pilot's couplings, about 360 at WP-D's
loosest cell (§3). I sweep 4, 8 and 16.

A retol after 'thr' refines two populations:

1. **The strip descendants 'thr' left between (1 + tol) L and 21,332** (thousands; the model gives 1,684–11,995 above
   1.8 L and 2,853–21,802 above 1.08 L at contractions 16 and 8). Each must come down from up to 21,332 to under the
   tolerance: one to three more levels, eight cells per refined leaf per level. This is most of the cost.
2. **The interior leaves above (1 + tol) L**: 0 above 1.8 L, 2 above 1.5 L, 14 above 1.25 L and 31 above 1.08 L in
   (2,1)'s 552 cells read (computed), perhaps twice that over the whole cover (estimated, for (2,1)'s unread side and
   (2,2)). Cheap if they end; they end only if their true values are under the tolerance.

### 4.3 Whether each tolerance ends

A retol ends only if the true sup of k3 is under (1 + tol) L everywhere a leaf may meet D^κ. Two places decide it:

- **Next to u* and the strip at x near 0 in (2,1)** (L0/1791 and its neighbours). The level-0 value is 6,788.56; L's scan
  has no point there (x = ±1 only, §2.4). For tolerance 0.08 the leaf's level-0 overestimate must be at least 1.66; for
  0.25 at least 1.43. Near RIG-LIE2's point (x = −1, v ≈ 1.53), the level-0 values 4,849–5,254 are 1.27–1.38 times L's
  point value (3,791–3,830), consistent with WP-D §4.1's 1.47 on the provisional cells (1.6 times wider in t), so the
  overestimate there is about 1.3 (estimated). σ row 7 at t row 4 rises from 4,150 at x = −1 to 6,789 at x = 0. If that
  rise is real, the true value near x = 0 is about 5,000–5,200 at an overestimate of 1.3, above 1.25 L and 1.08 L, and
  **A and tolerance 0.25 do not end** (estimated). If the rise is the enclosure's (the strip's k3 enclosures peak at x = 0
  by ten times), they may end.
- **In the strip itself.** The strip's true sup T is not known at x near 0 either. Tolerance 0.8 ends if T < 6,824; 0.25
  if T < 4,739; 0.08 if T < 4,095.

A retol that does not end is still sound: children never raise k3, so a retol stopped at maxlev (or changed to a looser
tolerance) leaves a K₃ no larger than the one before it, and K₃ is then the largest leaf, whatever the tolerance. What
it loses is the CPU.

### 4.4 The cost table (estimated; tools/optcost.py over striptree.json)

New cells beyond 'thr' (none for B), CPU-h at 78.7 CPU-s per cell, wall days on the serial recipe (letters + addq), disk.

⟨COSTTABLE⟩

## 7. The procedure at DONE.json

RUN = S/wpdp/runs/p1A, P = S/wpdp. The owner runs every command; nothing here was run by me.

**Step 0. Both workers have exited.** `next` answers DONE and each worker leaves. Check with bracket patterns (R-WP-GF
§8 step 1), for example `pgrep -af '[w]orker.sh .*p1A'` and `pgrep -af '[w]pd.py .*p1A'`, both empty, and no
directory under RUN/claims/L* or RUN/claims/refine_*.

**Step 1 (R-WP-PROV step 1a).** Read RUN/DONE.json and the last line of RUN/refine.log.
- `"complete": true` and `"hot": 0`: go on to step 2.
- `"complete": false` (maxlev 5 reached with hot leaves): K₃ is not read. The owner runs
  `python3 $P/wpd.py retol $RUN thr --maxlev 7` (two levels past the last; `retol` renames DONE.json to
  DONE.json.tol_thr and removes claims/refine_L05), then `bash $P/run/wpd_run.sh resume $RUN 2`, and returns to step 0
  at the next DONE.json. The model expects this only if the strip contracts by less than about 8 per level (§3).

**Step 2. Read K₃ and the element factors.**
- K₃ at the run's constants: the last refine.log line's `cases.1A.k3_upper` (over leaves with may; PROVED about p1A's
  background).
- K₃ at each candidate row's (θ, s_b): `python3 $P/wpd.py k3at $RUN 1A --sb 3e-4 --mu 1e-5 --theta 5/8`, and the same
  with `--theta 11/16` and `--theta 3/4`. It reads the store and DONE.json only, and prints `k3`, `refinement_finished`,
  `complete` and `hot_left`.
- 2𝒢^ρ for all four elements from RUN/gphi/el_*.json; the binding element is the one with the largest 𝒢^ρ.

**Step 3. Decide** by the rule in §6, on the table in §5 (interpolated in log K₃; or rerun S/k3dec/eval/sc.sh with a
K3 table built from step 2's values: tools/mktables.py takes the scale factor).

**Step 4 (only if a tolerance is chosen).**
- `python3 $P/wpd.py retol $RUN <tol> --maxlev <M>`. It sets the rule, raises maxlev to M, appends to tol_history,
  renames DONE.json to DONE.json.tol_thr, removes claims/refine_L<last>, and prints "rule 'thr' -> <tol>; maxlev M; the
  next refine (of level L) applies it to every leaf". M is the budget: the last level present plus the number of levels
  the coordinator will pay for (§4.4).
- `bash $P/run/wpd_run.sh resume $RUN 2`.
- **Per level**, read each new refine.log line (`level`, `leaves`, `hot`, `cases.1A.k3_upper`). Stop the pass early if
  `hot` has not fallen by at least four times since the previous line, or `k3_upper` has not fallen, or the cells written
  exceed the budget. To stop cleanly: `python3 $P/wpd.py retol $RUN <tol'> --maxlev <current level>` with
  (1 + tol') L just above the current `k3_upper`, then resume; the next refine finds no hot leaf and writes DONE.json with
  `complete: true` at once (wpd.py l.720–725). A pass that reaches M with hot leaves writes `complete: false`; the same
  retol to tol' turns it into `complete: true`, so R-WP-PROV step 1a passes. K₃ is sound in either case (§4.3).
- Never run `retol` while any addq runs (R-WP-CPL M3), and never after R-WP-GF §8 step 2 has begun: 042da6c7's L4 and CF
  jobs are gated on DONE.json, and a retol renames it.

**Step 5. Post-passes, in R-WP-GF §8's order,** once and over the final cover:
1. both workers have exited at DONE.json (step 0 again if a retol ran);
2. cpl addq with S/cplmod_p1A under 15288c29, repeated until it writes 0 chunks; cplcheck; verify;
3. optionally finish (verify and pack; it does not touch the store);
4. the 042da6c7 install (atomic, worker.sh's patch, l4/), selftest 65 of 65, `enable --l4 0 --cf --cf-phic fast`,
   resume;
5. when the workers exit again: verify;
6. cpf2 addq with S/cpfmod2gf_p1A (c097ac5a), detached, until 0 chunks; cpfcheck2; verify;
7. ax addq with S/axmod_p1A (f99b6236, WPAX_CPF=cpf2) until 0 chunks; axcheck_fix, axcheck, verify;
8. K₃ needs no further check;
9. finish.

Every addq walks every level present, so the cells a retol adds are covered by these same commands with nothing extra.
If a retol is decided after step 2 has begun (not advised), run it after the current addq ends, then repeat steps 2–7:
each addq skips chunks it has done.

**S5's timing.** S5 does not depend on K₃ (C1) and runs on the reference rerun's two cores when that ends (about 14 Dec,
19:00–21:00 UTC); it does not compete with p1A's workers or with the serial addq passes. Per R-SCOPE-W m6, set S5's tail
tolerance below the lowest target the chosen K₃ allows: under B that is Bhigh's ϱ_t at the chosen row (§5), so that a
later tighter K₃ only relaxes it and S5 need not run again.

## 8. What is left open

1. **Level 1 is not written.** The contraction per level (child/parent), which sets every cost figure's exponent, is
   estimated from three recorded cells, not measured on p1A. tools/contraction.py measures it the moment level 1 exists
   (copy the level-1 chunks with tools/copychunks.py, then census.py, then contraction.py; a few CPU-seconds).
2. **K₃ under 'thr' is a model figure** (about 21,300 at the run's constants) until DONE.json. Its value at the rows'
   (θ, s_b) assumes the strip descendants scale like L0/1791 (Bhigh); tools/hotratio.py checks that on the hot level-0
   parents (§5), not on the descendants.
3. **The true k3 near x = 0 next to u* and the strip in (2,1)** is unsampled: L's scan has x = ±1 only. It decides
   whether A or tolerance 0.25 can end. A point evaluation of k3 on production ĝ at three or four points of L0/1791's
   box (x = 0, −1/16, −1/8; v near the strip; u near u_b) would settle it. I did not run it: on production ĝ it needs
   p1A's case blocks (407 MB) or a re-parse of case.txt, and reading the run's blocks with the run's engine came too close
   to running a program of the run against p1A. On the provisional background (rig4l2's nodeval, as PREFLIGHT's scan)
   it would cost about 2 CPU-s per point and is the cheaper first look.
4. **(2,2) and the rest of (2,1)** are unread (888 of 2,880 level-0 cells); (2,2)'s 𝒢^ρ is still running. Either can
   change the binding element or the interior maximum.
5. **The S_F loss and the K₃ loss are measured apart.** The H run on both (WP-PROV2's) is what gives the combined loss;
   R-SCOPE-W M2's structure says it lies between the larger and the sum (§5).
6. **R-SCOPE-P's 34** (against 31 here) and **SCOPE-W's 2.6–5 days of post-pass wall time** (against about twice that
   on the serial recipe) are recorded, not repaired.
