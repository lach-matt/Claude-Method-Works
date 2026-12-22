# WP-L4 decision: how Λ_4 and Λ^R_4 enter the jets pass

First written 2026-12-12 01:51 UTC. Rewritten at 04:10 UTC with the measurements finished since, and again at 05:46 UTC.
The 12-cell only4 job (J4) was stopped by its timeout after the long run started, so the per-cell cost below is a range.
The decision does not depend on where in that range it falls.

**Decision.** Λ_4 and Λ^R_4 enter later, through their own claimable job kind `L4 LEV CHUNK`, which is a patch to R-WP-D's
fixed wpd.py. They do not go into the letters chunks: there is no version-2 store. They do not go through addq either.
- Level 0 only is computed: 2,880 cells for (1, D_A).
- Every finer cell takes its level-0 ancestor's record. That is a valid upper end, because a parent's sup bounds the child's
  (child ∩ parent).
- By default `next` hands out an L4 job only once the letters are DONE, so no letters job ever waits for one
  (`--l4-when done`). `--l4-when idle` also uses the idle tail of each level.
- 𝒞_f's inputs are one more 𝒢^Φ job kind (`CF I J`, `enable --cf`), gated the same way.
  The recommended phic is R-PHI-F's fast one (`--cf-phic fast`).

Labels: computed (measured here), read (from another report), estimated (a model over measured numbers),
FLOAT (computed from floating-point inputs with no enclosure).

## Measured cost of the order-six words

All rows are on WP-D's pilot chunk L00/c00234, 4 cells, one chart side, except where a row says otherwise.

| job | CPU-s | VmHWM | label |
|---|---|---|---|
| letters at N = 5, as stored by WP-D | 210.9 | 336 MB | read (chunk meta) |
| letters at N = 5 (`full5`), today's load | 316.3 | 220 MB | computed |
| the same letters from order-6 jets (`old6`) | 481.0 | 328 MB | computed |
| the new words only (`only4`, the L4 job's work) | 1,463.1 | 343 MB | computed |
| old and new words together (`full6`) | 1,372.1 | 342 MB | computed (another load window) |
| L4 job end to end on production ĝ (tB2 L00/c00100, 2 cells) | 1,452.0 | 129 MB | computed |
| only4 on 12 cells (seed 2, c00187) | more than 2,040: stopped by its 5,900 s timeout once p1A's workers took the CPUs | 564 MB (flat over its last 87 min) | computed (a lower bound) |

Most of the cost of a letters6 call is fixed, so the L4 job takes a whole chunk of the long run in one call
(`--l4-batch 32`, the default).

Model of one call, c(n) for n cells (estimated):
- **Central.** c(n) ≈ 1,183 + 70 n CPU-s, giving **107 CPU-s per cell at batch 32**.
  - The slope takes WP-D's N = 5 letters fit (177.1 + 8.44 n, read): slope over intercept 0.048, times about 1,440 per call.
  - That slope agrees with J4's lower bound, (2,040 − 1,463)/8 = 72.
  - The intercept is anchored at the 4-cell job.
- **Optimistic.** c(n) ≈ 1,441 + 5.5 n, giving **50 CPU-s per cell**. This is the 2-cell production job against the 4-cell
  pilot job. They run on different backgrounds, so this slope is the weaker evidence.
- **Memory.** About 28 MB per cell (J4 against the 4-cell job), so about 1.0–1.2 GB at 32 cells, under the 2.4 GB limit.
  The worker halves the batch if a job ever reaches the limit.

## Extra cost per cell of each route

| route | extra CPU-s per cell | cells | total | on the K3 critical path? |
|---|---|---|---|---|
| version-2 store: every letters job computes the new words, from one N = 6 jet pass | 58–114 (only4 50–107, plus +7 for the old letters at N = 6: ×1.52 of N = 5's 14), against N = 5's 14: ×5 to ×9 | every cell of every level, 9,100–13,000 (read: WP-D) | **+147 to +412 CPU-h** | yes |
| addq as it stands | 50–107 | every chunk of every level, 9,100–13,000 (verify requires it) | **128–386 CPU-h, in one serial process** | no, but 5–16 days of wall time on one CPU |
| L4 job, level 0 only (chosen) | 50–107 at level 0; finer levels only read their parent's record | 2,880 = 88 chunks of 32 + 8 of 8 | **43–88 CPU-h**, shared by the workers | no (`when done`) |

Labels for this table:
- Per-cell figures at batch 32 are estimated from the model above.
- At batch 4 the measured extra cost of a version-2 letters job is +1,056 to +1,628 CPU-s per 4 cells, computed: full6, or
  old6 + only4, against full5.

Wall time after DONE, with `when done` and p1A's two workers (estimated): level 0's Λ_4 takes 22–44 h and (1, D_A)'s 𝒞_f
inputs with the fast phic about 17 h (34 CPU-h on two workers), so 39–61 h in all. This affects no K₃ figure. It can be shortened in two ways:
- `--l4-when idle --cf-when idle`, which uses the idle tail of every level, at the price of a worker sometimes holding one
  job when the next level's chunks appear;
- more workers once the letters are DONE.

## Why

- **R1.** Nothing in the long run waits for Λ_4 or Λ^R_4. K₃, k₃^ψ, k₃^ψ(ν), the refinement rule and WP-H use Λ_1..3 only
  (k3b.k3 sets Lk[4] = 0). Only package P reads Λ_4 and Λ^R_4 (WPP §2.4: Lk4, LR4).
- **R2.** A version-2 store would multiply every letters job by 5 to 9, on every cell of every level, on the critical path. It also
  changes the old letters: computed from order-6 jets, they move by +3.5·10⁻¹⁵ to +3.0·10⁻¹⁴ relative (computed, all larger).
  That is harmless, but the run would no longer reproduce WP-D's validated N = 5 numbers bit for bit. Running letters.py at
  N = 5 beside the new words at N = 6 in the same job shares nothing, so it costs what the separate job costs.
- **R3.** Level 0 is enough for package P. Multiplying Lk4 and LR4 by 10 at every node of WPP's four dumps moves WPP's outputs
  as follows (computed, FLOAT inputs):
  - grq: by at most +0.55 % (case (2, D_A)); +0.14 % for (1, D_A); 0.022 % and 0.008 % for the D* cases.
  - KD: by at most 0.077 %.
  - K, Kp, Kr, K0: not at all.
  - For scale, Lk3 and LR3 ×2 move grq by up to +1.0 %.

  On pilot cell c00234 the level-0 upper ends are 13.6–17.2× the point letters at one interior point (computed, val6) and
  1.9–13.6× the largest of 27 FLOAT point values per cell (computed, val6dense: 108 points). By linear interpolation
  (estimated), cells of zero size could gain at most about 0.25 % of grq for (1, D_A) and 0.95 % for (2, D_A), and nothing
  on the K family. Part of the width is the Taylor model's own overestimate and does not shrink with the cell, so the real
  gain from finer levels is smaller still.
- **R4.** addq is the wrong vehicle as it stands. It runs as one serial process with no claims, so the worker pool cannot share
  it. verify then demands the extra field on every chunk of every level. It has no level or parent information, so child ∩
  parent would have to be formed at read time. And the jets it keeps are order 5, which order-six words cannot use.
  The L4 job keeps addq's record format: a file beside the chunk (`cNNNNN.l4.npz`), bound to the chunk's sha256 and checked
  by verify. To that it adds claims, resume, parents and levels.
- **R5.** The patch is backward compatible. A run without the config fields `l4` and `cf` behaves as R-WP-D's fixed v1: all
  34 of R-WP-D's selftest checks print the same lines. code/ is unchanged, and letters6.py and phic_fast.py sit in l4/, so a
  running run keeps passing `work`'s engine check. It can be switched on mid-run: stop the workers, swap wpd.py and
  worker.sh and add l4/, run `wpd.py enable RUN --l4 0 [--cf --cf-phic fast]`, then resume.

## 𝒞_f (one more 𝒢^Φ kind)

- `CF I J`: prodbg.gphi_element_prod, unchanged, at μ = the least binary64 number ≥ the case's decimal μ, with kmax = 4.
  It runs per element over the 𝒢^ρ cover and is checkpointed per batch.
- Each job does `--cf-slice` batches (default 8) and returns its worker to `next`.
- Validated with PHI-G's test (c) at μ = 1e-5 (tB2 element (1, 1), point P1, three x-nodes) against gres5's floats:
  every k ≤ 4 is contained. The ratios to the float are 1.0000–1.1995 for Gw and 1.0000–1.0857 for Gmax (computed).
  - Adopted phic and fast phic agree to +3.8·10⁻¹⁵ … +2.2·10⁻⁸ relative (computed); the fast one is always the larger.
- Cost per cell at batch 1:
  - adopted phic: 187–192 CPU-s, about 1.07–1.10 GB (computed);
  - fast phic: 38–45 CPU-s, about 0.88–0.89 GB (computed);
  - fast phic at batch 12 with stage 2 one cell at a time (s2batch 1, PHI-F's case-μ setting): 12 cells in 282.6 CPU-s,
    **23.6 CPU-s per cell**, VmHWM 993 MB; verify 0 problems (computed, tB2f12b, under p1A's load). Cell 0's Gmax_k is
    bitwise equal to the batch-1 run's for k = 0..4 (computed).
  - fast phic at batch 12 without s2batch: abandoned at RSS 2,474 MB, over the 2.4 GB guard (computed). prodbg passes no
    s2batch, so the patch wraps the fast phic's gphi_cells to default it to the run's recorded s2batch (`--cf-s2batch`,
    default 1).
- For (1, D_A), 4 elements × 1,296 cells = 5,184 cells (read: WP-D). That is about **34 CPU-h with the fast phic** at batch 12
  and about **276 CPU-h with the adopted one** at batch 1, about ×8 (estimated from the per-cell figures).
- The weights z, z̲ of the energy identity are read by none of this. The z_(q,α) in 𝒢^Φ are 𝒢^Φ's own weights, built from μ,
  n_α and p_γ.
