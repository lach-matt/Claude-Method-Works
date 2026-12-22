# R-PHI-F: a line-by-line reading of PHI-F (a faster and tighter 𝒢^Φ code)

Reader: R-PHI-F, 2026-12-11. Branch ccr-af9edcf6-9a60sz at fb7087fa. S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited no repository
file and committed nothing. All work is in `S/rphif/`, with a running log in `S/rphif/NOTES.md`. Line numbers below are
those of `notes/reports/PHI-F.md` (the committed report) unless a file is named.

**What I read.** The report `notes/reports/PHI-F.md` (md5 0c75dbcc; the same text as
`S/reader/reports/PHI-F.interim1.md`, e244ac3b, rewrapped) and PHI-F's brief. The code `S/phif/code/phic.py` (c33e4e57)
and its engine (ball 379625b6, bjet b574e018, cells 981202bf, cells3 efc7b11c, che 1ceccc22, letters acf54306, tm
fce63af4, tmk 2e5430af: the report's §6 figures; `eng/` and `fl/` are byte-identical to the adopted copy's), the diff
`out/phic_final.diff` (508bcc22), the adopted copy `S/rphic/code_fix/phic.py` (22124672), PHI-F's drivers, tables and
outputs in `S/phif/` and its `NOTES.md`; PHI-C's report and R-PHI-C's review (the adopted code's history), R-RIG-AUD1
and R-RIG-AUD2 (the engine's error model and its open holes, none of which the new path reaches); ch87 (134adfed) lines
10564–10651 and the a^U_α rule at 4053–4057; P-APPC2 (443c510e) lines 1205–1256.

**What I ran** (on copies `S/rphif/new/` of PHI-F's code and `S/rphif/adopt/` of the adopted copy; one job at a time,
nice 19, autogroup 10, oom_score_adj 800, one BLAS thread, more than 4,000 MB available at every start, peak resident
memory at most 1,529 MB): the adopted selftest; PHI-F's selftest under all old settings and under the new defaults; a
bitwise dump of every word and cell of three batches from both copies under the old settings; the u* site u2 and the
chart-B site b2 at μ = 1 under `r4` and `min`; b2's three-cell batch with `s2batch` None and 1; fast against full at
b2's validation cell at the case μ, k ≤ 4; the cell counts from `element_grid`; a 15-cell u2 batch for the cost
question; and, on a fixed copy `S/rphif/code_fix/`, the selftest under both settings (§8).

## Verdict

**CONFIRMED WITH THE FIXED COPY.** Every changed path still gives an upper bound: the Ball words by the lemma of §3.2,
which holds relative to the engine's model (the adopted copy's trust base); the row restriction by the lemma of §3.3;
the ρ⁻¹ minimum because each cell keeps one of two whole enclosures, chosen after both are made; `PHIC_ADY` because the
value it stops recomputing is never read; and `s2batch` because stage 2 is cellwise. Under all old settings PHI-F's code
is the adopted copy bit for bit: the selftest line for line, and every word and cell of three batches on both charts.
The figures I checked reproduce: the ρ⁻¹ tables and the t-cliff ×6.8 → ×1.12 (from PHI-F's outputs and by rerunning u2
and b2), the fast/full loosening 0.30 % / 1.31 % with k0 and k1 bitwise equal (b2 rerun bitwise), the cell counts at
every width, the fit 30.8 + 31.94 n and the 293 / 288 CPU-hours. The recommendations follow. What needs fixing is the
report's wording in two places of substance (m1, m2) and fifteen small ones (n1–n15), all made in
`S/rphif/PHI-F.fixed.md`, and the selftest's new block, which should carry the assertion and the control in
`S/rphif/code_fix/phic.py` (m1). None of them changes a bound, a value or a recommendation.

## Findings

No finding of grade M. Every changed path gives an upper bound (§§2–4), the old settings reproduce the adopted copy bit
for bit (§1), and the report's figures reproduce, apart from the slips below.

- **m1** (lines 442–444 and 448–449; `phic.py` 1722–1737). The selftest's new block would pass any fault in the Ball
  words that kept the thin cells between the float and ×1.2 / ×1.3 of it: its control `drop_q5` acts in stage 2 and is
  decided at k1, where every word is still a TMK, and fast/full, the one figure that would see such a fault, is printed
  and not asserted. Fix: assert |fast/full − 1| ≤ 10⁻³ and add a control inside the Ball path; done in
  `S/rphif/code_fix/phic.py` (its selftest passes under both settings and the new control is rejected, §8).
- **m2** (lines 316–318). "The per-cell results are bitwise equal whatever the batch" is not so: stage 2's chunk of J
  rows depends on the batch, and `s2batch` None against 1 on b2's three tiles differs by one unit in the last place at 4
  of 24 values; the evidence quoted compares two runs in which stage 2 saw one cell. Each value is still a bound. Fix:
  "a bound whatever the batch, equal to the last place".
- **n1** (line 378). "31.8 + 31.86 n (all nine case-μ batches, n = 1, 3, 15)": the nine batches have n = 3 and 15; with
  the one-cell batch there are ten and the fit is 30.75 + 31.94 n, the one §4 uses. Fix: name the ten-batch fit.
- **n2** (line 369). The CPU table's header says all rows ran with stage2r and ADY; its first row ran under all old
  settings (stage2t, no ADY). Fix: say so in the header.
- **n3** (lines 55, 412). The 15-cell batches at μ = 1 cost 112.7–129.2 CPU-s over the three sites and three forms (u1
  127.9 / 129.2 / 116.3, u2 128.8 / 127.9 / 128.4, b2 128.4 / 120.8 / 112.7), not 127.9–128.8; line 55 quotes u2 only.
  Fix: give all three.
- **n4** (lines 22–23, 87). "`min` / `r4` ≤ 1 on every cell" and "never worse at 54 pairs" fail by rounding on the thin
  cells, where the two forms agree to 2.5 × 10⁻¹⁴ and `min` is the larger by up to that much. Fix: "never worse beyond
  rounding (2.5 × 10⁻¹⁴ on the thin cells)".
- **n5** (line 117). "`r4` on d00 and d04 and `min` on the 13 other cells": the `min` batch holds 13 cells including d00
  and d04 (the eight d0 tiles and the five wide cells). Fix as stated.
- **n6** (line 413). "Today's ordinary site … fits 19.1 + 3.06": the three batches come from two sites (A(0,0)'s two and
  A(0,1)'s `r4` batch). Fix as stated.
- **n7** (lines 108, 110). "§3.4" should be §3.3 (stage 2's summation order is §3.3).
- **n8** (line 270). "95 of stage 1's 123 s": 123 s is the coefficient pass (`adfs`); stage 1 took 477 s.
- **n9** (lines 30, 146). "Halving t costs 4–12 %" means doubling the t half-width (halving the number of cells in t);
  line 30's "t at 2⁻⁴ halves either" reads better as doubling the t half-width to 2⁻⁴. Fix the wording.
- **n10** (`phic.py` 179–185). Under `min`, R's reciprocal is outside the `try`, so a batch where R⁻¹ fails and R⁴ does
  not raises where `r4` would succeed. Never met. Fixed in `code_fix/phic.py`.
- **n11** (lines 259, 342). §3.2(iv) gives the stacked pass's midpoint differences but not its radii, which differ both
  ways (an exact zero becomes 10⁻³⁰⁰ where a factor is zero in some columns only). And `tstack_k3.log` gives the
  smallest Ball-to-TMK ratio as 1 − 1.1 × 10⁻¹³, where line 342 says "never below ×(1 − 10⁻¹³)". Neither affects
  soundness.
- **n12** (line 239). The constants named "±1, ½, 2" include a ½ that does not occur on the path (q, −q, −k₂, 2.0, 0.0
  do). Harmless.
- **n13** (lines 451–452). The list of what the selftest leaves out omits most of the new code: the Ball words at the
  case μ, `s2batch`, `PHIC_STACKQ=0` with `deep`, `deep` other than 2, `min`'s mixed pick and fallbacks, every new path
  on chart B. Fix: list them and where each is covered instead (§7).
- **n14** (line 319). The case for `s2batch = 1` (stage 2 at 39–43 CPU-s per cell in a three-cell batch against 29–34
  one at a time, k = 4) compares runs from different jobs at different loads; at μ = 1, k ≤ 3 the two settings cost the
  same. The recommendation is harmless either way, since the values agree to the last place. Fix: say how it was
  measured.
- **n15** (lines 411–414). The μ = 1 range's two ends are presented as special sites (2026-12-06) against an ordinary
  site (today); they are one cost at two loads: u2's batch of 15 rerun today costs 63.6 CPU-s against 128.4, on the
  ordinary-site fit (65.0). Fix: say the ×2 is the load, and that 37–39 is today's figure.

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

Two behaviours differ from the adopted copy outside its domain, as the report says (line 475): `PHIC_IRHO` other than
the three names now raises, and the timing dictionaries carry more keys. And one is easy to miss: the default of
`PHIC_IRHO` changed, so "the old setting" means `PHIC_IRHO=r4` set explicitly; an unset variable now gives `min`.

**The old settings reproduce the adopted copy** (`PHIC_IRHO=r4 PHIC_DEEP=off PHIC_ADY=0 PHIC_STACKQ=0 PHIC_S2ROWS=0`):

- The selftest under these settings on PHI-F's code (`out/J2_new_oldsettings_selftest.log`, 68.1 CPU-s, 907 MB) and the
  adopted copy's selftest (`out/J1_adopt_selftest.log`, 68.3 CPU-s, 894 MB) are identical line by line apart from the
  timing lines, and both equal R-PHI-C's `selftest_fix.log` and PHI-F's `selftest_final_old.log`.
- The selftest prints four to six digits, so I also dumped every word's 𝒢^Φ_J and 𝒢^Φ_(k) for every cell, k ≤ 3, of
  three batches from both copies (`dump.py`): the selftest's three thin cells at μ = 1 (chart A), and b2's two tiles d00
  and d04 (chart B) at μ = 1 and at 3 × 10⁻⁶. All 36 arrays (2,856 values) are bitwise equal between the two copies
  (`out/J8a_adopt.npz`, `J8b_new_old.npz`, `cmp_npz.py`; 92.2 and 92.1 CPU-s).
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
- `der`: `BJet.d` (bjet.py 213–219, `c[pos] * float(a[k] + 1)`, a Ball times an exact integer), `tr`, `mul(self.xp1,
  …)`, `smul` by the integers q, −q, −k₂ and by 2.0;
- `tmul`: `mul`, and `Xpow` (225–228), which extends the Ball list `Xp` by `mul(Xp[-1], Xp[1])`;
- `Side.frame_comps` (phic.py 264–305): `tr(·, 0)`, `charge` (integers), `C.tmul`, `add`, and `smul(·, 0.0)` for a pair
  with no component;
- `che.mul` (39–49): at order 0 the coefficient product `a.c[:1] * b.c[:1]`, else `BJet.__mul__` (bjet.py 129–150),
  whose Cauchy product is `a[PIk] * b[PJk]` (Ball × Ball) and `segsum`, with `_nz` skipping pairs whose factor is
  identically zero (mid and radius both 0 on every cell);
- `che.add` → `BJet.__add__` → `Ball.__add__`; `che.smul`, Ball branch (69): `mid·s`, radius `_up(rad|s| + 3U|mid·s| +
  ETA, 4)`, which allows s itself to be off by a relative U;
- `tball` (order-0 mid and radius), `stack_ten`, `tile_jet`: indexing, broadcasting and concatenation, no arithmetic.

The Ball primitives these reach are `Ball.__add__`/`__sub__` (ball.py 110–120: radius `_up(r₁ + r₂ + 2U|m|, 6)`),
`__neg__` (exact), `__mul__` (123–129: `|m₁|r₂ + r₁(|m₂| + r₂) + 2U|m|`, `_up(·, 10)`), `segsum` (75–80: summed radii
plus `(cnt + 1)U Σ|m|`, `_up(·, cnt + 6)`), and `_up` itself (25–33, factor 1 + 2kU plus ETA). Each contains the exact
result for all members under the header's model (lines 1–16). There is no `recip`, division, `sqrt`, `exp` or `pow` on
the path; I checked that by reading every function above, not only the report's list. (The report's "±1, ½, 2" names a ½
that does not occur; harmless, n12.)

**(iii) Induction.** The stored number is a fixed composition of these operations on the input coefficients, the same
composition the adopted copy applies to TMKs, and at each point p it is φ_(u,q,MN)(p) when applied to the exact
coefficients there: the jets are Taylor jets in (u, v, x) at each point of the cell, and the jet algebra (truncated
products, `d`) is the same at every point. Each Ball operation contains its exact result for every choice of members, so
by induction the final Ball contains φ(p) for every p ∈ 𝒞. `_nz`'s skip drops only products that are exactly zero. The
proof is complete relative to the engine's model (ball.py and tmk.py headers), which is the adopted copy's trust base.

**(iv) Stacking.** `stack_ten` (103–125) asserts that the eight tensors share `sl` (slots), `k` (mode) and `N` (order),
and that every component present in several q has the same jet length L; an absent component becomes an exact-zero Ball
of that length. It does not check charges, which follow from slots and mode. `tile_jet` repeats a jet's columns `reps`
times along the cell axis (q-major, `[m] * reps`), the stacked tensor is concatenated q-major, and `sdfs` writes back
with `reshape(8, nc)`, also q-major, so column q·nc + c is q's cell c throughout. Every Ball operation is elementwise
along that axis. The one difference from a pass per q is that a product with a zero factor in some columns but not all
is formed, not skipped; a zero Ball times a Ball has radius `_up(0, 10) = ETA`, so those columns carry 10⁻³⁰⁰-size radii
where the per-q pass has exact zeros. The report's figure for the midpoints (≤ 1.1 × 10⁻¹⁴ at k ≤ 3, `tstack_k3.log`
`max_dmid`) is right; the radii differ both ways (n11).

**Corollary.** At the case μ, μ^½ ≤ 5.5 × 10⁻³ < 10⁻², so a column is a box column (`P8 > mu_cut`) only if its weight
carries μ⁰: (q < 6, |α| = k) and (q = 6, 7, |α| = k − 1). Their complementary words have length ≤ k − |α| ≤ 1, which
`deep = 2` leaves in TMK; the top terms read only `Amid`, `Alin`, `Arad`. So the box columns and top terms are the
adopted copy's, and `resolve_deep`'s test μ^½ ≤ `mu_cut` matches `P8 > mu_cut` at equality. The lemma does not need the
corollary: a Ball word is an enclosure in any column. Measured: k0 and k1 are bitwise equal in all three fast/full
pairs.

**Remark 3 (`PHIC_ADY`) is exact.** `che.lie` computes `dvec(Y)` only when `dY` is None (line 309), reads `dY` only in
the loop over `A.sl` (316–328), which is empty for the scalar tensors `adfs` passes, and `dvec` has no side effect. The
profile (`prof1_d2.log`) gives `dvec` 95.5 s of `adfs`'s 123.5 s, not of stage 1's (477 s): n8.

## 3. Lemma (row restriction), §3.3, and `s2batch` (check 3)

(a) `expand` multiplies by i·m for a Cartan letter (or drops the term when m = 0) and prepends one letter otherwise, so
all words of a row have length k minus the number of Cartan letters; `_row_len` (1152–1166) asserts it. (b) `adfs`
starts from {(0,0,0): 1}; each letter adds `Y_L A(v)` (same α) and `ζ_r(L) A(v)[α − e_r]` (α raised by one), so a_α(v)
is written only for |α| ≤ |v| and the arrays `Amid`, `Alin`, `Arad` are zero elsewhere. A row of length n < |α|
therefore multiplies exact zeros (mid, slopes and radius); `_tmmul`, `_mulx`, `_tt_apply` and the remainder terms
(`16U(|P0| + Σ|P1|)`, `gam(…)(|H0| + Σ|H1|)`) give exact zeros, since `_powtm`'s outputs are finite, and `_lin_abs(0, 0,
0) = (0, 0)`. (c) So the row adds exact zeros, and leaving it out reorders sums only. The allowances that depend on
counts use the global `nrJmax` and NA (unchanged), and every sum they cover is either of nonnegative terms (Y0, W0, W2)
or is bounded through them, so they hold in any order. The top terms keep only rows of length k (`rl >= k`), which is
(b) with |α| = k. Measured on the same stage-1 data (`tcmp_*.json`): ≤ 3.0 × 10⁻¹⁶ relative; I recomputed the three
figures.

**`s2batch`.** `_slice_s1` slices every stage-1 array on the cell axis; `gphi_cells` slices `nsup`, `psup`, `Xm3` and
`rhoP` the same way; stage 2 reads `Sd` only for `side`. So stage 2 per sub-batch is the same computation on the same
numbers, and its output is a bound whatever the sub-batch. It is not bitwise independent of the batch: stage 2's chunk
of J rows, `Jc = lim / (NB·15·nc·rows/J)`, shrinks as nc grows, so 𝒢^Φ_(k)'s sums W0, Wj, W2 are grouped differently. I
ran b2's three tiles d00, d01, d04 at μ = 1, k ≤ 3, `min`, as one batch with `s2batch` None and with 1
(`out/J5a_b2_s2none.json`, `J5b_b2_s2one.json`): 4 of the 24 values differ, each by one unit in the last place (at most
2.2 × 10⁻¹⁶ relative), and the two cost the same (27.4 and 27.0 CPU-s; 599 and 483 MB). The report's evidence (line 318)
compares b2's validation cell alone with the same cell inside a three-cell batch run with `s2batch = 1`, where stage 2
saw one cell both times; it shows that stage 1's batch did not matter there, not that `s2batch` changes nothing (m2).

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
0.99995, u2's vc, k0, case μ). On the thin cells the two forms agree to 2.5 × 10⁻¹⁴ but not exactly: the largest ratio
is 1 + 2.5 × 10⁻¹⁴ (u2, μ = 1, 𝒢^Φ max at k3), so "≤ 1 on every cell" and "never worse at 54 pairs" are false by that
much (n4).

**Reproduced** (`out/J4a_u2_mu1.json`, `J4b_b2_mu1.json`, μ = 1, k ≤ 3, both forms, against PHI-F's 15-cell batches):

| site | ratio, 𝒢^Φ max ; 𝒢^Φ_(k) at k3 | `r4` | `min` |
|---|---|---|---|
| u2 | vc / thin | 1.080 ; 1.165 | 1.080 ; 1.163 |
| u2 | t4 / thin | 1.496 ; 1.746 | 1.242 ; 1.617 |
| u2 | vc / float | 1.136 ; 1.339 | 1.135 ; 1.337 |
| u2 | t4 / float | 1.573 ; 2.007 | 1.306 ; 1.859 |
| b2 | d00 / thin | 1.799 ; 2.830 | 1.660 ; 2.146 |
| b2 | d00 / float | 1.449 ; 2.464 | 1.337 ; 1.868 |
| b2 | t4 / thin | 16.843 ; 62.032 | 2.595 ; 4.207 |
| b2 | t4 / float | 13.568 ; 54.002 | 2.090 ; 3.662 |
| b2 | t4 / max(d00, d04), k1 / k2 / k3 | 1.811;2.440 / 3.415;5.996 / 6.784;16.407 | 1.025;1.108 / 1.069;1.204 / 1.118;1.415 |

`min`/`r4` at k3: u2 vc 0.9996 ; 0.9978, t4 0.8301 ; 0.9261; b2 d00 0.9226 ; 0.7581, d04 0.9346 ; 0.7861, t4 0.1541 ;
0.0678. Every figure is the report's (lines 79–80, 99–100, and the b2 rows of the t-cliff table, lines 135 and 138), to
the printed digit, including the t-cliff ×6.8 → ×1.12. My batches of three and four cells agree with PHI-F's batches of
15 to at most 2.2 × 10⁻¹⁶ relative per value; 5 of the 14 (cell, form) pairs are bitwise equal and the rest differ in
the last one or two places, which is the batch-size effect of §3. The two forms cost the same today: 25.3 / 27.0 CPU-s
for u2's three cells (`r4` / `min`) and 30.2 / 29.2 for b2's four. The b2 thin cell lies below the float (2.4097 against
2.9914), which is no fault: the float is the sampled maximum over the whole d00 tile and the thin cell sits at its
corner; every tile's bound exceeds the float.

## 5. Fast against full, §3.5 (check 5)

Fast (`deep = 2`) against full (`deep` off), both under `r4`, at the three validation cells, case μ, k ≤ 4, from PHI-F's
JSONs (I recomputed every ratio; PHI-F's `fastfull.py` run on a copy prints the same table):

| cell | fast / full, 𝒢^Φ max, k0..k4 | fast / full, 𝒢^Φ_(k), k0..k4 |
|---|---|---|
| u1 vc (S1(2,1), 10⁻⁶) | 1 / 1 / 1.000018 / 1.000051 / 1.000148 | 1 / 1 / 1.000301 / 1.000906 / 1.001952 |
| u2 vc (S2(1,0), 3 × 10⁻⁶) | 1 / 1 / 1.000189 / 1.000387 / 1.000593 | 1 / 1 / 1.000279 / 1.000901 / 1.002072 |
| b2 vc = d00 (S2(0,1), chart B) | 1 / 1 / 1.000798 / 1.001845 / 1.003033 | 1 / 1 / 1.001516 / 1.005339 / 1.013074 |

So the loosening is at most 0.30 % on 𝒢^Φ max and 1.31 % on 𝒢^Φ_(k), both at b2, k4, as the report says, and k0 and k1
are bitwise equal in all three (the corollary: at k ≤ 1 no Ball word enters). I reran b2 both ways
(`out/J6_b2vc_fast.json`, `J7_b2vc_full.json`): both are bitwise equal to PHI-F's at every k for both numbers. They cost
32.9 and 123.5 CPU-s today (stage 1's word pass 10.4 against 99.0 CPU-s, stage 2 17.2 against 18.8), against PHI-F's
58.6 and 216.9 on 2026-12-06: the ratio, ×3.7, is the same on both days, and the absolute cost fell by ×0.56. Peak
memory 951 and 948 MB. The u1 and u2 "full" figures are the adopted copy's values (PHI-C's `val_s1`, which R-PHI-C
reproduced, and `val_r2`, which PHI-F's code reproduces bitwise under the old settings, §1); stage2r and `PHIC_ADY`
change nothing beyond the last place there (§3, Remark 3), so the ratio isolates the Ball words. Fast ≥ full at every k,
which the lemma does not require. No 2⁻⁴ cell was compared, as the report says.

## 6. Widths and costs, §§1.4, 2 and 4 (check 6)

**Cell counts.** `counts2.py` (`out/J9_counts.log`) calls `element_grid`, `element_cells` and `side_of` at the eight
widths for every element of both seeds: every element of a layout has the same grid (nt, ns, nx/2) — at d0 (9, 9, 8),
(12, 9, 8), (17, 9, 8) for A, S1, S2, the report's 9×9×16 and so on — and the totals are the report's at every width:
30,528 / 16,128 / 16,960 / 15,264 / 8,480 / 8,960 / 8,064 / 4,480, with seed 1 = 4 A + 6 S1 and seed 2 = 4 A + 4 S2. The
batch counts (⌈cells / n⌉ per element and chart side, as `gphi_element` forms them) are 2,544 at 12 and 2,056 at 15 for
d0 and 1,344 / 1,084 for t4, the figures `cost.txt` uses.

**The case-μ fit.** The ten batches measured on 2026-12-06 with the final code (three of 15 cells under `min`, six of 3
cells under `r4`/`rinv4`, one of 1 cell, `fast_b2vc_fast`) fit 30.75 + 31.94 n CPU-s by least squares (I refitted from
the JSONs). With `cost.py`'s batch counts (per element and chart side, ⌈cells/12⌉ summed: 2,544; at 15: 2,056) the d0
run is (30.75 × 2,544 + 31.94 × 30,528)/3,600 = 292.6 CPU-h, and 288.4 at batch 15: the report's 293 and 288. Every
other row of the §4 table reproduces the same way. §3.5's "31.8 + 31.86 n (all nine case-μ batches, n = 1, 3, 15)" is
the fit without the one-cell batch, whose nine batches have n = 3 and 15 only (n1); both fits give 34.5 CPU-s per cell
at batch 12.

**The μ = 1 range.** The low end is the fit 19.1 + 3.06 n over three batches made on 2026-12-11 at ordinary A sites
(seed 1 A(0,0)'s two, and the `r4` batch of A(0,1), which `cost.txt` read before that site's `min` part existed: n6),
giving 37–39 CPU-h at d0. The high end is the special sites' 15-cell batches on 2026-12-06, about 8.5 CPU-s per cell, 70
CPU-h. Those batches range 112.7–129.2 CPU-s over the three sites and three forms, not 127.9–128.8 (n3).

**Why the two differ by ×2.** It is the load on the day, not the kind of site or the batch size. I ran u2's batch of 15
again under `min` today (`out/J12_u2_mu1_min15.json`): bitwise equal to PHI-F's at every cell, k and number, and 63.6
CPU-s against 128.4 on 2026-12-06, where the ordinary-site fit gives 65.0. My smaller special-site batches today sit on
the same fit (u2's three cells 25.3 / 27.0 and b2's three 27.4 / 27.0 against 28.3; b2's four 30.2 / 29.2 against 31.3).
The same factor appears at the case μ (b2's fast cell 58.6 → 32.9 CPU-s, full 216.9 → 123.5, §5) and in PHI-F's own
selftest figures (147.8 → 70.7). So 37–39 CPU-hours is the μ = 1 estimate at today's load and about 70 the same estimate
at 2026-12-06's; the report presents them as special against ordinary sites (n15). The case-μ 290 was fitted on
2026-12-06, as the report says, and would be nearer 165 if the factor 0.56 held across the run. Peak memory 1,529 MB at
15 cells, inside the report's 1.34–1.56 GB.

**Do the recommendations follow?** Yes. `min` is never worse beyond rounding at any cell measured and removes the
chart-B cliff; the fast path at the case μ costs at most 0.30 % / 1.31 % at the three validation cells (b2's is a d0
tile) for a cost ×3.7 lower at one cell than `deep` off (216.9 → 58.6 CPU-s on 2026-12-06, 123.5 → 32.9 today), ×4.8
lower than all old settings (283.2 → 58.6), and about 290 CPU-hours at d0 against PHI-C's 1,440; `s2batch = 1` was
measured faster in stage 2 at k = 4 (29–34 against 39–43 CPU-s per cell, the second from `tcmp2_nc3.log`, in different
jobs: n14) and changes values only in the last place (§3); batches of 12–15 stay under 1.6 GB. Two qualifications the
report already makes are worth keeping in view: fast against full and the ρ⁻¹ check were not measured on 2⁻⁴ cells or at
more than one ordinary site, and the costs are upper estimates measured under contention.

## 7. The selftest (check 7)

Under the new defaults (`out/J3_new_defaults_selftest.log`): PASS, 79.3 CPU-s, 621 MB, identical line by line to PHI-F's
`selftest_final_new.log` apart from timing. Its first fourteen lines equal the adopted copy's; the phase-domain line
gives 4.06 × 10⁻¹⁶ against the adopted 5.65 × 10⁻¹⁶ (stage2r's order).

**The negative controls.**

- `drop_epszb` removes ε's z̄-component from the frame; the Gram check sees k(ε, ε̄) off by 0.768. The right reason.
- `drop_q5` sets W5's weight to zero in stage 2 (`Z[:, 5] = 0`); the containment check sees 𝒢^Φ max at 0.8961 of the
  float at k1. The right reason: a true term is missing and the result falls below a value of the function.
- `drop_q5` with `deep = 2` is rejected at the same k1 value. At k1 every word has length ≤ 1 and is formed in TMK, so
  the verdict does not involve the Ball words; the printed k2 and k3 (0.9321, 0.9494) are also below the float, but the
  check would pass the Ball path with any fault that kept the thin cells between the float and ×1.2 of it on 𝒢^Φ max
  (×1.3 on 𝒢^Φ_(k)). The figure that would see such a fault, fast/full (1.000000–1.000004 here), is printed and not
  asserted (m1). The fixed copy asserts it and adds a control in the new path (§8).

**What the selftest does not cover.** R-PHI-C m5's list stands (stage 2 on chart B, μ < 1 and the low columns, k = 4,
`p_tables` over the full x-range, wide cells, `element_grid`, the jets path, the Klein check at k ≥ 3), and the new code
adds: the Ball words where production uses them (the case μ, low columns only); `s2batch`; `PHIC_STACKQ=0` with `deep`;
`deep` other than 2; `min` choosing R⁴ on some cells and R⁻¹ on others (no run has done so: every cell measured picked
R⁻¹) and both fallbacks; stage2r's row selection at k = 4; every new path on chart B. Where each is covered instead: the
case μ, k = 4, chart B and the Ball words by the fast/full runs (§5); stage2r at k = 4 and on chart B by `tcmp`;
`s2batch` by §3 above; the mixed pick by reading only (n13).

## 8. The fixed copy of the code, and its runs

`S/rphif/code_fix/phic.py` (md5 1871c3b74fdd4bd7de196cbdbe73f8f2; the diff against PHI-F's is `out/code_fix.diff`, 38
lines):

1. **n10:** both reciprocals in `try`; `min` raises only if both fail, and `_pick_cells` accepts a missing R⁻¹ form. No
   number changes where both succeed (the same operations in the same order).
2. **m1:** the selftest's deep block also requires |fast/full − 1| ≤ 10⁻³ at every k ≤ 3, and adds a negative control in
   the new path, `ball_scramble`: `sdfs` stores the stacked Ball words cell-major instead of q-major (a hook in
   `stage1`, active only for that mutant), which must be rejected.

**Runs.** Under the new defaults (`out/J10_fix_selftest_new.log`): PASS, 93.7 CPU-s, 629 MB. The output is PHI-F's
(`J3`) line for line, with two additions: "fast / full within 1e-3 of 1 at every k: True", and the new control,
rejected. With the stacked Ball words stored cell-major, k0 and k1 are unchanged (no Ball word enters there) and k2 and
k3 rise to 1.2391 / 1.4610 of the float on 𝒢^Φ max (1.3066 / 1.5481 on 𝒢^Φ_(k)), 1.166 / 1.346 and 1.193 / 1.330 of the
full computation. Containment still holds, as it would for any fault that only adds; the ×1.2 / ×1.3 check and the 10⁻³
check reject it. This particular fault is gross enough that PHI-F's tightness check alone would have caught it at k2;
the 10⁻³ check is what catches the smaller ones, and it costs no extra run. Under all old settings
(`out/J11_fix_selftest_old.log`): PASS, 68.7 CPU-s, 911 MB, identical line for line to `J2` and hence to the adopted
copy's selftest; the new lines are skipped with `PHIC_DEEP=off`, and the `try` around R⁻¹ is not reached under `r4`. The
n10 change was exercised only where both reciprocals succeed (every selftest cell), where it changes nothing; no cell
measured makes R's reciprocal fail, so its fallback is checked by reading.

## 9. Files

All under `S/rphif/`: `NOTES.md`; `run.sh`, `q.sh` and `cont.sh` (the job wrapper, the sequential queue and its
restart), `jobs1.txt`; the copies `new/`, `adopt/` and `code_fix/`; `dump.py` and `cmp_npz.py` (the bitwise dump and its
comparison), `t1w.py` (PHI-F's driver pointed at `new/`), `counts2.py`, `chk_tables.py`, `chk_floats.py`, `cmp_runs.py`,
`st2t.py`/`st2r.py` (the extracted stage-2 bodies), `ffcopy/fastfull.py` (PHI-F's table script, run on a copy); results
in `out/` (every job's log J1–J12 with its CPU time and peak memory, `queue.log`, the JSON and npz outputs,
`chk_tables.txt`, `chk_floats.txt`, `cmp_runs.txt`, `code_fix.diff`); the fixed report `PHI-F.fixed.md` (md5
d22874479f6747ff4389ec7d83e8a004); this review's draft and fills (`R-PHI-F.draft.md`, `fill/`, `assemble.py`).
