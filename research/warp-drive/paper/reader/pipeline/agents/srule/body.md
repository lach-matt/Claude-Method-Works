---

## 0. Recommendation in one table

**The rule.** Plain Picard iteration of the solver's own collocation map, cell by cell, in fixed-point integer arithmetic
with 320 fractional bits and one stated rounding (floor) for every product and quotient, every matrix–vector product an
exact dot product floored once. The right-hand side is the solver's generated straight-line program (226 temporaries,
about 950 products), evaluated on full values. The element boxes of "layout B" start at u = −10 and at v = ½, so the
rule needs only the quadrant u ≥ −10, v ≥ ½ and no analytic continuation. The output is z = ⌊10^p C + ½⌋ per
coefficient. Each case is then fixed in the paper by its parameters, a SHA-256 digest of a canonical text form of the
integers, per-block sums and spot values. The certification of P-APPC is applied unchanged to these integers.

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| ϱ to certify (record, G0g) | 10^−32.4 | 10^−30.9 | 10^−39.6 | 10^−36.9 |
| output quantum 10^−p (deduced, §1) | p = 58 | p = 56 | p = 65 | p = 62 |
| rule accuracy needed in G (deduced) | 10^−61 | 10^−59 | 10^−68 | 10^−65 |
| arithmetic | 320-bit fixed point (computed noise floor ≈ 10^−83 relative, §5) | same | same | same |
| layout B; elements | 2 × 2 | 2 × 2 | 3 × 2 | 2 × 2 |
| cells; (p_ξ, p_v); M | 30 × 30; (26, 39); M = 192 | 30 × 30; (26, 39); M = 176 | 60 × 30; (30, 45); M = 336 | 60 × 30; (28, 42); M = 192 |
| element degrees (N_t, N_s, M) | (112, 144, M) | (112, 144, M) | (136, 200, M) | (152, 192, M) |
| Picard sweeps per cell N_P (fixed) | 64 | 64 | 80 | 80 |
| **reader's cost, rule** (core-hours, deduced from the pilot) | ≈ 870 (≈ 580 with the precision ramp) | ≈ 760 (≈ 510) | ≈ 7,000 (≈ 2,300 with the ramp and a per-column M) | ≈ 2,500 (≈ 1,700) |
| reader's cost, certification (deduced from B-SOLV) | ≈ 6 | ≈ 6 | ≈ 12 | ≈ 8 |
| printed length of the rule | ≈ 12–15 pages for the rule, shared by all cases, plus ≈ 2 pages of digests and spot values per case | | | |

Against the tables it replaces: G0g's page model with ϱ certified gives 4,675 / 4,271 / 19,749 / 11,118 pages (record),
and the solver's pilot measured about 2.5 times S-APP's model (record, B-SOLV §4), so ≈ 11,700 / 10,700 / 49,000 /
28,000 pages (deduced).

**Recommendation.** **Adopt the rule of §3** (plain Picard in 320-bit fixed point on the solver's
discretisation, layout B) as the definition of the approximant, for seed 1 on D_A and seed 2 on D\* now, and seed 1 on
D\* when its closing is wanted.
- Under the rule, seed 1's D\* is a question of cost, not of reach. It is the dearest case, by about ×3 over seed 2's D\*,
  because of its slow angular decay near u\*.
- **Before the numbers are frozen in the text:**
  1. implement the rule, with an independent exact-integer implementation of one cell as a check of the text;
  2. run each case at low resolution (p ≈ 40) and certify it, to measure the ratio of the order-3 certificate to the
     quantum (§1), which sets every parameter; at that point widen the transitions d, d′, which is free now;
  3. fix the parameters, run, certify, and enter the digests and spot values.
- **The reader's cost, which is also the authors':**
  - ≈ 500–900 core-hours for each D_A case;
  - ≈ 1,700–2,500 for seed 2's D\*;
  - ≈ 2,300–7,000 for seed 1's D\*.
  - That is about a day per D_A case on a 32-core workstation, two days for seed 2's D\* and up to a week for seed 1's.
    **It is not practical on this 4-core machine for the D\* cases.**
- **The text is ≈ 12–15 pages for the rule plus ≈ 2 pages per case.** That replaces ≈ 11,700–49,000 pages per case of
  tables.
- **The quad-double production runs are not the rule's output and cannot be made so** (§8). They remain a useful
  independent reference.

---

## 1. What the rule must reach

**The binding target is ϱ** in every case (record, G0g.0, at the least θ that attains the best f):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| f (weighted, orders ≤ 4) | 10^−30.2 | 10^−28.5 | 10^−36.9 | 10^−33.4 |
| ϱ | 10^−32.4 | 10^−30.9 | 10^−39.6 | 10^−36.9 |
| μ | 10⁻⁵ | 10⁻⁴ | 3 × 10⁻⁶ | 10⁻⁵ |

ϱ(p) is the supremum of max_(|J| ≤ N−1) |ℒ^J(2R̂ic)| over Q(a, b) (lem:tl5-hf-linfty; record): the residual and its Lie
derivatives along the commutation fields up to order 3 at level 4, **unweighted**. So the certificate must bound
derivatives of order ≤ 3 of the residual by ϱ, with margin. I keep G0b's margin of 10: the certified bound per element is
to be ≤ ϱ/10.

**From ϱ to the accuracy of the coefficients (deduced, by linear scaling of the pilot's certificate).** The pilot's
p = 30 tables (seed 2, D_A, layout A) were certified at derivative order 3 (record, `validation/cert_s2A_p30.txt`):

| at quantum 10⁻³⁰ | element (1,1) | (1,2) | (2,1) | (2,2) |
|---|---|---|---|---|
| own interpolant part Σ\|c\| at \|α\| = 3 | 2.3e-10 | 5.9e-10 | 1.0e-10 | 4.4e-11 |
| overlap Λ₃ | 1.7e-7 | 1.9e-7 | 1.2e-7 | 1.9e-7 |

B-SOLV §5 shows that both scale with the quantum: the element mismatch on the strips is the tables' own truncation,
about 200 quanta (record), and Λ is linear in it. The largest ratio is Λ₃ ≈ 1.9 × 10²³ × quantum. The tails E_α are not a
property of the integers; they fall with the certificate's node counts N (§8). So the quantum must satisfy
1.9 × 10²³ q ≤ ϱ/10:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| ϱ/10 | 10^−33.4 | 10^−31.9 | 10^−40.6 | 10^−37.9 |
| q ≤ (ϱ/10)/(1.9 × 10²³) | 10^−56.7 | 10^−55.2 | 10^−63.9 | 10^−61.2 |
| **p chosen** (q = 10^−p; D\* one decade extra for its larger boxes) | **58** | **56** | **65** | **62** |
| rule accuracy (3 decades below q, so that no noise is quantized) | 10^−61 | 10^−59 | 10^−68 | 10^−65 |

The last row is a requirement on the rule, not on the printing. If the quantum sits below the coefficients' noise, the
noise is kept at high degree in two directions at once and the polyellipse majorant explodes (record, B-SOLV §7.2). So the
rule must be accurate to about three decades below its own output quantum.

**Uncertainty of this conversion (deduced).** The ratio 1.9 × 10²³ is measured on one case (seed 2, D_A, layout A, in
the element variables (t, σ, x)). The commutation fields are the static Killing field and the rotations; the arsinh chart
makes ξ-derivatives track the Killing field near the horizon, so the chart factors stay O(1) per order. The D\* layouts
have twice the ξ-transition width (d = 14/125 against 11/200), which lowers Λ in the ξ-strips by up to 2⁵, but not in the
v-strips. I take the D_A ratio for all four cases and add one decade for D\*. The cost of the rule grows steeply with the
number of decades (§6), so **the authors should measure the ratio on the rule's own output first**: a low-resolution run
at p ≈ 40, certified, gives B₃/q for each case in a few core-hours. Then fix the final parameters.

---

## 2. The candidates, and why this rule

### 2.1 (R1) The solver's algorithm restated in exact fixed-point arithmetic

The solver (solver/solver.cpp) does more than the collocation map:
- defect correction, with the residual in dd/qd and the correction by Picard sweeps in **double** precision (IEEE binary64,
  libm `exp`, compiled with `-march=native`, so FMA contraction is up to the compiler);
- difference arithmetic about the seed;
- data-dependent stopping: a tolerance, a "floor", a stall test (gain < 4 over two evaluations), and in the inner loop a
  best-iterate rule and a growth stop;
- four quadrants around the corner, with the data continued analytically, for the boxes of layout A.

To make that reproducible bit for bit, the text would have to specify two arithmetics (the high-precision one and the
inner one), the scaling of the correction (a fixed-point inner loop cannot hold a correction 10⁻⁴⁰ times smaller than the
state unless it is rescaled and linearised), the Jacobian-vector products the linearised inner loop needs, and each
heuristic exactly. That is at least twice the text of the chosen rule. And the saving is small (deduced from the pilot's
timings):
- one 320-bit sweep costs 6.9 s; a 64-bit fixed-point sweep 1.0 s (computed);
- the linearised inner loop needs dual numbers (about ×2), and each outer step repeats the inner convergence to the low
  precision;
- so defect correction in fixed point saves about ×1.6 against plain Picard;
- it saves ×4–5 only if the inner loop is IEEE binary64 in hardware, at the price of specifying IEEE arithmetic operation
  by operation and forbidding contraction.

**Not chosen.** The one part of R1 kept is the solver's discretisation itself: cells, nodes, the Goursat boundary terms,
the G-form near N₀ and the integration operators. That is what makes the rule's output agree with the solver's (§5).

### 2.2 (R2) A mathematically simpler rule

**(R2a) A formal power series without elements: none converges on D_A or D\*.**
- *Taylor series in v − ½ at fixed (u, x).* Computed from the pilot's jets on N₀⁺ (`scratchpad/bsolv/s2A_dd/s2A.jets`,
  the Taylor coefficients of F at orders 4–12, all x-modes): max_k |a_j| does not decay through order 12. The apparent
  radius (|a₆|/|a₁₂|)^(1/6) is **0.99–1.21** for m, n and s, and **0.42–0.47** for R, at u = −10, −5.6, −3.1 and −2.0
  (`jetrad.py`). The region needs v − ½ up to 3.
  - Why (deduced): B-SOLV §7.1 measured that the continuation into v < ½ loses x-analyticity. ρ_x falls from 2.3 to
    1.52 at Δv = −0.0855, Δu = 8.06; the Riemann function of an angular mode l there is I₀(2cl√|ΔuΔv|).
  - With that measured rate, the continuation at Δu ≈ 8 is analytic in x only for |Δv| ≲ 0.35. So the solution has
    singularities at distance 0.35–1.2 from v = ½ (for fixed real x), consistent with the jets.
  - So the series diverges at v ≥ ½ + 1.2 at the latest.
- *The double characteristic (Goursat) series at the corner (−10, ½).* It must also converge in u up to u = −2 (Δu = 8,
  D_A) or −1.1 (Δu = 8.9, D\*) with Δv = 3 at the same time.
  - The continuation into u < −10 has ρ_x = 1.73 at (Δu, Δv) = (−0.59, 3.08) (record, B-SOLV §7.1). With the same model
    that gives |Δu| ≲ 5 at Δv = 3 (deduced).
  - So it diverges too, before either corner of the region is reached.
- *Re-expansion* (re-centring the v-series along v, the u-dependence of every jet obtained by the transport of jets.cpp)
  is a Taylor-series marching solver. It is not shorter to state than the cell solver, needs ≈ 6–10 re-centrings at
  ≈ 100–150 orders each, and a u-discretisation of its own for every order. Not pursued.

**(R2b) Plain Picard on the solver's collocation map: chosen.** The definition of one sweep is one line,
G ← B + I[Ψ(G) − Ψ(seed)], and the cell problem, the data and the output are the solver's. In fixed point it converges
(computed, §5): ≈ 1.6 digits per sweep to 10⁻³⁷, then ≈ 0.9 digits per sweep, down to the arithmetic's floor ≈ 2 × 10⁻⁸³
at sweep ≈ 80. It agrees with the solver's quad-double cell to 1.4 × 10⁻⁶⁴ absolute (≈ 10⁻⁶² relative), the quad-double solver's own floor (§5.2).

### 2.3 (R3) Hybrids

- **A coarse printed table plus a correction rule.** The rule needs no starting table: Picard from the boundary terms
  converges in every cell. A coarse table would only add pages: S-APP's model gives ≈ 400 pages at f = 10⁻¹⁵ (record),
  so ≈ 1,000 at the measured ×2.5 (deduced). It would save the first ≈ 10 of ≈ 120 sweeps. **No gain.**
- **A low-precision start, then the full precision ("precision ramp").** The same sweep, in 64-bit arithmetic for the
  first sweeps and then 128, 192, 256 and 320 bits, is one more sentence in the text. It saves about ×1.5 (deduced from
  the measured per-sweep costs, 64 bits 1.0 s, 256 bits 5.4 s, 320 bits 6.9 s, and from the measured floor: each
  precision stalls about 12 decades above its resolution, because of the 1/ε³ of the first row, §5.1). A good option
  for the writer.
- **An existential theorem instead of a deterministic rule.** "The theorem holds for any approximant whose certificate
  passes; here is a procedure that produces one." The continuation lemma is existential in ĝ (lem:tl5-continuation only
  needs a background satisfying the certified conditions), so this would be logically sufficient. But the paper would
  then not contain its witness, which the author's decision (2026-11-27, "it contains the complete definition of the
  approximant") excludes. **Not recommended.**

### 2.4 A closed form for the correction

**None is known.** The seed (lem:tl5-seed) is the only closed-form part. The first-order correction is a solution of the
linearised equations on the seed with the cone data, whose Riemann function on this background is not known in closed
form either. I found no route to one.

---

## 3. The rule (specification for Appendix C)

Everything below is stated for one case (seed, region). The parameters of §4 are its only inputs besides the seed's
λ (1 for seed 1, √(1/10) for seed 2) and the formulas already in the paper (lem:tl5-seed, eq:cone-data,
lem:appc-regular).

### 3.1 The arithmetic model (≈ 0.5 page)

- B := 320. A *number* is an element of 𝔽 := 2^(−B) ℤ, held as the integer X = 2^B x. There is no bound on X.
- For real y, ⌊y⌋_B := 2^(−B) ⌊2^B y⌋, the largest element of 𝔽 not exceeding y. **Floor, not truncation toward zero**: an
  implementation in a language whose integer division truncates (C, C++, Java) must correct for negative quotients.
- Operations on 𝔽:
  - x + y and x − y are exact;
  - n x for an integer n is exact;
  - x ⊙ y := ⌊xy⌋_B;
  - x ⊘ y := ⌊x/y⌋_B for y ≠ 0, and x ⊘ n := ⌊x/n⌋_B for an integer n ≠ 0;
  - √x := ⌊√x⌋_B for x ≥ 0 (the integer square root of 2^B X);
  - a **dot product** ⟨a, b⟩ := ⌊Σ_i a_i b_i⌋_B: the exact sum of the exact products, floored once. Every matrix–vector
    product of the rule is a dot product in this sense. Since the inner sum is exact, it does not depend on the order of
    summation, so the result is the same under any parallelisation.
- A rational number q given in the text enters as ⌊q⌋_B.
- An expression written as a product chain a ⊙ b ⊙ c means (a ⊙ b) ⊙ c, left to right, as in the printed program (§3.6).

This model is exactly what `fx.h` implements (computed: 200 random cases of ⊙, −, ⊘, the reciprocal, dot products and
⊘ n agree bit for bit with Python's integer arithmetic, `fxtest.cpp`).

### 3.2 Elementary functions and constants (≈ 1 page)

Each is a stated finite computation in 𝔽, so the rule is a finite integer computation throughout. Accuracy is not part
of the definition; the stated degrees make each function accurate to a few units of 2^(−B) on the arguments that occur.
- **π̂** := 16 A(5) − 4 A(239), where A(n) := Σ_(j=0)^(J_n) (−1)^j ⌊1/((2j + 1) n^(2j+1))⌋_B, J₅ = 70, J₂₃₉ = 20
  (Machin's formula; every term an exact floored rational).
- **L̂₂** (log 2) := 2 Σ_(j=0)^(100) ⌊1/((2j + 1) 3^(2j+1))⌋_B.
- **exp(y)**:
  - let k ≥ 0 be the least integer with |y| ≤ 2^(k−3), and z := y ⊘ 2^k;
  - E := 1, then for n = 45, 44, …, 1: E := 1 + ((z ⊙ E) ⊘ n);
  - then k times E := E ⊙ E.
- **log(y)**, y > 0:
  - let m be the integer with 1 ≤ w := 2^(−m) y < 2 (exact, a shift); if w ≥ 3/2, put w := w/2 and m := m + 1;
  - t := (w − 1) ⊘ (w + 1);
  - log y := m L̂₂ + 2 S, where S := Σ_(j=0)^(70) t^(2j+1)/(2j + 1), by Horner in t ⊙ t from j = 70 down.
- **sin, cos (y)**:
  - k and z as for exp;
  - S and C, the Taylor polynomials of sin and cos of degrees 45 and 44 at z, by Horner;
  - then k times (S, C) := (2 S ⊙ C, C ⊙ C − S ⊙ S).
- **sinh, cosh**: (exp(ξ) − exp(−ξ)) ⊘ 2 and (exp(ξ) + exp(−ξ)) ⊘ 2.
- **ξ̂₀** := −log(4500 + √(4500² + 1)) (= −arsinh 4500, the image of u = −10); **â** := ⌊1/500⌋_B;
  **λ̂** := 1 (seed 1) or √(⌊1/10⌋_B) (seed 2).
- **ĉ(r)** := cos(π̂ ⊙ r) for rational r (all node sets below).

### 3.3 Nodes and spectral matrices (≈ 1–1.5 pages)

- **Node sets** on [−1, 1], all in 𝔽:
  - Chebyshev–Lobatto τ^L_j := −ĉ(j/p), j = 0, …, p (ascending);
  - Radau τ^R_j: the numbers ĉ(2j/(2p + 1)), j = 0, …, p, in ascending order (they include 1 and exclude −1);
  - angle x_k := ĉ(k/M), k = 0, …, M (descending).
- **Matrices.** Each entry is ⌊e⌋_B of an exact rational number e determined by the (dyadic) nodes. The nodes are
  rational, so e is rational and ⌊e⌋_B is an exact integer computation; any rational arithmetic gives it. With
  ℓ_j the Lagrange basis of the node set:
  - integration Q_ij := ∫_(−1)^(τ_i) ℓ_j;
  - differentiation D_ij := ℓ′_j(τ_i), with D₂ := the matrix of dot products ⟨D_i·, D_·j⟩;
  - for the Radau set on σ = (τ + 1)/2: W4_ij := σ_i^(−4) ∫_0^(σ_i) s³ ℓ_j(s) ds and
    V4_ij := σ_i^(−4) ∫_0^(σ_i) (σ_i − s) s² ℓ_j(s) ds;
  - QQ := the dot-product square of Q (the double integral);
  - the values-to-coefficients matrix of degree N (DCT-I): C_nm := ⌊(2/N) ε_n ε_m ĉ((nm mod 2N)/N)⌋_B, with ε = ½ at the
    two ends and 1 otherwise;
  - the barycentric weights, and for an element node t the values ℓ_j(t), again as floors of exact rationals.
- These are the matrices of `consts.py` (which computes them in 90-digit floating point) with the nodes first rounded to 𝔽.

### 3.4 The seed at a node (≈ 0.5 page)

At (ξ, v) ∈ 𝔽²:
- u + 1 := â ⊙ sinh ξ, u := (u + 1) − 1, du/dξ := â ⊙ cosh ξ;
- H := v − 2u + log((u + 1) ⊘ (u − 1));
- R_s: bisection on [r₀, r₁] with r₀ := 1 + 2^(−32), r₁ := max(H, 0) ⊘ 2 + 3, 80 steps
  (mid := (r₀ + r₁) ⊘ 2; r₀ := mid if 2 mid + log((mid − 1) ⊘ (mid + 1)) < H, else r₁ := mid), then 6 Newton steps
  R := R − (2R + log((R − 1) ⊘ (R + 1)) − H) ⊘ (2 + 2 ⊘ (R ⊙ R − 1)) from R := r₀;
- f := 1 − 1 ⊘ (R ⊙ R), g := 1 − 1 ⊘ (u ⊙ u); R_v := f ⊘ 2, R_u := −(f ⊘ g), Ω² := f ⊘ (2g), W_v := 1 ⊘ (2 R ⊙ R ⊙ R)
  (eq:appc-seed-jets).

### 3.5 Data on N₁ and N₀ (≈ 1 page)

- **N₀** (v = ½) enters only through the seed form: G := (F − F_seed)/(v − ½)⁴ is the unknown, and the first row of cells
  uses the Radau nodes, which exclude v = ½, with the exact operators W4 and V4. Nothing is divided by (v − ½)⁴ near N₀.
- **N₁** (u = −10, i.e. ξ = ξ̂₀), at the v-nodes of each row and the x-nodes:
  - m and n of eq:cone-data in G-form: with ε := v − ½, z := π̂ ⊙ ε ⊘ 3, s_c := (π̂ ⊘ 3) ⊙ (sin z ⊘ z),
    h := √(2 ⊘ (1 + x ⊙ x)), θ := v ⊘ λ̂ and r := R_s(ξ̂₀, v):
    G_m := h ⊙ λ̂ ⊙ ½ ⊙ (1 ⊘ (r ⊙ √r)) ⊙ s_c⁴ ⊙ cos θ, and G_n the same with sin θ (amp = 1);
  - W := W_seed, so G_W := 0;
  - R from the Raychaudhuri equation D_R,vv = 2W_s,v D_R,v − (R_s + D_R) σ²/3 along the row (σ² the shear of the data),
    by a fixed number N_Ray := 40 of sweeps of the row's integration operator (V4 in the first row, QQ with the
    Goursat end values in the others), from G_R := 0 in the first row and the continuation of the row below otherwise;
  - s is not needed on N₁: its equation is a transport in v.
- These are `n1_row` and `mn_data` of solver.cpp, with a fixed count in place of the tolerance.

### 3.6 Cells and the cell problem (≈ 2 pages, the straight-line program another 2–3)

- **Cells.** n_c columns of equal width in ξ from ξ̂₀ to ξ_e, and n_r rows of equal height in v from ½ to v_e, where ξ_e
  and v_e are the far ends of the element boxes (§4). Breakpoints ξ̂₀ + ((ξ_e − ξ̂₀) i) ⊘ n_c and ½ + ((v_e − ½) j) ⊘ n_r.
- **Nodes of cell (i, j).** Lobatto of degree p_ξ in ξ; in v, Radau of degree p_v in row j = 0, Lobatto of degree p_v
  otherwise; the x-nodes. The unknown is G^F at the nodes, F ∈ {R, m, n, W, s}.
- **Order.** Columns from ξ̂₀ outward; in each column, rows from v = ½ upward. A cell takes its left edge (R, m, n, W at
  the last ξ-node of its left neighbour, or the N₁ data) and its lower edge (all five fields at the last v-node of the
  cell below, and s_v there).
- **The boundary term B** (the Goursat terms, as in `solve_cell`):
  - row 0: B^F := G^F_left for F ≠ s, B^s := 0;
  - other rows: B^F := (ε_b⁴ G^F_bot(a) + ε⁴ G^F_left(b) − ε_b⁴ G^F_bot(0)) ⊘ ε⁴ for F ≠ s, and
    B^s := (ε_b⁴ G^s_bot(a) + (v − v_b) s_v,bot(a)) ⊘ ε⁴, with ε := v − ½ and ε_b the value at the lower edge.
- **Jets at a node** from the derivative matrices (dot products, then ⊙ 1/h): D^F := ε⁴ ⊙ G^F, D^F_x, D^F_xx,
  D^F_v := 4ε³ G^F + ε⁴ ⊙ ∂_v G^F, D^F_vx, D^F_u := (ε⁴ ⊙ ∂_ξ G^F) ⊙ (1 ⊘ du/dξ) (F = R, m, n). Then the full jets:
  - R := R_s + D_R and 1 ⊘ R;
  - e^(±S) := exp(±S), with S := ((1 + x) D_m + (1 − x) D_n) ⊘ 3;
  - Ω² := Ω_s² ⊙ exp(2D_W), Ω⁻² := (1 ⊘ Ω_s²) ⊙ exp(−2D_W);
  - R_u, R_v, W_v: the seed's plus the D's; all other jets are the D's.
- **The right-hand side** X = (X_R, X_m, X_n, X_W, S_vv) is the axis-regular evolution system of lem:appc-regular, solved
  for (R, m, n, W)_uv and s_vv (B-SOLV §1). **It is printed as a straight-line program**: 226 lines t_k := (product of
  earlier t's, jets and 29 rational constants), five sums r₁…r₅, and five output lines. This is `rhs_gen.h` (15.2 kB;
  computed), about 1.6 pages at 79 × 121 and 2–3 pages typeset. The program fixes the order of every rounded operation,
  and it can be checked against lem:appc-regular by symbolic algebra.
  - The alternative is to define X̂ := ⌊X(J)⌋_B, the exact polynomial value floored once. That is order-free but costs
    exact big-integer evaluation of degree-8 products, several times slower. Not recommended.
- **Ψ** := du/dξ ⊙ (X(J) − X(J_seed)) for F = R, m, n, W, and Φ := S_vv(J) − S_vv(J_seed), where J_seed is the same node
  with D = 0. In exact arithmetic X(J_seed) is the seed's own right-hand side; the difference makes D = 0 an exact solution
  for seed data.
- **The integration I**:
  - row 0: I^F := h_ξ ⊙ ⟨Q_ξ, ⟨W4, Ψ^F ⊙ (1 ⊘ ε³)⟩⟩ and I^s := ⟨V4, Φ ⊙ (1 ⊘ ε²)⟩;
  - other rows: I^F := (h_ξ h_v) ⊙ ⟨Q_ξ, ⟨Q_v, Ψ^F⟩⟩ ⊘ ε⁴ and I^s := h_v² ⊙ ⟨QQ, Φ⟩ ⊘ ε⁴.
- **The top edge's s_v** := s_v,bot + h_v ⊙ ⟨Q_v(p_v, ·), Φ⟩ (zero below row 0), from the final iterate.

### 3.7 The iteration and the stopping rule (≈ 0.3 page)

- G⁰ := B; G^(n+1) := B + I(G^n); the cell's value is G^(N_P), with N_P fixed per case (§4).
- **The stopping rule is the fixed count.** An implementation may stop early if a sweep leaves every integer unchanged:
  G^(n+1) is a function of G^n, so the remaining sweeps would change nothing, and the output is identical.
- In the pilot the iterate reaches no exact fixed point. From sweep ≈ 80 on it wanders within ≈ 2 × 10⁻⁸³ (relative) of
  the limit, the rounding noise amplified by the 1/ε³ of the first row (computed, §5). The fixed count decides which of
  these states is the output, deterministically.

### 3.8 Element values and coefficients (≈ 0.7 page)

- For element (i, j) with box [ξ_lo, ξ_hi] × [v_lo, v_hi] and degrees (N_t, N_s, M): nodes
  ξ_a := (ξ_lo + ξ_hi) ⊘ 2 − ((ξ_hi − ξ_lo) ⊘ 2) ⊙ ĉ(a/N_t), and v_b likewise with N_s.
- **The cell of a node**: the column with the least index whose right end is ≥ ξ_a (the first column for ξ_a < ξ̂₀:
  the box edge −1821/200 lies 2 × 10⁻⁵ outside, so its first node is a short extrapolation), and likewise the row.
- The value: ⟨ℓ(ξ_a), ⟨ℓ(v_b), G⟩⟩, the cell's interpolant at the node, with the Lagrange values of §3.3 (a node that
  equals a cell node takes that value).
- The coefficients C^F_abk: the DCT-I in t, then σ, then x, each a dot product with the matrix C of §3.3 (x in the
  order of x_k, t and σ ascending).
- **The output**: z^F_abk := ⌊10^p C^F_abk + ½⌋ (exact: ⌊(10^p X + 2^(B−1))/2^B⌋), the index set the nonzero z, and p
  the case's quantum. This is def:appc-approximant's input, unchanged.

### 3.9 Output in canonical form, digest and spot values

- **Canonical text** of a case:
  - ASCII only, LF line ends, no trailing blanks, a final LF;
  - for each element (i, j) in the order of i then j, and each field in the order R, m, n, W, s, a header line
    `block i j F p Nt Ns M`;
  - then one line per row (a, b) that has a nonzero entry, in the order of a then b: `a b z_ab0 z_ab1 … z_abK`, with K
    the last k of a nonzero entry, zeros inside the row written `0`, negatives with `-` (U+002D), single blanks.
  - This is P-APPC's row structure without labels, wrapping or line checks.
  - Size (deduced): ≈ 10⁷ integers of ≈ 15–65 digits, about 0.3–1 GB per case. Not printed.
- **Digest: SHA-256** (FIPS 180-4) of the canonical text of the case, and of each block's text. That is 20 block digests
  (2 × 2 × 5) or 30 (3 × 2 × 5) per case.
  - Why SHA-256: a published standard, defined on bytes, with implementations everywhere; the canonical form makes it a
    function of the integers alone.
  - **What it checks, mathematically.** SHA-256 is a fixed function, so "SHA-256(canon(Z)) = h" is a decidable statement
    about Z. A **mismatch proves** that a reader's integers are not the rule's output. A **match does not prove
    equality**: a digest of 256 bits cannot be injective on sets of 10⁷ integers, and the inference rests on collision
    resistance, which is not a theorem.
  - **Nothing in the proof rests on the match.** The certificate is a theorem about the rule's exact output, and the
    reader who computes the output and runs the certification on it has the whole proof, digest or not. The digest
    tells the reader that the paper's printed certificate numbers B_ij apply to the integers in hand, and it localises
    an implementation error to a block.
  - The per-block sums S₁, S₂, S₀ (eq:appc-sums; values of the block's polynomial at three points) are exact checks. A
    match there is a proved equality of three linear functionals, and a mismatch is a proof of difference.
- **Spot values**, printed per case:
  - per block: S₁, S₂, S₀, the number of nonzero entries, and z₀₀₀, z₁₀₀, z₀₁₀, z₀₀₁;
  - intermediate values, as hexadecimal integers 2^B x, for an implementer to locate an error by bisection: π̂, L̂₂,
    ξ̂₀, R_s at (ξ̂₀, ½), G_m on N₁ at the first node of row 0, G at the last node of cell (0, 0) after N_P sweeps, and the
    first element node value.
- **Pages** (deduced): a block line of a 64-hex digest, three ≈ 60-digit sums, a count and four ≈ 60-digit coefficients
  is ≈ 500 characters, 4–5 lines; 20–30 blocks are 100–150 lines; the intermediates ≈ 30 lines. So **≈ 2 pages per
  case**, ≈ 8 pages for all four.

---

## 4. Parameters for the four cases

Layout B is P-APPC's def:appc-layouts with the first ξ-box starting at −1821/200 (just outside ξ₀ = −9.104979…) and the
first v-box at ½. The breakpoints c_i, d, c′₁ = 2, d′ = 3/80 and the far edges are unchanged:

| case | ξ-boxes (layout B) | v-boxes | ξ_e, v_e |
|---|---|---|---|
| (1, D_A), (2, D_A) | [−1821/200, −7891/1000], [−813/100, −3421/500] | [1/2, 21231/10000], [18769/10000, 7171/2000] | −3421/500, 7171/2000 |
| (2, D\*) | [−1821/200, −827/125], [−1421/200, −4473/1000] | same | −4473/1000, 7171/2000 |
| (1, D\*) | [−1821/200, −7447/1000], [−7777/1000, −5943/1000], [−6273/1000, −4517/1000] | same | −4517/1000, 7171/2000 |

These are the boxes the quad-double production samples as its "layout B" (record, B-SOLV §7.1, `s1A.cfg`, `s2D.cfg`).

**The resolution** (deduced from the measured decay rates; the rule accuracy of §1):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| rule accuracy (in G) | 10^−61 | 10^−59 | 10^−68 | 10^−65 |
| x-rate used (record: B-SOLV §2, S-APP §2.1) | 2.1 | 2.2 | 1.6 (s near u\*) | 2.2 |
| **M** | **192** | **176** | **336** | **192** |
| (ρ_t, ρ_σ) used (record) | (3.7, 2.7) | (3.7, 2.7) | (3.2, 2.2) | (2.7, 2.2) |
| **element degrees (N_t, N_s)** | **(112, 144)** | **(112, 144)** | **(136, 200)** | **(152, 192)** |
| **cells n_c × n_r** | **30 × 30** | **30 × 30** | **60 × 30** | **60 × 30** |
| **(p_ξ, p_v)** | **(26, 39)** | **(26, 39)** | **(30, 45)** | **(28, 42)** |
| **N_P** (sweeps per cell) | **64** | **64** | **80** | **80** |
| B (bits); p (quantum) | 320; 58 | 320; 56 | 320; 65 | 320; 62 |
| fixed counts | N_Ray = 40; Newton 6 after 80 bisection steps; exp, sin/cos degree 45; log 70 terms | | | |

- **M** is the least multiple of 8 with ρ_x^(−M) A ≤ (rule accuracy), A ≈ 10⁻² the largest x-coefficient of G
  (record, `validation/rates_s2A.txt`).
- **Seed 1's D\* sets the hardest x-resolution.** Its shift s has ρ_x ≈ 1.6 at (u\*, 2.5), with a real singularity just
  beyond the axis at x ≈ −1.11 (record, S-APP §2.1). One Chebyshev expansion in x then needs M ≈ 330 at 10⁻⁶⁸. That is a
  question of cost, not of reach (§6).
- **(N_t, N_s)** come from the same rule with the element rates.
- **The cells and (p_ξ, p_v)** come from the cell discretisation error measured in quad-double (computed, §5.3).

---
