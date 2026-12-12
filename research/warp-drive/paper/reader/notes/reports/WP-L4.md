# WP-L4: Λ_4, Λ^R_4 and 𝒞_f's inputs for the jets pass

WP-L4, 2026-12-12. The work started at 23:51 UTC on 2026-12-11. A first instance was stopped at about 03:20 UTC; a second
resumed at 03:32 and finished. S is
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, and all work is in
S/wpl4/.

**R-WP-L4's fixed copy (2026-12-12).** Every change is marked [R-WP-L4]; the review is S/reader/reviews/R-WP-L4.md. The
patch to install is R-WP-L4's S/rwpl4/code_fix/wpd.py.diff (wpd.py c0bb1c5ac64fe0086fdba0b50f4e2675), with WP-L4's
worker.sh.diff and l4/ unchanged.

Labels:
- **PROVED**: with the inputs it is proved about.
- **computed**: measured here by a program, nothing proved about it.
- **FLOAT**: floating point, no enclosure.
- **estimated**: a model over measured numbers.
- **read**: taken from a named report or file.

## 0. Summary

**Decision.**
- Λ_4 and Λ^R_4 enter later, through their own claimable job kind `L4 LEV CHUNK`, patched into R-WP-D's fixed wpd.py.
  There is no version-2 store and no addq.
- Only level 0 is computed: 2,880 cells for (1, D_A). Every finer cell takes its level-0 ancestor's record (child ∩
  parent).
- By default the L4 jobs run only once the letters are DONE, so they never delay K₃.
- 𝒞_f's inputs are one more 𝒢^Φ job kind, `CF I J`, with R-PHI-F's fast phic recommended.

**Built.**
- `l4/letters6.py`, the order-six words with outward real-word sums.
- The L4 and CF job kinds in wpd.py and worker.sh: config fields, `enable`, scheduling in `next`, and checks in `verify`.
- 28 new selftest checks; every new claim has a negative control among them. R-WP-D's 34 checks print the same lines.
  [R-WP-L4] Two controls do not kill a wrong formula: a mutant with SAFE4 = 1.0 and one with L4 = L4x (no max with
  L3; the mock L4x is 40 × L3) each pass all 62. The fixed copy adds 3 checks for its fixes (65 in all).
- A patch against R-WP-D's fixed code (§8).

**Costs (estimated from computed jobs).**
- Λ_4: 50–107 CPU-s per cell at batch 32, so 43–88 CPU-h for level 0.
- A version-2 store would instead add +147 to +412 CPU-h on the K₃ critical path.
- 𝒞_f with the fast phic: 23.6 CPU-s per cell (computed at batch 12), about 34 CPU-h for (1, D_A)'s 5,184 cells. The
  adopted phic costs ×4.3 as much per cell at batch 1 (191.9 against 44.9 CPU-s, computed), and about ×8 against the fast
  phic at batch 12 (estimated).
- With `when done` and p1A's two workers, the two kinds add about 39–61 h of wall time after DONE.

**Left.**
- Installing and enabling the patch in p1A. [R-WP-L4] Not now: after p1A's v1 workers have exited on their own at
  DONE.json and after the coupling addq, with R-WP-L4's fixed wpd.py (§9).
- Finer-level Λ_4 is not computed, by decision.
- 𝒞_f is validated at one point of one element.
- Forming 𝒞_f = 2𝒮₀[…] from the records is package P's step.

**Weights.** Nothing built here reads the energy identity's weights z, z̲. Λ_4 and Λ^R_4 are jets of ĝ only. The z_(q,α)
inside 𝒢^Φ are 𝒢^Φ's own weights, built from μ, n_α and p^(i)_γ.

## 1. The decision and its numbers

The full text with its tables is S/wpl4/DECISION.md. The core follows.

**Why not a version-2 store.** Only package P reads Λ_4 and Λ^R_4 (WPP §2.4, read). K₃, k₃^ψ, k₃^ψ(ν), the refinement
rule and WP-H use Λ_1..3 only (k3b.k3 sets Lk[4] = 0, read), so nothing in the long run waits for them.

A version-2 store would cost the following:
- Every letters job would carry the order-six words, on every cell of every level (9,100–13,000 cells, read: WP-D), on
  the critical path.
- That is 58–114 CPU-s extra per cell against N = 5's 14, i.e. ×5 to ×9, or **+147 to +412 CPU-h** (estimated).
- The old letters would come from order-6 jets. They move by +3.5·10⁻¹⁵ to +3.0·10⁻¹⁴ relative (computed, all larger), so
  WP-D's validated N = 5 numbers would no longer be reproduced bit for bit.
- Running letters.py at N = 5 beside the new words at N = 6 in one job shares nothing, so it costs what a separate job
  costs.

**Why not addq.**
- It runs as one serial process with no claims.
- verify would demand the field on every chunk of every level: 128–386 CPU-h, 5–16 days on one CPU (estimated).
- It has no parents or levels, and the jets it keeps are order 5.

The L4 job keeps addq's record format and adds claims, resume, parents and levels.

**Why level 0 is enough.** Multiplying Lk4 and LR4 by 10 at every node of WPP's four dumps changes WPP's outputs as
follows (computed, FLOAT inputs):

| output | change |
|---|---|
| grq | at most +0.55 % (case (2, D_A)); +0.14 % for (1, D_A); 0.022 % and 0.008 % for the D* cases |
| KD | at most +0.077 % |
| K, Kp, Kr, K0 | none |

For scale, Lk3 and LR3 ×2 move grq by up to 1.0 %.

On test cell c00234 the level-0 upper ends are 2.1–17.2× the point letters at one interior point per cell, and 1.9–13.6×
the largest FLOAT letter over 27 points per cell (computed, §5.1). Cells of zero size could therefore gain at most about
0.26 % of grq for (1, D_A) and 0.99 % for (2, D_A), and nothing on the K family (estimated, by linear interpolation of
the ×10 and ×100 runs). [R-WP-L4: recomputed from meas/wppsens.json at ×17.2; the original said 0.25 % and 0.95 %. At
the 19.8× ratio against the smallest point value of §5.1 D they are 0.30 % and 1.15 %. The widths are one pilot chunk's
on the provisional background; production's level-0 widths were not measured. WP-D F4 measured level-0 k₃ widths of ×471
for D* near u*, where WPP is far less sensitive (grq +2.5 % at ×1000 for (1, D*), +0.9 % for (2, D*)). `--l4 all`
remains available.]

**Cost of the chosen route.** Level 0's 2,880 cells are 88 chunks of 32 and 8 of 8, each taken in one letters6 call.
- Model of a call (estimated):
  - **central**: c(n) ≈ 1,183 + 70 n CPU-s. The slope is WP-D's N = 5 slope-to-intercept ratio applied to the order-six
    call. [R-WP-L4] It is just below the 12-cell job's lower bound of 72 (that job ran partly under p1A's load); with
    slope 72 the 32-cell call costs about 109 CPU-s per cell, so read the upper end as "about 107–109".
  - **optimistic**: c(n) ≈ 1,441 + 5.5 n, from the 2-cell production job against the 4-cell pilot job.
- That gives **50–107 CPU-s per cell and 43–88 CPU-h for level 0**.
- Finer levels only read their parent's record.
- Memory is about 1.0–1.2 GB at 32 cells (estimated from 343 MB at 4 cells and 564 MB at 12).

## 2. Construction of Λ_4 and Λ^R_4, and why each end is outward

def:tl5-hfg-graded (87:5204, read) asks two things:
- Λ_k bounds |ℒ^B π^Z|, |ℒ^B Γ′[π^Z]|, |ℒ^B D̂Γ′[π^Z]| and |D̂ℒ^B Γ′[π^Z]| for |B| ≤ k − 1 and Z ∈ Γ, and Λ_k is
  nondecreasing in k.
- Λ^R_k bounds |ℒ^B R̂| for |B| = k.

So:

    Λ_4 = max(Λ_3, L4x),  with L4x the largest of the |B| = 3 levels of the four kinds P, G1, G2, G3;
    Λ^R_4 = the |B| = 4 level of R̂.

The steps, each an upper end over the cell:

1. **Jets.** `cells3.cell_jets_tmk_shared(bg, cells, 6)`: the Taylor-model jets of ĝ that letters.py takes at order 5,
   taken here at order 6 (K = 3). Every coefficient is a ball enclosure over the cell. The engine (ball.py, tmk.py,
   cells3.py, che.py) is WP-D's, unchanged, and its md5s are in each run's config.json.
2. **Words.**
   - They are built by letters.py's own calls (che.Chart.lie, cov, gprime, riemann_up), in the same order on the same
     tensors.
   - P, G1, G2 and G3 words of length 3 carry 4, 5, 6 and 6 derivatives of ĝ, and ℒ^B R̂ with |B| = 4 carries 6; hence
     N = 6. §5.1's control N1′ confirms these counts.
   - The value enclosure over the cell is the jet's order-0 coefficient, and that is what is normed.
   - The walk differs from letters.py only in order. The suffix tree of the target words is walked depth first, and a
     tensor is dropped once its subtree is done. That changes memory, not numbers: letters6's walker at N = 5 reproduces
     letters.py's stored letters bit for bit (§5.1).
3. **Norms.** `che.Chart.norm2`, then sqrt(upper)·(1 + 4u) + η. This is letters.py's nval, unchanged: the squared norm's
   upper end, rounded up through the root.
4. **Real words.** As in letters.py, the triangle inequality over the complex expansion (che.expand_abs, exact dyadic
   coefficients), valid at every point of the S³ fibre.
   - The new levels have 1,715 real words per Z-kind and 2,401 for R̂, up to 256 complex terms each, over 195 matrix
     columns.
   - 38 of those columns are shorter labels, because K12 and K34 shorten words. 'only4' norms every column; a selftest
     check shows that the full-length words alone miss 38.
   - The sum is one product of a nonnegative matrix with nonnegative values. In any summation order the relative
     rounding of a row is at most γ_(n+1) ≈ 1.6·10⁻¹³ for n < 700. The factor SAFE4 = 1 + 4·10⁻¹² on the maximum covers
     it and its own rounding.
   - A non-finite value gives +inf.
5. **Λ_4 = max(Λ_3, L4x)**, with Λ_3 the chunk's stored, already intersected Λ_3. This is allowed because Λ_k is
   nondecreasing in k, and |B| ≤ 2 is bounded by Λ_3.
6. **Child ∩ parent.** A parent's upper end bounds a sup over a set that contains the child, so min(child raw, parent)
   is an upper end. A level the run does not compute takes raw = +inf and so carries its parent's value.
7. **Failures.** A batch that fails an assertion is halved; a single failing cell gets +inf.

**PROVED:** the L4 record's L4x, LR4, L4 and lev_<kind>_3 are upper ends over each cell for the run's background
coefficient table. This is given the correctness of the engine's ball and Taylor-model arithmetic (che, tmk, ball,
cells3), which is the same premise as WP-D's letters. §5 tests that this holds in fact.

## 3. The L4 job

- **Config.** `l4 = {levels, batch, N 6, words 'only4', when}`, written by `wpd.py enable RUN --l4 0` (or by init).
  `--l4-batch` defaults to 32, one call per chunk of p1A, because a call's cost is mostly fixed.
- **Record.** `store/Lnn/cNNNNN.l4.npz` with its `.sha256`, written atomically, bound to the chunk's sha256 and cell ids.
  - Fields: L4x_raw, LR4_raw, L4x, LR4, L4 and lev_P/G1/G2/G3_3.
  - Meta: letters6's md5, the engine md5s, N, batch, failures, CPU-s, VmHWM and timing.
- **Scheduling.** `next` hands out `L4 LEV CHUNK` after every letters and 𝒢^ρ job.
  - With when = 'done' (the default) only once DONE.json exists.
  - With 'idle' whenever no letters or 𝒢^ρ job can be claimed.
  - A finer level's job waits for its parents' records.
  - The run is DONE only when every chunk of every level has an L4 record.
  - [R-WP-L4] So DONE.json, which refine still writes when the letters are done, no longer means the run is done, and
    the workers run on after it. In WP-L4's code verify did not count a pending L4 record or an unwritten C_f element as
    a problem even with DONE.json present, so `wpd_run.sh finish` would pack a partial set with "verify: 0 problems"
    (demonstrated on a copy). The fixed copy counts them as problems once DONE.json exists, as v1 does for 𝒢^ρ elements.
  - [R-WP-L4] The l4 job and verify hold each computed record to letters6.py's md5 as enable recorded it.
- **verify** checks each record for:
  - checksum, version and background;
  - binding to its chunk;
  - computed or inherited, as the run says;
  - each end ≤ its raw end and ≤ its parent's;
  - L4 = max(L3, L4x).
- **worker.sh.** The L4 case retries at half the batch on the memory limit (rc 3), up to 3 tries.
- **Launcher.** wpd_run.sh is unchanged. Its stale-claim release (c?????, refine_L??, el_*_* at depth ≤ 2) covers
  `l4_Lnn/cNNNNN` and `cf/el_I_J`. finish's tar packs store/.

## 4. 𝒞_f as one more 𝒢^Φ kind

- **What is needed.** 𝒞_f = 2𝒮₀[𝒢^Φ_(j′)(μ)] (87:~10509; row C1 of P-APPC2, read) takes 𝒢^Φ_(j′) per element at the case
  μ (lem:tl5-hfphi-residual, 87:10564; 𝒢^q in lem:tl5-hfxi-residual (b)/(c) uses j′ ≤ N = 4).
- **`CF I J`** runs prodbg.gphi_element_prod, unchanged, with these settings:
  - μ = mu_up(case μ), the least binary64 number ≥ the decimal μ. 𝒢^Φ is nondecreasing in μ, and binary64 1e-6 lies below
    10⁻⁶.
  - kmax = 4, over the 𝒢^ρ element cover.
  - Checkpointed per batch; each job does `--cf-slice` batches (default 8) and returns its worker.
- **Record.** `store/cf/el_I_J.npz` holds GJ_k, Gw_k (= 𝒢^Φ_(k)(V_ℓ), what 𝒢^q takes) and Gmax_k for k ≤ 4.
  - A non-finite value is recorded as +inf, and check_cf refuses a NaN.
  - The meta names μ, the decimal μ, the phic, its md5 and s2batch.
- **The fast phic.** `--cf-phic fast` installs R-PHI-F's fixed phic.py (l4/phic_fast.py, 1871c3b7…, PHI-F's case-μ path)
  as the module phic of the CF process only; the 𝒢^ρ jobs keep code/phic.py.
  - It also sets PHI-F's case-μ setting s2batch = 1: stage 2 one cell at a time.
  - prodbg does not pass that argument, and without it a 12-cell batch passed 2.4 GB at tB2 element (2, 1) and was
    abandoned (computed).
  - [R-WP-L4] Stage 2 is cellwise, so every value is a bound whatever s2batch is; the values are not bitwise independent
    of it (R-PHI-F m2: None against 1 differs by 1 ulp at 4 of 24 values). At tB2 element (2, 1), cell 0's Gmax_k from
    the 12-cell batch with s2batch 1 is bitwise equal to the batch-1 run's for k = 0..4; both ran stage 2 one cell at a
    time, so this shows the stage-1 batch did not change cell 0's numbers, not that s2batch does not. The batch's GJ_k
    and Gw_k are ≥ the batch-1 values, as maxima over a batch containing that cell must be (computed).
  - [R-WP-L4] A CF job refuses an environment that sets PHIC_* or PRODBG_* (switches that change phic's or prodbg's
    numbers, PRODBG_MUTANT among them), so the record's phic, md5 and s2batch name everything that sets its numbers.
- **Batch.** The default is 12 cells with the fast phic and 2 with the adopted one.

## 5. Validation

### 5.1 Λ_4 and Λ^R_4

**Test cells.** WP-D's pilot chunk L00/c00234, seed 1: 4 cells, t ∈ [−1/8, 0], s ∈ [−3/8, −1/4], and x in the four cells
of [−1, −1/2].

**Reference.** RIG-S1's lie5c, copied unchanged to S/wpl4/ref/lie/ (lie5c.py a2d7f0b1…, sources.py 44b8cb1b…). It takes
exact Lie derivatives in other coordinates with float jets from numpy's Chebyshev derivatives, and shares no code with
che, bjet or letters6.

**W: word by word at 4 points, one per cell** (val6.py). All 195 order-six labels of each kind (R, P, G1, G2, G3) were
checked.
- Engine thin-ball midpoint against lie5c: max relative difference 8.9·10⁻¹¹ (computed).
- lie5c values inside the engine balls: all of them, none of 975 × 4 outside (computed).
- Ball relative widths ≤ 4.6·10⁻⁷.

**C: containment at the same points.** At every cell the cell's upper end (PROVED, §2) is ≥ the proved lower letter at
the point inside. The proved lower letter is the all-T word, mode 0, lower end: PROVED about the table. The cell's upper
end is also ≥ the engine's point upper end and ≥ lie5c's FLOAT letter.

Cell upper over point letter (computed):

| level | ratio |
|---|---|
| P | 2.13–2.24 |
| G1 | 3.64–4.64 |
| G2 | 13.6–17.2 |
| G3 | 13.5–16.7 |
| Λ^R_4 | 11.6–14.5 |

Cell values (PROVED upper ends): L4x 7,997 / 8,395 / 9,091 / 10,166 and LR4 7,947 / 8,300 / 8,905 / 9,823. The point
letters are about 586–591 and 680–688.

**D: containment at 108 points** (val6dense.py; lie5c FLOAT). lie5c's order-six words at a 3 × 3 × 3 grid in each cell
(t ∈ {−0.1249, −0.0625, −0.0001}, s ∈ {−0.3749, −0.3125, −0.2501}, x at 10⁻⁴ inside each end and the centre), 27 points
per cell, summed into levels by letters6.real_level, the same triangle bound the cells use. Every level is contained at
every point (computed). Cell upper end over the largest of its 27 FLOAT point values (computed):

| level | cell 0 | cell 1 | cell 2 | cell 3 |
|---|---|---|---|---|
| P | 1.95 | 1.93 | 1.95 | 2.03 |
| G1 | 3.08 | 3.27 | 3.60 | 4.08 |
| G2 | 7.74 | 10.34 | 11.74 | 13.61 |
| G3 | 7.44 | 9.44 | 10.69 | 12.39 |
| Λ^R_4 | 6.96 | 7.57 | 8.50 | 9.78 |

The FLOAT values vary across a cell: G2 506–1,033 and Λ^R_4 587–1,143 over the 108 points, where W's single interior
points gave 586–591 for the largest Z-level. Against the smallest point value in each cell the ratio is 15.8–19.8 for G2
and 13.5–16.6 for Λ^R_4. So part of the single-point ratio above is the letter's own variation over the cell, and part is
the Taylor model's overestimate.

**Negative controls.**
- **N1′** (val6lie.py, computed, FLOAT). Zeroing lie5c's field-jet coefficients of order ≥ 6:
  - moves 157 of the 195 R, G2 and G3 words, by a median of 2.8–3.5 % and a maximum of 15–19 %;
  - leaves P and G1 exactly unchanged.

  Zeroing order ≥ 5 moves G1's 157 as well. So W sees the order-six coefficients, ≫ 8.9·10⁻¹¹, and the derivative counts
  of §2 hold.
- **N2′.** lie5c on the other seed's table differs from seed 1 on every word, by at least 8 % relative. By the triangle
  inequality the engine is ≥ 0.08 − 9·10⁻¹¹ off seed 2, so W would reject the wrong table.
- **N3b.** The order-2 levels in place of the order-six ones fail at every cell. L2 is 62–73 against proved lower L4x
  letters of 426–478, and LR2 is 63–72 against proved lower LR4 letters of 486–573 (computed).
  At the 108 points of D they fail at every cell as well: L2 62.3–73.3 against the largest FLOAT Z-level per cell,
  782–1,033, and LR2 63.1–72.4 against the largest FLOAT Λ^R_4 per cell, 1,004–1,143 (computed).
- **N3c.** The order-3 levels (Λ_3 696–813, Λ^R_3 731–821) do **not** fail at W's single points. At D's 108 points they
  do (computed, from val6dense's maxima and the stored levels; FLOAT reference): Λ_3 falls below the largest FLOAT
  Z-level at cells 0–2 (696.1 < 1,032.7, 715.4 < 851.9, 752.1 < 812.9), though not at cell 3 (812.6 > 782.0), and Λ^R_3
  falls below the largest FLOAT Λ^R_4 at all four cells (730.8 < 1,142.6 … 821.0 < 1,004.3). So D tells the order-six
  levels from the order-three ones, which W could not.
- The engine-side versions of N1 and N2 (rerunning the thin-ball engine with zeroed jets, about 600 CPU-s each) were not
  run once the long run took the CPUs. The reference-side N1′ and N2′ replace them.

**Agreements (computed).**
- 'only4' and 'full6' give bitwise-equal L4x, LR4 and lev_*_3 on c00234.
- letters6 at N = 5 ('full5') gives letters bitwise equal to letters.py's stored N = 5 letters, for all letters and
  levels.
- The old letters from order-6 jets differ from N = 5 by +3.5·10⁻¹⁵ to +3.0·10⁻¹⁴ relative, all larger.

**End to end on production ĝ.** The L4 job on runs/tB2 L00/c00100 (2 cells, tB2's background) gave L4x 5,413.5 / 5,508.3
and LR4 5,445.1 / 5,498.6 (PROVED upper ends), with L3 695.6 / 698.2. verify: 0 problems (computed).

### 5.2 𝒞_f

**Test (c) of PHI-G at the case μ = 1e-5** (vcf.py): tB2 element (1, 1), point P1, x-nodes −0.25, −0.1875 and −0.125.
- Reference: gres5's FLOAT records (v5 for k ≤ 3, v4 for k = 4, the sup over the three nodes).
- The production phic takes p as a sup over x ∈ [−1, 1], so for like with like vcf passes p_tables_x.
- Both phics contain every k ≤ 4 (computed):

  | | k = 0 | k = 1 | k = 2 | k = 3 | k = 4 |
  |---|---|---|---|---|---|
  | Gw / float | 1.0000 | 1.0668 | 1.1126 | 1.1865 | 1.1995 |
  | Gmax / float | 1.0000 | 1.0307 | 1.0525 | 1.0857 | 1.0501 |

- The k = 0 margin is +1.08·10⁻⁹ absolute, 1.33·10⁻⁷ relative. [R-WP-L4]
- fast / adopted − 1 lies between +3.8·10⁻¹⁵ and +2.2·10⁻⁸ at these thin cells, where the fast phic is the larger.
  [R-WP-L4] It is not the larger on a production-width cell: at tB2 element (2, 1), cell 0 (the same cell, cells_md5
  3aedd476, in runs tB2 and tB2f), fast / adopted − 1 is −1.45 % to −2.83 % for GJ_k and Gmax_k and −1.45 % to −4.11 %
  for Gw_k, k = 0..4 (computed, from the two checkpoints). Both are bounds (R-PHI-F), so the fast one is the tighter
  there.

**Negative controls** (fast phic, x-node −0.125, whose values are the three-node maximum at every k, so the right code
contains the floats there):
- **phic's own mutant drop_q5** (the W5 term dropped) is REJECTED. k = 1–4 fall below the floats: Gmax 0.897–0.944,
  Gw 0.939 (k1) and 0.982 (k2). 45.6 CPU-s, 912 MB (computed).
- **The right code at μ = 1e-7** is NOT REJECTED. Gw at 1e-7 is only 0.016 % (k1) to 4.4 % (k4) below its value at 1e-5,
  well inside the enclosure's 3–20 % overestimate. So this test cannot see a ×100 error in μ downward at P1. This is
  recorded as a limit of the test, not passed off as a control. [R-WP-L4] The record now catches such an error
  instead: check_cf holds every record's μ to the case μ of k3b.CASES (k3b.py is in the engine set config.json pins), and
  enable refuses a --cf-mu below it. A μ above the case μ still passes: by monotonicity it is a bound, a looser one, and
  verify says the run's μ is an override.
- **The control that does see μ**, from data in hand: the right code's μ = 1e-5 enclosure against gres5's float at μ = 1
  (PHI-G's other record at P1) is REJECTED at k2 (Gw 0.731, Gmax 0.885) and k3 (Gw 0.462, Gmax 0.492) (computed).
- μ's rounding itself (mu_up) is checked exactly by the selftest.
- An earlier queue ran these controls at x-node −0.25, where even the right code lies below the three-node float at k =
  0. That queue was stopped before it ran them.

**End-to-end slices** (one batch each, computed). Each completed slice passes verify with 0 problems, the element
pending: its record is written once all 1,296 cells are done, which the selftest's three-slice check covers.
- tB2 element (2, 1), adopted phic, batch 1: 191.9 CPU-s, 1,071 MB.
- tB2f, fast phic, batch 1: 44.9 CPU-s, 892 MB.
- The same element, fast phic, batch 12 without s2batch: abandoned at 2,474 MB.
- tB2f12b, the same element, fast phic, batch 12 with s2batch 1: 12 of 1,296 cells in 282.6 CPU-s (23.6 per cell),
  VmHWM 993 MB, wall 1,548 s.

## 6. Costs

All in CPU-seconds on the shared machine. The load rose sharply at 04:41, when p1A's workers started, and CPU-s grow with
contention (PHI-F §3 measured ×2 for the same job).

**Λ_4 (computed unless marked)**

| job | cells | CPU-s | VmHWM |
|---|---|---|---|
| only4, pilot c00234 (the L4 job's work) | 4 | 1,463.1 | 343 MB |
| full6, the same cells, another window | 4 | 1,372.1 | 342 MB |
| L4 job end to end, production tB2 c00100 | 2 | 1,452.0 | 129 MB |
| only4, pilot seed 2 c00187 (stopped by its timeout under p1A's load) | 12 | > 2,040 | 564 MB |
| full5: today's letters at N = 5, c00234 | 4 | 316.3 | 220 MB |
| old6: the same letters from order-6 jets | 4 | 481.0 | 328 MB |
| WP-D's stored N = 5 letters, c00234 (read) | 4 | 210.9 | 336 MB |

- What N = 6 does to the existing letters (computed, same load window): ×1.52 CPU-s (old6 against full5), with values
  +3.5·10⁻¹⁵ to +3.0·10⁻¹⁴ relative.
- Per cell at batch 32: 50–107 CPU-s; level 0: 43–88 CPU-h; memory 1.0–1.2 GB (estimated, §1).

**𝒞_f (computed unless marked)**

| job | cells | CPU-s | VmHWM |
|---|---|---|---|
| vcf, adopted phic, thin cells | 3 | 563.8 (187–190 each) | 1,099 MB |
| vcf, fast phic, thin cells | 3 | 117.1 (38–41 each) | 880 MB |
| CF slice, adopted, batch 1 | 1 | 191.9 | 1,071 MB |
| CF slice, fast, batch 1 | 1 | 44.9 | 892 MB |
| CF slice, fast, batch 12, stage 2 whole | 12 | abandoned at 2.4 GB | 2,474 MB |
| CF slice, fast, batch 12, s2batch 1 | 12 | 282.6 (23.6 each) | 993 MB |

- For (1, D_A): 4 elements × 1,296 = 5,184 cells (read: WP-D). With the fast phic at batch 12 that is 5,184 × 23.6 ≈
  122,000 CPU-s ≈ **34 CPU-h**; with the adopted phic at batch 1, 5,184 × 191.9 ≈ 995,000 CPU-s ≈ **276 CPU-h**, about ×8
  (estimated from the per-cell figures). On two workers the fast phic's 34 CPU-h is about 17 h of wall time at full CPU.

**Other jobs (computed).** val6 at 4 points: 600.2 + 3.5 CPU-s, 277 MB. val6lie: 16.7 CPU-s, 100 MB. val6dense at 108
points: 26.2 CPU-s, 231 MB. WPP sensitivity: 113.1 CPU-s, 154 MB. Selftest: 5.6 CPU-s.

## 7. Selftest

`python3 wpd.py selftest` on the patched copy prints "selftest: 62 of 62 passed, 5.6 CPU-s" (computed, logs/st6.log).
[R-WP-L4] The fixed copy prints "selftest: 65 of 65 passed" (S/rwpl4/logs/st_fix.log); its first 62 lines are these,
and checks 29–31 are listed after the 28 below.
- The first 34 lines are R-WP-D's checks. They are byte-identical to the fixed copy's own run (logs/st_fixorig.log,
  34 of 34).
- The 28 WP-L4 checks:

1. letters6: the word tree of the order-six targets is suffix-closed (157 R words |w| = 4, 157 words |w| = 3)
2. letters6 only4: the words normed are every column of the two new real-word matrices on both chart sides (195 and 195
   labels); negative control: the words of full length alone miss 38 and 38 of them (K12, K34 shorten words)
3. letters6: the matrix form of the real-word bound of P (|B| = 3) is >= the term-by-term sum and within 1e-11
4. negative control: dropping the largest term of the maximal real word lowers the P bound
5. letters6: the matrix form of the real-word bound of R (|B| = 4) is >= the term-by-term sum and within 1e-11
6. negative control: dropping the largest term of the maximal real word lowers the R bound
7. enable: Lambda_4 switched on in a written run (levels [0]); negative control: a level list without 0 is refused
8. negative control: enabling Lambda_4 twice is refused
9. next: with the letters not DONE and no letters job claimable, when = 'done' (enable's default) gives 'WAIT'; negative
   control: when = 'idle' gives 'L4 0 0'
10. next: with the letters DONE it gives "L4 0 0" first, and WAITs (not "L4 1 c") while level 1's parents have no record
    ('L4 0 0', 'WAIT')
11. l4: level 0 computed, level 1 takes its parent's values (child cap parent with +inf raw ends), L4 = max(L3, L4x)
    (['L4 1 0', 'L4 1 1'])
12. verify: every Lambda_4 record complete, bound and consistent (['Lambda_4 records (levels computed: [0]): 3 complete
    and consistent, 0 pending; MOCK values'])
13. next: DONE once the letters, G^rho and every Lambda_4 record are written
14. negative control: one Lambda_4 record missing -> not DONE, that chunk is handed out again ('L4 1 1')
15. negative controls: a record not intersected with its parent, one with L4 below max(L3, L4x), and one whose letters
    chunk was rewritten each fail verify
16. negative control: records taken from the parents where the run says "computed" fail verify (they pass under levels
    [0])
17. mu_up: the binary64 mu is at or above the decimal (1e-6 -> next float up, 1e-5 unchanged); negative control:
    binary64 1e-6 is below 10^-6
18. cf: three one-batch slices resume one checkpoint and write one record at mu_up(1e-6), kmax 4 (['CF 2 1', 'CF 2 1',
    'CF 2 1'])
19. next: DONE once the C_f record is written
20. the CF gate: when 'done' (and a record without the field) only once the letters are DONE; negative control: 'idle'
    also before ([False, True, True, True])
21. negative controls: a C_f record at binary64 1e-6 (below the case mu) and one with kmax 3 each fail (mu 1e-06 is not
    at or above the case mu 1e-6; kmax 3, the run wants 4)
22. cf: a G^Phi that phic returns as NaN is recorded as +inf (Gw_2 = inf, finite = False) and the record passes
    check_cf; negative control: a record carrying a NaN fails it (a NaN in GJ, Gw or Gmax (each value must be an upper
    end or +inf))
23. enable --cf-phic fast records the fast phic and its md5 (1871c3b74fdd4bd7de196cbdbe73f8f2); the default records none
24. enable: --cf-batch 0 (the default) gives 12 cells per batch with the fast phic and 2 with the adopted one ([12, 2]);
    an explicit batch is kept (2)
25. the fast phic installs as "phic" before prodbg in a fresh process and prodbg serves it (installed True True True)
26. negative controls: a wrong md5 and a second installation are refused (md5-refused True; second-refused True)
27. enable --cf-phic fast records s2batch 1 (PHI-F's case-mu setting) and gphi_cells as prodbg calls it then runs stage
    2 in sub-batches of 1 unless told otherwise (True 1 5); negative control: installed without it, gphi_cells is phic's
    own (False - -)
28. negative control: a C_f record written under the adopted phic fails check_cf in a run naming the fast one (written
    with the adopted phic, the run names the fast one); it passes in its own run
29. [R-WP-L4] with DONE.json present a pending Lambda_4 record is a problem for verify; negative controls: without
    DONE.json it is not, and with every record written verify passes
30. [R-WP-L4] enable records letters6.py's md5 and verify holds each computed record to it; negative control: a record
    naming another md5 fails
31. [R-WP-L4] a C_f record at μ 1e-7 in a 1S run whose cf μ was overridden to 1e-7 fails check_cf, and enable refuses
    that override; negative control: a record at 1e-5, above the case μ (a bound, looser), passes

## 8. The patch

The patch is against R-WP-D's fixed code, which is what p1A runs: S/wpdp/wpd.py 1477e3e67e2d9cec31da0fd2adf4995b,
run/worker.sh dfb8bd63bc82750a91ee786b263dc202 and run/wpd_run.sh 5ddaf2fa9aef5f14f74062d3a3324c2d.

| file | md5 | what |
|---|---|---|
| S/wpl4/patch/wpd.py.diff | c81f4697afea98647990f4d77d1cf6f6 | unified diff, 884 lines; removes one v1 line, the DONE test in `next` (`if ldone and gdone:`), which becomes the same test plus the new kinds' completeness and reduces to v1's when neither is enabled |
| S/wpl4/patch/worker.sh.diff | df0ff6552224de6506295fcc7fab3426 | 49 lines, adds the L4 and CF cases, removes nothing |
| S/wpl4/patch/l4/letters6.py | 82e9bb8c5ded60f7282f8f649915e53c | new |
| S/wpl4/patch/l4/phic_fast.py | 1871c3b74fdd4bd7de196cbdbe73f8f2 | new, a byte copy of S/rphif/code_fix/phic.py |
| result: wpd.py | 0f8a467ee1951f5651b8288761829f8f | = S/wpl4/wpd5/wpd.py |
| result: run/worker.sh | bf878311acd4ecb1282e448880646468 | = S/wpl4/wpd5/run/worker.sh |

- The diffs were applied to a copy of the fixed files with `patch -p0` and give exactly these md5s (computed).
  S/wpl4/patch/MD5SUMS lists them all.
- code/, ref/ and run/wpd_run.sh are unchanged, byte for byte against S/wpd and S/wpdp.
- A run without the config fields `l4` and `cf` behaves as v1.
- [R-WP-L4] Superseded for installation by S/rwpl4/code_fix/wpd.py.diff (md5 5d55571ab26a94a8d1f49582c0bd1a6b), a diff
  against the same v1 wpd.py that gives wpd.py c0bb1c5ac64fe0086fdba0b50f4e2675;
  S/rwpl4/code_fix/wpd.py.rwpl4-over-wpl4.diff (md5 8aae52f7b3eafa82cd199915e42380a0) shows the change from 0f8a467e
  alone. worker.sh.diff, l4/letters6.py and l4/phic_fast.py are unchanged. wpd5/ref holds only finalpts.json, the one
  ref file wpd.py reads itself; it is byte-identical to S/wpdp/ref's.

## 9. Run instructions (for the coordinator; WP-L4 ran nothing against p1A) [R-WP-L4: replaced]

Write P = S/wpdp and RUN = S/wpdp/runs/p1A. **p1A's workers have been running on v1 since 04:41:16 UTC.**

**When.** Do not install now. With `when done` (the default) the patched code does nothing different from v1 until
DONE.json, so installing now buys nothing. It would cost the two jobs in flight (a letters chunk, 560–680 CPU-s at 32
cells on p1A, and an 8-cell 𝒢^ρ batch, 80–183 CPU-s). Worse, the workers would then run on after DONE.json for the L4
and CF jobs, 39–61 h (estimated). R-WP-CPL's coupling addq needs DONE.json and no worker running, so it would wait that
long, or the workers would have to be stopped for it. On v1 the workers exit by themselves once the letters and 𝒢^ρ are
done. That is the window for the addq, for finish if the K₃ store is wanted at once, and then for the install.

**Order.** Every line runs under the job conventions:

```
echo 10 > /proc/self/autogroup; echo 800 > /proc/self/oom_score_adj
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad
P=$S/wpdp; RUN=$P/runs/p1A
```

1. Now: nothing. Let p1A run on v1, and do not stop it.
2. When both workers have exited on their own (each workers/wN.log ends "run complete (DONE.json): exit"):
   ```
   bash $P/run/wpd_run.sh status $RUN        # w0, w1 "not running"; a "DONE:" line
   test -f $RUN/DONE.json || exit 1
   ```
3. The coupling addq, by R-WP-CPL's recipe, still under v1's wpd.py. D is a copy of the coupling module's directory as
   its reader last confirmed it, and CPLMD5 is that cplmod.py's md5. On 2026-12-12 at 07:57 UTC the module was WP-Z's
   fixed copy (S/wpz/run/code, cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09, under review by R-WP-Z, which may change it);
   set both from the last reader's verdict.
   ```
   D=<copy of the confirmed module directory>; CPLMD5=<its cplmod.py md5>
   test "$(md5sum < $D/cplmod.py | cut -d' ' -f1)" = "$CPLMD5" || exit 1
   M=$D/cplmod.py
   WPCPL_RUN=$RUN WPCPL_NAME=cpl timeout 5900 nice -n 19 python3 $P/wpd.py addq $RUN cpl $M both
   #   repeat the line until it prints "extra cpl: 0 chunks written"
   python3 $D/cplcheck.py $RUN cpl $CPLMD5
   python3 $P/wpd.py verify $RUN
   ```
   Which module it is does not change this order. Every step above keys on wpd.py's addq, which writes only
   cNNNNN.cpl.npz and config.json's extras entry, and on R-WP-CPL's conditions, not on the module. The l4 and cf records
   are separate files that addq's glob does not reach. Both cplmod 2367c21d and WP-Z's 2d86d7dd hold only the code/
   entries of the engine record (read), which the install leaves alone. A later module that also held wpd.py's md5 would
   be satisfied too, because the addq runs before the install.
4. Optional, if the K₃ store is to be handed off before Λ_4 and 𝒞_f: `bash $P/run/wpd_run.sh finish $RUN` (then move as
   planned). The finish in step 7 packs again under the same tag.
5. Install. No worker runs, so nothing is stopped:
   ```
   cp $P/wpd.py $P/wpd.py.v1; cp $P/run/worker.sh $P/run/worker.sh.v1
   cd $S && patch -p0 < $S/rwpl4/code_fix/wpd.py.diff && patch -p0 < $S/wpl4/patch/worker.sh.diff
   cp -r $S/wpl4/patch/l4 $P/l4
   md5sum $P/wpd.py $P/run/worker.sh $P/l4/letters6.py $P/l4/phic_fast.py
   #   c0bb1c5ac64fe0086fdba0b50f4e2675  bf878311acd4ecb1282e448880646468
   #   82e9bb8c5ded60f7282f8f649915e53c  1871c3b74fdd4bd7de196cbdbe73f8f2
   python3 $P/wpd.py selftest                 # "selftest: 65 of 65 passed"; writes and removes a wpdst_ directory in $P
   python3 $P/wpd.py enable $RUN --l4 0 --cf --cf-phic fast
   env | grep -E '^(PHIC_|PRODBG_)'           # must print nothing: a CF job refuses these switches
   cd $P && WPD_AUTOGROUP=0 WPD_NICE=5 bash $P/run/wpd_run.sh resume $RUN 2
   ```
   The enable defaults are --l4-batch 32, --l4-when done, --cf-batch 12, --cf-s2batch 1, --cf-slice 8, --cf-when done,
   and μ = the case μ of k3b.CASES. Leave out `--cf-phic fast` for WP-D's adopted phic (default batch 2; ×4.3 the fast
   phic's cost per cell at batch 1, about ×8 against the fast phic at batch 12).
6. `python3 $P/wpd.py verify $RUN` reports "Lambda_4 records (levels computed: [0]): n complete and consistent, m
   pending" and one line per C_f element. With DONE.json present, every pending record and unwritten element counts as a
   problem.
7. When both workers have exited again ("run complete (DONE.json): exit"; `next` says DONE only when every L4 record and
   C_f element is written):
   ```
   python3 $P/wpd.py verify $RUN              # "verify: 0 problems"
   bash $P/run/wpd_run.sh finish $RUN
   ```

`work` checks the engine files against config.json, wpd.py excepted. code/ is unchanged and l4/ sits outside it, so
chunks written before and after the swap are alike.

**Shortening the tail.** Enabling with `--l4-when idle --cf-when idle` uses the idle tail of every level. The cost is
that a worker can sit in one L4 job or one CF slice (about 1–2 h of wall time at nice 5 under today's load) when the
next level's chunks appear. That only applies to a run enabled before DONE.json, which the order above does not do.

**For package P.**
- Per leaf cell: store/Lnn/cNNNNN.l4.npz, with fields L4 (= Λ_4) and LR4 (= Λ^R_4), aligned with the chunk's id. +inf
  means no bound.
- Per element: store/cf/el_I_J.npz, with Gw_k = 𝒢^Φ_(k)(V_ℓ) for k ≤ 4 at the case μ.

## 10. What is left

1. **Installing and enabling** the patch in p1A (§9) is the coordinator's step, after p1A's v1 workers exit. [R-WP-L4]
2. **Wall time.** With `when done`, the L4 and CF jobs follow the letters: about 39–61 h on two workers (estimated). That
   affects no K₃ figure. It can be cut with `when idle`, or with more workers after DONE.
3. **Finer-level Λ_4** is not computed, by decision (R3). `enable` refuses to change the levels of a run that already has
   them, so finer levels later would need a new config field or a new run.
4. **𝒞_f's validation scope.** It is validated at one point (P1) of one element of tB2 at μ = 1e-5, with both phics.
   - The other cases' μ (2A 3e-5, 1S 1e-6, 2S 3e-6) and the other elements rest on mu_up's monotonicity and on PHI-C's
     and PHI-G's earlier validation of the same code.
   - The test cannot see a ×100 error in μ downward at that point (§5.2). [R-WP-L4] check_cf now refuses a record below
     the case μ, so such an error cannot reach a record that verify passes.
5. **Which phic** is the coordinator's choice. The fast one is ×4.3 cheaper per cell at batch 1 and about ×8 at batch 12,
   agrees with the adopted one to 2.2·10⁻⁸ at P1's thin cells, where it is the larger, and is 1.4–4.1 % below it on a
   production-width cell of tB2 element (2, 1) [R-WP-L4]; both are bounds. It is R-PHI-F's fixed copy of PHI-F's code.
   The adopted one is WP-D's copy. `enable` records the choice, and check_cf holds every record to it.
6. **The per-cell costs.** The L4 cost at batch 32 is extrapolated from jobs of 2–12 cells; the 12-cell L4 measurement
   was lost to the load, hence the 50–107 range. The CF cost at batch 12 was measured on one slice of one element (23.6
   CPU-s per cell), under p1A's load. Every production record carries its own CPU-s and VmHWM.
7. **Width.** At level 0, G2's upper end is 13.6–17.2× the letter at one interior point and 7.7–13.6× the largest of 27
   FLOAT point values. The latter bounds the supremum from below, so the end exceeds the true supremum by at most
   7.7–13.6×: the Taylor model's overestimate plus whatever the 27 points miss. A tighter model was not tried. By R3 it
   would buy less than 1 % of grq.
8. **Points.** Λ_4 was validated against lie5c on the pilot background. On production ĝ only the cell values and verify
   were checked (tB2 c00100). This is the same split RIG-LIE and WP-D used.
9. **Forming 𝒞_f** = 2𝒮₀[𝒢^Φ_(j′)(μ)] from the CF records, and Λ_4/Λ^R_4 into WPP's P1, is package P's step.

## 11. Notes

- The repository HEAD when read was 5b948d8b, on branch ccr-af9edcf6-9a60sz; the brief named 812dc231. Files read:
  chapters/87-ten-l5.md (134adfed…) and proofs/P-APPC2.md (443c510e…). No repository file was edited, and nothing was
  committed.
- Nothing ran against S/wpdp/runs/p1A. Its level-0 plan and logs were read. No process of the jets pass, of the reference
  run, of switch.sh or of another agent was signalled.
- The earlier instance's queue was chain10 (the brief called it chain9), and it was left to finish. Its last job, J4, was
  stopped by its own timeout.
- Four of my own queues were stopped by exact PID before or between jobs: chain11, chain11a, chain11c and the C_f job of
  chain11c.
- Files:
  - S/wpl4/DECISION.md
  - S/wpl4/NOTES.md
  - S/wpl4/wpd5/ (the patched state)
  - S/wpl4/patch/
  - S/wpl4/meas/: meas6.py, val6.py, val6lie.py, val6dense.py, vcf.py, wppsens.py and their JSONs
  - S/wpl4/logs/
  - S/wpl4/runs/ (test runs tB2, tB2f, tB2f12, tB2f12b)
  - S/wpl4/ref/lie/ (lie5c)

  About 16 MB in all.
