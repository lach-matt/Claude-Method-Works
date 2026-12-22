### 5.5 R1: φ from the τ-rates, through the patched evaluator (step 4)

`ev/levelM_wpe.py` with `WPE_PHI=r1/phi_<case>_t.npz` and `WPE_PHIMODE=tau` forms φ = Φ_o(τ₁) + Φ_i(τ₂) exactly from the
R1 τ-rates (every pair of the run's PAIRS, each re-solved by the τ-LP with the tilt) in place of the evaluator's trapezoid
of its u-rates; nothing else in the run changes. The control (`r1/ucheck.py`): the same patch in mode `u` with the
evaluator's own rates reproduces the evaluator's φ at every node of every pair to 3.6 × 10⁻¹⁵ (2, D_A), 7.1 × 10⁻¹⁵ (1, D*),
3.6 × 10⁻¹⁵ (2, D*) and 3.6 × 10⁻¹⁵ (1, D_A), so the patch carries nothing but the rates.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| Φ_o(u*), evaluator / R1 | 9.662 / 9.450 | 7.732 / 7.337 | 21.299 / 19.640 | 14.281 / 13.491 |
| Φ_i(v*), evaluator / R1 | 9.613 / 9.413 | 8.148 / 8.343 | 18.877 / 16.972 | 13.962 / 13.224 |
| the evaluator's φ at its top node, φ_tc (read) | 19.104 | 15.757 | 40.176 | 28.244 |
| φ_tc moves by: the τ-reading alone, evaluator's rates | +0.172 | +0.123 | 0 | 0 |
| φ_tc moves by: R1 (τ-reading, R1 rates) | −0.240 | −0.077 | −3.564 | −1.529 |
| … φ moves at other nodes, min / max | −0.385 / +0.094 | −0.322 / +0.204 | −3.564 / +0.275 | −1.529 / +0.274 |
| −Δφ_tc/(2 ln 10), decades (estimated) | +0.052 | +0.017 | +0.774 | +0.332 |
| **log₁₀ f: B0 → R1t (Δ)** | −19.61018 → −19.56786 (**+0.04232**) | −18.51722 → −18.51531 (**+0.00191**) | −26.68258 → −25.93578 (**+0.74680**) | −23.67693 → −23.39881 (**+0.27812**) |
| **log₁₀ ϱ: B0 → R1t (Δ)** | −19.46025 → −19.41793 (+0.04232) | −18.39618 → −18.39428 (+0.00190) | −26.51394 → −25.76715 (+0.74679) | −23.67402 → −23.39590 (+0.27812) |
| chosen pair (ϑ₁, ϑ₂), unchanged | (0.005613, 0.03) | (0.001871, 0.01) | (0.004297, 0.1) | (0.001289, 0.03) |
| evaluator run, CPU-s / peak | 105.1 / 1,056 MB | 107.8 / 1,056 MB | 211.2 / 1,846 MB | 216.4 / 1,846 MB |

**What R1 does to f, plainly (FLOAT, computed).** Every difference here is attributed to the evaluator, not to the text.
The evaluator reads its rates at (u, v) on the whole rectangle. The text reads them at (τ₁, τ₂) on D^κ, so the rates the
text asks for are **lower**: the requirement at a node p is met by the rate at τ₁(p) ≥ u, to the right of the node, where
the required rate is higher anyway. Re-solved that way:
- **R1 raises f in every case, by +0.042, +0.002, +0.747 and +0.278 decades.**
- ϱ rises by the same amount to 10⁻⁵, so ϱ − f does not change.
- The size follows the fall of φ at the evaluator's top node. −Δφ_tc/(2 ln 10) predicts 80–97 % of the measured change at
  (1, D_A), (1, D*) and (2, D*), where f follows φ_tc; at (2, D_A) φ rises elsewhere by up to 0.20 and takes most of the
  gain back.
- The large gain in D* comes from a_o near u*. The evaluator's a_o reaches 159 at (1, D*), and the τ-LP does not need the
  corner of the rectangle that D^κ cuts off (τ₁ > u* for u near u* and v > ½).

**These are not usable gains yet.** The R1 rates are exactly the ones that pass at every node and fail between nodes by
4.9 to 17.6 % on the stub's data (§5.4). What the targets get is R1t's figure **less** the cost of rates that hold
everywhere, and that is §5.6.

### 5.6 What a margin between the nodes costs: R1m and R1c

Two ways to make rates that hold between the nodes, both FLOAT in their inputs:

- **R1m** (§3.3b): the τ-LP constrained at a 4 × 4 lattice per grid rectangle (12,527 points in D_A, 22,621 in D*, the strip
  to u* included) with a 1 % margin. It is a pointwise statement: λ ≤ 1/1.01 on the lattice, nothing between.
- **R1c** (`m/r1c.py`): the τ-LP constrained on the **cells** of a uniform cover of depth d (the grid rectangles split d
  times), with the ray points of each cell's upper-bound matrix 𝔐̄_ℓ and lower bounds Ē, and the rates entering through their
  exact minimum over each cell's τ-range (per-cell auxiliaries α_ℓ ≤ a_o(c) at the candidate points c). R2 is then run on the
  same cells: **it passes on every cell by construction**, which is the design this package recommends for the proved run
  (§6). The cost is the price of the cell size.

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| Φ ends (Σ wu·a_o, Σ wv·a_i), R1 | 9.274 / 9.413 | 7.216 / 8.343 | 19.640 / 16.972 | 13.491 / 13.224 |
| R1m, 1 % margin on the lattice | 9.198 / 9.748 (+1.4 % in sum) | 7.364 / 8.443 (+1.6 %) | 20.161 / 17.051 (+1.6 %) | 13.579 / 13.664 (+2.0 %) |
| … node ratios to R1, a_o / a_i | [0.96, 1.01] / [0.92, 1.25] | [1.00, 1.04] / [0.87, 1.27] | [0.83, 1.34] / [0.95, 1.15] | [0.95, 1.31] / [0.90, 1.24] |
| R1c depth 1: cells / LP rows | 3,233 / 87,232 | 3,233 / 87,232 | 5,738 / 155,144 | 5,738 / 155,144 |
| … R2 on the same cells: max λ, cells failing | 0.99708, 0 | 0.99349, 0 | 0.999999, 0 | 0.99702, 0 |
| … Φ ends (+ % in sum against R1) | 10.255 / 10.788 (+12.6 %) | 8.219 / 9.138 (+11.6 %) | 22.902 / 19.304 (+15.3 %) | 15.236 / 15.283 (+14.2 %) |
| … node ratios to R1, a_o / a_i | [0.98, 1.18] / [0.97, 1.60] | [0.99, 1.27] / [0.89, 1.52] | [0.93, 1.46] / [1.01, 1.40] | [0.99, 1.41] / [0.90, 1.65] |
| R1c depth 2: cells / LP rows | 12,743 / 337,661 | 12,743 / 337,661 | 22,656 / 600,944 | 22,656 / 600,944 |
| … R2 on the same cells: max λ, cells failing | 0.99651, 0 | 0.99312, 0 | 0.99878, 0 | 0.99617, 0 |
| … Φ ends (+ % in sum against R1) | 9.844 / 10.059 (+6.5 %) | 7.876 / 8.630 (+6.1 %) | 21.332 / 18.159 (+7.9 %) | 14.412 / 14.424 (+7.9 %) |
| … node ratios to R1, a_o / a_i | [1.00, 1.30] / [0.94, 1.42] | [1.00, 1.20] / [0.87, 1.34] | [0.88, 1.41] / [1.00, 1.24] | [0.98, 1.37] / [0.88, 1.59] |
| excess at depth d, fitted as A + B·2^(−d) through depths 1 and 2: A (the limit) | 0.4 % | 0.6 % | 0.5 % | 1.6 % |
| … depth 3 / depth 4 (estimated) | 3.5 % / 1.9 % | 3.4 % / 2.0 % | 4.2 % / 2.4 % | 4.8 % / 3.2 % |
| **log₁₀ f, R1c depth 2 through the evaluator** (Δ against B0; against R1t) | −19.80495 (**−0.195**; −0.237) | −18.68249 (**−0.165**; −0.167) | −26.56107 (**+0.122**; −0.625) | −23.83546 (**−0.159**; −0.437) |
| **log₁₀ ϱ** (Δ against B0) | −19.77995 (**−0.320**) | −18.67060 (**−0.274**) | −26.39243 (**+0.122**) | −23.83255 (**−0.159**) |
| ϱ − f: B0 → R1c depth 2 | 0.150 → 0.025 | 0.121 → 0.012 | 0.169 → 0.169 | 0.003 → 0.003 |
| the rule's x (𝔰₁): B0 → R1c depth 2 | 0.2 → 0.25 (1.16 → 1.45 × 10⁻⁴) | 0.25 → 0.3 (4.87 → 5.85 × 10⁻⁵) | 0.65, unchanged | 0.45, unchanged |
| f lost per 1 % of Φ over R1, decades (computed from the two lines above) | 0.036 | 0.027 | 0.079 | 0.055 |
| evaluator run, CPU-s / peak | 109.3 / 1,056 MB | 108.8 / 1,056 MB | 217.1 / 1,846 MB | 214.9 / 1,846 MB |

**What the two say (FLOAT, computed).**

*R1c.* Rates that pass the cell test can always be had: the R1c LP is feasible at every depth, and R2 on its cells passes
on every cell of every case (0 failures in 3,233 to 22,656 cells; max λ 0.9931 to 0.999999). (1, D*) at depth 1
(max λ 0.999999) shows that the allowance of 10⁻⁶ is what the outward rounding needs, and no more.

What it costs is φ:
- Φ_o(u*) + Φ_i(v*) rises over R1 by 11.6–15.3 % at depth 1 and by 6.1–7.9 % at depth 2. The excess halves with the cell
  side in all four cases (ratios 0.52, 0.53, 0.51, 0.56), as it should when it comes from the variation of the data across
  a cell: a cell takes every entry at its worst corner and each rate at its minimum over the cell's τ-range.
- A straight line in the cell side through the two depths puts the limit at 0.4–1.6 %. Depths 3 and 4 would cost about
  3.4–4.8 % and 1.9–3.2 % (estimated), at 4 and 16 times depth 2's cells.
- Those are the costs on the stub's data, whose only variation within a cell is the multilinear interpolation of the
  evaluator's node values. WP-D's enclosures add their own width on top, and that is the part this package cannot measure.

*R1m.* R1m is a pointwise statement, λ ≤ 1/1.01 on its lattice of points. It is reported for the size of the limit, not as
a design: its 1 % margin costs only +1.4 to +2.0 % in Φ, which agrees with the R1c fit's limit plus the 1 %. I did not check
R1m off its lattice: pipe3, built for that, was not run. R1c makes the check unnecessary, because it is a cell statement and
holds between the points by construction.

*Through the evaluator (`ev/levelM_wpe.py` with `WPE_PHI=r1/phi_<case>_c2p.npz`, mode `tau`).* These are the targets'
float figures with rates that pass the cell test on every depth-2 cell of the stub:
- **f moves by −0.195, −0.165, +0.122 and −0.159 decades against the B0 records.** That is R1's gain (+0.042, +0.002,
  +0.747, +0.278) less the cost of the cells (−0.237, −0.167, −0.625, −0.437).
- **ϱ moves by −0.320, −0.274, +0.122 and −0.159.**
- In D_A the rule answers the larger φ by raising x one grid level (0.2 → 0.25 and 0.25 → 0.3). That raises 𝔰₁ and moves
  part of the loss from f to ϱ, through the (1 − 𝔵^z)⁻¹ cost SCOPE-R §1.2 describes. So ϱ − f there falls from 0.150 to
  0.025 and from 0.121 to 0.012. In D* x stays and ϱ follows f exactly.
- Per 1 % of Φ over R1, f loses 0.036, 0.027, 0.079 and 0.055 decades. SCOPE-R's 0.031–0.059 per 1 % of rate margin
  (S-RIG) holds in D_A and at (2, D*), and (1, D*) is above it, because its φ is twice as large. The direct measurement
  with the rates × 1.01 is in the next table.

**A run that measured nothing, kept as a warning.** The first depth-2 run at (1, D_A) used a file in which only the fitted
pair carried R1c's rates. The other pair of the run's PAIRS, (0.03, 0.03), kept the R1 rates, which fail between nodes. The
evaluator chose that pair (f −19.61634), so the figure belongs to rates that fail the cell test, and I stopped the chain.
`r1/mkpairs.py` now writes every pair with the fitted pair's hat rates, a_k = â/(1 − ϑ_k). Admissibility is a property of
the hat rates, so every pair passes the same cells, and all four runs above chose the fitted pair 0. **Any rate file handed
to the evaluator, or to the proved chain, must carry admissible rates for every pair it offers**, since the choice among
pairs follows φ and not admissibility.

*The cost of a 1 % margin, measured.* The R1c depth-2 rates were multiplied by 1.01 (`r1/scalephi.py`), which gives
λ ≤ 1/1.01 on every depth-2 cell, and run through the evaluator again (`R1c2px`):

| | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| log₁₀ f, rates × 1.01 (Δ against R1c depth 2) | −19.84432 (**−0.0394**) | −18.71372 (**−0.0312**) | −26.64682 (**−0.0858**) | −23.89421 (**−0.0588**) |
| log₁₀ ϱ (Δ) | −19.81932 (−0.0394) | −18.70183 (−0.0312) | −26.47818 (−0.0858) | −23.89130 (−0.0588) |
| the same against B0, f | −0.234 | −0.197 | +0.036 | −0.217 |
| evaluator run, CPU-s / peak | 107.6 / 1,056 MB | 117.7 / 1,056 MB | 229.0 / 1,846 MB | 217.7 / 1,846 MB |

**Each 1 % of rate margin costs 0.039, 0.031, 0.086 and 0.059 decades of f, and the same of ϱ.** In every case x and the
chosen pair stay. That agrees with SCOPE-R's 0.031–0.059 (S-RIG) in three cases, and is half as much again at (1, D*),
where φ is largest. It also agrees with the per-percent cost of the cells above, 0.036, 0.027, 0.079 and 0.055, which is
slightly lower. The cells raise the rates unevenly (node ratios to R1 from 0.87 to 1.65), so a percent of Φ at the ends
is not a percent everywhere.
