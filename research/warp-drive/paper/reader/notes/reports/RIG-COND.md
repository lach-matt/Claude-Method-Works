# RIG-COND — a well-conditioned |R̂| on cells, its axis form, and what it costs to prove Λ^R_0

S-RIG stage S2, item RIG-COND. Builder's report, 2026-12-05. All work in `scratchpad/rig3c/`; no repository file
edited, nothing committed, `rig2/` and `rig3f/` untouched.

Labels:
- **proved**: outward-rounded ball / Taylor-model arithmetic (binary64 midpoint–radius, U = 2⁻⁵³, the TMK/Ball/BJet API
  of tmk.py, ball.py, bjet.py; arb for the non-dyadic constants). A proved statement is an enclosure over a stated set.
- **computed**: floating point. A pointwise check is computed, never proved.
- **deduced**: an argument given here.

## In short

- **Formulation chosen: the closed-form frame components (candidate b).** The 19 non-zero frame components of R_abcd,
  derived symbolically (sympy) from the metric in terms of the five fields' (u, v, x)-jets of order 2, with the 1/(1 −
  x²) terms cancelled analytically. Each component is a sum over five exponentials exp(aW + bP + cQ) of polynomials in
  x, the jets and 1/R. **There is no division by 1 ± x anywhere**, so the same code is the regular form at x = ±1. It is
  generated as straight-line code (`rfrm.py`) and runs unchanged in float, ball, BJet and TMK arithmetic.
- **Why.** Cancellation factor Σ|terms|/|R̂| (computed, 120 points per seed):

  | form | median | max | median where \|R̂\| > 0.1 |
  |---|---|---|---|
  | coordinate (rhat.py) | 64 / 91 | 1.3·10⁵ / 1.5·10⁵ | 23 / 42 |
  | frame / Cartan (a) | 36 / 50 | 6.7·10⁴ / 7.7·10⁴ | 13 / 23 |
  | **closed form (b)** | **4.1 / 6.5** | **60 / 68** | **3.0 / 2.4** |

  (seed 1 / seed 2). The frame form halves the cancellation but keeps the polar 1/w terms and is singular at the axis;
  the closed form removes them.
- **Pointwise validation (computed):** against rhat.py at all 469,154 nodes of dA2, dense2 and dS15 in both seeds, the
  closed form agrees to **≤ 1.1·10⁻¹² relative at every node with |x| ≤ 0.99** (median 4·10⁻¹⁶). Above |x| = 0.99 the two
  differ by up to 1.5·10⁻⁴. Thin-ball arithmetic of both formulas from the same float jets (arbit.py) shows that this is
  rhat's rounding error: the closed form's ball is 5·10⁻¹³ wide and contains the closed-form float; rhat's own ball is
  wide (7·10⁻⁴ relative, 0.34 at x = −0.999999), contains the closed value, and rhat's float lies outside the closed
  ball. **So the 10⁻¹⁰ target holds everywhere it is meaningful, and where it fails the reference is wrong.**
- **Conditioning on cells is no longer the obstacle.** At order 3 the closed-form enclosure is within **1.02–1.10× the
  range |R̂| actually spans on the cell** for half-widths 2⁻⁷ to 2⁻⁹ (1.2–2.0× at 2⁻⁶ to 2⁻⁴), in all four cases, with no
  containment violation at any of 600 cells × 27 sample points per width. K = 2, 3, 4 give the same widths to three
  digits from 2⁻⁵ down. The models work from half-width **2⁻⁴** (the coordinate form failed at every half-width down to
  2⁻⁶–2⁻⁸, and where it worked its worst cells were 10²–10⁹ times |R̂| wide).
- **The 5 % criterion is therefore set by |R̂|'s own variation, not by the formulation:** the true relative range on a
  cell is ≈ 12–18 h (h the half-width in the chart), so 5 % needs h ≈ 2⁻⁹ whatever the arithmetic. A cover of the
  rectangle in which *every* cell is 5 %-tight needs 5–13·10⁷ cells (table in §4). **That is the wrong measure of cost
  for Λ^R_0**, which is a supremum:
- **Branch and bound proves sup|R̂| over D^κ in 1.5–3 minutes per case.** Level 0 is a tensor-product grid of
  half-width ≈ 2⁻⁴; only cells whose upper bound exceeds the best proved lower bound by more than the tolerance are cut;
  cells that provably miss D^κ are dropped. **Proved enclosures of Λ^R_0 = sup_(D^κ)|R̂|** (κ = κ′ = 0.01, v* = 7/2):

  | case | sup over D^κ | gap | cells | time (one core) |
  |---|---|---|---|---|
  | (1, D_A) | [4.08643, 4.09409] | 0.19 % | 2,824 | 92 s |
  | (2, D_A) | [3.93307, 3.97215] | 0.99 % | 3,396 | 84 s |
  | (1, D*) | [17.0926, 17.1236] | 0.18 % | 6,358 | 189 s |
  | (2, D*) | [20.5382, 20.6755] | 0.67 % | 4,406 | 151 s |

  RIG-S2 had estimated ~8·10⁶ cells and ~150 hours per case. The supremum over D^κ is 0.25–8.9 % below the supremum over
  the chart rectangle (also proved, §4), because the rectangle's face u = u* is outside D^κ except at v = ½ and |R̂| is
  steep there; RIG-S1's sampled 17.77 for (1, D*) is above the proved D^κ upper bound.
- **The pilot (task 3):** RIG-S2 proved sup|R̂| over the (2, D_A) box in [3.91546, 3.99142] (gap 1.9 %) with 2,048 cells
  in 130 s. With the closed form: the **same 2,048 cells give [3.98190, 3.98498], gap 0.077 %, in 57 s**; adaptively,
  **96 cells give a 0.46 % gap in 9.6 s, and 160 cells a 0.10 % gap in 12.4 s**. On RIG-S2's own lower bound (cells
  only), the 2,048 cells give 1.61 % against 1.9 %.
- **Axis (task 2):** the closed form at x = ±1 is the limit: |closed(x) − closed(±1)| falls exactly ×10 per decade of
  1 − |x| (Lipschitz, no singular term), its proved point value at x = ±1 (thin balls from the background's exact point
  jets) agrees with the float to ≤ 3·10⁻¹³ relative, and on 960 cells with x = ±1 in their closure there is no
  containment violation, at widths equal to the interior ones. No special chart (y² = 1 ± x) is needed.
- **Two rigour holes found and closed in my copies** (they are in rig2's tmk.py and rnew's first draft; RIG-FAST should
  take the first): `TMK.spread()` summed up to 35 nonnegative terms in float and the bounds added only 4–8 U, short of
  the (KC) U a float sum can lose when |c₀| ≲ spread; and the sum of the 19 term upper bounds in `rnorm_bounds` was not
  rounded up. Both are now rounded outward (§7). tmk's selftest passes for K = 1–4 after the change.

## 1 The formulation

**Candidate (b), chosen: closed-form frame components** (`symR.py` → `symR.pkl` → `gen.py` → `rfrm.py`, evaluated by
`rnew.py`).
- symR.py (sympy, 407 s) writes the metric
  g = −4e^(2W) du dv + G_x(dx − b du)² + g₃₃ dφ₁² + g₄₄ dφ₂², with G_x = R² e^(−2(P+Q))/(4w), w = 1 − x², b = w s,
  g₃₃ = R²(1+x)e^(2P)/2, g₄₄ = R²(1−x)e^(2Q)/2, P, Q the class's combinations of m, n.
  It forms the coordinate R_abcd from the second derivatives and the Christoffel symbols, with the inverse metric in
  closed form, contracts with the unnormalised null-orthonormal frame (kp = ∂_u + b∂_x, km = ∂_v, ∂_x, ∂_φ₁, ∂_φ₂),
  multiplies in the normalisations, and divides by √w where the count of index 2 is odd (that factor is restored in the
  norm as (1 − x²)^o). The derivatives of the five fields are symbols, the exponentials are monomials in e^W, e^P, e^Q.
  After `cancel`, **every denominator is a monomial in R, e^W, e^P, e^Q** (logged in symR.log): w has cancelled
  identically. Because 2P + Q = (1 + x)m and P + 2Q = (1 − x)n, the factors (1 ± x) of g₃₃, g₄₄ are absorbed and nothing
  singular remains at x = ±1.
- gen.py groups each component by its exponential factor exp(aW + bP + cQ) (five factors occur), replaces 1/R by one
  reciprocal, runs common-subexpression elimination and prints straight-line code (`rfrm.py`, 50 KB). Integer
  constants are exact; non-dyadic rationals and the one √2 come through `ar.K(p, q)`, `ar.SQ`, which are exact
  enclosures (arb) in the rigorous arithmetic.
- rnew.py evaluates the 19 components and |R̂|² = Σ_k mult_k c^(w_k) (1 − x²)^(o_k) C_k², c = (1 − u⁻²)/2 (rhat.py's
  k-frame), mult 4 on the diagonal and 8 off it, in any of float, Ball, BJet or TMK arithmetic. Upper bound: the smaller
  of the TMK range of |R̂|² and the sum of the 19 terms' upper bounds; lower bound: the TMK lower bound of |R̂|², both
  through √ with outward rounding.

**Candidate (a), measured and not chosen: the frame (Cartan) form** (`cartan.py`): brackets of the explicit frame,
structure functions, Koszul connection coefficients Γ_CAB, then R^A_BCD = e_C(Γ^A_DB) − e_D(Γ^A_CB) + ΓΓ − CΓ, in BJet
arithmetic. It agrees with the coordinate form to 6·10⁻¹² (computed) and halves its cancellation, but the frame vector
e₂ = √w e^(P+Q)(2/R)∂_x carries √w, so it is not regular at the axis and keeps the polar cancellation (6.7·10⁴ at
x = 0.999).

**Cancellation** (`t_canc.py`, computed, 5 t × 3 σ × 4 x per seed, x ∈ {−0.9, 0.1, 0.95, 0.999}): Σ|terms| / |R̂|,
the factor by which an interval or Taylor-model enclosure is inflated before anything else:

| | coordinate | frame (a) | closed (b) |
|---|---|---|---|
| median, seed 1 / 2 | 64.3 / 90.5 | 35.7 / 50.1 | 4.1 / 6.5 |
| max | 1.3·10⁵ / 1.5·10⁵ | 6.7·10⁴ / 7.7·10⁴ | 59.9 / 68.3 |
| median where \|R̂\| > 0.1 | 23.2 / 42.0 | 12.9 / 22.6 | 3.0 / 2.4 |

The closed form's residual factor (up to ~60) occurs only where |R̂| ~ 10⁻³, at the past corner u ≈ −8, and it does not
grow towards the axis (canc_s1.txt: 57.7 at x = −0.9, 0.1, 0.95 and 0.999 alike at u = −8.19, v = 0.5). The 0.02
absolute allowance covers it there.

## 2 Pointwise validation (computed)

`val3.py`, closed form against rhat.py's floating values at RIG-S1's node sets (`$S/rig/`), both seeds:

| seed / nodes | nodes | median rel | max rel, \|x\| ≤ 0.99 | max rel, \|x\| > 0.99 | time |
|---|---|---|---|---|---|
| 1 / dA2 | 59,568 | 3.8·10⁻¹⁶ | 1.7·10⁻¹³ | 4.8·10⁻⁷ | 19 s |
| 1 / dense2 | 108,624 | 3.5·10⁻¹⁶ | 8.5·10⁻¹³ | 1.3·10⁻⁴ | 31 s |
| 1 / dS15 | 66,385 | 3.4·10⁻¹⁶ | 1.8·10⁻¹³ | 4.8·10⁻⁷ | 32 s |
| 2 / dA2 | 59,568 | 4.3·10⁻¹⁶ | 2.0·10⁻¹³ | 5.7·10⁻⁷ | 25 s |
| 2 / dense2 | 108,624 | 3.9·10⁻¹⁶ | 1.1·10⁻¹² | 1.5·10⁻⁴ | 48 s |
| 2 / dS15 | 66,385 | 3.7·10⁻¹⁶ | 1.8·10⁻¹³ | 5.3·10⁻⁷ | 20 s |

The nodes above 10⁻¹⁰ (6–10 %) are the rows x = ±0.99999 and ±0.999999. **Which formula is wrong there was settled by
thin-ball arithmetic** (`arbit.py`, both formulas in outward-rounded balls from the same float jets; each ball encloses
its formula's exact value at those inputs). At the three worst nodes of every file the closed form's ball has relative
width ~5·10⁻¹³ and contains the closed-form float; rhat's ball is 7·10⁻⁴ wide (0.34 at x = −0.999999), contains the
closed value, and rhat's float lies outside the closed ball. Example, u = −10, v = 0.5014, x = −0.99999: closed
0.000769365566619, rhat 0.000769365195068, rhat's ball [0.000769127, 0.000769631]. So the disagreement is rhat's
cancellation error (it is (1 − |x|)⁻¹-amplified, as §5 shows), and the closed form meets the 10⁻¹⁰ target against the
exact value of its own inputs everywhere.

## 3 Conditioning on cells (proved enclosures, sampled against floats)

`t_cond.py SEED DOM K 100 e…`: 100 random cell centres per case in the chart rectangle (t ∈ [−1, t(u*)], σ, x ∈
[−1, 1]; cells clipped into it, so cells touching x = ±1 are included), cells of half-width 2⁻ᵉ in all three chart
directions, e = 3…9. Per cell: the order-K Taylor-model enclosure [lo, up] of |R̂| (proved) and the closed-form float at
the 27 points of a 3³ grid (computed), for containment and for the range |R̂| actually spans on the cell.
**Containment violations: 0** at every width, case and K.

Order 3, all four cases (median relative width (up − lo)/|R̂|(centre); *over* = width / sampled range, median; *pass* =
fraction of cells with up − lo ≤ max(0.05 up, 0.02)):

| half-width | (1, D_A) rel / over / pass | (2, D_A) | (1, D*) | (2, D*) | coordinate form (rhat), (1, D_A) |
|---|---|---|---|---|---|
| 2⁻³ | fails (a recip range reaches 0) | fails | fails | fails | fails |
| 2⁻⁴ | 1.73 / 1.65 / 0.00 | 1.87 / 1.82 / 0.02 | 1.58 / 1.87 / 0.00 | 1.71 / 2.01 / 0.00 | fails |
| 2⁻⁵ | 0.726 / 1.36 / 0.04 | 0.849 / 1.51 / 0.05 | 0.529 / 1.35 / 0.02 | 0.596 / 1.46 / 0.03 | fails |
| 2⁻⁶ | 0.303 / 1.17 / 0.08 | 0.338 / 1.23 / 0.13 | 0.220 / 1.16 / 0.05 | 0.251 / 1.18 / 0.08 | fails |
| 2⁻⁷ | 0.141 / 1.07 / 0.20 | 0.153 / 1.10 / 0.31 | 0.0996 / 1.07 / 0.28 | 0.114 / 1.08 / 0.24 | med 0.173, max 670 |
| 2⁻⁸ | 0.0686 / 1.04 / 0.57 | 0.0729 / 1.05 / 0.57 | 0.0482 / 1.03 / 0.72 | 0.0547 / 1.04 / 0.65 | med 0.082, max 4.6 |
| 2⁻⁹ | 0.0339 / 1.02 / 0.95 | 0.0354 / 1.02 / 0.87 | 0.0237 / 1.02 / 0.99 | 0.0269 / 1.02 / 0.92 | med 0.041, max 0.21 |

The coordinate column is rhat.py on the same jets for the off-axis cells only (99 of 100); "fails" means some cell's
model hit a reciprocal whose range reaches 0, which stops the batch. In the other cases rhat failed at every width down
to 2⁻⁸ ((2, D_A), (1, D*)) or 2⁻⁶ ((2, D*)), and where it ran its worst cell was 1.3·10⁴ ((2, D_A), 2⁻⁹), 547 ((1, D*),
2⁻⁹) and 5.9·10⁹ ((2, D*), 2⁻⁷) times |R̂| wide.

Per K, (1, D_A) (median relative width / over / pass; ms per cell at 100-cell lists, before the speed-up of §7):

| half-width | K = 2 | K = 3 | K = 4 |
|---|---|---|---|
| 2⁻³ | 5·10⁷ (finite but useless) | fails | fails |
| 2⁻⁴ | 1.79 / 1.74 / 0.00 | 1.73 / 1.65 / 0.00 | 1.72 / 1.60 / 0.00 |
| 2⁻⁵ | 0.760 / 1.39 / 0.04 | 0.726 / 1.36 / 0.04 | 0.722 / 1.35 / 0.04 |
| 2⁻⁶ | 0.305 / 1.17 / 0.08 | 0.303 / 1.17 / 0.08 | 0.303 / 1.17 / 0.08 |
| 2⁻⁷ | 0.142 / 1.08 / 0.20 | 0.141 / 1.07 / 0.20 | 0.141 / 1.07 / 0.20 |
| 2⁻⁸ | 0.0686 / 1.04 / 0.57 | 0.0686 / 1.04 / 0.57 | 0.0686 / 1.04 / 0.57 |
| 2⁻⁹ | 0.0339 / 1.02 / 0.95 | 0.0339 / 1.02 / 0.95 | 0.0339 / 1.02 / 0.95 |
| ms / cell | 82–195 | 64–124 | 129–197 |

What this measures (deduced from the tables):
- **The enclosure is essentially the true range.** "over" is 1.02–1.10 from 2⁻⁷ down and ≤ 2.01 at 2⁻⁴. A Taylor model
  cannot be narrower than the range of the function on the cell, so nothing is left to gain from conditioning there.
- **The order does not matter.** K = 2, 3 and 4 agree to three digits from 2⁻⁵ down: the Taylor remainder is far below
  the first-order variation. K = 2 is enough for |R̂|; K = 3 stays the reference only because the brief named it.
- **The 5 % criterion is variation-limited.** The sampled relative range is ≈ 12–18 h (median; 0.0335 at 2⁻⁹, 0.0669
  at 2⁻⁸, 0.134 at 2⁻⁷ in (1, D_A), 0.0234 at 2⁻⁹ in (1, D*)); 5 % therefore needs h ≈ 2⁻⁹ whatever the formulation.
  Each further halving of h halves the width, as it must.
- **Largest half-width at which the criterion holds** (pass fraction ≥ 0.95): 2⁻⁹ in (1, D_A) and (1, D*), and just
  beyond 2⁻⁹ in (2, D_A) (0.87) and (2, D*) (0.92), for every K. Cells near the axis pass as often as the rest (axis
  columns of the logs, and §5).

## 4 Cell counts and wall time

**(a) A cover in which every cell is 5 %-tight** (`count.py`, from the per-cell pass masks: per location the coarsest
passing half-width, the count V·mean (2h*)⁻³ over the rectangle's chart volume V; locations that never pass are given
2⁻¹⁰, so the adaptive counts are floors):

| case | V | adaptive (floor) | uniform, at the 95 % width | ×26 ms |
|---|---|---|---|---|
| (1, D_A) | 3.906 | 5.4·10⁷ | 6.6·10⁷ (2⁻⁹) | ~390 h |
| (2, D_A) | 3.906 | 9.0·10⁷ | none at ≤ 2⁻⁹ | ~650 h |
| (1, D*) | 8 | 5.5·10⁷ | 1.3·10⁸ (2⁻⁹) | ~400 h |
| (2, D*) | 8 | 1.3·10⁸ | none at ≤ 2⁻⁹ | ~930 h |

D^κ differs from the rectangle by a wedge of a few per cent of the chart volume (τ₁ ≤ u* cuts at most 0.01(v* − 1/2) =
0.03 in u, i.e. ≤ 0.013 in t for D_A and ≤ 0.13 in t for D*), so these counts hold for D^κ to within that. The counts are
the same for every K and for any formulation that encloses the range (they are set by |R̂| itself), so **a uniformly
5 %-tight cover is unaffordable and is not what Λ^R_0 needs**: Λ^R_0 is a supremum, and a supremum needs tight cells
only where |R̂| is near its maximum.

**(b) What Λ^R_0 actually costs: branch and bound over D^κ** (`bnbfull.py SEED DOM 3 NT NS NX 0.01 … dk`, proved).
Level 0 is a tensor-product grid of half-width ≈ 2⁻⁴ (8 × 16 × 16 in D_A, 16 × 16 × 16 in D*); a cell whose upper bound
exceeds L(1 + 0.01) is cut in eight; cells that provably miss D^κ are dropped (ball bounds of τ₁, τ₂ at the cell's lower
corner); L is the best proved lower bound of the supremum over D^κ (cell lower bounds of cells that provably meet D^κ,
and thin-ball point values at points of D^κ). D^κ = D̄ ∩ {τ₁ ≤ u*} ∩ {τ₂ ≤ v*} with τ₁ = u + κ′(v − ½),
τ₂ = v + κ(u + 10), v* = 7/2 (def:tl5-wg-domains, 87:2110) and κ = κ′ = 0.01 (the program's value, S-RIG; rigio.tilt).

| case | set | sup \|R̂\| ∈ (proved) | gap | cells computed | levels | time | lower-bound point (u, v, x) |
|---|---|---|---|---|---|---|---|
| (1, D_A) | D^κ | [4.08431, 4.12219] | 0.93 % | 2,512 | 5 | 65 s | (−2.0134, 1.842, −0.996) |
| (1, D_A) | D^κ, TOL 0.2 % | **[4.08643, 4.09409]** | 0.19 % | 2,824 | 6 | 92 s | (−2.0135, 1.845, −0.998) |
| (2, D_A) | D^κ | **[3.93307, 3.97215]** | 0.99 % | 3,396 | 5 | 84 s | (−2.0145, 1.947, +0.934) |
| (1, D*) | D^κ | [17.0407, 17.1892] | 0.87 % | 6,084 | 4 | 167 s | (−1.1121, 1.690, −0.996) |
| (1, D*) | D^κ, TOL 0.2 % | **[17.0926, 17.1236]** | 0.18 % | 6,358 | 7 | 189 s | (−1.1119, 1.686, −0.9995) |
| (2, D*) | D^κ | **[20.5382, 20.6755]** | 0.67 % | 4,406 | 5 | 151 s | (−1.1139, 1.886, +0.998) |
| (1, D_A) | rectangle | [4.09901, 4.13187] | 0.80 % | 2,488 | 4 | 75 s | (−2.0086, 1.842, −0.996) |
| (2, D_A) | rectangle | [3.95185, 3.98679] | 0.88 % | 3,152 | 4 | 106 s | (−2.0086, 1.947, +0.934) |
| (1, D*) | rectangle | [18.3235, 18.4798] | 0.85 % | 6,760 | 4 | 221 s | (−1.1009, 2.111, +0.996) |
| (2, D*) | rectangle | [22.5814, 22.6939] | 0.50 % | 4,456 | 5 | 155 s | (−1.1004, 1.880, +0.998) |

Cross-checks (proved against proved): the axis point values of §5, which lie in the rectangle, fall inside the
rectangle's enclosures — 4.12912 ≤ 4.13187 ((1, D_A), x = −1), 18.46969 ∈ [18.3235, 18.4798] ((1, D*), x = +1),
22.68817 ∈ [22.5814, 22.6939] ((2, D*), x = +1) — and the pilot's point 3.98190 ≤ 3.98679 ((2, D_A)). No cell failed (no
model range reached 0) in any run; peak memory 0.43 GB (D_A) and 0.80 GB (D*).

So **Λ^R_0 over D^κ costs 2,500–6,400 cells and 1–3 minutes per case on one core at a 1 % gap, and 5–12 % more cells
for 0.2 %**, against RIG-S2's
estimate of ~8·10⁶ cells and ~150 hours per case at width 2⁻⁷. The level-0 grid is two-thirds or more of the work;
refinement touches only a strip along the face τ₁ = u* near the maximum.

What the D^κ results say about Λ^R_0 itself (proved):
- The branch and bound localises the supremum over D^κ on the future face τ₁ = u* (u = u* − 0.01(v − ½)), at v ≈
  1.7–1.95, within 0.004 of an axis in three cases (x ≈ −1 in (1, D_A) and (1, D*), x ≈ +1 in (2, D*)) and at x ≈ 0.93
  in (2, D_A). The rectangle's face u = u* is not in D^κ except at v = ½, and |R̂| is steep there, so **sup over D^κ is
  lower than over the rectangle**: by at least 0.85 % in (1, D_A) (4.09409 against the axis point 4.12912), 0.25 % in
  (2, D_A) (3.97215 against the pilot point 3.98190), 7.3 % in (1, D*) (17.1236 against 18.4697) and 8.9 % in (2, D*)
  (20.6755 against 22.6882), each a D^κ upper bound against a proved rectangle value.
- Against RIG-S1's sampled values (3.673 for (1, D_A), 17.77 for (1, D*)): over D^κ the proved supremum is
  11.3–11.5 % above RIG-S1 in (1, D_A) and 3.6–3.8 % below it in (1, D*). RIG-S1's 17.77 is therefore not a value on
  D^κ (it exceeds the proved upper bound 17.1236); it is below the rectangle's [18.32, 18.48]. Whoever fixes Λ^R_0 for
  K₃ should take the D^κ values, and the program should check which set RIG-S1's sampling used.
- Elasticities (RIG-S2, sens.py): Λ^R_0 enters K₃ with 0.11 (D_A) and 0.36 (D*), so the 1 % gap costs ≤ 0.4 % on K₃.

**Expected cost for K₃ (deduced, not measured).** K₃ = sup_(D^κ) k₃, with k₃ a polynomial with nonnegative
coefficients in Λ_1–Λ_3, Λ^R_0–Λ^R_3, ℋ′_0–ℋ′_2 (RIG-S2 §7), so the same branch and bound applies to k₃ evaluated on the
cells' upper bounds. Its cost is set by how tightly Λ_1 (elasticity ≈ 1) is enclosed, which is task 4 and not done. If
Λ_1 is conditioned as well as |R̂| now is, the count is of the same order as above (10³–10⁴ cells per case); each
quantity adds its own evaluation time per cell (|R̂| is 3.4 ms of the ~30 ms per cell; the jets are the rest and are
shared by all the quantities).

## 5 Axis treatment and its validation

**Treatment: none is needed.** The closed form contains no 1/(1 ± x) and no √(1 − x²) (the odd-index-2 components are
stored as R/√w, and √w enters the norm squared, as (1 − x²)). It is evaluated at x = ±1 exactly, in every arithmetic;
cells with x = ±1 in their closure are ordinary cells. The alternative chart y² = 1 + x was not needed and not built.

Validation (`t_axis.py SEED DOM 3`, all four cases), at the face-u* argmax over σ of each axis, at mid-domain and at
the past corner (the points snapped to the 2⁻²⁴ grid):
- **Proved value at the axis** (thin balls from the background's exact point jets, `cells.cell_jets(point=True)`): the
  balls are 10⁻¹⁶–10⁻¹³ wide and agree with the closed-form float at x = ±1 to ≤ 3·10⁻¹³ relative at all 24 points.
  Examples: (1, D_A) x = −1, face: 4.1291246573; (1, D*) x = +1, face: 18.4696866693; (2, D*) x = +1, face:
  22.6881668121; (2, D_A) x = +1, face: 3.9687006699.
- **The limit is regular:** |closed(x) − closed(±1)| / closed(±1) falls by exactly 10 per decade of 1 − |x| from
  1 − |x| = 10⁻¹ to 10⁻⁸ at every point (e.g. 2.0·10⁻⁵, 2.0·10⁻⁶, 2.0·10⁻⁷ at 10⁻⁴, 10⁻⁵, 10⁻⁶ for (1, D_A) x = −1):
  a Lipschitz approach with no singular term.
- **Against floating values at x = ±0.999999:** the coordinate form differs from the closed form by 10⁻¹⁰–10⁻⁷ where
  |R̂| ~ 1 and by up to 8.7·10⁻⁵ at the corner (|R̂| ≈ 0.0017); at 1 − |x| = 10⁻⁸ the difference reaches 10⁻⁴ (face)
  and 0.88 (corner). The difference grows as (1 − |x|)⁻¹, which is rhat's polar cancellation, not the closed form's
  (arbitrated in §2).
- **Cells touching the axes** (24 cells per axis per half-width 2⁻⁴…2⁻⁸ per case, x-interval [−1, −1 + 2h] or
  [1 − 2h, 1]; 960 cells): **no containment violation** of the closed-form float at {axis, axis ∓ 10⁻⁶, far end} × 3 × 3
  (t, σ). Widths equal the interior ones (median relative 0.052–0.109 at 2⁻⁸ against 0.048–0.073 in the interior). Two
  of the 8,640 rhat samples (at x = ±0.999999) lay outside the enclosure by more than 10⁻⁶ relative — again rhat's
  error at that x.

## 6 The pilot (task 3)

The (2, D_A) box of bnb_demo_s2.json: t ∈ [−0.085893, −0.023393] (u from about −2.16 to −2, the top t(−2) rounded up),
σ ∈ [−0.10612, 0.01888], x ∈ [0.80352, 0.92852]. Proved enclosures of sup|R̂| over the box (`bnb3.py`):

| run | cells | time | sup over the box | gap | gap on cell lower bounds only |
|---|---|---|---|---|---|
| RIG-S2 (rhat.py, order 3, 2,048 cells of width 2⁻⁷) | 2,048 | 130 s | [3.91546, 3.99142] | 1.94 % | 1.94 % |
| closed form, the same 2,048 cells | 2,048 | 57 s | [3.98190, 3.98498] | 0.077 % | 1.61 % |
| closed form, from 32 cells, TOL 0.5 % | 96 | 9.6 s | [3.98190, 4.00023] | 0.46 % | — |
| closed form, order 2, same | 104 | 9.5 s | [3.98190, 3.99894] | 0.43 % | — |
| closed form, from 32 cells, TOL 0.1 % | 160 | 12.4 s | [3.98190, 3.98587] | 0.10 % | — |

The lower bound 3.98190 is a thin-ball point value at the best point of a 33³ float grid (3–4 s of each run); RIG-S2's
lower bound was the largest cell lower bound. **For RIG-S2's gap the closed form needs 32 cells (1.5 % at level 0, 7 s);
for a four-times smaller gap, 96 cells in 10 s; for a nineteen-times smaller one, 160 cells in 12 s.** On RIG-S2's own
definition of the lower bound, the same 2,048 cells give 1.61 % against 1.94 %, and the upper bound drops from 3.99142 to
3.98498.

Two remarks:
- The best float point of the box lies on the box's own boundary (t = t(−2)↑, x = 0.92852, the box's top in t and in x;
  computed), so the box is not around (2, D_A)'s maximum. Its value there is proved ≥ 3.98190, above the face value
  3.9687 proved at the axis x = +1 (§5).
- (Deduced.) The box's top face is u = −2 at v ∈ [1.84, 2.03], which is outside D^κ (τ₁ = u + 0.01(v − ½) > u* there).
  This is why the box's supremum (≥ 3.98190) exceeds D^κ's (≤ 3.97215).

## 7 Speed, memory and rigour notes

- **Jets dominate the cost; the formula is cheap.** On a list of 1,024 branch-and-bound children (`prof.py`): jets
  71 ms per cell with the per-cell enclosure, **35 ms with shared contractions**, formula (rnew) 3.4 ms. In the
  branch-and-bound runs, level-0 tensor-product grids cost 22–33 ms per cell and refinement lists of ≥ 300 cells
  26–30 ms per cell (short lists cost more per cell: fixed overhead).
- **Shared contractions** (`cells3.cell_jets_tmk_shared`): the Chebyshev contraction in t is done once per distinct
  t-interval and the σ-contraction once per distinct (t, σ) rectangle, then x per cell. Branch-and-bound children share
  most of these (1,024 cells: 60 t-intervals, 496 rectangles). Same enclosure formula; the |R̂| bounds agreed with the
  per-cell version exactly on all 1,024 cells.
- **Profile of the shared path** (cProfile, `prof2.py`, 61 s under the profiler for the 1,024 cells): Ball einsums of the
  contractions 24 s (13 s of it numpy's internal reshape-copies in its batched-matmul path), the arb re-expansion
  matrices of the distinct intervals 10 s (cached across calls), the TMK products of the chart composition 12 s
  (RIG-FAST's area).
- Memory ≤ 0.8 GB per job (D*, 4,096-cell level 0); each job single-threaded, nice 19, autogroup 10.
- **Two rigour holes, closed in rig3c's copies** (to be carried over):
  1. `tmk.TMK.spread()` returned the float sum of |c_α| (α ≠ 0) and the radius — up to KC terms (20 at K = 3, 35 at
     K = 4), which a float sum can underestimate by KC·U relative — and `upper`, `lower`, `absup`, `abslo`, `_hull`,
     `_series` then added only 4–8 U. When |c₀| ≲ spread this is not outward. Now `spread()` multiplies by
     1 + 2(KC + 1)U and adds ETA. (A ~10⁻¹⁵-relative effect; no measured number moved.) tmk's selftest passes, K = 1–4.
     **RIG-FAST's tmk.py should take the same change.**
  2. `rnew.rnorm_bounds` took the float sum of the 19 term upper bounds; it is now multiplied by 1 + 2(19 + 2)U.
  The conditioning sweeps of §3 ran before these changes (their widths are unaffected at the digits shown); the axis
  validation, the pilot and every branch and bound ran after them.
- **What is proved, exactly:** the enclosures [L, U] of sup |R̂| over the stated sets, where |R̂| is computed from the
  background as RIG-S2 defines it (the binary64 Chebyshev data, chart and constants are the background), with the
  closed form derived by sympy. Not independently proved: that symR.py's algebra is the Riemann tensor of the metric —
  it is checked against the coordinate form and the frame form in floating point to 10⁻¹²–10⁻¹³ at generic points and
  against arb-thin balls at the worst nodes; a second derivation in another CAS would close that. For D*, the
  rectangle's t ≤ 1 is u ≤ −1.1 up to the rounding of the chart's own constants, as in RIG-S2.

## 8 Files (all in `scratchpad/rig3c/`)

Copied unchanged from rig2: ball.py, bjet.py, cells.py, tm.py, rhat.py, bnb_demo.py, t_tmk.py, t_rhat.py, t_quick.py,
fargmax.py, validate.py. Copied and changed: **tmk.py** (spread() rounded outward, §7).

| file | what it does |
|---|---|
| `symR.py` → `symR.pkl`, `symR.log` | sympy derivation of the 19 frame components in terms of the fields' jets; denominators logged |
| `gen.py` → `rfrm.py` | straight-line code for the components in any arithmetic (exponential groups, cse, exact constants) |
| `rnew.py` | the closed-form \|R̂\|: components, S = \|R̂\|², float values, proved [lo, up] from TMK/Ball enclosures |
| `cartan.py` | candidate (a), the frame (Cartan) form in BJet arithmetic (comparison only) |
| `diag.py`, `t_canc.py` → `canc_s1.txt`, `canc_s2.txt` | cancellation diagnosis; cancellation factors of the three forms |
| `val3.py`, `runval3.sh` → `val3_s*_*.json` | pointwise validation against rhat.py at RIG-S1's node sets |
| `arbit.py` | thin-ball arbitration of the nodes where the two forms disagree |
| `cells3.py` | Taylor-model jets on cell lists: per cell (`cell_jets_tmk_list`) and with shared contractions (`cell_jets_tmk_shared`) |
| `t_cond.py`, `runcond.sh` → `cond_s*_*_K*.json/.log` | conditioning sweep (§3) |
| `count.py` | cell counts for a 5 %-tight cover (§4a) |
| `t_axis.py` → `axis_s*_*_K3.json`, `axis_*.log` | axis validation (§5) |
| `bnb3.py` → `bnb3_K*_E*_T*.json`, `bnb3_*.log` | the pilot (§6) |
| `bnbfull.py` → `bnbfull_s*_*_K3_{dk,rect}[_T*].json/.pkl`, `bnb_*.log` | branch and bound for sup \|R̂\| over D^κ or the rectangle, resumable (§4b) |
| `bnbsum.py` | summary of the bnbfull results |
| `prof.py`, `prof2.py` → `prof_*.json`, `prof2.log` | shared vs per-cell jets, timing split, cProfile (§7) |
| `job.sh` | job wrapper: autogroup 10, nice 19, single-threaded BLAS, wall time and max RSS |

## 9 Next steps

1. **Adopt the closed form for |R̂| and Λ^R_0.** Λ^R_0 over D^κ is proved here per case at ≤ 1 % (0.2 % in (1, D_A)
   and (1, D*); tightening from 1 % to 0.2 % cost 5–12 % more cells, §4b). Rerun for any other κ, κ′ in a few minutes
   (`bnbfull.py SEED DOM 3 NT 16 16 TOL 14 dk`, NT = 8 for D_A and 16 for D*).
2. **Task 4, not done here: the same route for Λ_1–Λ_3, Λ^R_1–Λ^R_3 and ℋ′_0–ℋ′_2.** Derive the Lie-derivative letters
   of lie5c symbolically in terms of the jets (orders 3–5), check that the 1/(1 − x²) cancels as it did here, generate
   straight-line code with gen.py's pattern and evaluate in TMK on cells. Λ_1 must be tight (elasticity ≈ 1); measure
   its "over" ratio as in §3. Jets of order ≥ 3 need `cell_jets_tmk_shared` with N = 3…5 (the code takes N).
3. **K₃ by branch and bound on k₃** (RIG-S2 §7 item 5), on the cells' upper bounds of all inputs, over D^κ with the
   cell filter of bnbfull.py. Expect 10³–10⁴ cells per case if Λ_1 is as well conditioned as |R̂|.
4. **Carry the tmk.py rigour fix into RIG-FAST's tmk.py**, and use `cell_jets_tmk_shared` for branch-and-bound children
   (it gains 2× on top of whatever tmk gains; it uses only TMK(c, rad), TK.K and the monomial order TK._tables(K)[0]
   that rig2's cells.enclose_tmk_tp already relies on).
5. **Settle which set RIG-S1's Λ^R_0 samples covered** (its 17.77 for (1, D*) is above the proved sup over D^κ).
6. Optional: confirm symR.py's algebra in a second CAS (Maxima ctensor or Cadabra via the `sci` toolchain).

