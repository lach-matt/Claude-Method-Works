## 6. Evaluations (computed, floating point)

Conventions for every table below:
- log₁₀F² is for the report's y (two sups summed): F² = 2e^{A+B}, with A = ∫a_o du and B = ∫a_i dv from the LP.
- "L0 (V)" is level 0 on the class subspace.
- "L3 same" is level 3 with the same-level commutator coupling (Sym² norms): a floor for level 3.
- "L3" adds the cross-level estimate with μ optimised for F₃²G, and G carries μ^{−3/2}.
- G and the multipliers M₁ := 4F₃²G and M_w := 4√2 c_NL S_F^{NL} are such that the closing quantities are
  Ξ₁ = M₁(δ + 2ε_r) and Ξ_w = M_w(δ_w + 2ε_w).

### 6.1 (a) The seed

On the seed every commutator vanishes, so level 3 equals level 0 on Sym², which here coincides with V to 0.01.

| region | A | B | log₁₀F₀² (= log₁₀F₃²) | G | log₁₀F₃²G | log₁₀M₁ | log₁₀M_w |
|---|---|---|---|---|---|---|---|
| D_A = [−10, −2] × [½, 7/2] | 1.22 | 1.28 | 1.39 | 2.6 × 10³ | 4.81 | 5.41 | 4.51 |
| [−10, −1.5] × … | 2.14 | 2.03 | 2.11 | 2.2 × 10³ | 5.45 | 6.06 | 4.64 |
| [−10, −1.3] × … | 3.04 | 2.72 | 2.80 | 2.0 × 10³ | 6.10 | 6.71 | 4.82 |
| [−10, −1.2] × … | 3.83 | 3.36 | 3.43 | 1.8 × 10³ | 6.68 | 7.28 | 5.00 |
| **D\* = [−10, −1.1] × [½, 7/2]** | 5.44 | 4.71 | **4.71** | 1.7 × 10³ | **7.94** | 8.54 | 5.51 |
| Π's (u, v) rectangle | 4.22 | 2.84 | 3.36 | 7.8 × 10² | 6.26 | 6.86 | 4.76 |

S-H123 had 10^{35.7} for the seed over D\* (E3) and 10^{18.9} on Π. The difference is §4.

### 6.2 (b) The Π approximant (rcert5_C3R.npz, Π = [−4, −1.1] × [0.55, 1.6], all x)

| u-range of Π | L0 (V) | L3 same | L3 (μ\*) | μ\* | G(μ = 1) | log₁₀F₃²G | log₁₀M₁ | log₁₀M_w | seed L0 on the same nodes |
|---|---|---|---|---|---|---|---|---|---|
| [−4, −2] | 2.69 | 3.45 | {{P2L3}} | {{P2mu}} | 7.6 × 10² | {{P2FG}} | {{P2M1}} | {{P2Mw}} | 1.00 |
| [−4, −1.5] | 3.51 | 4.81 | 5.52 | 10⁻⁴ | 1.1 × 10³ | 14.56 | 15.16 | 10.93 | 1.52 |
| **Π (to −1.1)** | **5.97** | **8.44** | **9.98** | 10⁻⁴ | 1.6 × 10³ | **19.18** | 19.79 | 13.74 | 3.36 |

- On Π the wave adds +2.6 decades at level 0 and +5.1 at level 3 (same level).
- Level 0 on Π is 10^{5.97}, against S-H123's crude 10^{30.7} (approximant) and 10^{18.4} (non-degenerate multiplier).
- Cross-check: the provisional D\* approximant restricted to Π's rectangle gives 10^{6.30} with the seed's weights,
  against 10^{5.97} for the record's Π approximant with optimised weights. The two approximants agree on the constant.

### 6.3 (c) The provisional approximant on D\* (L6a), what it is and how far it can be trusted

**What it is.**
- The record's double-null solver (docket68/n1star/dnsolve5.py, imported read-only) at seed 1, run on D\* only:
  u ∈ [−10, −1.05] (logarithmic grid in |1 + u|, a = 0.002), v ∈ [0, 3.6], M = 16 Chebyshev–Gauss angular nodes,
  long double at three nodes next to each axis.
- Three nested null grids: 132 × 144, 264 × 288 and 528 × 576 (189 s, 465 s and 801 s), plus 264 × 288 at M = 24.
  D\*'s domain of dependence lies in u ≤ −1.1, so stopping at −1.05 loses nothing.
- The Richardson combination (4F₅₂₈ − F₂₆₄)/3 at the 264-grid nodes, the record's own construction on Π, is resampled
  to Chebyshev–Lobatto nodes of (t, σ) on D\*. This uses local 8-point Lagrange interpolation in (ξ, v), where
  ξ = arsinh((u + 1)/0.002) and t is affine in ξ.
- It is then interpolated exactly at degrees 40 × 48, and in x through the run's 16 nodes (degree 15).
  - A first construction by equispaced least squares at degrees 24 × 30 and 32 × 40 was discarded: it had residuals of
    0.33 and 0.06 at the edges of D\*.

**How far it can be trusted (computed).**
- *Convergence.* Second order over all of D\*: max |F₅₂₈ − F₂₆₄| against max |F₂₆₄ − F₁₃₂|, ratios 3.5–4.0 in every
  field and in every sub-region, including [−1.3, −1.1] × [2, 3.5].
- *Angular.* M = 24 against M = 16: ≤ 2 × 10⁻⁷ (R), 1.6 × 10⁻⁵ (m) on u ≤ −2; up to 2 × 10⁻³ (m), 10⁻³ (n),
  5 × 10⁻³ (s) on [−1.3, −1.1] × [2, 3.5]. **The angular truncation dominates the error near u\* at late v.**
- *Ricci residual of the fitted metric* (Frobenius of the frame components, in units of √𝒦₀): median 4 × 10⁻⁶;
  ≤ 5 × 10⁻⁶ at v = 1; 1.2 × 10⁻⁴ at v = 2; 2 × 10⁻³ at v = 3; max 4.3 × 10⁻³ at (u\*, 7/2).
  - The plain 528 run gives the same maximum, so that corner is limited by the run, not the fit.
- *What it supports.* Its curvature, deformation tensors and frame quantities, and so the rates, are accurate to a few
  per cent. It is a scoping object: not certified, and no part of a proof.

**Numbers on D\* and its sub-rectangles (the u\* sweep of §7 uses the same approximant).**

| region | L0 (V) | L3 same | L3 (μ\*) | μ\* | G(μ = 1) | log₁₀F₃²G | log₁₀M₁ | log₁₀M_w | seed L0 |
|---|---|---|---|---|---|---|---|---|---|
| D_A (u\* = −2) | 6.75 | 9.35 | {{A2L3}} | {{A2mu}} | 3.5 × 10³ | {{A2FG}} | {{A2M1}} | {{A2Mw}} | 1.39 |
| **D\* (u\* = −1.1)** | **{{D1V}}** | **{{D1L3s}}** | **{{D1L3}}** | {{D1mu}} | {{D1G}} | **{{D1FG}}** | {{D1M1}} | {{D1Mw}} | 4.71 |

### 6.4 The wave's surcharge beyond Π (computed; seed weights held fixed, so the comparison is like for like)

| rectangle | approx L0 | approx L3 same | seed L0 | surcharge L0 | surcharge L3 |
|---|---|---|---|---|---|
| [−4, −1.1] × [0.55, 1.6] (Π) | 6.30 | 7.88 | 3.41 | +2.90 | +4.47 |
| [−4, −1.1] × [0.5, 3.5] | 12.70 | 18.71 | 4.66 | +8.04 | +14.05 |
| [−10, −1.1] × [0.5, 1.6] | 7.69 | 9.79 | 3.55 | +4.14 | +6.24 |
| [−10, −1.1] × [0.5, 2.5] | 14.06 | 19.58 | 4.25 | +9.82 | +15.34 |
| [−10, −1.1] × [0.5, 3.5] (D\*) | 15.44 | 22.41 | 4.71 | +10.73 | +17.70 |
| [−10, −2] × [0.5, 1.6] | 4.47 | 5.31 | 1.12 | +3.35 | +4.19 |
| [−10, −2] × [0.5, 3.5] (D_A) | 8.64 | 10.98 | 1.83 | +6.82 | +9.16 |

- **The surcharge S-H123 could only extrapolate is measured:** +10.7 decades at level 0 and +17.7 at level 3 (same
  level) over D\*, of which the envelope's peak region v ∈ [1.6, 2.5] contributes +5.7 and +9.1.
- It sits in the curvature coupling (§4).
- With optimised weights the D\* approximant's level 0 is 10^{{{D1V}}}, against 10^{15.44} with the seed's weights.
  Weight optimisation is worth ≈ 2–3 decades for the approximant (10^{6.75} against 10^{8.64} on D_A).
- S-H123 estimated the surcharge as +12 to +25 over D\* on its crude bookkeeping. Here it is +8 to +11 at level 0.

### 6.5 The closing quantities with projected residuals

ε_r/f ≈ 231 at level 0 over D\* (computed: f is the pointwise residual bound in units of the curvature scale,
eq:tl5-residual), and ≈ 2 × 10³ at level 3 (estimated factor 10). Take δ ≈ ε_r: the data error on N₁ is of the same
precision as the approximant. Then, for D\*:

| approximant precision f | ε_r + δ (level 3) | Ξ₁ = M₁(δ + 2ε_r) | Ξ_w = M_w(δ_w + 2ε_w) |
|---|---|---|---|
| double, 10⁻¹² | 4 × 10⁻⁹ | {{X1d}} | {{Xwd}} |
| double-double, 10⁻²⁰ | 4 × 10⁻¹⁷ | {{X1dd}} | {{Xwdd}} |
| quad-double, 10⁻³⁰ | 4 × 10⁻²⁷ | {{X1qd}} | {{Xwqd}} |
| quad-double, 10⁻³⁵ | 4 × 10⁻³² | {{X1qd2}} | {{Xwqd2}} |
