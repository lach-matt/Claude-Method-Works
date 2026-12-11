# PHI-F report: a faster and tighter 𝒢^Φ code

*Fixed copy by R-PHI-F (2026-12-11) of `notes/reports/PHI-F.md` (md5 0c75dbcc). The only changes are the fixes of the
findings in `S/reader/reviews/R-PHI-F.md`; no measurement is added except where a fix needs one, and each such place
says it is R-PHI-F's.*

**Ground rules held.** I edited no repository file and committed nothing. I read the branch ccr-af9edcf6-9a60sz
(HEAD 9b0a8735 at the end, tree clean); chapter 87 is `chapters/87-ten-l5.md`, md5 134adfed, in which
lem:tl5-hfphi-residual is at lines 10564–10651 (byte-identical to lines 10509–10596 of the version the brief cites, md5
6a21e38a). All work is in `S/phif/`, with a running log in `S/phif/NOTES.md`; S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. Every job ran one at a
time, at nice 19 with autogroup 10 and oom_score_adj 800, single-threaded BLAS, under a timeout below 100 minutes, and
was started only with more than 4,000 MB available; every job's peak resident memory (VmHWM, read as ru_maxrss) is given
with its cost and none passed 1.6 GB. The work was stopped at the usage pause on 2026-12-06 and resumed on 2026-12-11
after a machine restart; the two selftests cut by the stop were run again, and nothing else was in flight. The
background is still the provisional appC_R528 table; nothing I changed depends on it.

## Summary

- **The 𝒞_f inputs now cost about 290 CPU-hours over 30,528 cells, down from PHI-C's 1,440, and so meet the target of
  about 520.** The path is new and proved: words of length ≥ 2 are formed in Ball arithmetic (a lemma with its proof in
  §3.2, complete relative to the engine's error model, the trust base of the adopted copy), the eight q are stacked into
  one pass, a redundant recomputation in the coefficient pass is removed, and stage 2 skips rows that are exact zeros
  (a second lemma, §3.3). The fast result was at least the full computation at every cell, k and number measured
  (smallest ratio 1.000000); the loosening is at most 0.30 % on 𝒢^Φ max and 1.31 % on 𝒢^Φ_(k), at k = 4 on chart B.
- **The ρ⁻¹ remedy is the new default, as a per-cell minimum** (`PHIC_IRHO=min`). It was never worse than the adopted
  form beyond rounding at any of 54 cell–site pairs at u* and chart B (at most 2.5 × 10⁻¹⁴ relative, on the thin
  cells, where the two forms agree), or at the one ordinary site measured, and it removes the t-cliff:
  on chart B the 2⁻⁴ cell went from ×6.8 the 2⁻⁵ tiles under the old form to ×1.12. Every cell containing the validation
  cell stays above gres5's floats (smallest ratio 1.0004).
- **Wider cells are now possible but cost tightness.** Under `min`, t at 2⁻⁴ costs 3–24 % of 𝒢^Φ max at the sites
  measured (17–42 % of 𝒢^Φ_(k)); σ at 2⁻³ is cheap except at the seed-1 u* cell (×2.5 at μ = 1); x at 2⁻³ costs 6–34 %.
  The frame enclosure held at every 2⁻³ cell tried. Cell counts per element are in §2.
- **Recommended settings:** the new defaults for both runs, with the default widths (2⁻⁵, 2⁻⁴, 2⁻⁴). μ = 1 run: about
  37–70 CPU-hours; case-μ run: about 290 CPU-hours (both upper estimates, measured under contention). Doubling the t
  half-width to 2⁻⁴ halves either, for the losses above.
- **The selftest passes under the new defaults and under all old settings**, the latter line by line equal to the
  adopted log; both negative controls are rejected (in the Ball-word block the `drop_q5` control is decided at k1,
  where no Ball word enters; §5). Every change is behind a switch. **Not finished:** 17 of the 18
  ordinary sites at μ = 1, the four ordinary sites at the case μ, and fast against full on 2⁻⁴ cells were queued but
  had not run when the work was stopped (§"What is left").

## 1. The ρ⁻¹ remedy at u* and on chart B (task 1)

### 1.1 What changed

`Side.__init__` forms ρ⁻¹ in one of three ways, chosen by `PHIC_IRHO`:

- `r4`: the adopted copy's form, √72 times a Taylor-model (TMK) reciprocal of R⁴;
- `rinv4`: R-PHI-C's remedy, √72 (R⁻¹)⁴, the reciprocal taken of R;
- `min` (the new default): both are formed, and on each cell the one whose TMK remainders, summed over the jet's
  coefficients, are smaller is kept (`_pick_cells`). If the reciprocal of R⁴ fails on some cell of the batch (its
  range reaches 0), the R⁻¹ form is used on every cell. If the reciprocal of R fails, this code raises even where R⁴'s
  would succeed (never met); R-PHI-F's copy `S/rphif/code_fix/phic.py` then uses the R⁴ form on every cell and raises
  only if both fail.

Why `min` is a bound. A TMK of a function on a cell stands for every function whose deviation from the polynomial is
at most the remainder on that cell (eng/tmk.py, header). The arrays carry the cell on the last axis and every
operation is elementwise along it, so the model on one cell is independent of the others. Both forms enclose the same
function ρ⁻¹ = √72 R⁻⁴ on every cell, so a per-cell choice of one whole model (coefficients and remainder together) is
an enclosure of ρ⁻¹ on each cell, and everything downstream is unchanged. The choice is made on ρ⁻¹'s remainders, not
on the final 𝒢^Φ, so "never worse" is a measurement, not a theorem (below). Its cost is one extra reciprocal and two
products per batch; the batches of 15 cells at μ = 1 cost 127.9 / 129.2 / 116.3 CPU-s under `r4` / `rinv4` / `min` at
u1, 128.8 / 127.9 / 128.4 at u2 and 128.4 / 120.8 / 112.7 at b2 (2026-12-06): `min` was never the dearest.

### 1.2 The check at u* and on chart B

Sites, as the brief names them. Each is a block of cells with a common corner c₀ in the global chart; every cell has c₀
as a corner, except the eight default tiles d0, which tile the block 2⁻⁴ × 2⁻³ × 2⁻³ (half-widths (t, σ, x) =
(2⁻⁵, 2⁻⁴, 2⁻⁴) each). The validation cell (vc) is PHI-C's and R-PHI-C's.

| site | element | c₀ (t, σ, x) | vc (half-widths) |
|---|---|---|---|
| u1 | seed 1 S1(2,1), u* | (1, 0.142417, −0.1875) | 2⁻⁵ cube at the corner |
| u2 | seed 2 S2(1,0), u* | (1, −1, −0.1875) | 2⁻⁵ cube at the corner |
| b2 | seed 2 S2(0,1), chart B | (−0.491317, 0.4375, 0.5) | the tile d00 itself |

Cells at each site: the thin cell (2⁻²⁴ cube at c₀), vc, the eight d0 tiles, and the wide cells t4 (2⁻⁴, 2⁻⁴, 2⁻⁴),
s3 (2⁻⁵, 2⁻³, 2⁻⁴), x3 (2⁻⁵, 2⁻⁴, 2⁻³), sx3 (2⁻⁵, 2⁻³, 2⁻³) and t4sx3 (2⁻⁴, 2⁻³, 2⁻³). At μ = 1 (k ≤ 3) all 15 cells ran
under each of `r4`, `rinv4` and `min`; at the case μ (k ≤ 4) all 15 ran under `min`, and thin, vc and t4 under `r4`
and `rinv4` (`t1w.py`; `out/t1_{u1,u2,b2}_{mu1,case}.json`; tables by `rep.py`, `t1sum.py`).

**`min` against `r4`** (the adopted form), on the same cell, at k = kmax, 𝒢^Φ max ; 𝒢^Φ_(k):

| site, μ | vc | d0 tiles (range of 8) | t4 | s3 | x3 | sx3 | t4sx3 |
|---|---|---|---|---|---|---|---|
| u1, 1 | 0.9987 ; 0.9928 | 0.9936–0.9954 ; 0.9722–0.9797 | 0.9611 ; 0.8447 | 0.9792 ; 0.9240 | 0.9929 ; 0.9726 | 0.9646 ; 0.9176 | 0.8291 ; 0.6886 |
| u2, 1 | 0.9996 ; 0.9978 | 0.9961–0.9985 ; 0.9819–0.9923 | 0.8301 ; 0.9261 | 0.9820 ; 0.9320 | 0.9981 ; 0.9914 | 0.9819 ; 0.9355 | 0.6761 ; 0.7635 |
| b2, 1 | 0.9226 ; 0.7581 | 0.9226–0.9486 ; 0.7581–0.8258 | 0.1541 ; 0.0678 | 0.8291 ; 0.5881 | 0.9190 ; 0.7812 | 0.8149 ; 0.6185 | 0.0836 ; 0.0421 |
| u1, 10⁻⁶ | 0.9992 ; 0.9974 | | 0.9713 ; 0.9379 | | | | |
| u2, 3 × 10⁻⁶ | 0.9999 ; 0.9996 | | 0.9958 ; 0.9899 | | | | |
| b2, 3 × 10⁻⁶ | 0.9864 ; 0.9428 | | 0.5798 ; 0.2601 | | | | |

- `min` picked the R⁻¹ form on every one of the 90 cells of the six `min` batches, so `min` equals `rinv4` on every
  cell here.
- `min` / `r4` < 1 on every cell but the thin cells, at every k and for both numbers (54 cell–site pairs; the largest
  such ratio is 0.99995, u2's vc at k0 at the case μ). On the thin cells the two forms agree to rounding: the largest
  ratio is 1 + 2.5 × 10⁻¹⁴ (u2, μ = 1, 𝒢^Φ max at k3).
- The gain grows with the cell's width in t, and is largest on chart B: r4's t-cliff (R-PHI-C §5, F3) is there at
  every site. At b2, t4 under `r4` is ×6.8 the larger of the two d0 tiles it covers at k3 (×16.4 on 𝒢^Φ_(3)); under
  `min` ×1.12 (×1.42).

**Containment.** Ratio to the thin cell, and to gres5's floats at the vc's 27 nodes (v5 for k ≤ 3, v4 at k = 4, the
floats R-PHI-C used), at k = kmax, 𝒢^Φ max ; 𝒢^Φ_(k):

| site, μ | thin cell | vc / thin, r4 → min | t4 / thin, r4 → min | float | vc / float, r4 → min | t4 / float, r4 → min |
|---|---|---|---|---|---|---|
| u1, 1 | 4,078.1 ; 9,758.7 | 1.837;1.731 → 1.835;1.719 | 3.188;4.152 → 3.064;3.507 | 623.43 ; 1,981.7 | 12.015;8.525 → 12.000;8.464 | 20.852;20.447 → 20.041;17.272 |
| u2, 1 | 1,484.8 ; 3,680.4 | 1.080;1.165 → 1.080;1.163 | 1.496;1.746 → 1.242;1.617 | 1,412.4 ; 3,201.5 | 1.136;1.339 → 1.135;1.337 | 1.573;2.007 → 1.306;1.859 |
| b2, 1 | 2.4097 ; 5.4442 | 1.799;2.830 → 1.660;2.146 | 16.843;62.032 → 2.595;4.207 | 2.9914 ; 6.2538 | 1.449;2.464 → 1.337;1.868 | 13.568;54.002 → 2.090;3.662 |
| u1, 10⁻⁶ | 649.88 ; 2,497.4 | 1.183;1.238 → 1.182;1.235 | 1.640;1.994 → 1.593;1.870 | 594.64 ; 2,129 | 1.292;1.452 → 1.291;1.449 | 1.792;2.339 → 1.741;2.194 |
| u2, 3 × 10⁻⁶ | 1,064.1 ; 4,439.7 | 1.028;1.165 → 1.028;1.165 | 1.125;1.550 → 1.120;1.534 | 1,014.9 ; 3,908.5 | 1.078;1.324 → 1.078;1.323 | 1.180;1.760 → 1.175;1.743 |
| b2, 3 × 10⁻⁶ | 1.311 ; 4.0438 | 1.615;2.311 → 1.593;2.179 | 3.831;14.144 → 2.221;3.679 | 2.0319 ; 4.9769 | 1.042;1.878 → 1.028;1.770 | 2.472;11.492 → 1.433;2.990 |

- Every cell that contains the vc (vc, d00, t4, s3, x3, sx3, t4sx3) is at least gres5's float at every k, for both
  numbers and under every form; the smallest ratio is 1.0004 (u2, vc, k0, under `min`).
- The `r4` values reproduce the adopted copy: at u2 the vc at μ = 1 agrees with R-PHI-C's `val_r2.json` to
  2.2 × 10⁻¹⁶ relative (stage 2's summation order, §3.3), and under all old settings it is bitwise equal at the case μ
  (§3.5). At u1, μ = 1, the run imported an intermediate version of stage 2 (a real-arithmetic phase sum, removed
  afterwards, §3.3) and agrees to 3.3 × 10⁻¹⁴; the ratios above are not affected at the printed digits.
- u1's ×12 against the float at μ = 1 is PHI-C's outlier (D2 there; R-PHI-C §5, F2): gres takes p over the cell's
  three x-nodes only.

### 1.3 Ordinary cells in every element

Eighteen ordinary sites, one in every element of both seeds (a block at the element's centre, the x-block cycling
through four positions), were queued at μ = 1 with `r4` on the tiles d00 and d04 and `min` on 13 cells (the eight d0
tiles and the five wide cells). **Only the first had finished when the work was stopped** (`out/rep_ord.txt`):

| element | c₀ (t, σ, x) | min/r4 d00, k3 | min/r4 d04, k3 | largest min/r4 over k ≥ 1 | R⁻¹ picks |
|---|---|---|---|---|---|
| seed 1 A(0,0) | (−0.807, −0.612, −1.000) | 0.858 ; 0.665 | 0.870 ; 0.686 | 0.9534 ; 0.9373 | 13 of 13 |

So on an ordinary default tile the remedy is worth 13–14 % of 𝒢^Φ max and 31–34 % of 𝒢^Φ_(k) at k3, more than at the u*
tiles. One site is not a sample of every element; the other 17 are in `jobs_resume2.txt`, ready to run.

### 1.4 What t half-width 2⁻⁴ costs

The t4 cell against the larger of the two d0 tiles it covers (same corner, t at 2⁻⁴ against 2⁻⁵), 𝒢^Φ max ; 𝒢^Φ_(k):

| site, μ | k1 | k2 | k3 | k4 |
|---|---|---|---|---|
| u1, 1, `min` | 1.013 ; 1.036 | 1.030 ; 1.096 | 1.043 ; 1.169 | |
| u2, 1, `min` | 1.011 ; 1.037 | 1.017 ; 1.083 | 1.076 ; 1.200 | |
| b2, 1, `min` | 1.025 ; 1.108 | 1.069 ; 1.204 | 1.118 ; 1.415 | |
| u1, 1, `r4` | 1.031 ; 1.072 | 1.071 ; 1.190 | 1.080 ; 1.354 | |
| u2, 1, `r4` | 1.013 ; 1.042 | 1.023 ; 1.103 | 1.294 ; 1.284 | |
| b2, 1, `r4` | 1.811 ; 2.440 | 3.415 ; 5.996 | 6.784 ; 16.407 | |
| u1, 10⁻⁶, `min` | 1.010 ; 1.031 | 1.046 ; 1.076 | 1.135 ; 1.165 | 1.236 ; 1.262 |
| u2, 3 × 10⁻⁶, `min` | 1.009 ; 1.027 | 1.008 ; 1.059 | 1.010 ; 1.100 | 1.058 ; 1.173 |
| b2, 3 × 10⁻⁶, `min` | 1.021 ; 1.093 | 1.029 ; 1.120 | 1.034 ; 1.169 | 1.031 ; 1.239 |

At the one ordinary site finished (seed 1 A(0,0), μ = 1, `min`), t4 against the larger of d00 and d04: 1.003 / 1.050 /
1.082 / 1.116 on 𝒢^Φ max and 1.003 / 1.099 / 1.205 / 1.412 on 𝒢^Φ_(k), k0..k3.

So with `min` the cliff is gone at u* and on chart B: doubling the t half-width costs 4–12 % of 𝒢^Φ max at k3 (μ = 1)
and 3–24 % at k4 (case μ), 17–42 % of 𝒢^Φ_(k), where `r4` lost up to ×6.8 and ×16.4. PHI-C's rule "t half-width ≤ 2⁻⁵"
was a rule against the TMK reciprocal of R⁴; under `min` it becomes a choice between tightness and cost (§4).

## 2. Wider cells in σ and x (task 2)

The wide cells against the largest of the d0 tiles they cover, under `min`, 𝒢^Φ max ; 𝒢^Φ_(k), at k = kmax (k3 at
μ = 1, k4 at the case μ); the other k are in `out/rep_special.txt`:

| site, μ | s3 (σ 2⁻³) | x3 (x 2⁻³) | sx3 (both) | t4 (t 2⁻⁴) | t4sx3 (all three) |
|---|---|---|---|---|---|
| u1, 1 | 2.541 ; 3.017 | 1.121 ; 1.328 | 3.019 ; 4.659 | 1.043 ; 1.169 | 3.533 ; 7.019 |
| u2, 1 | 1.089 ; 1.339 | 1.173 ; 1.244 | 1.321 ; 1.691 | 1.076 ; 1.200 | 1.411 ; 2.025 |
| b2, 1 | 1.056 ; 1.124 | 1.165 ; 1.306 | 1.243 ; 1.486 | 1.118 ; 1.415 | 1.553 ; 2.384 |
| u1, 10⁻⁶ | 1.192 ; 1.410 | 1.063 ; 1.256 | 1.342 ; 2.043 | 1.236 ; 1.262 | 1.889 ; 3.243 |
| u2, 3 × 10⁻⁶ | 1.013 ; 1.088 | 1.079 ; 1.215 | 1.094 ; 1.323 | 1.058 ; 1.173 | 1.127 ; 1.558 |
| b2, 3 × 10⁻⁶ | 1.009 ; 1.056 | 1.153 ; 1.418 | 1.166 ; 1.500 | 1.031 ; 1.239 | 1.237 ; 2.001 |

At the one ordinary site finished (seed 1 A(0,0), μ = 1, k3): s3 1.024 ; 1.063, x3 1.338 ; 1.466, sx3 1.381 ; 1.570,
t4 1.116 ; 1.412, t4sx3 1.837 ; 2.964. The case-μ ordinary sites (`c_e*`) did not run.

**Cells per element** (`element_grid` at each width; `counts.py`), and the saving against the default
(2⁻⁵, 2⁻⁴, 2⁻⁴). Every element of a layout has the same grid:

| element (geometry) | d0 | t4 | s3 | x3 | sx3 | t4s3 | t4x3 | t4sx3 |
|---|---|---|---|---|---|---|---|---|
| A(i,j), both seeds (8 elements) | 1,296 (9×9×16) | 720 (5×9×16) | 720 (9×5×16) | 648 (9×9×8) | 360 (9×5×8) | 400 (5×5×16) | 360 (5×9×8) | 200 (5×5×8) |
| S1(i,j), seed 1 (6) | 1,728 (12×9×16) | 864 (6×9×16) | 960 (12×5×16) | 864 (12×9×8) | 480 (12×5×8) | 480 (6×5×16) | 432 (6×9×8) | 240 (6×5×8) |
| S2(i,j), seed 2 (4) | 2,448 (17×9×16) | 1,296 (9×9×16) | 1,360 (17×5×16) | 1,224 (17×9×8) | 680 (17×5×8) | 720 (9×5×16) | 648 (9×9×8) | 360 (9×5×8) |
| seed 1 | 15,552 | 8,064 | 8,640 | 7,776 | 4,320 | 4,480 | 4,032 | 2,240 |
| seed 2 | 14,976 | 8,064 | 8,320 | 7,488 | 4,160 | 4,480 | 4,032 | 2,240 |
| both | 30,528 | 16,128 (×1.89) | 16,960 (×1.80) | 15,264 (×2.00) | 8,480 (×3.60) | 8,960 (×3.41) | 8,064 (×3.79) | 4,480 (×6.81) |

The savings fall short of ×2 per halved direction where the element's extent is not a whole number of the wider
cells (A's t: 9 cells of 2⁻⁵ become 5 of 2⁻⁴).

**Reading.** σ at 2⁻³ is the expensive direction at the seed-1 u* cell (×2.5 at k3, μ = 1; ×1.19 at the case μ),
where PHI-C already found the loss linear in σ; elsewhere it costs 1–9 %. x at 2⁻³ costs 6–17 % of 𝒢^Φ max at the
special sites and 34 % at the ordinary one, and up to 47 % of 𝒢^Φ_(k). The frame's TMK enclosure held at every cell
tried here (σ and x half-width 2⁻³); PHI-C's failure at 0.256 / 0.5 was not reached.

## 3. The faster path at the case μ (task 3)

### 3.1 What is built, and what reads it

Notation as in chapter 87, lem:tl5-hfphi-residual (lines 10564–10651) and PHI-C §2. For a real word J of length k,
one of the eight r_q and |α| ≤ k,

    c^(q,α)_MN = |Σ_U a^U_α (ℒ^(J∖U) 𝒲_q)(F^Φ_M, F^Φ_N)|,  the sum over U ⊂ {1, …, k} with |U| ≥ |α|   (line 10574),

and 𝒴^Φ_MN = Σ_q Σ_α z_(q,α) c^(q,α)_MN (line 10580), with z_(q,α) = μ^((k−|α|)/2) n_α for the six f̃_ab and
μ^((k−|α|−1)/2) (α₃ + 1)⁻¹ p^(i)_(α⁺) for the two Δ terms with |α| < k (lines 10576–10578). The a^U_α are the
coefficients of Z_U F = Σ_(|α|≤|U|) a^U_α ∂^α F (lines 4053–4057).

The code expands each real word J into complex words (`expand`, `expansion_matrix`; the complex coefficients are
exact), and writes a^U_α ℒ^(J∖U) 𝒲_q as the operator coefficient a_α(v) of the sub-word v = w_U times the frame
components of ℒ^u 𝒲_q on the complementary sub-word u = w_(∖U), times a power of X (the charge factor). Stage 1
stores, for each complex word u of length ≤ k, each q and each frame pair (M, N), a first-order model of the frame
component φ_(u,q,MN) := (ℒ^u 𝒲_q)(F_M, F_N) on the cell 𝒞:

    (m, l, r)  with  |φ(p) − m − l·δ(p)| ≤ r  for every p ∈ 𝒞,  δ(p) ∈ [−1, 1]³ the cell's normalised coordinates.   (∗)

Stage 2 reads stage 1 only through (∗): it forms X^(q,α)_w = Σ_U a_α(w_U) φ_(w∖U) X^e with first-order products
(`_tmmul`, `_mulx`), which satisfy (∗) for the product whenever the factors do, and bounds |c^(q,α)_MN|, over each phase
box in the box columns (the weight's power of μ above `mu_cut` = 10⁻², or μ = 1) and without phases in the low columns,
by Σ_w |coefficient| (|X₀| + Σ|X₁| + X_r). Both bounds hold for any inputs satisfying (∗) (PHI-C §2, checked by R-PHI-C
§2); I changed nothing in them.

In the adopted copy every φ_(u,q,MN) is the order-0 coefficient of a TMK jet built by Lie derivatives in TMK arithmetic
(order K = 3, with products truncated and their tails moved into the remainder). At k = 4 there are 5⁴ = 625 complex
words of length 4 for each of the eight q, and building them was 280 of PHI-C's 440 s per cell.

### 3.2 Lemma (Ball words)

**Lemma.** Fix a cell 𝒞 and n₀ ≥ 1, and let u be a complex word with |u| ≥ n₀. Let (m, r) be what stage 1 stores for
φ_(u,q,MN) when `deep = n₀`: the word of length n₀ − 1 is formed in TMK arithmetic as in the adopted copy, its
coefficients are replaced by Balls, and its Lie derivatives along the remaining letters of u, and their frame
components, are formed in Ball arithmetic. Then |φ_(u,q,MN)(p) − m| ≤ r for every p ∈ 𝒞; that is, (m, 0, r) satisfies
(∗).

*Proof.* (i) *Inputs.* The Ball computation reads TMK jets only: the jet of ℒ^(u′) 𝒲_q for the word u′ of length n₀ − 1
that ends u (`ball_ten`), and the jets that the Lie derivative and the frame contraction read, namely the letters'
fields Y_L, their derivatives dY_L, the frame's order-0 values, x + 1, the powers of X and the constant 1 (`BallView`,
phic.py lines 128–149). Each jet coefficient is a TMK T = Σ_(|β|≤K) c_β δ^β with remainder ρ_T, which stands for every
function g on 𝒞 with |g(p) − Σ_β c_β δ(p)^β| ≤ ρ_T (eng/tmk.py, header, lines 5–9); the adopted copy's own correctness
is that each of these TMKs encloses, on 𝒞, the exact coefficient of the corresponding jet at each point. `TMK.to_ball`
(tmk.py lines 294–295) turns T into Ball(c₀, s) with s = `spread()` = rup(Σ_(β≠0) |c_β| + ρ_T) (lines 215–218), rounded
upward. Since |δ^β| ≤ 1 on [−1, 1]³, |g(p) − c₀| ≤ Σ_(β≠0) |c_β| + ρ_T ≤ s at every p ∈ 𝒞. So at every point of the cell
each input coefficient lies in its Ball.

(ii) *Operations.* From these inputs the stored number is produced by `che.Chart.lie` (eng/che.py lines 306–330) with
`der`, `tmul` and `Xpow` (lines 225–255), and by `Side.frame_comps` (phic.py lines 264–305). They use only sums of jets,
truncated jet products (Cauchy products of the coefficients, `BJet.__mul__`, eng/bjet.py lines 129–150), products with
exact constants (integers from the charges and the jet derivative's factors, ±1, 2, 0), truncation, and the jet
derivative `BJet.d` (bjet.py lines 213–219), which multiplies a coefficient by an integer. There is no division, root
or transcendental function. So the stored order-0 coefficient is a fixed polynomial P of the input coefficients, the
same at every point of the cell, and P applied to the exact input coefficients at p is φ_(u,q,MN)(p): it is the same
code that the adopted copy runs on TMK coefficients (che's operations take any coefficient type), and the adopted
copy's enclosure rests on exactly this identity. A product whose factor is identically zero is skipped (`_nz`, bjet.py
lines 45–53 and 135); such a product is exactly zero, so the skip changes nothing.

(iii) *Arithmetic.* Every Ball operation returns a ball that contains the exact result of the operation for every
choice of members of its operands, with radii rounded outward (eng/ball.py, header, lines 1–15). By induction along the
evaluation of P, at each p the number P(exact coefficients at p) lies in the final Ball (m, r), which is the claim.

(iv) *Stacking* (`PHIC_STACKQ`, on by default with `deep`). The eight q's tensors of the word of length n₀ − 1 have the
same slots, mode and order (asserted in `stack_ten`, phic.py lines 103–125); they are laid side by side along the cell
axis, q-major, and a component that one q lacks enters as an exact zero Ball. The letters' and frame's jets are
repeated eight times along the same axis (`tile_jet`, `BallView(reps=8)`). Every Ball operation acts elementwise along
that axis, and ℒ_Y and the frame contraction are linear in the tensor, so the columns of q receive the operations of (ii)
applied to q's own tensor with its absent components entered as exact zeros, which is q's tensor. So (i)–(iii) hold
column by column. (The stacked numbers are not bit-identical to a pass over each q alone: there a product with an
absent factor is skipped, while stacked it is formed from a zero Ball and picks up a radius of order ETA = 10⁻³⁰⁰; other
products round differently too. Measured at k ≤ 3 on two cells, the midpoints differ by at most 1.1 × 10⁻¹⁴ in absolute
value, and the radii differ both ways (stacked smaller by up to 8.5 × 10⁻¹⁴ in absolute value on some components, larger
on others); both are enclosures by (iii).) ∎

**Remark 1** (what changes in the inputs). The word of length n₀ − 1 enters as a range bound, so its linear part is
lost, and every later operation is a range operation; the TMK path keeps first-order dependence on δ through every
product. That is the whole loosening, and it is measured in §3.5.

**Remark 2** (what is not claimed). The lemma gives "fast ≥ the exact value", which is what the paper needs. It does
not give "fast ≥ the adopted copy's bound": both are upper bounds of the same number, and a range bound of a Ball word
need not dominate a Taylor model's. That comparison is measured (§3.5).

**Remark 3** (`PHIC_ADY`, default 1). In the coefficient pass (`adfs`), ℒ_Y of a scalar coefficient was called without
dY, so `che.lie` recomputed dvec(Y) on every call (95 of the coefficient pass's 123 s, of stage 1's 477 s, in the
profile `out/prof1_d2.log`). For a tensor with no slots (A.sl = '') `che.lie` never reads dY (its loop over A.sl is
empty; lines 314–315 only), so passing the stored `Sd.dY[L]` gives the same numbers bit for bit. Checked: with
`PHIC_ADY=1` (and r4, `deep` off) stage 1 followed by the adopted stage 2 gives values bitwise equal to R-PHI-C's reruns
of the adopted copy at u2's vc and at b2's cell at μ = 1 (`val_r2.json`, every k, both numbers;
`out/tcmp_u2_mu1_k3.json`, `out/tcmp_b2_mu1_k3.json`).

**Corollary** (which columns change). In X^(q,α)_w the complementary word has length |w| − |U| ≤ k − |α|, since
|U| ≥ |α|. At the case μ, μ^(1/2) ≤ 10⁻² in every element (A: 10⁻⁵ and 3 × 10⁻⁵ for seeds 1 and 2; S1: 10⁻⁶; S2:
3 × 10⁻⁶), so stage 2's box columns are exactly those whose weight carries μ⁰ (phic.py, `P8 > mu_cut`): (q < 6,
|α| = k) and (q = 6, 7, |α| = k − 1). Their complementary words have length at most 1. The top terms (q = 6, 7, |α| = k)
read only a_α. So with n₀ = 2 the Ball words enter only the low columns, whose weights carry μ^(1/2) or a higher power,
and the box columns and top terms are the adopted copy's bit for bit (and at k ≤ 1 everything is: k0 and k1 agree to the
last digit in every comparison below). `resolve_deep('auto', μ)` sets n₀ = 2 exactly when μ < 1 and μ^(1/2) ≤
`mu_cut`, so at μ = 1 the path is off. `PHIC_DEEP` = off | auto | an integer overrides it; off is the adopted copy.

**Is the proof complete?** Yes, relative to the error model of the engine (ball.py's and tmk.py's headers: IEEE
binary64 round-to-nearest, libm within 4 ulp), which is the same assumption the adopted copy rests on, and to the
identity in (ii) that the adopted copy's TMK enclosure also rests on. Two things in it are read off the code rather than
proved from the text, and I checked both by reading: that the Ball path calls only the listed operations (a call to
anything that is not defined on `BallView`'s chart, which has only N, side, check, xp1 and Xp, would raise rather than
pass), and that the eight q's stacked tensors share slots and mode (asserted at run time).

### 3.3 Stage 2: only the rows that can be nonzero

**Lemma** (row restriction; `stage2r`, switch `PHIC_S2ROWS`, default 1; 0 = the adopted `stage2t`). (a) All complex
words in a row (J, m) of the expansion matrix have the same length: k minus the number of Cartan letters (K₁₂, K₃₄) in
J. (b) If a row's words have length n < |α|, then X^(q,α)_w = 0 exactly for each of them, with its slopes and its
remainder. (c) So stage2t's contribution of column (q, α) on that row is an exact floating zero, and leaving the row
out changes only the order of the floating sums.

*Proof.* (a) A Cartan letter acts on a complex word of the chart as a factor i m (`expand`), every other letter adds
one letter; `_row_len` asserts it at every k used. (b) The coefficients are generated from A(∅) = {0: 1} by
A(L v) = Y_L A(v) + Σ_r ζ_r(L) A(v)[α − e_r] (`adfs`; the text's rule, lines 4053–4057), which raises |α| by at most one
per letter, so a_α(v) is never written for |α| > |v|, and the arrays start at zero. In X^(q,α)_w the sub-word w_U has
length |U| ≤ n < |α|, so every factor a_α(w_U) is an exact zero (mid, slopes and radius), and the products `_tmmul`,
`_mulx` and `_tt_apply` of exact zeros with finite numbers are exact zeros (the powers of X from `_powtm` are finite).
(c) The bound of |c| from (0, 0, 0) is 0 (`_lin_abs`), so the row adds an exact zero to each sum. stage2t's rounding
allowances (multiples of the unit roundoff over sums of absolute values, tmk.py header E1, ball.py header) hold for any
order of summation, so they hold for the reordered sums. ∎

The top terms (q = 6, 7) carry min(α₃ + 1, 2) p_α ρ⁻¹ e^(−2P_i) only for |α| = k (`wtop`); stage2r keeps those columns
and the rows of length k, by (b). Measured on one stage-1 data set (`tcmp.py`): at u2's vc, μ = 1, k ≤ 3, stage2r
against stage2t agrees to 3.0 × 10⁻¹⁶ relative (𝒢^Φ max identical); on chart B (b2) to 2.9 × 10⁻¹⁶; at the case μ, k ≤
4, to 2.2 × 10⁻¹⁶. Stage 2's CPU at the case μ, one cell: 63.2 → 29.0 CPU-s (prep 33.4 → 12.8, phase boxes 20.4 → 10.0).

**Stage 2 one cell at a time** (`s2batch`, default None = the adopted path, the whole batch at once). With
`s2batch = 1` stage 1 runs on the whole batch and stage 2 on one cell after another (`_slice_s1`). Stage 2 is cellwise
(every array carries the cell on its last axis and no step mixes cells), so each cell's numbers are a bound whatever the
batch. They are not bitwise independent of it: stage 2 takes its J rows in chunks whose size falls as the batch grows,
so the sums W0, Wj, W2 are grouped differently. R-PHI-F ran b2's three cells d00, d01, d04 at μ = 1, k ≤ 3, with
`s2batch` None and 1: 4 of the 24 values differ, each by one unit in the last place (at most 2.2 × 10⁻¹⁶ relative). (The
b2 vc alone and inside a three-cell batch run with `s2batch = 1` agree to every bit, but stage 2 saw one cell in both.)
Three cells in one stage-2 batch at k = 4 cost 39–43 CPU-s per cell (`tcmp2_nc3.log`) against 29–34 one at a time,
measured in different jobs; at μ = 1, k ≤ 3 the two settings cost the same (27.4 and 27.0 CPU-s for three cells). I did
not isolate the cause.

**Two things tried and dropped.** (i) The phase sums in real arithmetic, Re(e^(iθ) H) = cos θ Re H − sin θ Im H as one
real sparse product with the rounding allowance doubled: a bound, but alternated on the same stage-1 data it gained
about 2 CPU-s in the phase boxes and lost 6–11 in the preparation (117.5 / 128.5 / 130.2 CPU-s, off / on / off). The
final code has no such path. (ii) Stage 2 in batches of several cells at k = 4 (above).

### 3.4 Where the time went, and stacking

A profile of one cell (cProfile; u2's vc, the case μ, k ≤ 4, `deep = 2` without stacking; `out/prof1_d2.log`) put the
time in Python's overhead per operation, not in arithmetic: 664,000 jet products and 9.2 million Ball constructions in
the run (312 CPU-s under the profiler), a Ball word node costing about 19 ms of wall time and a TMK node about 45 ms.
Two consequences shaped the code.

- The coefficient pass recomputed dvec(Y) 5,380 times (95 of its 123 s under the profiler); `PHIC_ADY` removes that
  (Remark 3).
- Batching cells amortises the overhead, and the eight q can be batched too (`PHIC_STACKQ`, §3.2 (iv)). At k ≤ 3 on two
  cells, stage 1's word pass took 31.8 CPU-s in TMK arithmetic, 17.0 with Ball words one q at a time, and 3.75 stacked
  (`out/tstack_k3.log`). At k ≤ 4 with Ball words, stacking and `PHIC_ADY`, stage 1 for 1, 4 and 12 cells took 30.1,
  38.0 and 56.9 CPU-s, that is 30.1, 9.5 and 4.7 per cell (`out/bench2s_k4.log`).

What the Ball words lose on their own: over the components of the words of length 2 and 3 at one cell, the Ball bound
|m| + r against the TMK bound |m| + Σ|l| + r has median ×1.26 (length 2) and ×1.86 (length 3), and reaches ×100s on
components whose value is near zero (`out/tstack_k3.log`); it was never below ×(1 − 1.1 × 10⁻¹³). These words enter only
the low columns, whose weights carry μ^(1/2) or less, so the effect on 𝒢^Φ is the small one of §3.5.

After these changes stage 2 is the cost at the case μ (about 90 % of it); stage2r (§3.3) halved it.

### 3.5 Containment, loosening and CPU

**Fast against full on the same cell** (`fastfull.py`; irho `r4`, the case μ, k ≤ 4; "full" is the same cell with
`deep` off). Ratios fast / full:

| cell | 𝒢^Φ max, k0..k4 | 𝒢^Φ_(k), k0..k4 | the full computation |
|---|---|---|---|
| u1 vc (S1(2,1), 10⁻⁶) | 1 / 1 / 1.000018 / 1.000051 / 1.000148 | 1 / 1 / 1.000301 / 1.000906 / 1.001952 | PHI-C's values (reproduced by R-PHI-C) |
| u2 vc (S2(1,0), 3 × 10⁻⁶) | 1 / 1 / 1.000189 / 1.000387 / 1.000593 | 1 / 1 / 1.000279 / 1.000901 / 1.002072 | every switch at its old setting |
| b2 vc (S2(0,1), chart B, 3 × 10⁻⁶) | 1 / 1 / 1.000798 / 1.001845 / 1.003033 | 1 / 1 / 1.001516 / 1.005339 / 1.013074 | `deep` off |

The same comparison on the 2⁻⁴ cells (`full_t4_*`) was queued and did not run.

- fast ≥ full at every cell, every k and both numbers. The k0 and k1 values are identical (the corollary).
- The loosening grows with k and is largest on chart B: at most 0.30 % on 𝒢^Φ max and 1.31 % on 𝒢^Φ_(k), at k = 4.
- Under all old settings (`PHIC_IRHO=r4 PHIC_DEEP=off PHIC_ADY=0 PHIC_STACKQ=0 PHIC_S2ROWS=0`) the u2 vc at the case
  μ is bitwise equal to the adopted copy's values in R-PHI-C's `val_r2.json` ('3e-06|nb4'), every k, both numbers
  (`out/old_u2vc_case.json`; 283 CPU-s, VmHWM 1,134 MB).
- The selftest forces `deep = 2` at μ = 1 at FIX_NODE, where the Ball words also enter the phase boxes: it contains
  gres5's floats with the same margins (×1.0316–1.0854 on 𝒢^Φ max, ×1.0632–1.1639 on 𝒢^Φ_(k)), fast / full is 1.000000
  to 1.000004, and the negative control is rejected there too (§5).

**CPU per cell at the case μ, k ≤ 4** (the first row under all old settings, stage2t and no ADY; the others with stage2r
and ADY, one stage-2 cell at a time):

| run | stage 1, words | stage 1, coefficients | stage 2 | total |
|---|---|---|---|---|
| adopted settings, u2 vc, one cell | 186.7 | 34.2 | 61.2 | 283.2 CPU-s (VmHWM 1,134 MB) |
| deep off, b2 vc, one cell | 174.1 | 9.5 | 32.4 | 216.9 CPU-s (941 MB) |
| deep 2, b2 vc, one cell | 18.2 | 8.5 | 30.9 | 58.6 CPU-s (974 MB) |
| deep 2, batch of 15, per cell (u1 / u2 / b2) | 1.7 / 2.0 / 1.7 | 1.5 / 1.5 / 1.3 | 28.1 / 30.3 / 33.4 | 31.5 / 33.9 / 36.6 CPU-s (1,060–1,089 MB) |

The batches fit 30.8 + 31.94 n CPU-s for n cells (the ten case-μ batches of §4, n = 1, 3, 15), so 34.5 CPU-s per cell in
batches of 12 against PHI-C's ≈ 170. Stage 2 is now 90 % of the cost. Its preparation was the brief's other target
(about 50 s at k = 4): it is 13–16 CPU-s per cell now (stage2r), and the phase boxes 9–10.

**CPU-seconds depend on the load.** The same selftest took 147.8 CPU-s on 2026-12-06 (load about 8) and 70.7 today;
the cores are shared, and a process's CPU time grows when they are busy. Every cost here was measured under load,
mostly 0.2–0.5 of a core per job; the ratios between runs made back to back (fast against full, stage2r against
stage2t) are the robust figures, the absolute CPU-hours an upper estimate for a quiet machine.

## 4. Costs of the full runs, and the settings I recommend (task 4)

**Model.** A batch of n cells costs a + b·n CPU-s; a run costs, per element and chart side, ⌈cells / batch⌉·a +
cells·b, with the cell counts of §2 (`cost.py`, `out/cost.txt`).

**The case-μ run (𝒞_f inputs, 𝒢^Φ_(k) for k ≤ 4).** The ten case-μ batches measured with the final code (1, 3 and 15
cells at the three special sites, all S elements; 2026-12-06) fit 30.8 + 31.94 CPU-s per batch of n cells. Peak resident
memory was 1.06–1.09 GB at 15 cells.

| widths | cells | batch 12 | batch 15 |
|---|---|---|---|
| d0 (2⁻⁵, 2⁻⁴, 2⁻⁴) | 30,528 | 293 CPU-h | 288 |
| t4 (2⁻⁴, 2⁻⁴, 2⁻⁴) | 16,128 | 155 | 152 |
| s3 (2⁻⁵, 2⁻³, 2⁻⁴) | 16,960 | 163 | 160 |
| x3 (2⁻⁵, 2⁻⁴, 2⁻³) | 15,264 | 146 | 144 |
| sx3 | 8,480 | 81 | 80 |
| t4s3 | 8,960 | 86 | 85 |
| t4x3 | 8,064 | 77 | 76 |
| t4sx3 | 4,480 | 43 | 42 |

PHI-C estimated 1,440 CPU-hours for the adopted copy at d0; the target was about 520. A single cell under every old
setting cost 283.2 CPU-s on the same day (VmHWM 1,134 MB), against 58.6 for a single fast cell and 31.5–36.6 per cell
in batches of 15.

**The μ = 1 run (𝒢^ϱ_ij, 𝒢^Φ max over |J| ≤ 3).** Two measurements, which differ by ×2: the special sites (S elements,
2026-12-06) cost 112.7–129.2 CPU-s per batch of 15 over the three sites and the three forms (§1.1), about 8.5 CPU-s per
cell, which gives about 70 CPU-hours at d0; three batches made today at two ordinary A sites (A(0,0)'s two and A(0,1)'s
`r4` batch) fit 19.1 + 3.06 CPU-s per batch of n, which gives 37–39 CPU-hours at d0 and 19–21 at t4. The ×2 is the
load, not the kind of site: R-PHI-F ran u2's batch of 15 again on 2026-12-11 under `min`; it is bitwise equal to the
2026-12-06 batch and cost 63.6 CPU-s against 128.4, where the fit gives 65.0 (`S/rphif/out/J12_u2_mu1_min15.json`). So
37–39 CPU-hours is the estimate at today's load and about 70 the same estimate at 2026-12-06's. Peak memory was
1.34–1.56 GB at 13–15 cells (1.53 GB in R-PHI-F's rerun). PHI-C's figure was 76–85.

**These are upper estimates.** CPU time here depends on contention for the shared cores: the same selftest took 147.8
CPU-s on 2026-12-06 and 70.7 today, and the new-defaults selftest 150.8 and 85.9. The case-μ fit was measured on
2026-12-06 under the heavier contention; b2's fast cell at the case μ, rerun by R-PHI-F on 2026-12-11, cost 32.9 CPU-s
against 58.6 (and the full computation 123.5 against 216.9), so at today's load the case-μ run would cost nearer 165
CPU-hours if that factor held across the run.

**Recommended settings.**

- *Both runs:* the new defaults (`PHIC_IRHO=min`, `PHIC_DEEP=auto`, `PHIC_STACKQ=1`, `PHIC_ADY=1`, `PHIC_S2ROWS=1`),
  batches of 12–15 cells, all well inside 2.5 GB.
- *Case μ:* `deep` resolves to 2 by itself; `s2batch=1` (stage 2 one cell at a time, §3.3). Widths d0: about 290
  CPU-hours meets the target without giving up tightness. t4 (about 155) is the fallback if the budget is tighter than
  the target; it costs 3–24 % of 𝒢^Φ max and 17–26 % of 𝒢^Φ_(k) at k4 at the three sites measured.
- *μ = 1:* `deep` resolves to off. Widths d0: 37–70 CPU-hours, so there is no need to widen; t4 halves it for 4–12 % of
  𝒢^Φ max at k3 at the three special sites and 12 % at the ordinary site.
- *Not measured:* a two-pass refinement (a wide cover first, then the default tiles only in the cells whose bound comes
  near the element's maximum) is valid, since each number is a supremum over the element and any cover gives a bound.
  Its saving depends on how many cells come near the maximum, which I did not measure.

## 5. Selftest, negative controls, switches and the diff (task 5)

**Selftest** (`python3 phic.py --selftest`), rerun on 2026-12-11 on the final code (md5
c33e4e57fa489026024c5b43bc61b9f2):

- New defaults (`out/selftest_final_new.log`): PASS, 85.9 CPU-s, VmHWM 622 MB. The Gram check (deviation 0; mutant
  `drop_epszb` 0.768), the containment at FIX_NODE (×1.0000 / 1.0316 / 1.0628 / 1.0854 on 𝒢^Φ max, ×1.0000 / 1.0632 /
  1.0950 / 1.1639 on 𝒢^Φ_(k)) and the negative control `drop_q5` (k1 at 0.8961 of the float, rejected) are the adopted
  copy's to every printed digit; the phase-domain check gives 4.09 × 10⁻¹⁶ / 4.06 × 10⁻¹⁶ (adopted 4.09 / 5.65 × 10⁻¹⁶;
  stage2r's summation order). The new block, `deep = 2` forced at μ = 1: contains the floats within ×1.2 / ×1.3, fast /
  full 1.000000 1.000000 1.000000 1.000001 on 𝒢^Φ max and 1.000000 1.000000 1.000001 1.000004 on 𝒢^Φ_(k), and
  `drop_q5` with `deep = 2` is rejected (k1 0.8961). Identical to the 2026-12-06 run of the same code. That control acts
  in stage 2 (W5's weight set to zero) and is decided at k1, where every word has length ≤ 1 and is formed in TMK, so it
  says nothing about the Ball words; and fast / full, the figure that would see a fault in them, is printed but not
  asserted. R-PHI-F's copy (`S/rphif/code_fix/phic.py`) asserts |fast / full − 1| ≤ 10⁻³ and adds a control in the new
  path (`ball_scramble`, the stacked Ball words stored cell-major), which is rejected.
- All old settings (`PHIC_IRHO=r4 PHIC_DEEP=off PHIC_ADY=0 PHIC_STACKQ=0 PHIC_S2ROWS=0`; `out/selftest_final_old.log`):
  PASS, 70.7 CPU-s, VmHWM 897 MB; the output equals R-PHI-C's `S/rphic/out/selftest_fix.log` line by line (timing lines
  excepted). With `PHIC_DEEP=off` the new block is skipped.
- Both negative controls are rejected in both runs: `drop_epszb` by the Gram check, `drop_q5` by the containment check
  (and, under the new defaults, also in the Ball-word block, where it is decided at k1, before any Ball word enters).

What the selftest leaves out: R-PHI-C m5's list (stage 2 on chart B, μ < 1 and the low columns, k = 4, `p_tables` over
the full x-range, wide cells, `element_grid`, the jets path, the Klein check at k ≥ 3), except that the Ball path is now
in it at μ = 1; and of the new code, the Ball words where production uses them (the case μ, low columns only),
`s2batch`, `PHIC_STACKQ=0` with `deep`, `deep` other than 2, `min` choosing R⁴ on some cells and R⁻¹ on others (no run
has: every cell measured picked R⁻¹) and its fallbacks, and every new path on chart B. Stage 2 on chart B, the case μ
with k = 4, the Ball words at the case μ and wide cells are covered by the runs of §§1–3 instead; `s2batch` by §3.3; the
mixed pick by reading only.

**Switches.** Every change is behind a switch whose old setting reproduces the adopted copy
(`S/rphic/code_fix/phic.py`, md5 22124672fdf976e7f4e34412b41f5f84):

| switch | default | old setting | what it does |
|---|---|---|---|
| `PHIC_IRHO` | `min` | `r4` | ρ⁻¹ as √72 (R⁴)⁻¹ (`r4`), √72 (R⁻¹)⁴ (`rinv4`) or per cell the one with smaller remainders (`min`) |
| `PHIC_DEEP` / `deep=` | `auto` (n₀ = 2 iff μ < 1 and μ^(1/2) ≤ 10⁻²) | `off` | words of length ≥ n₀ in Ball arithmetic (§3.2) |
| `PHIC_STACKQ` | 1 | 0 | with `deep`: the eight q's Ball words in one pass |
| `PHIC_ADY` | 1 | 0 | pass the stored dY to ℒ_Y of a scalar coefficient (no number changes) |
| `PHIC_S2ROWS` | 1 | 0 | stage2r in place of stage2t (§3.3) |
| `s2batch=` | None | None | stage 2 in sub-batches of this many cells |

Under all old settings the code reproduces the adopted copy bit for bit (the selftest above, and the u2 vc at the case μ,
§3.5). Two behaviours differ at the old settings only outside the adopted copy's domain: an unknown `PHIC_IRHO` value
now raises (the adopted copy treated anything but `rinv4` as `r4`), and the timing dictionaries carry extra keys
(CPU times, the ρ⁻¹ picks).

**The diff** against `S/rphic/code_fix/phic.py` (`out/phic_final.diff`, md5 508bcc2248e02683dc2ab72909c5b4f5; 465
lines added, 26 removed):

1. `ADY` flag and `_pick_cells` (new, after `BMULT`).
2. `ball_jet`, `ball_ten`, `tile_jet`, `stack_ten`, `BallView` (new): the Ball inputs of §3.2.
3. `Side.__init__`: `PHIC_IRHO` = `r4` | `rinv4` | `min`, and `self.irho_pick`.
4. `stage1(…, deep=None)`: the Ball branch of the word DFS (`ball_ten` at length n₀ − 1, `BallView`), the stacked pass
   over the eight q (`roots`, `sdfs`), and in `adfs` the `dY` argument under `ADY`; CPU timings.
5. `stage2t`: CPU timings only (no number changes).
6. `_row_len`, `stage2r` (new): §3.3.
7. `_slice_s1` (new); `resolve_deep` (new); `gphi_cells(…, deep='auto', s2batch=None)`: chooses stage2r / stage2t by
   `PHIC_S2ROWS`, resolves `deep`, records the ρ⁻¹ picks, and runs stage 2 in sub-batches when `s2batch` is set;
   timing values add over the sub-batches and labels are copied.
8. `gphi_element(…, deep='auto', s2batch=None)`: passes both through.
9. `selftest`: `deep` passed to `gphi_cells`; the new block (Ball words forced at μ = 1, with the negative control), run
   unless `PHIC_DEEP=off`.

`element_grid` and its default widths are unchanged; the widths of §4 are passed as `grid=` (or `element_grid(…, ht, hs,
hx)`). The engine `eng/` is unchanged (md5s as in PHI-C).

## 6. Files

All under S/phif/.

- `code/phic.py` (md5 c33e4e57fa489026024c5b43bc61b9f2): the changed code. `code/eng/` is the adopted engine,
  unchanged (ball 379625b6, bjet b574e018, cells 981202bf, cells3 efc7b11c, che 1ceccc22, letters acf54306, tm fce63af4,
  tmk 2e5430af). Earlier states beside it: `phic.py.bak_real`, `.bak_s2b`, `.bak_s2r1`.
- `out/phic_final.diff` (md5 508bcc2248e02683dc2ab72909c5b4f5): `diff -u S/rphic/code_fix/phic.py code/phic.py`.
- Drivers: `t1w.py` (one site block: the thin cell, vc, the eight d0 tiles and the wide cells, under the chosen ρ⁻¹
  forms, one batch per form), `tcmp.py` (stage2r against stage2t on one stage-1 data set), `tstack.py`, `bench2.py`,
  `prof1.py`.
- Tables: `rep.py`, `etab.py`, `esum.py`, `t1sum.py` (special and ordinary sites), `fastfull.py` (§3.5), `counts.py`
  (cells per element), `cost.py` (batch fits and run costs), `merge.py`.
- Running: `run.sh` (nice 19, autogroup, oom_score_adj, single-threaded BLAS, a 3.5 GB address-space cap, RUSAGE and EXIT
  lines), `q.sh` and `q2.sh` (sequential queues that skip finished jobs and wait for more than 4,000 MB available),
  `envrun.py`, the job lists `jobs*.txt`.
- Results in `out/`: the special sites `t1_{u1,u2,b2}_{mu1,case}.json` (with `_r` and `_min` parts at the case μ) and
  `rep_special.txt`; the ordinary sites `t1_e*.json` (μ = 1; the first finished) with `rep_ord.txt`; fast against
  full `fast_*.json`, `full_t4_*.json`, `old_u2vc_case.json`; stage 2 `tcmp_*.json`; `prof1_d2.log`, `tstack_k3.log`,
  `bench2s_k4.log`; `counts.txt`, `cost.txt`; the selftests `selftest_final_new.log` and `selftest_final_old.log` (the
  2026-12-06 run of the first is `selftest_final_new.dec06.log`; the cut run of the second
  `selftest_final_old.cut_dec06.log`); every job's log, and `queue.log` with each job's CPU time and peak resident
  memory.
- `NOTES.md` (the running log), `draft_lemma.md` (the lemma's first draft).

## What is left

- **The queued runs that did not finish.** 17 of the 18 ordinary sites at μ = 1 (the ρ⁻¹ check and the width losses in
  every element), the four ordinary sites at the case μ (width losses and today's case-μ cost per layout), and fast
  against full on the three 2⁻⁴ cells. All are in `S/phif/jobs_resume2.txt`; `q2.sh jobs_resume2.txt 3000` under an outer
  `timeout 5900` runs them in order and skips what has finished. At handback my queue (q2.sh PID 2056, under timeout PID
  2053) was still running the second ordinary site; it starts no job after about 06:33 and its timeout ends it by about
  07:21. It writes only in `S/phif/out/`.
- **Costs at production's contention.** The CPU-hours are upper estimates that vary up to ×2 with the load. One batch run
  beside production at its normal load would pin them.
- **The full runs themselves**, which need production's ĝ (PHI-C F1).
- **fast ≥ full is measured, not proved.** It is not needed for soundness: both are upper bounds.
- **The lemma's two code-reading steps** (§3.2, last paragraph) were checked by reading, not by a tool.
- **Wide cells in a full run.** The frame's enclosure held at every 2⁻³ cell tried, but a full run at wider cells could
  meet a cell where it fails. The driver falls back to single cells; splitting a failed cell is not built.
- **Stage 2 batched over several cells at k = 4** was slower per cell than one cell at a time, in runs made in different
  jobs at different loads; the cause was not isolated, and at μ = 1, k ≤ 3 the two cost the same.
- **The selftest** does not cover stage 2 on chart B, k = 4 at the case μ, wide cells, or of the new code the Ball words
  at the case μ, `s2batch`, `deep` other than 2 and `min`'s mixed pick (the list is in §5); the runs of §§1–3 cover the
  first three and the Ball words at the case μ, and §3.3 covers `s2batch`.


# PHI-F addendum (2026-12-11): the measurements queued at handback

*Fixed copy by R-PHI-F (2026-12-11) of `S/reader/reports/PHI-F.addendum.md` (md5 515a4cf7). The only changes are the
fixes in `S/reader/reviews/R-PHI-F-addendum.md`; the one measurement added is R-PHI-F's and says so.*

**What this adds.** At handback the report (`notes/reports/PHI-F.md`) listed as not run: 17 of the 18 ordinary sites at
μ = 1, the four ordinary sites at the case μ, and fast against full on the three 2⁻⁴ cells. All of them have now run, and
the seed-1 A(0,1) site that finished at 06:12, after the report was written, is included. Every job ran with the code the
report describes (`S/phif/code/phic.py`, md5 c33e4e57, unchanged since). R-PHI-F found the adopted fixed copy
(`S/rphif/code_fix/phic.py`, md5 1871c3b7) equal to it in values. The ground rules of the report held: one job at a time,
nice 19, single-threaded BLAS, timeouts under 100 minutes, a job started only with more than 4,000 MB available, and peak
resident memory recorded for every job (at most 1,363 MB). All 25 jobs ended with EXIT 0, and none fell back to single
cells. The frame enclosure held at every 2⁻⁴ and 2⁻³ cell of the 22 ordinary sites. Every figure below was measured on
2026-12-11 at that day's load, and the costs are that day's (see §4).

## Is the min default or the fast path worse than the old form anywhere?

- **`min` against `r4`: never worse, not even by rounding.** At the 18 ordinary sites both forms ran on the tiles d00 and
  d04. Over every k from 0 to 3 and both numbers that is 288 values, and none has `min` above `r4`. The largest ratio is
  0.9986 (seed 1 S1(2,0), d04, k0, where the two numbers coincide); over k ≥ 1 it is 0.9974 (seed 1 S1(2,0), d00, k1,
  𝒢^Φ max). `min` took the R⁻¹ form at all 234 cells at μ = 1 and all 28 at the case μ.
- **The fast path against the full computation on the 2⁻⁴ cells: looser by at most 0.28 % on 𝒢^Φ max and 0.46 % on
  𝒢^Φ_(k), at k4 on chart B.** Both are upper bounds, so this costs tightness only; fast ≥ full is measured, not proved,
  as the report says. The largest loosening is smaller than at the validation cells (0.30 % and 1.31 % there).
  - At one value the fast result is lower than the full one by one unit in the last place: b2's t4 cell at k0,
    0.11235935266985618 against 0.1123593526698562. By the report's corollary the two paths compute k0 the same way.
    The difference comes from the batch: the fast value came from a batch of three cells (thin, vc, t4) and the full
    one from a single cell. R-PHI-F reran the fast t4 alone (`S/rphif/out/A2_b2t4_fast1.json`, 32.7 CPU-s): its k0 is
    0.1123593526698562, the full value to every bit. Both runs had `s2batch = 1` and k0 is the closed form evaluated
    over the batch before stage 2, so this is not the stage-2 effect of R-PHI-F's m2 but a last-place effect of the
    batch in an earlier step. Both values are upper bounds.
- **One thing is worse than the report said, and it is a width, not the default or the fast path.** At μ = 1, doubling
  the t half-width to 2⁻⁴ costs more at ordinary sites than at the special ones: median ×1.13 on 𝒢^Φ max, and up to
  ×1.81 (×3.30 on 𝒢^Φ_(k)) at seed 2 A(0,0). At μ = 1 the report gave 4–12 % at the special sites and 12 % at its one
  ordinary site (3–24 % over both runs). §1 has the table and §5 what it changes.

## 1. Ordinary sites at μ = 1 (k ≤ 3)

One site in every element of both seeds. Each site is a block at the element's centre, with the x-block cycling through
four positions. The 15 cells per site are:

- under `r4`: d00 and d04;
- under `min`: the eight d0 tiles and the five wide cells, which share the block's corner c₀.

Ratios are at k3, given as 𝒢^Φ max ; 𝒢^Φ_(k):

- min/r4 is on the same tile;
- a wide cell's loss is the wide cell under `min` against the largest of the d0 tiles it covers.

`t1w.py`, `addendum.py`; `out/t1_e*.json`, `out/addendum_tables.txt`.

| element | c₀ (t, σ, x) | min/r4 d00 | min/r4 d04 | loss t4 | loss s3 | loss x3 | loss sx3 | loss t4sx3 | R⁻¹ picks | CPU-s (r4 2 / min 13) | VmHWM |
|---|---|---|---|---|---|---|---|---|---|---|---|
| seed 1 A(0,0) | (-0.807, -0.612, -1.000) | 0.858 ; 0.665 | 0.870 ; 0.686 | 1.116 ; 1.412 | 1.024 ; 1.063 | 1.338 ; 1.466 | 1.381 ; 1.570 | 1.837 ; 2.964 | 13/13 | 25 / 59 | 1344 MB |
| seed 1 A(0,1) | (-0.807, 0.362, -0.500) | 0.788 ; 0.543 | 0.814 ; 0.579 | 1.356 ; 2.046 | 1.044 ; 1.093 | 1.221 ; 1.324 | 1.279 ; 1.487 | 3.225 ; 7.144 | 13/13 | 25 / 58 | 1316 MB |
| seed 1 A(1,0) | (-0.343, -0.612, 0.250) | 0.805 ; 0.570 | 0.826 ; 0.602 | 1.241 ; 1.671 | 1.117 ; 1.253 | 1.215 ; 1.283 | 1.363 ; 1.659 | 2.624 ; 5.252 | 13/13 | 25 / 57 | 1345 MB |
| seed 1 A(1,1) | (-0.343, 0.362, 1.000) | 0.969 ; 0.912 | 0.973 ; 0.922 | 1.058 ; 1.193 | 1.077 ; 1.124 | 1.342 ; 1.537 | 1.475 ; 1.777 | 1.648 ; 2.284 | 13/13 | 25 / 58 | 1326 MB |
| seed 1 S1(0,0) | (-0.714, -0.612, -1.000) | 0.876 ; 0.695 | 0.889 ; 0.716 | 1.099 ; 1.365 | 1.029 ; 1.075 | 1.340 ; 1.468 | 1.390 ; 1.593 | 1.760 ; 2.754 | 13/13 | 24 / 56 | 1356 MB |
| seed 1 S1(0,1) | (-0.714, 0.362, -0.500) | 0.825 ; 0.596 | 0.847 ; 0.632 | 1.283 ; 1.829 | 1.058 ; 1.116 | 1.219 ; 1.327 | 1.295 ; 1.528 | 2.649 ; 5.601 | 13/13 | 26 / 58 | 1334 MB |
| seed 1 S1(1,0) | (-0.065, -0.612, 0.250) | 0.887 ; 0.700 | 0.900 ; 0.727 | 1.141 ; 1.418 | 1.155 ; 1.344 | 1.198 ; 1.270 | 1.411 ; 1.776 | 2.064 ; 3.729 | 13/13 | 25 / 57 | 1352 MB |
| seed 1 S1(1,1) | (-0.065, 0.362, 1.000) | 0.983 ; 0.947 | 0.985 ; 0.952 | 1.067 ; 1.180 | 1.149 ; 1.217 | 1.354 ; 1.535 | 1.601 ; 1.926 | 1.837 ; 2.436 | 13/13 | 24 / 57 | 1321 MB |
| seed 1 S1(2,0) | (0.586, -0.612, -1.000) | 0.905 ; 0.969 | 0.924 ; 0.974 | 1.762 ; 1.177 | 1.378 ; 1.304 | 1.359 ; 1.424 | 1.554 ; 1.933 | 2.609 ; 2.320 | 13/13 | 24 / 55 | 1337 MB |
| seed 1 S1(2,1) | (0.586, 0.362, -0.500) | 0.986 ; 0.947 | 0.987 ; 0.952 | 1.113 ; 1.253 | 1.655 ; 1.817 | 1.151 ; 1.327 | 1.963 ; 2.583 | 2.481 ; 3.652 | 13/13 | 24 / 53 | 1343 MB |
| seed 2 A(0,0) | (-0.807, -0.612, 0.250) | 0.606 ; 0.354 | 0.632 ; 0.376 | 1.811 ; 3.298 | 1.050 ; 1.113 | 1.213 ; 1.311 | 1.281 ; 1.482 | 6.531 ; 15.541 | 13/13 | 24 / 58 | 1321 MB |
| seed 2 A(0,1) | (-0.807, 0.362, 1.000) | 0.913 ; 0.775 | 0.924 ; 0.799 | 1.084 ; 1.311 | 1.013 ; 1.039 | 1.342 ; 1.487 | 1.361 ; 1.554 | 1.615 ; 2.408 | 13/13 | 25 / 56 | 1346 MB |
| seed 2 A(1,0) | (-0.343, -0.612, -1.000) | 0.936 ; 0.810 | 0.943 ; 0.827 | 1.056 ; 1.232 | 1.037 ; 1.119 | 1.345 ; 1.473 | 1.409 ; 1.675 | 1.626 ; 2.410 | 13/13 | 24 / 56 | 1323 MB |
| seed 2 A(1,1) | (-0.343, 0.362, -0.500) | 0.932 ; 0.786 | 0.942 ; 0.810 | 1.137 ; 1.405 | 1.109 ; 1.193 | 1.156 ; 1.304 | 1.354 ; 1.621 | 1.837 ; 3.091 | 13/13 | 25 / 59 | 1354 MB |
| seed 2 S2(0,0) | (-0.539, -0.612, 0.250) | 0.722 ; 0.460 | 0.747 ; 0.489 | 1.380 ; 2.104 | 1.067 ; 1.177 | 1.210 ; 1.302 | 1.307 ; 1.565 | 3.184 ; 6.982 | 13/13 | 25 / 60 | 1341 MB |
| seed 2 S2(0,1) | (-0.539, 0.362, 1.000) | 0.952 ; 0.865 | 0.958 ; 0.882 | 1.058 ; 1.219 | 1.027 ; 1.064 | 1.344 ; 1.508 | 1.390 ; 1.633 | 1.562 ; 2.220 | 13/13 | 26 / 62 | 1363 MB |
| seed 2 S2(1,0) | (0.412, -0.612, -1.000) | 0.988 ; 0.948 | 0.990 ; 0.956 | 1.140 ; 1.157 | 1.075 ; 1.263 | 1.351 ; 1.455 | 1.487 ; 1.888 | 1.725 ; 2.275 | 13/13 | 25 / 61 | 1321 MB |
| seed 2 S2(1,1) | (0.412, 0.362, -0.500) | 0.976 ; 0.917 | 0.976 ; 0.920 | 1.060 ; 1.252 | 1.318 ; 1.451 | 1.151 ; 1.270 | 1.618 ; 1.992 | 1.862 ; 2.776 | 13/13 | 25 / 63 | 1328 MB |

Over the 18 sites:

| column | sites | Gmax min / median / max (where) | Gw min / median / max (where) |
|---|---|---|---|
| min/r4 d00 | 18 | 0.606 / 0.909 / 0.988 (seed 2 S2(1,0)) | 0.354 / 0.781 / 0.969 (seed 1 S1(2,0)) |
| min/r4 d04 | 18 | 0.632 / 0.924 / 0.990 (seed 2 S2(1,0)) | 0.376 / 0.804 / 0.974 (seed 1 S1(2,0)) |
| loss t4 | 18 | 1.056 / 1.127 / 1.811 (seed 2 A(0,0)) | 1.157 / 1.338 / 3.298 (seed 2 A(0,0)) |
| loss s3 | 18 | 1.013 / 1.071 / 1.655 (seed 1 S1(2,1)) | 1.039 / 1.151 / 1.817 (seed 1 S1(2,1)) |
| loss x3 | 18 | 1.151 / 1.279 / 1.359 (seed 1 S1(2,0)) | 1.270 / 1.376 / 1.537 (seed 1 A(1,1)) |
| loss sx3 | 18 | 1.279 / 1.390 / 1.963 (seed 1 S1(2,1)) | 1.482 / 1.646 / 2.583 (seed 1 S1(2,1)) |
| loss t4sx3 | 18 | 1.562 / 1.850 / 6.531 (seed 2 A(0,0)) | 2.220 / 2.870 / 15.541 (seed 2 A(0,0)) |

- **The ρ⁻¹ gain is larger on ordinary tiles than at u*.** The median min/r4 on d00 is 0.909 on 𝒢^Φ max and 0.781 on
  𝒢^Φ_(k), and it falls to 0.606 ; 0.354 at seed 2 A(0,0). At the u* tiles it was 0.994–0.999 on 𝒢^Φ max, and
  0.92–0.95 at chart B's (report §1.2).
- **σ to 2⁻³** costs 1–16 % at 15 sites. The exceptions are seed 1 S1(2,1) (×1.66), seed 1 S1(2,0) (×1.38) and seed 2
  S2(1,1) (×1.32). All three are in the last column of elements in t, the column that holds u*; S1(2,1) is u1's element,
  where the report found the same.
- **x to 2⁻³** costs 15–36 % everywhere.
- **The cost:** 24–26 CPU-s for the two `r4` cells and 53–63 for the 13 `min` cells, with peak memory 1.32–1.36 GB.

## 2. Ordinary sites at the case μ (k ≤ 4)

Four sites, all under `min` with the fast path (`deep` resolving to 2), seven cells each (d00, d01, d02, d04, t4, s3,
x3). Losses are at k4, against the largest covered tile, as 𝒢^Φ max ; 𝒢^Φ_(k) (`out/c_e*.json`):

| element | μ | loss t4 | loss s3 | loss x3 | t4 by k (Gmax) | R⁻¹ picks | CPU-s (7 cells) | VmHWM |
|---|---|---|---|---|---|---|---|---|
| seed 1 A(1,0) | 1e-05 | 1.056 ; 1.377 | 1.029 ; 1.106 | 1.103 ; 1.323 | 1.039 / 1.048 / 1.054 / 1.056 | 7/7 | 130 | 984 MB |
| seed 1 S1(1,1) | 1e-06 | 1.092 ; 1.114 | 1.025 ; 1.072 | 1.212 ; 1.645 | 1.010 / 1.036 / 1.064 / 1.092 | 7/7 | 156 | 1005 MB |
| seed 2 A(1,1) | 3e-05 | 1.033 ; 1.225 | 1.014 ; 1.064 | 1.105 ; 1.332 | 1.020 / 1.027 / 1.032 / 1.033 | 7/7 | 149 | 1013 MB |
| seed 2 S2(0,1) | 3e-06 | 1.023 ; 1.133 | 1.010 ; 1.031 | 1.253 ; 1.655 | 1.018 / 1.017 / 1.019 / 1.023 | 7/7 | 142 | 1024 MB |

- t4 costs 2–9 % of 𝒢^Φ max and 11–38 % of 𝒢^Φ_(k).
- s3 costs 1–3 % ; 3–11 %.
- x3 costs 10–25 % ; 32–66 %.
- `min` took the R⁻¹ form at all 28 cells.

## 3. Fast against full on the 2⁻⁴ cells (r4, case μ, k0..k4)

The fast values are the t4 cells of the report's case-μ `r4` batches. The full values were computed now, one cell each,
with `deep` off and every other switch as in the fast run (`out/full_t4_*.json`; `fastfull.py`, `out/fastfull.txt`).
Ratios are fast / full:

| cell | 𝒢^Φ max, k0..k4 | 𝒢^Φ_(k), k0..k4 |
|---|---|---|
| u1 t4 (S1(2,1), 10⁻⁶) | 1 / 1 / 1.000039 / 1.000106 / 1.000319 | 1 / 1 / 1.000571 / 1.001683 / 1.003369 |
| u2 t4 (S2(1,0), 3 × 10⁻⁶) | 1 / 1 / 1.000389 / 1.000805 / 1.000104 | 1 / 1 / 1.000515 / 1.001683 / 1.003626 |
| b2 t4 (S2(0,1), chart B, 3 × 10⁻⁶) | 1.000000 (one unit in the last place below 1) / 1 / 1.000757 / 1.001681 / 1.002812 | 1.000000 (the same) / 1 / 1.000904 / 1.002409 / 1.004575 |

Every k1 value, and every k0 value at u1 and u2, is bitwise equal.

**Cost of one full cell today:** 117.4–126.6 CPU-s, of which stage 1's word pass took 95.2–103.9; peak memory 951–954 MB.
For comparison, a fast cell costs about 20 CPU-s in the 7-cell batches of §2.

## 4. Costs at the load of 2026-12-11

R-PHI-F (n15) found that the ×2 between the report's two μ = 1 figures is the load on the day, not the kind of site: u2's
batch of 15 cost 63.6 CPU-s on 2026-12-11 against 128.4 on 2026-12-06. So the figures here are today's, from the ordinary
sites. The report's 70 and 293 CPU-hours are the same costs at the heavier load of 2026-12-06.

- **μ = 1 run.** There are 36 batches over the 18 sites (2 and 13 cells each). Fitted per layout as a + b·n CPU-s per
  batch of n cells:

| layout | batches | fit |
|---|---|---|
| A | 16 | 18.7 + 2.98 n |
| S1 | 12 | 19.0 + 2.83 n |
| S2 | 8 | 18.7 + 3.28 n |

  With the cell counts of the report's §2, the run costs:

| widths | batch 12 | batch 15 |
|---|---|---|
| d0 | 39 CPU-hours | 36 |
| t4 | 21 | 19 |

  The S2 fit gives 67.9 CPU-s for u2's batch of 15, against the 63.6 R-PHI-F measured today.
- **Case-μ run.** The four 7-cell batches cost 18.5–22.2 CPU-s per cell: A 18.5 and 21.3, S1 22.2, S2 20.3. Peak memory
  was 984–1,024 MB.
  - Priced per layout at the highest rate measured for that layout, the run costs 181 CPU-hours at d0 and 95 at t4.
  - At this load they are upper estimates for batches of 12–15, because the cost per cell falls with batch size. Only
    batches of 7 ran at the case μ today, so there is no case-μ fit of today's; but a fast cell alone cost 32.7–32.9
    CPU-s today (R-PHI-F's reruns of b2's vc and t4) against 18.5–22.2 per cell in batches of 7, and the 2026-12-06
    fit, 30.8 + 31.94 n, falls about 5 % per cell from 7 cells to 12. At a heavier load they can be exceeded, as
    2026-12-06 showed.
  - R-PHI-F's estimate from the load factor, about 165 at d0, is consistent with this.

## 5. What this changes in the report

- **The recommendations stand, and the default widths are now the clearer choice for both runs.**
  - At μ = 1, t at 2⁻⁴ is not a safe halving: it costs up to ×1.81 on 𝒢^Φ max, the number the μ = 1 run uses, at an
    ordinary cell.
  - At the case μ it costs 2–24 % of 𝒢^Φ max (at most 9 % at the four ordinary sites, 24 % at u1) and 11–38 % of
    𝒢^Φ_(k), the number the 𝒞_f inputs use.
  - At d0 today the runs cost about 36–39 CPU-hours (μ = 1) and at most about 180 (case μ).
- **Figures in the report that this widens.** These are measurements, not errors:
  - t at 2⁻⁴ costs 2–81 % of 𝒢^Φ max over all sites (the report said 3–24 %).
  - x at 2⁻³ costs 6–36 % over all sites (the report said 6–34 %).
  - At the case μ, t4 costs up to 38 % of 𝒢^Φ_(k) at k4 (the report said 17–26 %).
- **Items in the report's "What is left" that are now done:** the queued runs, the ρ⁻¹ check in every element, and fast
  against full on 2⁻⁴ cells. The costs are now measured at today's load. What remains is a batch run beside production
  at its normal load, which would pin the costs that the full runs will see.

## Files

All under `S/phif/`:

- `out/t1_e*.json` and `.log` (18 sites at μ = 1);
- `out/c_e*.json` and `.log` (4 sites at the case μ);
- `out/full_t4_{u1,u2,b2}.json` and `.log`;
- `out/addendum_tables.txt`, written by `addendum.py`;
- `out/fastfull.txt`, written by `fastfull.py`;
- `out/queue.log`, which has every job's CPU time and peak memory;
- the job list `jobs_resume2.txt`, and `waitq.py` (polls the queue log);
- `NOTES.md`, the running log.

The report's own files are unchanged.
