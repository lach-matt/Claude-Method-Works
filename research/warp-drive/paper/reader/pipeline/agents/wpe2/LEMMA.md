# WP-E2: the vertex bound (Lemma V)

This is the lemma behind `code/cplv.py` (md5 in `code/code.md5`). It carries WP-CPF's P-F7b, as rebuilt in R-WP-CPF §2,
over to the three bounds cpl takes over a cell: the bulk blocks 2Ω̂²𝔟_ϰϰ (a largest eigenvalue), 2Ω̂²𝔟_ϰλ for ϰ ≠ λ (an
operator norm), and the family Gram matrices whose largest eigenvalues are ℳ_(m,ϰ)² and ℳ_m² (def:tl5-hf-blocks,
def:tl5-hfxi-terms). Status: PROVED, given tmk.py's error model (E1, E2) and the platform assumptions stated there
(binary64, round to nearest, correctly rounded +, −, ×, /, √). Nothing in it is a float estimate.

## 0. Setting and notation

A cell is a box in an element's chart, written with normalised coordinates δ = (δ₁, δ₂, δ₃) ∈ Δ := [−1, 1]³ (t, σ and
cpl's axis coordinate ρ). A quantity of cpl on the cell is a matrix function X : Δ → ℝ^(r×n), and cpl holds it as a
Taylor model of order K (tmk.py, K = 3): coefficient matrices c_α (floats, |α| ≤ K) and an entrywise radius ϱ ≥ 0 with

    X(δ) = Σ_(|α|≤K) c_α δ^α + e(δ),   |e(δ)| ≤ ϱ entrywise, for every δ ∈ Δ.                          (0.1)

tmk.py orders the multi-indices by degree, so c₀ is the constant term and c₁, c₂, c₃ are the coefficients of δ₁, δ₂, δ₃
(the module asserts this: DST[1] = 1, DST[2] = 4). The basis is plain monomials in normalised δ, so |δ^α| ≤ 1 on Δ
(R-WP-CPF §2 checked this in tmk.py). Write

    L(δ) := c₀ + δ₁c₁ + δ₂c₂ + δ₃c₃,     𝔑 := Σ_(|α|≥2) |c_α| + ϱ   (entrywise),                         (0.2)

and V := {−1, 1}³ for the eight vertices of Δ. ‖·‖ is the spectral norm, |A| the entrywise absolute value, and A ≤ B
between matrices is entrywise.

The three uses in cpl (side_quantities, layout of `full`, slices [0:15], [15:30], [30:75], [75:90]):

- ϰ = λ: X is the diagonal block of 2Ω̂²(ℬ_ϰλ), symmetrised as (X + Xᵀ)/2 by TMK arithmetic, which leaves the coefficients
  and the radius exactly symmetric; 2Ω̂²𝔟_ϰϰ = sup over the cell of λ_max(X(δ)).
- ϰ ≠ λ: X is the off-diagonal block; 2Ω̂²𝔟_ϰλ = sup ‖X(δ)‖.
- ℳ_(m,ϰ) and ℳ_m: X is the stacked family map (family_cols), and the number is sup ‖X(δ)‖, cpl taking its square
  λ_max(XᵀX) and then the rounded-up square root.

## 1. Rounding facts used

U = 2⁻⁵³, ETA = 10⁻³⁰⁰. For a nonnegative float array x, `upr(x) = x + 2U|x| + ETA` (cpl.upr, evaluated left to right)
and `rup(x, m) = x (1 + 2(m + 1)U) + ETA` (tmk.rup).

- **E1** (tmk.py). A sum of n terms, each a product of at most two floats, evaluated by numpy in any order (pairwise,
  blocked, BLAS, with or without FMA) differs from the exact sum by at most γ_n Σ|terms|, γ_n = nU/(1 − nU) ≤ 2nU.
- **E2** (tmk.py). A nonnegative quantity built from nonnegative floats by + and × with an expression tree of depth m
  (an addition adds 1 to the larger depth of its operands, a product adds 1 to the sum of their depths, a sum of n terms
  counts n − 1) is at most (1 − U)^(−m) times its computed value, and `rup(x, m)` of the computed value is at least the
  exact value.
- **R3** (the grid fact). If y = fl(s) is the correctly rounded result of one operation (+, −, ×, /, √) on floats, then
  upr(y) ≥ s. Proof: round to nearest returns one of the two floats bracketing s, so s ≤ succ(y), the next float above
  y. For normal y > 0 write y = m 2^q with m an integer in [2^52, 2^53); then succ(y) = y + 2^q, and 2U|y| = m 2^(q−52)
  (exact, a power-of-two scaling) lies in [2^q, 2^(q+1)), so y + 2U|y| ≥ succ(y) and its rounding is ≥ succ(y) because
  rounding is monotone and succ(y) is a float. For normal y < 0, y = −m 2^q, succ(y) ≤ y + 2^q ≤ y + 2U|y|, the same
  way. Adding ETA and rounding cannot decrease a float. Near underflow (|y| below about 2^−969, where 2U|y| is no longer
  exact) every absolute rounding error is at most 2^−1074 per operation, far below ETA. ∎
  R3 with monotonicity gives: if the operands of a nondecreasing operation are upper bounds of exact quantities, upr of
  its rounded result is an upper bound of the operation applied to those exact quantities.
- **Sterbenz.** If 1/2 ≤ x ≤ 2 then fl(x − 1) = x − 1 exactly.

## 2. Lemma V

**Lemma V** (the vertex bound). Let X satisfy (0.1) on Δ, and let L and 𝔑 be as in (0.2).

(V1) For every δ ∈ Δ, ‖L(δ)‖ ≤ max_(s∈V) ‖L(s)‖, and if every c_q (q ≤ 3) is symmetric, λ_max(L(δ)) ≤ max_(s∈V)
λ_max(L(s)).

(V2) For every real matrix H with |H| ≤ 𝔑: ‖H‖ ≤ ‖𝔑‖ = λ_max(𝔑ᵀ𝔑)^(1/2); if 𝔑 is square and symmetric, ‖𝔑‖ = ρ(𝔑) =
λ_max(𝔑), and ρ(𝔑) ≤ ρ(𝔑′) for every 𝔑′ ≥ 𝔑, and ρ(𝔑) ≤ max_i Σ_j 𝔑_ij.

(V3) If X(δ) is symmetric for every δ and every c_α and ϱ are symmetric, then for every δ ∈ Δ

    λ_max(X(δ)) ≤ max_(s∈V) λ_max(L(s)) + λ_max(𝔑).

(V4) For every δ ∈ Δ

    ‖X(δ)‖ ≤ max_(s∈V) λ_max(L(s)ᵀL(s))^(1/2) + λ_max(𝔑ᵀ𝔑)^(1/2).

(V5) The computed vertex matrix L̃_s := fl(fl(fl(c₀ + s₁c₁) + s₂c₂) + s₃c₃) satisfies |L(s) − L̃_s| ≤ E_V :=
rup(8U·S₁, 4), S₁ := fl(fl(fl(|c₀| + |c₁|) + |c₂|) + |c₃|), for every s ∈ V.

(V6) For an exactly symmetric float matrix V̂ (n × n) and a float matrix E ≥ 0, the number `lam_up(V̂, E)` defined in §3
is at least λ_max(W) for every symmetric W with |W − V̂| ≤ E.

Consequently `sym_vertex(X)` ≥ sup_Δ λ_max(X(δ)) under the hypothesis of (V3), `norm_vertex(X)` ≥ sup_Δ ‖X(δ)‖,
`opnorm_vertex(X)` ≥ sup_Δ ‖X(δ)‖ and `gram_vertex(X)` ≥ sup_Δ λ_max(X(δ)ᵀX(δ)), every one outward-rounded. With X the
blocks and family maps of §0: 2Ω̂²𝔟_ϰϰ ≤ sym_vertex, 2Ω̂²𝔟_ϰλ ≤ opnorm_vertex (ϰ ≠ λ), ℳ_(m,ϰ)² and ℳ_m² ≤ gram_vertex,
on the whole cell. Since cpl's own sym_top, opnorm_top and gram_top are upper bounds of the same suprema (WP-CPL, PROVED
there; see Remark 2 for the one rounding step I re-derived), so is the minimum of the two, which is what cplv's default
mode returns.

## 3. Proof

**(V1).** λ_max is convex on symmetric matrices (it is sup_(|x|=1) xᵀAx, a supremum of linear functionals), and ‖·‖ is
a norm. L is affine in δ. Every δ ∈ Δ is a convex combination of the vertices: with w_s(δ) := Π_(i=1..3) (1 + s_iδ_i)/2
≥ 0, Σ_s w_s = 1 and Σ_s w_s s = δ, so L(δ) = Σ_s w_s L(s). Hence λ_max(L(δ)) ≤ Σ_s w_s λ_max(L(s)) ≤ max_s λ_max(L(s)),
and the same for ‖L(δ)‖. ∎

**(V2).** For a unit vector x, ‖Hx‖ ≤ ‖|H||x|‖ ≤ ‖𝔑|x|‖ ≤ ‖𝔑‖, the middle step because 0 ≤ |H| ≤ 𝔑 and |x| ≥ 0. ‖𝔑‖² =
λ_max(𝔑ᵀ𝔑) by definition of the spectral norm. For 𝔑 symmetric and nonnegative, ρ(𝔑) is an eigenvalue (Perron–Frobenius
for nonnegative matrices), every eigenvalue is real and at most ρ(𝔑) in absolute value, so λ_max(𝔑) = ρ(𝔑) = ‖𝔑‖. The
spectral radius of a nonnegative matrix is nondecreasing in its entries (Perron–Frobenius), and is at most any induced
norm, here the maximal row sum. No irreducibility is used. ∎

**(V3).** By (0.1), X(δ) = L(δ) + H(δ) with H(δ) := Σ_(|α|≥2) c_α δ^α + e(δ). L(δ) is symmetric because c₀, …, c₃ are,
and H(δ) = X(δ) − L(δ) is then symmetric. Since |δ^α| ≤ 1, |H(δ)| ≤ 𝔑 entrywise on all of Δ. Weyl's inequality gives
λ_max(L + H) ≤ λ_max(L) + λ_max(H) ≤ λ_max(L) + ‖H‖, and ‖H‖ ≤ λ_max(𝔑) by (V2). Then (V1). The vertices are used only
for the affine part; the remainder is bounded on the whole cube, not at the vertices. ∎

**(V4).** ‖X(δ)‖ ≤ ‖L(δ)‖ + ‖H(δ)‖ ≤ max_s ‖L(s)‖ + ‖𝔑‖ by (V1) and (V2), and ‖L(s)‖ = λ_max(L(s)ᵀL(s))^(1/2). ∎

**(V5).** Multiplication by s_i = ±1 is exact, so L̃_s is the sum of the four terms c₀, s₁c₁, s₂c₂, s₃c₃ evaluated
left to right, and by E1 (n = 4) |L̃_s − L(s)| ≤ γ₄ (|c₀| + |c₁| + |c₂| + |c₃|) ≤ 8U·(|c₀| + |c₁| + |c₂| + |c₃|), since γ₄ =
4U/(1 − 4U) < 8U. The factor 8U = 2⁻⁵⁰ is exact; S₁ is a sum of depth 3 and 8U·S₁ a product of depth 4 (E2), so
rup(8U·S₁, 4) ≥ 8U(|c₀| + ⋯ + |c₃|). (P-F7b used γ₃ ≤ 4U; the larger constant here costs nothing measurable.) If the c_q
are exactly symmetric, so is every L̃_s, since entry (i, j) and entry (j, i) go through the same operations on the same
operands. ∎

**(V6).** `lam_up(V̂, E)` is computed as follows (P cells at once; n ≥ 2; for n = 1 it is upr(V̂ + E) and the claim is
R3). Let W be any symmetric matrix with |W − V̂| ≤ E.

(a) *A congruence with a near-orthogonal float matrix.* Q is the float eigenvector matrix numpy returns for V̂, columns
reversed so that column 1 belongs to the largest eigenvalue. Nothing about Q is assumed: what follows holds for any
float matrix Q, and (d) measures how far it is from orthogonal. Put Y := fl(V̂Q) and M̂ := fl(QᵀY). Let M := QᵀWQ
(exact, symmetric). By E1 (sums of n products), |Y − V̂Q| ≤ γ_n |V̂||Q| and |M̂ − QᵀY| ≤ γ_n |Q|ᵀ|Y|; and |Qᵀ(W −
V̂)Q| ≤ |Q|ᵀE|Q|. Writing M − M̂ = Qᵀ(W − V̂)Q + Qᵀ(V̂Q − Y) + (QᵀY − M̂),

    |M − M̂| ≤ Err := rup(2nU (|Q|ᵀ|Y| + |Q|ᵀ(|V̂||Q|)) + (|Q|ᵀE)|Q|, 4n + 8),

with γ_n ≤ 2nU (2nU is exact). Depths for E2: |Q|ᵀ|Y| has depth n; |Q|ᵀ(|V̂||Q|) has depth 2n; their sum 2n + 1; the
product with 2nU 2n + 2; (|Q|ᵀE)|Q| depth 2n; the final sum 2n + 3 ≤ 4n + 8. Put Ab := rup(|M̂| + Err, 1) ≥ |M|.

(b) *The 2 × 2 compression.* Split M = [[a₀, bᵀ], [b, C]] with a₀ = M₁₁. Then

    a := upr(M̂₁₁ + Err₁₁) ≥ a₀,
    β := upr(√(rup(Σ_(k≥2) Ab₁ₖ², n + 4))) ≥ ‖b‖                (sum of n − 1 squares: depth n − 1),
    c := max_(j≥2) upr(M̂_jj + rup(Err_jj + Σ_(k≥2, k≠j) Ab_jk, n + 2)) ≥ λ_max(C)   (Gershgorin; depth n − 1),

each step by R3, E2 and monotonicity. For a unit vector x = (ξ, y), xᵀMx = a₀ξ² + 2ξ bᵀy + yᵀCy ≤ aξ² + 2|ξ|β|y| +
c|y|² = zᵀ[[a, β], [β, c]]z with z = (|ξ|, |y|) a unit vector, so λ_max(M) ≤ λ_max([[a, β], [β, c]]) = (a + c)/2 +
√(((a − c)/2)² + β²). cpl.top2 evaluates this as upr(t + r) with t = upr(upr(a + c)·0.5), d = upr(|a − c|)·0.5, r =
upr(√(upr(upr(d²) + upr(β²)))); multiplication by 0.5 is exact (or loses at most 2^−1075, absorbed by the next ETA), and
every other step is R3, so λ' := top2(a, c, β) ≥ λ_max(M). The 2 × 2 compression loses nothing to first order when the
top eigenvalues of V̂ coincide (then β is of the size of Err), which is why the bound stays tight on clusters (selftest
`cluster`).

(c) *How far Q is from orthogonal.* Let G := fl(QᵀQ). If every diagonal entry of G lies in [1/2, 2], the computed G − I
equals the exact G − I (Sterbenz on the diagonal, subtraction of 0 elsewhere). By E1, |G − QᵀQ| ≤ 2nU |Q|ᵀ|Q|.
`eps_up(Q)` returns

    ε := upr(e₁ + e₂),  e₁ := upr(√(rup(Σ_ij (G − I)_ij², n² + 2))),  e₂ := upr(√(rup(Σ_ij (2nU·fl(|Q|ᵀ|Q|))_ij², n² + 2n + 8))),

and +∞ if some G_ii is outside [1/2, 2]. Depths: Σ(G − I)² has depth n²; the entries of 2nU fl(|Q|ᵀ|Q|) have depth
n + 1, their squares 2n + 3, the sum n² + 2n + 2. So e₁ ≥ ‖G − I‖_F and e₂ ≥ ‖2nU|Q|ᵀ|Q|‖_F ≥ ‖G − QᵀQ‖_F (the exact
expression is what E2 bounds), and ε ≥ ‖QᵀQ − I‖_F ≥ ‖QᵀQ − I‖.

(d) *Undoing the congruence.* If ε < 1/2, Q is invertible and (1 − ε)|y|² ≤ |Qy|² ≤ (1 + ε)|y|² for every y. Then
λ_max(W) = max_(y≠0) yᵀMy / yᵀQᵀQy. If λ' ≥ 0: each quotient is either negative or at most λ'|y|²/((1 − ε)|y|²), so
λ_max(W) ≤ λ'/(1 − ε) ≤ λ'(1 + 2ε) (since 1/(1 − ε) ≤ 1 + 2ε for ε ≤ 1/2). If λ' < 0: every numerator is at most λ'|y|²
< 0 and every denominator at most (1 + ε)|y|², so λ_max(W) ≤ λ'/(1 + ε). `unscale_up(λ', ε)` returns

    rup(|λ'|·(1 + 2ε), 3)                       for λ' ≥ 0  (2ε exact, 1 + 2ε depth 1, the product depth 2),
    −(fl(|λ'|·fl(1 − ε))·(1 − 4U)) + ETA         for λ' < 0,

and +∞ unless ε < 1/2 and the result is finite. In the second line fl(1 − ε) ≤ (1 − ε)(1 + U), each product adds at
most a factor (1 + U), and 1 − 4U is a float, so the computed magnitude is at most |λ'|(1 − ε)(1 + U)³(1 − 4U) <
|λ'|(1 − ε) ≤ |λ'|/(1 + ε) (as (1 − ε)(1 + ε) ≤ 1); the negation is exact and adding ETA does not decrease it. So
lam_up(V̂, E) = unscale_up(λ', ε) ≥ λ_max(W). Non-finite inputs give +∞. ∎

**The assembled bounds.**

*sym_vertex(X).* `_parts` takes c_α and ϱ. If they are not exactly symmetric (in cpl's use they are), it replaces c_α by
c′_α := fl(c_α + c_αᵀ)·0.5, which is exactly symmetric, and ϱ by max(ϱ, ϱᵀ); as X(δ) is symmetric, X = (X + Xᵀ)/2 =
Σ c′_α δ^α + e′(δ) with |e′| ≤ max(ϱ, ϱᵀ) + Σ_α |c′_α − (c_α + c_αᵀ)/2| ≤ max(ϱ, ϱᵀ) + rup(Σ_α (2U|c′_α| + ETA), K_C + 2),
K_C the number of coefficients (one rounded addition per coefficient, U|c′|/(1 − U) ≤ 2U|c′|, halving exact up to
2^−1075). That term goes into 𝔑. Then 𝔑̃ := rup(Σ_(|α|≥2) |c′_α| + ϱ′ + extra, K_C + 4) ≥ 𝔑 (a sum of at most K_C + 2
terms), and its symmetric part max(𝔑̃, 𝔑̃ᵀ) ≥ 𝔑. The eight vertex matrices L̃_s are exactly symmetric with |L(s) − L̃_s| ≤
E_V (V5), so lam_up(L̃_s, E_V) ≥ λ_max(L(s)) (V6). perron_up(𝔑̃) := min(rup(max_i Σ_j 𝔑̃_ij, n + 1), lam_up(𝔑̃, 0)) ≥ ρ(𝔑̃)
≥ λ_max(𝔑) by (V2) and (V6) (a row sum of n terms has depth n − 1). The output upr(max_s lam_up(L̃_s, E_V) + perron_up)
bounds the right side of (V3) by R3. +∞ wherever a coefficient or the radius is not finite.

*norm_vertex(X)* (X of shape r × n, no symmetry). G̃_s := fl(L̃_sᵀL̃_s), its upper triangle mirrored to the lower so that it
is exactly symmetric. For any L with |L − L̃_s| ≤ E_V, write L = L̃_s + D, |D| ≤ E_V: LᵀL − L̃_sᵀL̃_s = DᵀL̃_s + L̃_sᵀD +
DᵀD, and |fl(L̃_sᵀL̃_s) − L̃_sᵀL̃_s| ≤ γ_r |L̃_s|ᵀ|L̃_s| ≤ 2rU|L̃_s|ᵀ|L̃_s| (E1; the mirrored entries inherit the bound of the
entry they copy, the exact Gram being symmetric). So |L(s)ᵀL(s) − G̃_s| ≤ E_G := rup(2rU|L̃_s|ᵀ|L̃_s| + E_Vᵀ|L̃_s| +
|L̃_s|ᵀE_V + E_VᵀE_V, 2r + 6) (depth at most r + 4), and lam_up(G̃_s, E_G) ≥ λ_max(L(s)ᵀL(s)) (V6). For the remainder,
fl(𝔑̃ᵀ𝔑̃) rounded up as rup(·, r + 2) (depth r) and symmetrised by the entrywise maximum is ≥ 𝔑ᵀ𝔑 ≥ 0, so its
perron_up bounds λ_max(𝔑ᵀ𝔑) by (V2) monotonicity. The output upr(upr(√max(lv, 0)) + upr(√pr)) bounds the right side of
(V4) by R3.

*opnorm_vertex(X)* applies norm_vertex to X or to Xᵀ (exact), whichever has fewer columns; ‖X‖ = ‖Xᵀ‖.
*gram_vertex(X)* = rup(b², 1) with b = norm_vertex(X) ≥ sup ‖X‖, so it is ≥ sup λ_max(XᵀX). ∎

## 4. Remarks

**Remark 1** (what is lost). The bound exceeds the supremum by the vertex rounding (relative O(U)) and by the second-order
remainder λ_max(𝔑) or ‖𝔑‖, which is O(h²) in the cell's half-width h when the jets are smooth; cpl's own bound loses a
first-order term when the top eigenvalues of the centre matrix are close (the 2 × 2 compression at the centre with the
whole first-order spread in Err). That is P-F7b's comparison, and it is why the default takes the minimum. On SCOPE-P's
D-box of B_2_3 at 2⁻⁷ the excess over the near-point maximum drops from 29.20 % to 0.596 % (selftest `vert`).

**Remark 2** (cpl.unscale, the one rounding step of the frozen cpl I re-derived). cpl.unscale (a0a5a88b, line 355)
computes upr(λ'/max(fl(1 − ε), 1/2)) for λ' ≥ 0. Because fl(1 − ε) can round up, this alone can fall short of
λ'/(1 − ε) by a relative U (the quotient loses at most a factor (1 − U)/(1 + U), upr regains at least (1 + U)). The
shortfall is covered: cpl.qtq_eps adds 4(n + 2)nU to the computed Frobenius norm, while the rounding of fl(QᵀQ) it must
cover is at most ‖2nU|Q|ᵀ|Q|‖_F ≤ 2n²U(1 + ε) (Cauchy–Schwarz on the columns), so cpl's ε exceeds a true bound of
‖QᵀQ − I‖ by at least about 2n²U + 8nU ≥ 2U, and λ'(1 − U)/(1 − ε) ≥ λ'/(1 − ε + 2U) holds whenever that surplus is at
least 2U(1 − ε)/(1 − U). So cpl's bound stands as proved; it leans on a surplus that the paragraph proving it does not
name. unscale_up in cplv does not need the surplus. Recorded, not repaired (cpl is frozen).

**Remark 3** (the negative controls). The selftest breaks one ingredient at a time and requires the bound to fall
below a sampled value of a member of the model: dropping Σ_(|α|≥2)|c_α| (`no_hi`), dropping ϱ (`no_rad`, R-WP-CPF m2),
replacing the vertices by the centre (`centre`), and dropping every rounding term (`no_round`, which fails the exact
rational PSD test on 59 of 90 near-degenerate matrices).
