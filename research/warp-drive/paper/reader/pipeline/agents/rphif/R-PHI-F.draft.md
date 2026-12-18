# R-PHI-F: a line-by-line reading of PHI-F (a faster and tighter 𝒢^Φ code)

Reader: R-PHI-F, 2026-12-11. Branch ccr-af9edcf6-9a60sz at fb7087fa. S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited no repository
file and committed nothing. All work is in `S/rphif/`, with a running log in `S/rphif/NOTES.md`. Line numbers below are
those of `notes/reports/PHI-F.md` (the committed report) unless a file is named.

**What I read.** The report `notes/reports/PHI-F.md` (md5 0c75dbcc; the same text as `S/reader/reports/PHI-F.interim1.md`,
e244ac3b, rewrapped) and PHI-F's brief. The code `S/phif/code/phic.py` (c33e4e57) and its engine (ball 379625b6, bjet
b574e018, cells 981202bf, cells3 efc7b11c, che 1ceccc22, letters acf54306, tm fce63af4, tmk 2e5430af: the report's §6
figures; `eng/` and `fl/` are byte-identical to the adopted copy's), the diff `out/phic_final.diff` (508bcc22), the
adopted copy `S/rphic/code_fix/phic.py` (22124672), PHI-F's drivers, tables and outputs in `S/phif/` and its `NOTES.md`;
PHI-C's report and R-PHI-C's review (the adopted code's history), R-RIG-AUD1 and R-RIG-AUD2 (the engine's error model and
its open holes, none of which the new path reaches); ch87 (134adfed) lines 10564–10651 and the a^U_α rule at 4053–4057;
P-APPC2 (443c510e) lines 1205–1256.

**What I ran** (on copies `S/rphif/new/` of PHI-F's code and `S/rphif/adopt/` of the adopted copy; one job at a time,
nice 19, autogroup 10, oom_score_adj 800, one BLAS thread, more than 4,000 MB available at every start, peak resident
memory at most {{VMAX}} MB): the adopted selftest; PHI-F's selftest under all old settings and under the new defaults; a
bitwise dump of every word and cell of three batches from both copies under the old settings; the u* site u2 and the
chart-B site b2 at μ = 1 under `r4` and `min`; b2's three-cell batch with `s2batch` None and 1; fast against full at b2's
validation cell at the case μ, k ≤ 4; the cell counts from `element_grid`; a 15-cell u2 batch for the cost question; and,
on a fixed copy `S/rphif/code_fix/`, the selftest under both settings (§8).

## Verdict

{{VERDICT}}

## Findings

{{FINDINGS}}

## 1. The diff, item by item (check 1)

I read `phic_final.diff` against both files. Every change is behind a switch or is timing only, and the old branch of
each switch is the adopted copy's code, literally:

| item | switch | old branch | new branch sound? |
|---|---|---|---|
| 1 `ADY`, `_pick_cells` | `PHIC_ADY` (read at import), `PHIC_IRHO` | `ADY = 0` passes `None` to `lie`, as the adopted `adfs` did | yes (§2, Remark 3; §4) |
| 2 `ball_jet` … `BallView` | used only when `deep` is set | not called | yes (§2) |
| 3 `Side.__init__` ρ⁻¹ | `PHIC_IRHO` = r4 \| rinv4 \| min, default **min** | `r4` is the adopted expression `smul(mul(Rsq, Rsq).recip(), √72)`; `rinv4` is R-PHI-C's | yes (§4) |
| 4 `stage1(deep=None)` | `deep` | `BV = None`: the adopted DFS and `adfs`, unchanged | yes (§2) |
| 5 `stage2t` | none | timing lines only; I diffed the function body against the adopted one (`st2t.py`): no other change | — |
| 6 `_row_len`, `stage2r` | `PHIC_S2ROWS` | `0` selects `stage2t` | yes (§3) |
| 7 `_slice_s1`, `resolve_deep`, `gphi_cells` | `deep`, `s2batch`, `PHIC_DEEP` | `s2batch=None` takes the adopted single call; `PHIC_DEEP=off` gives `deep=None` | yes (§3) |
| 8 `gphi_element` | pass-through | — | — |
| 9 `selftest` | new block skipped iff `PHIC_DEEP=off` | the adopted selftest | yes, but see m1 |

Two behaviours differ from the adopted copy outside its domain, as the report says (line 475): `PHIC_IRHO` other than the
three names now raises, and the timing dictionaries carry more keys. And one is easy to miss: the default of `PHIC_IRHO`
changed, so "the old setting" means `PHIC_IRHO=r4` set explicitly; an unset variable now gives `min`.

**The old settings reproduce the adopted copy** (`PHIC_IRHO=r4 PHIC_DEEP=off PHIC_ADY=0 PHIC_STACKQ=0 PHIC_S2ROWS=0`):

- The selftest under these settings on PHI-F's code (`out/J2_new_oldsettings_selftest.log`, 68.1 CPU-s, 907 MB) and the
  adopted copy's selftest (`out/J1_adopt_selftest.log`, 68.3 CPU-s, 894 MB) are identical line by line apart from the
  timing lines, and both equal R-PHI-C's `selftest_fix.log` and PHI-F's `selftest_final_old.log`.
- The selftest prints four to six digits, so I also dumped every word's 𝒢^Φ_J and 𝒢^Φ_(k) for every cell, k ≤ 3, of three
  batches from both copies (`dump.py`): the selftest's three thin cells at μ = 1 (chart A), and b2's two tiles d00 and d04
  (chart B) at μ = 1 and at 3 × 10⁻⁶. {{J8}}
- PHI-F's `old_u2vc_case.json` (u2's validation cell, the case μ, k ≤ 4, all old settings) is bitwise equal to R-PHI-C's
  `val_r2.json` '3e-06|nb4' at every k for both numbers; I compared the floats.

## 2. Lemma (Ball words), §3.2 (check 2)

I read the proof against `phic.py` 83–149 and 337–420, `che.py` 39–69, 225–345, `bjet.py` 45–53, 110–150, 213–224,
`ball.py` 1–131 and 282–290, and `tmk.py` 1–40, 170–200, 213–218 and 292–295. It holds.

**(i) Inputs.** `ball_jet` (phic.py 83–86) maps a TMK-coefficient jet to `BJet(F.c.to_ball(), N)`; `TMK.to_ball` (tmk.py
294–295) is `Ball(c[0], spread())` and `spread` (215–218) is `rup(Σ_(β≠0)|c_β| + rad, KC + 2)`, with NaN sent to +∞. For
δ ∈ [−1, 1]³, |δ^β| ≤ 1, so every function the TMK stands for lies in c₀ ± spread on the cell. `BallView` (128–149)
converts exactly the quantities the Ball path reads: `xp1`, the powers `Xp[1:]`, the letters' `Y` and `dY`, `frame0`
and `one`; `frame` is kept only for its modes `.k`. Its chart is a bare `che.Chart` with `N`, `side`, `check` (False, as
in the adopted copy) and these two attributes, so any call to another chart field raises `AttributeError` rather than
reading a TMK.

**(ii) Operations.** From the root (the TMK tensor of the word of length n₀ − 1, through `ball_ten`) the path calls:

- `che.Chart.lie` (che.py 306–333): `A.q`, `Y.q` (integers), `dA` → `der` (237–249), `tmul` (230–235), `add`, and
  negation of a jet (`-self.tmul(…)`);
- `der`: `BJet.d` (bjet.py 213–219, `c[pos] * float(a[k] + 1)`, a Ball times an exact integer), `tr`, `mul(self.xp1, …)`,
  `smul` by the integers q, −q, −k₂ and by 2.0;
- `tmul`: `mul`, and `Xpow` (225–228), which extends the Ball list `Xp` by `mul(Xp[-1], Xp[1])`;
- `Side.frame_comps` (phic.py 264–305): `tr(·, 0)`, `charge` (integers), `C.tmul`, `add`, and `smul(·, 0.0)` for a pair
  with no component;
- `che.mul` (39–49): at order 0 the coefficient product `a.c[:1] * b.c[:1]`, else `BJet.__mul__` (bjet.py 129–150), whose
  Cauchy product is `a[PIk] * b[PJk]` (Ball × Ball) and `segsum`, with `_nz` skipping pairs whose factor is identically
  zero (mid and radius both 0 on every cell);
- `che.add` → `BJet.__add__` → `Ball.__add__`; `che.smul`, Ball branch (69): `mid·s`, radius
  `_up(rad|s| + 3U|mid·s| + ETA, 4)`, which allows s itself to be off by a relative U;
- `tball` (order-0 mid and radius), `stack_ten`, `tile_jet`: indexing, broadcasting and concatenation, no arithmetic.

The Ball primitives these reach are `Ball.__add__`/`__sub__` (ball.py 110–120: radius `_up(r₁ + r₂ + 2U|m|, 6)`),
`__neg__` (exact), `__mul__` (123–129: `|m₁|r₂ + r₁(|m₂| + r₂) + 2U|m|`, `_up(·, 10)`), `segsum` (75–80: summed radii plus
`(cnt + 1)U Σ|m|`, `_up(·, cnt + 6)`), and `_up` itself (25–33, factor 1 + 2kU plus ETA). Each contains the exact result
for all members under the header's model (lines 1–16). There is no `recip`, division, `sqrt`, `exp` or `pow` on the path;
I checked that by reading every function above, not only the report's list. (The report's "±1, ½, 2" names a ½ that does
not occur; harmless, n12.)

**(iii) Induction.** The stored number is a fixed composition of these operations on the input coefficients, the same
composition the adopted copy applies to TMKs, and at each point p it is φ_(u,q,MN)(p) when applied to the exact
coefficients there: the jets are Taylor jets in (u, v, x) at each point of the cell, and the jet algebra (truncated
products, `d`) is the same at every point. Each Ball operation contains its exact result for every choice of members, so
by induction the final Ball contains φ(p) for every p ∈ 𝒞. `_nz`'s skip drops only products that are exactly zero. The
proof is complete relative to the engine's model (ball.py and tmk.py headers), which is the adopted copy's trust base.

**(iv) Stacking.** `stack_ten` (103–125) asserts that the eight tensors share `sl` (slots), `k` (mode) and `N` (order),
and that every component present in several q has the same jet length L; an absent component becomes an exact-zero Ball
of that length. It does not check charges, which follow from slots and mode. `tile_jet` repeats a jet's columns `reps`
times along the cell axis (q-major, `[m] * reps`), the stacked tensor is concatenated q-major, and `sdfs` writes back with
`reshape(8, nc)`, also q-major, so column q·nc + c is q's cell c throughout. Every Ball operation is elementwise along that
axis. The one difference from a pass per q is that a product with a zero factor in some columns but not all is formed,
not skipped; a zero Ball times a Ball has radius `_up(0, 10) = ETA`, so those columns carry 10⁻³⁰⁰-size radii where the
per-q pass has exact zeros. The report's figure for the midpoints (≤ 1.1 × 10⁻¹⁴ at k ≤ 3, `tstack_k3.log`
`max_dmid`) is right; the radii differ both ways (n11).

**Corollary.** At the case μ, μ^½ ≤ 5.5 × 10⁻³ < 10⁻², so a column is a box column (`P8 > mu_cut`) only if its weight
carries μ⁰: (q < 6, |α| = k) and (q = 6, 7, |α| = k − 1). Their complementary words have length ≤ k − |α| ≤ 1, which
`deep = 2` leaves in TMK; the top terms read only `Amid`, `Alin`, `Arad`. So the box columns and top terms are the
adopted copy's, and `resolve_deep`'s test μ^½ ≤ `mu_cut` matches `P8 > mu_cut` at equality. The lemma does not need the
corollary: a Ball word is an enclosure in any column. Measured: k0 and k1 are bitwise equal in all three fast/full pairs.

**Remark 3 (`PHIC_ADY`) is exact.** `che.lie` computes `dvec(Y)` only when `dY` is None (line 309), reads `dY` only in the
loop over `A.sl` (316–328), which is empty for the scalar tensors `adfs` passes, and `dvec` has no side effect. The profile
(`prof1_d2.log`) gives `dvec` 95.5 s of `adfs`'s 123.5 s, not of stage 1's (477 s): n8.

## 3. Lemma (row restriction), §3.3, and `s2batch` (check 3)

(a) `expand` multiplies by i·m for a Cartan letter (or drops the term when m = 0) and prepends one letter otherwise, so all
words of a row have length k minus the number of Cartan letters; `_row_len` (1152–1166) asserts it. (b) `adfs` starts from
{(0,0,0): 1}; each letter adds `Y_L A(v)` (same α) and `ζ_r(L) A(v)[α − e_r]` (α raised by one), so a_α(v) is written only
for |α| ≤ |v| and the arrays `Amid`, `Alin`, `Arad` are zero elsewhere. A row of length n < |α| therefore multiplies
exact zeros (mid, slopes and radius); `_tmmul`, `_mulx`, `_tt_apply` and the remainder terms (`16U(|P0| + Σ|P1|)`,
`gam(…)(|H0| + Σ|H1|)`) give exact zeros, since `_powtm`'s outputs are finite, and `_lin_abs(0, 0, 0) = (0, 0)`. (c) So the
row adds exact zeros, and leaving it out reorders sums only. The allowances that depend on counts use the global
`nrJmax` and NA (unchanged), and every sum they cover is either of nonnegative terms (Y0, W0, W2) or is bounded through
them, so they hold in any order. The top terms keep only rows of length k (`rl >= k`), which is (b) with |α| = k.
Measured on the same stage-1 data (`tcmp_*.json`): ≤ 3.0 × 10⁻¹⁶ relative; I recomputed the three figures.

**`s2batch`.** `_slice_s1` slices every stage-1 array on the cell axis; `gphi_cells` slices `nsup`, `psup`, `Xm3` and
`rhoP` the same way; stage 2 reads `Sd` only for `side`. So stage 2 per sub-batch is the same computation on the same
numbers, and its output is a bound whatever the sub-batch. It is not bitwise independent of the batch: stage 2's chunk
of J rows, `Jc = lim / (NB·15·nc·rows/J)`, shrinks as nc grows, so 𝒢^Φ_(k)'s sums W0, Wj, W2 are grouped differently.
{{J5}} The report's evidence (line 318) compares b2's validation cell alone with the same cell inside a three-cell batch
run with `s2batch = 1`, where stage 2 saw one cell both times; it shows that stage 1's batch did not matter there, not that
`s2batch` changes nothing (m2).

## 4. The ρ⁻¹ minimum, §1 (check 4)

Both forms are rigorous TMK enclosures of the same function √72 R⁻⁴: `r4` reciprocates the TMK of R⁴ = (R²)², `rinv4`
reciprocates R and squares twice; `recip` asserts that the range excludes 0, and `smul` by √72 allows its rounding.
`_pick_cells` (68–80) compares, per cell, the remainders summed over the jet's coefficients and keeps one whole model
(coefficients and remainder), ties to R⁻¹, by `np.where` on the last axis of `c` (KC, L, nc) and `rad` (L, nc). A
per-cell choice of a whole enclosure is an enclosure on that cell, and `rhoP` and the k = 0 closed form read the chosen
`Sd.irho`. The choice is made after both are enclosed. One asymmetry: `R.recip()` is outside the `try`, so a batch where
R's reciprocal fails and R⁴'s does not makes `min` raise where `r4` would not (n10; never met).

**54 pairs.** 15 cells at three sites at μ = 1 plus thin, vc and t4 at three sites at the case μ. I recomputed every
`min`/`r4` ratio from PHI-F's JSONs (`chk_tables.py`): every table entry reproduces, `min` picked R⁻¹ on 90 of 90 cells
(and 13 of 13 at the ordinary site), and every cell other than the thin cells has `min`/`r4` < 1 at every k (largest
0.99995, u2's vc, k0, case μ). On the thin cells the two forms agree to 2.5 × 10⁻¹⁴ but not exactly: the largest ratio is
1 + 2.5 × 10⁻¹⁴ (u2, μ = 1, 𝒢^Φ max at k3), so "≤ 1 on every cell" and "never worse at 54 pairs" are false by that much (n4).

**Reproduced** (`out/J4a_u2_mu1.json`, `J4b_b2_mu1.json`, μ = 1, k ≤ 3, both forms, against PHI-F's 15-cell batches):

{{J4TABLE}}

## 5. Fast against full, §3.5 (check 5)

{{J67}}

## 6. Widths and costs, §§1.4, 2 and 4 (check 6)

**Cell counts.** {{J9}}

**The case-μ fit.** The ten batches measured on 2026-12-06 with the final code (three of 15 cells under `min`, six of 3
cells under `r4`/`rinv4`, one of 1 cell, `fast_b2vc_fast`) fit 30.75 + 31.94 n CPU-s by least squares (I refitted from the
JSONs). With `cost.py`'s batch counts (per element and chart side, ⌈cells/12⌉ summed: 2,544; at 15: 2,056) the d0 run is
(30.75 × 2,544 + 31.94 × 30,528)/3,600 = 292.6 CPU-h, and 288.4 at batch 15: the report's 293 and 288. Every other row of
the §4 table reproduces the same way. §3.5's "31.8 + 31.86 n (all nine case-μ batches, n = 1, 3, 15)" is the fit without
the one-cell batch, whose nine batches have n = 3 and 15 only (n1); both fits give 34.5 CPU-s per cell at batch 12.

**The μ = 1 range.** The low end is the fit 19.1 + 3.06 n over three batches made on 2026-12-11 at ordinary A sites
(seed 1 A(0,0)'s two, and the `r4` batch of A(0,1), which `cost.txt` read before that site's `min` part existed: n6),
giving 37–39 CPU-h at d0. The high end is the special sites' 15-cell batches on 2026-12-06, about 8.5 CPU-s per cell, 70
CPU-h. Those batches range 112.7–129.2 CPU-s over the three sites and three forms, not 127.9–128.8 (n3).

{{J12}}

**Do the recommendations follow?** Yes. `min` is never worse beyond rounding at any cell measured and removes the chart-B
cliff; the fast path at the case μ costs at most 0.30 % / 1.31 % at the three validation cells (b2's is a d0 tile) for a
cost ×3.7 lower at one cell than `deep` off (216.9 → 58.6 CPU-s on 2026-12-06, 123.5 → 32.9 today), ×4.8 lower than all
old settings (283.2 → 58.6), and about 290 CPU-hours at d0 against PHI-C's 1,440; `s2batch = 1` was measured faster in
stage 2 at k = 4 (29–34 against 39–43 CPU-s per cell, the second from `tcmp2_nc3.log`, in different jobs: n14) and changes values
only in the last place (§3); batches of 12–15 stay under 1.6 GB. Two qualifications the report already makes are worth keeping
in view: fast against full and the ρ⁻¹ check were not measured on 2⁻⁴ cells or at more than one ordinary site, and the
costs are upper estimates measured under contention.

## 7. The selftest (check 7)

Under the new defaults (`out/J3_new_defaults_selftest.log`): PASS, 79.3 CPU-s, 621 MB, identical line by line to PHI-F's
`selftest_final_new.log` apart from timing. Its first fourteen lines equal the adopted copy's; the phase-domain line gives
4.06 × 10⁻¹⁶ against the adopted 5.65 × 10⁻¹⁶ (stage2r's order).

**The negative controls.**

- `drop_epszb` removes ε's z̄-component from the frame; the Gram check sees k(ε, ε̄) off by 0.768. The right reason.
- `drop_q5` sets W5's weight to zero in stage 2 (`Z[:, 5] = 0`); the containment check sees 𝒢^Φ max at 0.8961 of the
  float at k1. The right reason: a true term is missing and the result falls below a value of the function.
- `drop_q5` with `deep = 2` is rejected at the same k1 value. At k1 every word has length ≤ 1 and is formed in TMK, so the
  verdict does not involve the Ball words; the printed k2 and k3 (0.9321, 0.9494) are also below the float, but the
  check would pass the Ball path with any fault that kept the thin cells between the float and ×1.2 of it on 𝒢^Φ max
  (×1.3 on 𝒢^Φ_(k)). The figure that would see such a fault, fast/full (1.000000–1.000004 here), is printed and not
  asserted (m1). The fixed copy asserts it and adds a control in the new path (§8).

**What the selftest does not cover.** R-PHI-C m5's list stands (stage 2 on chart B, μ < 1 and the low columns, k = 4,
`p_tables` over the full x-range, wide cells, `element_grid`, the jets path, the Klein check at k ≥ 3), and the new code
adds: the Ball words where production uses them (the case μ, low columns only); `s2batch`; `PHIC_STACKQ=0` with `deep`;
`deep` other than 2; `min` choosing R⁴ on some cells and R⁻¹ on others (no run has done so: every cell measured picked
R⁻¹) and both fallbacks; stage2r's row selection at k = 4; every new path on chart B. Where each is covered instead: the
case μ, k = 4, chart B and the Ball words by the fast/full runs (§5); stage2r at k = 4 and on chart B by `tcmp`; `s2batch`
by §3 above; the mixed pick by reading only (n13).

## 8. The fixed copy of the code, and its runs

`S/rphif/code_fix/phic.py` ({{FIXMD5}}; the diff against PHI-F's is `out/code_fix.diff`, 38 lines):

1. **n10:** both reciprocals in `try`; `min` raises only if both fail, and `_pick_cells` accepts a missing R⁻¹ form. No
   number changes where both succeed (the same operations in the same order).
2. **m1:** the selftest's deep block also requires |fast/full − 1| ≤ 10⁻³ at every k ≤ 3, and adds a negative control in
   the new path, `ball_scramble`: `sdfs` stores the stacked Ball words cell-major instead of q-major (a hook in `stage1`,
   active only for that mutant), which must be rejected.

{{J1011}}

## 9. Files

All under `S/rphif/`: `NOTES.md`; `run.sh`, `q.sh` and `cont.sh` (the job wrapper, the sequential queue and its
restart), `jobs1.txt`; the copies `new/`, `adopt/` and `code_fix/`; `dump.py` and `cmp_npz.py` (the bitwise dump and its
comparison), `t1w.py` (PHI-F's driver pointed at `new/`), `counts2.py`, `chk_tables.py`, `chk_floats.py`, `cmp_runs.py`,
`st2t.py`/`st2r.py` (the extracted stage-2 bodies), `ffcopy/fastfull.py` (PHI-F's table script, run on a copy); results
in `out/` (every job's log J1–J12 with its CPU time and peak memory, `queue.log`, the JSON and npz outputs,
`chk_tables.txt`, `chk_floats.txt`, `cmp_runs.txt`, `code_fix.diff`); the fixed report `PHI-F.fixed.md` ({{FIXEDMD5}});
this review's draft and fills (`R-PHI-F.draft.md`, `fill/`, `assemble.py`).
