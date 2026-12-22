# RIG-S2: the rigorous enclosure layer and the closed-form thresholds (S-RIG stage S2, checkpoint C2, intermediate)

Report of the builder RIG-S2 (2026-12-05). I edited no repository file and committed nothing. Everything ran from
`scratchpad/rig2/` at autogroup nice 10 and nice 19, and every background call stayed under 100 minutes. Three lapses, all
mine:

- My first validation runner chained the four cases in one call. That call would have run past 100 minutes, and
  OpenBLAS threads under load made it 12 times slower than it should have been. I stopped it by exact PID after 15
  minutes (10128, 10136), along with three orphans of an earlier failed launch (9960, 9962, 9963).
- A few short tests (under a minute each) ran beside that first runner.
- The runner's inner shell (PID 10135) survived the kill of its parent. At 01:44 it started case (2, D_A) with the old
  settings (PID 11689) and ran beside all my later work until I found and killed both by exact PID at 02:11. It never
  reached its first output and wrote nothing: the logs, JSON records and cache are the later runs', by their
  timestamps. It did share the CPU with every measurement after 01:44, so the times reported below are upper
  bounds.

I read nothing under method/, drive/, extracted/ or recovered/, and I touched no other agent's directory or process.
`scratchpad/rig/`, `g0x/` and `g0/`, `g0d/`, `g0e/` were only read (imported by path).

Labels:
- **proved**: outward-rounded ball arithmetic (binary64 midpoint–radius, U = 2⁻⁵³, libm to 4 ulp) or arb.
- **computed**: floating point.
- **record**: G0x, RIG-S1, the chapter.
- **deduced**: an argument given here.

## In short

- **The closed-form thresholds are proved exactly** for all eight case-levels (thresholds.py, arb 200 bits).
  - 𝔰_(θ,Θ) is the minimum of its two endpoint values: on D^κ, c ranges over [c_*, c(−10)], and both functions are
    monotone in c there.
  - c_* = 3/8 (D_A) and 21/242 (D*). The cap min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)) is 𝔰_(θ,Θ), through its ϑ₂ term, in every
    case. Neither 𝔰_♭ nor c_*κ_m/2 binds anywhere.
- **G0x evaluated c_* in D_A at the lattice's last node u = −2.0228, not at u* = −2.**
  - The proved D_A caps are therefore 0.74 % (0.0032 decades) below G0x's.
  - **At level 6, (1, D_A), G0x's 𝔰₁ = 2.2668·10⁻⁴ exceeds the proved cap 2.2499684·10⁻⁴.** It must be lowered by 0.74 %;
    𝔵^z follows it down (0.924 → 0.917 at fixed k₃^Ξ).
  - At level 4, (1, D*), G0x's 𝔰₁ is the floating value of the cap, one ulp above the ball's lower end. Use 1.7355358·10⁻⁴
    (loss 5·10⁻⁸ relative).
  - All other case-levels are admissible against the cap.
- **The enclosure layer is built and validated: 0 violations** at all 469,154 nodes. In the four cases those are
  RIG-S1's node sets dA2, dense2 and dS15, including x = ±0.999999 and the row u = −2 that lies in the strip.
  - What is enclosed: the five fields, all chart derivatives |α| ≤ 2 and the (u, v, x)-jets of order 2, per cell.
  - How: a local Chebyshev re-expansion per interval in arb, rounded outward to balls, vectorised.
  - The per-cell enclosures are cached for S3 in `rig2/cache/` (format in §5).
  - The cells of the initial covering are coarse (27,648 and 36,864 cells), so these are natural-extension widths:
    median relative 0.37–0.46 for the chart derivatives.
- **K₃, k₃^Ξ, k₃^ψ, k₃^ψ(ν) and the 𝔵's are not yet proved, and the reason is measured.**
  - The quantities behind K₃ are curvature-type: Λ^R_0 = sup|R̂|, Λ_1–Λ_3 and ℋ′. In coordinates they cancel terms 10³–10⁴
    times larger than their value.
  - On cells, the natural interval extension of |R̂| is useless: median relative width 394 / 29 / 6.5 at cell
    half-widths 10⁻² / 3·10⁻³ / 10⁻³.
  - Taylor models cure this (first order, and order K, built and selftested). The pilot shows it: **over a box around
    (2, D_A)'s float maximum, sup|R̂| is proved to lie in [3.9155, 3.9914]** (2,048 cells, order 3, 130 s; float maximum
    3.9637).
  - But the models break down above cell width ~2⁻⁶ in the chart. Covering D^κ therefore needs ~8·10⁶ cells per quantity
    in D_A (twice that in D*). That is ~150 hours per case for |R̂| alone at present speed, and ~30 after the
    optimisation in §7.
  - So the remaining build needs a better-conditioned formulation (frame or Cartan form, or symbolic frame components,
    which also give the regular form at the axes) before it is affordable. §7 gives the plan.
- **Where Λ^R_0 sits.** The float maximum of |R̂| on the dense node sets lies on the face u = u* in all four cases, and at
  an axis in three of them.
  - Values: 4.114 at (1, D_A), x = −0.99999; 3.964 at (2, D_A), x = 0.866; 18.42 at (1, D*); 22.27 at (2, D*).
  - RIG-S1's sampled values are lower: 3.673 for (1, D_A) and 17.77 for (1, D*).
  - So a proof will exceed RIG-S1's numbers by at least 12 % and 3.6 %, which is +1.3 % on K₃ by sens.py's elasticities.
  - The regular form at x = ±1 is therefore needed for the supremum itself, not only for completeness.
- **No statement missing from the chapter was met** at the point reached. lem:tl5-hfxi-thresholds and lem:tl5-hfxi-theta
  allow every replacement used here. The one domain discrepancy, c_* at u = −2.0228, is the program's, not the text's.

## RIG-S2.1 What was built (in `scratchpad/rig2/`)

| file | what |
|---|---|
| `thresholds.py` → `thresholds.json` | 𝔰_(θ,Θ), c_*, c_*κ_m/2, the cap and its binding term for the eight case-levels at G0x's choices, in arb (200 bits); each binary64 parameter taken as the exact dyadic it is; an overlap guard on the min. |
| `ball.py` | midpoint–radius balls (real; complex disks), outward rounded: arithmetic, recip, pow, exp, log, sqrt, sinh, arsinh, einsum with an (n + 2)U per-entry bound, segment sums; selftest against arb. |
| `bjet.py` | truncated jets in (u, v, x) whose coefficients are any of the arithmetics here (Ball, TM, TMK): a sparse product, series for recip, log, pow, exp, chart composition. |
| `cells.py` | the background (G0's approximant, degrees (40, 48, 15)) on cells. Per interval, T_i(c + rτ) = Σ B_im T_m(τ) is computed in arb (300 bits), truncated at M = (8, 8, 7) with the tail added to the m = 0 radius. Derivative tensors are taken in ball arithmetic. Entry points: `enclose` (tensor-product cells, balls), `cell_jets` (the (u, v, x)-jets through t(u) and σ(v)), `enclose_tm` and `enclose_tm_tp` (first-order Taylor models), `enclose_tmk_tp` and `cell_jets_tmk_tp` (order-K Taylor models; the re-expansion's terms of total degree ≤ K exactly as monomials). Cell endpoints sit on the 2⁻²⁴ grid, so centres and half-widths are exact. |
| `tm.py`, `tmk.py` | Taylor models on a cell (affine; order K): products truncated, the dropped part bounded into the remainder; functions by their Taylor series with the Lagrange remainder over the range's hull. `tmk.py --selftest` checks containment at 2,000 random points per operation for K = 1–4 and passes. |
| `rhat.py` | \|R̂\|, the Frobenius norm of the frame components of R_abcd (pointwise Λ^R_0), from order-2 jets in any of the arithmetics. Closed-form inverse metric; asserts the cells stay off the axes. |
| `validate.py`, `runval1.sh` | the initial covering, the cache, and containment at RIG-S1's nodes (one case per call). |
| `sens.py` | K₃'s sensitivity to each input (cg2's formulas on RIG-S1's exact values). |
| `t_quick.py`, `t_rhat.py`, `t_tm.py`, `t_tmk.py`, `t_tmktp.py`, `t_tmprof.py`, `fargmax.py`, `bnb_demo.py` | the measurements of §3–§6. |
| `NOTES.md` | state, findings, the cache format, next steps. |

## RIG-S2.2 The thresholds (proved)

Setting:
- 𝔰_(θ,Θ) = min(ϑ₁ · 2c(−10)κ′/(c(−10)² + κ′²), ϑ₂ · 2κc_*/(1 + κ²c_*²)), with κ = κ′ = 1/100 and c = (1 − u⁻²)/2.
- On D^κ, c ranges over [c_*, c(−10)]. The first function decreases there (c > κ′) and the second increases (κc < 1),
  so the infima are the endpoint values, exactly (deduced).
- The parameters are G0x's optimum's (record).
- The balls are narrower than 10⁻⁵⁰; the lower ends are shown.

| N | case | ϑ₁ term | 𝔰_(θ,Θ) (= ϑ₂ term) | c_*κ_m/2 | 𝔰_♭ | proved cap | G0x 𝔰₁ | G0x 𝔰₁ vs cap | cap vs G0x's cap |
|---|---|---|---|---|---|---|---|---|---|
| 4 | (1, D_A) | 7.5559411245e-05 | 7.4998945327e-05 | 1.875e-03 | 1e-4 | 7.4998945327e-05 | 7.002639e-05 | ok | −0.74 % |
| 4 | (2, D_A) | 2.2667823374e-05 | 2.2499683598e-05 | 1.875e-03 | 1e-4 | 2.2499683598e-05 | 1.418424e-05 | ok | −0.74 % |
| 4 | (1, D*) | 1.7355358832e-04 | 1.7355358832e-04 | 4.338843e-04 | 3e-4 | 1.7355358832e-04 | 1.735536e-04 | 1 ulp above | 0 |
| 4 | (2, D*) | 5.2066076496e-05 | 5.2066076496e-05 | 4.338843e-04 | 1e-4 | 5.2066076496e-05 | 4.920315e-05 | ok | 0 |
| 6 | (1, D_A) | 2.2667823374e-04 | 2.2499683598e-04 | 1.875e-03 | 3e-4 | 2.2499683598e-04 | 2.266782e-04 | **above, −0.74 % needed** | −0.74 % |
| 6 | (2, D_A) | 2.2667823374e-04 | 2.2499683598e-04 | 1.875e-03 | 3e-4 | 2.2499683598e-04 | 1.068260e-04 | ok | −0.74 % |
| 6 | (1, D*) | 1.7355358832e-04 | 1.7355358832e-04 | 4.338843e-04 | 3e-4 | 1.7355358832e-04 | 1.382661e-04 | ok | 0 |
| 6 | (2, D*) | 5.2066076496e-05 | 5.2066076496e-05 | 4.338843e-04 | 1e-4 | 5.2066076496e-05 | 3.391960e-05 | ok | 0 |

How the D_A loss arises, and what G0x should do:
- In D*, G0x chose ϑ₁ so that the two terms balance (they agree to ten digits; the guard shows they are not equal).
- In D_A, G0x balanced them against c(−2.0228) = 0.37780. With c_* = 3/8 the ϑ₂ term falls below the ϑ₁ term, which is
  G0x's cap value; that is the whole of the D_A loss.
- Re-optimising ϑ₁ and ϑ₂ against the right c_* is G0x's business. Lowering ϑ₁ to the balance point frees nothing,
  because the ϑ₂ term binds.

The second condition of lem:tl5-hfxi-theta (b), 𝔰₁ < 8/(8 + 5k₃^Ξ), needs k₃^Ξ (§7):
- With G0x's floating K₃ it reads 𝔰₁ < 5.83·10⁻⁴, 1.18·10⁻⁴, 2.85·10⁻⁴ and 6.15·10⁻⁵ at level 4, and 2.45·10⁻⁴,
  1.08·10⁻⁴, 1.38·10⁻⁴ and 3.40·10⁻⁵ at level 6 (cases in the table's order).
- At level 6, G0x's 𝔰₁ sits within 0.1 % of this bound at (1, D*) and (2, D*), and within 1 % at (2, D_A). A proved
  k₃^Ξ above G0x's K₃ (sens.py's decoupled bound is +41 % at (1, D_A)) will therefore lower 𝔰₁ there, and at level 4,
  (2, D*), where the margin is 25 %.

## RIG-S2.3 Validation of the enclosure layer (computed against proved)

Covering:
- Lobatto cells of 48 × 36 × 16 in (t, σ, x) for D_A, with t up to t(−2) rounded up, so the strip −2.0228 < u ≤ −2 is
  inside the covering.
- 64 × 36 × 16 for D*.

Checked: chart derivatives |α| ≤ 2 of R, m, n, W, s, and (u, v, x)-jet coefficients of order ≤ 2, against RIG-S1's
floating pipeline (S0.cheb_derivs, S0.approx_from_cheb) at every node the covering holds.

| case | nodes (sets) | \|x\| max | u max | violations | time (chart + jets) | median rel. width, chart (max over α) | jets of R: value, ∂_v, ∂_u, ∂_u² |
|---|---|---|---|---|---|---|---|
| (1, D_A) | 59,568 (dA2) + 108,624 (dense2) | 0.999999 | −2 | 0 | 106 + 21 s | 0.37–0.38 (0.76–0.83) | 2.1e-2, 1.8e-3, 8.4e-2, 17 |
| (2, D_A) | 59,568 + 108,624 | 0.999999 | −2 | 0 | 115 + 24 s | 0.45–0.46 (0.83–0.91) | 2.1e-2, 1.4e-3, 8.4e-2, 18 |
| (1, D*) | 66,385 (dS15) | 0.99999 | −1.1 | 0 | 154 + 30 s | 0.37 (0.65) | 2.2e-2, 1.3e-2, 0.12, 4.3 |
| (2, D*) | 66,385 | 0.99999 | −1.1 | 0 | 156 + 33 s | 0.45 (0.77) | 2.2e-2, 8.8e-3, 0.12, 4.4 |

Further checks (t_quick.py):
- Point jets of order 3 contain the floating jets at x = ±0.999999 and t = −0.0234, with radius ≤ 4·10⁻¹¹.
- Cells of half-width 10⁻³ contain them, with median relative width 1–3·10⁻².

The fields themselves are smooth across x = ±1 (Chebyshev in x), so their enclosures hold up to and including the
axes. Derived quantities that divide by 1 − x² do not (§7).

## RIG-S2.4 Curvature on cells: why the natural extension fails and what Taylor models do (computed)

\|R̂\| at points is enclosed with relative width 6·10⁻⁹ and contains geom.py's value. On cells:

| method | cell half-width | (up − lo)/\|R̂\| median | (up − lo)/max\|R̂\| max | containment |
|---|---|---|---|---|
| natural extension (t_rhat) | 10⁻² / 3·10⁻³ / 10⁻³ | 394 / 29 / 6.5 | — (max rel. 85,430 / 5,291 / 1,257) | yes |
| first-order TM (t_tm) | 10⁻² / 3·10⁻³ / 10⁻³ / 3·10⁻⁴ | 125 / 2.9 / 0.073 / 0.0079 | 408 / 4.8 / 0.31 / 0.0079 | yes |
| order-3 TM (t_tmk) | 2⁻⁶ / 2⁻⁷ / 2⁻⁸ / 2⁻⁹ | 30 / 0.58 / 0.091 / 0.032 | 28,452 / 4.6 / 0.075 / 0.025 | yes |
| order-5 TM (t_tmk) | 2⁻⁶ / 2⁻⁷ / 2⁻⁸ | 1.3 / 0.19 / 0.063 | 4,908 / 0.15 / 0.050 | yes |

Notes on the table:
- These are 27 test cells: t ∈ {−0.9, −0.5, −0.0234}, σ ∈ {−1, 0, 1} and x ∈ {−0.9, 0.1, 0.95}, kept off the axes.
- Half-widths of 2⁻⁴ and 2⁻⁵ fail at every order tried: g_xx's model contains 0.
- At small cells, up − lo is mostly the true variation of \|R̂\| across the cell, not overestimation.
- Throughput on an 8³ tensor-product block in mid-domain (t_tmktp):

  | order | half-width | relative width | cost per cell |
  |---|---|---|---|
  | 3 | 2⁻⁷ | 15 % | 65 ms |
  | 3 | 2⁻⁸ | 7 % | 70 ms |
  | 1 | 2⁻⁹ | 3.6 % | 22 ms |

  Python overhead dominates.

Why (deduced from these numbers):
- The background varies on a scale of about 1/40 in the chart coordinates; its Chebyshev degrees are 40 and 48.
- The coordinate curvature cancels terms 10³–10⁴ times larger than its value, so every intermediate quantity must be
  carried to about 10⁻⁵ relative.
- A Taylor model of order K on a cell of width w carries it to about (40w)^(K+1). That bounds w at about 2⁻⁷ for order
  3, and about 2⁻⁶ for order 5, which costs ~5× more per cell.

## RIG-S2.5 The cache for S3

`scratchpad/rig2/cache/cells_s{1,2}_{A,S}.npz` (np.savez_compressed, 41–56 MB each):

| key | content |
|---|---|
| `tb`, `sb`, `xb` | the cell boundaries in t, σ, x (Lobatto points); cell (i, j, k) = [tb_i, tb_(i+1)] × [sb_j, sb_(j+1)] × [xb_k, xb_(k+1)] |
| `alphas` | the 10 multi-indices \|α\| ≤ 2, order 000, 001, 010, 100, 002, 011, 020, 101, 110, 200 |
| `seed`, `kch` (= 2), `nj` (= 2), `chart` | the seed; the derivative and jet orders; [a, xa, h, va, vb] of the chart, with u(t) = −1 + a sinh(xa + (t + 1)h) and v(σ) = ((vb − va)σ + va + vb)/2 |
| `{k}_ch_mid`, `{k}_ch_rad` (k ∈ R, m, n, W, s; shape (10, nT, nS, nX)) | a ball enclosing ∂^αF_k/∂(t, σ, x)^α over each cell |
| `{k}_j_mid`, `{k}_j_rad` (same shape) | a ball enclosing the (u, v, x)-jet's Taylor coefficient ∂^αF_k/α! over each cell (α in (u, v, x), same index order) |

Regenerate any file with `runval1.sh SEED A|S` (2–3 minutes). Finer coverings and higher orders come from the same
routines (`Background.enclose`, `cell_jets`, `cell_jets_tmk_tp`) on any cell list whose endpoints lie on the 2⁻²⁴ grid.
**Export OPENBLAS_NUM_THREADS=1.** Under load, OpenBLAS's threads made `enclose` 12× slower (25 s against 2 s per call).

## RIG-S2.6 Where Λ^R_0 sits, and a proved piece of it

Float \|R̂\| on the dense node sets (fargmax.py):

| case | max \|R̂\| | where | RIG-S1's Λ^R_0 (sampled) |
|---|---|---|---|
| (1, D_A) | 4.114 | u = −2, x = −0.99999, σ = −0.087 | 3.673 |
| (2, D_A) | 3.964 | u = −2, x = 0.866, σ = −0.044 | — |
| (1, D*) | 18.42 | u = −1.1, x = +0.99999 (and 18.41 at x = −0.999999) | 17.77 |
| (2, D*) | 22.27 | u = −1.1, x = 0.99999 | — |

\|R̂\| grows monotonically towards u* (D_A profile: 0.47 at u = −10, 4.11 at u = −2).

**The pilot is proved on a box, not on D^κ.** Branch and bound (bnb_demo.py) for (2, D_A):
- Box: t ∈ [−0.085893, −0.023393], which is u from about −2.16 to −2 (the top is t(−2) rounded up); σ ∈ [−0.10612, 0.01888];
  x ∈ [0.80352, 0.92852].
- Cells: 2,048 of width 2⁻⁷, order-3 models.
- Result: sup\|R̂\| over the box ∈ [3.91546, 3.99142], a gap of 1.9 %, at level 0, in 130 s. No refinement was needed at a
  2 % tolerance.
- The absolute width at this cell size is ~0.08, both here and in mid-domain. A covering of all of D_A at width 2⁻⁷
  would therefore give Λ^R_0 to ~2 %, but it takes ~8·10⁶ cells.

## RIG-S2.7 What is not proved, and what it needs

Not proved: K₃ = sup k₃, k₃^Ξ, k₃^ψ, k₃^ψ(ν), and with them 𝔵^z, 𝔵^ψ, 𝔵^ψ_q, 𝔵^Π, and the largest 𝔰₁ under
𝔰₁ < 8/(8 + 5k₃^Ξ).

What is settled (deduced from the chapter and sens.py):
- The chapter allows every replacement by bounds. lem:tl5-hfxi-thresholds (b) and lem:tl5-hfxi-theta (b): any
  k₃^Ξ ≥ sup k₃, and 𝔵^(ψ,Ξ) formed with min(k₃^(ψ,Ξ), k₃^Ξ).
- So the crude choice k₃^(ψ,Ξ) := k₃^Ξ is legitimate, and it is the place S-RIG §5.3's remark applies. It gives
  𝔵^ψ = 𝔵^z, against G0x's R22·𝔵^z with R22 ≈ 0.0033 at (1, D_A). The cost lies in the factors (1 − 𝔵^ψ)⁻¹, for the
  program to price.
- Once k₃^Ξ is proved, 𝔵^z = (5/8)(1 − 𝔰₁)⁻¹𝔰₁k₃^Ξ.
- At level 4, K₃ needs Λ_1–Λ_3, Λ^R_0–Λ^R_3 and ℋ′_0–ℋ′_2 cell-wise:
  - the maxima of the inputs sit at different points, and the decoupled supremum overstates K₃ by 41 % at (1, D_A);
  - only Λ_1 (elasticity ≈ 1.0; 1.3 in D*) and Λ^R_0 (0.11; 0.36 in D*) need tight enclosures, and factor-2 bounds on
    the rest cost ≤ 2.4 %;
  - the cg2 formulas are polynomials with nonnegative coefficients in these inputs, so k₃ on a cell is bounded by
    evaluating them in arb on the cell's upper bounds.

Next steps, in order (also in NOTES.md):
1. **Speed.** Precompute einsum paths and drop the coefficient gathers in tmk; use 16³ blocks; add a cell-list enclose
   for branch-and-bound children. Target ≤ 10 ms per cell at order 3.
2. **Conditioning (the deciding item).** Compute R̂ in the frame (Cartan: commutators of the explicit frame, connection
   coefficients, frame derivatives), or from symbolically simplified frame components in terms of the five fields' jets.
   Measure the largest cell width at which order 3 gives ≤ 5 %; each doubling divides the cell count by 8.
3. **Regular forms at x = ±1.** These come from the symbolic route, or from a chart y² = 1 ± x, in which the Chebyshev
   series in x composes to a polynomial in y.
4. **Port lie5c (rig/) to the Taylor-model arithmetic** for Λ_1–Λ_3, Λ^R_1–Λ^R_3 and ℋ′_0–ℋ′_2. The complex
   single-mode letters need a complex TMK or a real/imaginary split. Bound the S³ fibre sup by Σ|a_k| or as two more
   cell coordinates.
5. **k₃ per cell in arb**, K₃ by branch and bound, k₃^ψ(ν) likewise or crude.
6. **Then the 𝔵's and the largest 𝔰₁.** Level 6 needs j ≤ 5: Λ up to 5 and jets of order 7.
7. **Cover D^κ rather than the rectangle where the corner matters.** For K₃ the rectangle is a valid, possibly lossy,
   cover.

**What S3 needs from S2:**
- the cache and the routines above;
- the warning that the cached widths are coarse natural-extension widths;
- the knowledge that any quantity built from derivatives of the metric with cancellations (rates, face constants
  involving curvature) needs the Taylor-model path and finer cells, not the cache directly;
- the warning that cells touching x = ±1 need the regular forms, which are not built.

**Cost of this stage:**

| step | time |
|---|---|
| thresholds | seconds |
| validation, four cases | 10.7 minutes |
| Taylor-model measurements | ~10 minutes |
| argmax runs | ~4 minutes |
| pilot | 130 s |

All runs were at nice 19 with single-threaded BLAS. The largest resident size observed was 0.5 GB (the pilot).
