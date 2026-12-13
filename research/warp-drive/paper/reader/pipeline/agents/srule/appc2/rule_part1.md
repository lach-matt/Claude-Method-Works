### The rule {#sec:appc-rule}

This section defines, for a case, the integers p and z_abk of [[def:appc-approximant]]. The definition is a finite
sequence of operations on integers in which every operation, its rounding and its order are stated, so that its result
does not depend on how it is carried out. The rule follows the characteristic initial value problem of
[[def:tl5-problem]] cell by cell; how close its output is to the solution plays no part in the definition, since
[[sec:appc-certification]] bounds the residual of whatever the rule gives.

#### The arithmetic {#sec:appc-arith}

**Definition {#def:appc-arith}** (The arithmetic of the rule.) Put B := 320 and 𝔽 := 2^(−B) ℤ, the multiples of 2^(−B).
For a real number y let ⌊y⌋_B := 2^(−B) ⌊2^B y⌋, the largest element of 𝔽 not exceeding y, and ⌊y⌋ the largest integer
not exceeding y. A rational number q written in the rule stands for ⌊q⌋_B. For x, y ∈ 𝔽, an integer n ≠ 0 and finite
families a = (a_l), g = (g_l) in 𝔽 of equal length, the rule uses:

    x + y, x − y, n x   (exact),       x ⊙ y := ⌊x y⌋_B,       x ⊘ y := ⌊x/y⌋_B  (y ≠ 0),       x ⊘ n := ⌊x/n⌋_B,
    √x := ⌊√x⌋_B  (x ≥ 0),       ⟨a, g⟩ := ⌊Σ_l a_l g_l⌋_B.                                            {#eq:appc-arith}

In ⟨a, g⟩ the sum is formed exactly and rounded once, so it does not depend on the order of summation. For a matrix
A = (A_rl) with entries in 𝔽 and a family g = (g_(…l…)) with one index l of the same range, A ⋆_l g denotes the family
whose entry with r in place of l is ⟨(A_rl)_l, (g_(…l…))_l⟩. In an expression ⊙ and ⊘ bind equally and more strongly
than + and −, and they are applied from the left: x ⊙ y ⊙ z := (x ⊙ y) ⊙ z and x ⊘ y ⊙ z := (x ⊘ y) ⊙ z. A product
n y with an integer n written before a bracket or a symbol, such as 4 (e₃ ⊙ G) or 2q, is the exact integer multiple. A
minus sign before a single symbol negates it, and −(…) negates the value of the bracket; both are exact. Every other
grouping is shown by brackets.

Negative values are rounded down, not toward zero: ⌊−1/3⌋_B = −⌊1/3⌋_B − 2^(−B).

#### Elementary functions and constants {#sec:appc-functions}

**Definition {#def:appc-functions}** (Elementary functions.) For y ∈ 𝔽:

(a) exp y. Let k ≥ 0 be the least integer with 8|y| ≤ 2^k and z := y ⊘ 2^k. Put E₄₅ := 1 and E_(n−1) := 1 + (z ⊙ E_n) ⊘ n
for n = 45, 44, …, 1; then exp y is the result of k squarings E ↦ E ⊙ E applied to E₀.

(b) sin y and cos y. With k and z as in (a) and u := z ⊙ z, put S₂₂ := 1, S_(j−1) := 1 − (u ⊙ S_j) ⊘ (2j(2j + 1)), and
C₂₂ := 1, C_(j−1) := 1 − (u ⊙ C_j) ⊘ ((2j − 1)2j), for j = 22, 21, …, 1, and (s, c) := (z ⊙ S₀, C₀). Then k times
(s, c) := (2 (s ⊙ c), c ⊙ c − s ⊙ s), both components formed from the previous pair; sin y := s and cos y := c.

(c) log y, for y > 0. Let m be the integer with 2^m ≤ y < 2^(m+1), and w := y ⊘ 2^m (for m ≤ 0 the exact product
2^(−m) y). If w ≥ 3/2, replace w by w ⊘ 2 and m by m + 1. Put t := (w − 1) ⊘ (w + 1), u := t ⊙ t, P₇₀ := 1/141 and
P_j := 1/(2j + 1) + u ⊙ P_(j+1) for j = 69, 68, …, 0. Then log y := m L̂₂ + 2 (t ⊙ P₀), with

    L̂₂ := 2 Σ_(j=0)^(110) ⌊1/((2j + 1) 3^(2j+1))⌋_B.

(d) π̂ := 16 A₅ − 4 A₂₃₉ with A_q := Σ_(j=0)^(J_q) (−1)^j ⌊1/((2j + 1) q^(2j+1))⌋_B, J₅ := 70 and J₂₃₉ := 20.

(e) For integers n ≥ 1 and 0 ≤ j < 2n put ĉ(0, n) := 1, ĉ(n, n) := −1, ĉ(j, n) := cos((j π̂) ⊘ n) for 0 < j < n and
ĉ(j, n) := ĉ(2n − j, n) for n < j < 2n; for other integers j, ĉ(j, n) := ĉ(j′, n) with 0 ≤ j′ < 2n and j′ ≡ j
(mod 2n). It stands for cos(πj/n).

(f) sinh y := (exp y − exp(−y)) ⊘ 2 and cosh y := (exp y + exp(−y)) ⊘ 2.

(g) The constants â := 1/500 (that is, ⌊1/500⌋_B), ξ̂₀ := −log(4500 + √20250001), which stands for −arsinh 4500, and
λ̂ := 1 at the first seed and λ̂ := √(1/10) at the second (that is, √(⌊1/10⌋_B)).

The accuracy of these functions plays no part in the definition.

#### Nodes and matrices {#sec:appc-nodes}

**Definition {#def:appc-nodes}** (Nodes and matrices.) For an integer p ≥ 1 the Lobatto nodes of degree p are
τ^L_j := −ĉ(j, p), and the Radau nodes of degree p are τ^R_j := ĉ(2(p − j), 2p + 1), for j = 0, 1, …, p; both families
increase with j, τ^L_0 = −1, τ^L_p = τ^R_p = 1, and the Radau nodes do not contain −1. For the integer M of the case the
angular nodes are x_k := ĉ(k, M), k = 0, 1, …, M; they decrease, x₀ = 1 and x_M = −1.

For a family τ₀, …, τ_p of distinct elements of 𝔽 let ℓ_j(τ) := Π_(i≠j) (τ − τ_i)/(τ_j − τ_i) be its Lagrange basis.
Its matrices have the entries below; each entry is ⌊e⌋_B of the exact rational number e shown, which the rational
nodes determine:

    Q_ij := ∫_(−1)^(τ_i) ℓ_j(s) ds,     D_ij := ℓ′_j(τ_i),     (QQ)_ij := ⟨(Q_il)_l, (Q_lj)_l⟩,      {#eq:appc-matrices}

the last formed from the rounded entries of Q by [[eq:appc-arith]]. For the Radau family put σ_i := (τ_i + 1)/2 and
λ_j(σ) := ℓ_j(2σ − 1), and

    W_ij := σ_i^(−4) ∫_0^(σ_i) s³ λ_j(s) ds,       V_ij := σ_i^(−4) ∫_0^(σ_i) (σ_i − s) s² λ_j(s) ds.

For the angular family put D¹_kl := ℓ′_l(x_k) and D²_kl := ℓ″_l(x_k). For a point τ ∈ 𝔽, ℓ_j(τ) also denotes ⌊ℓ_j(τ)⌋_B;
where τ is a node τ_i this is 1 for j = i and 0 otherwise. Finally, for an integer N ≥ 1, with ω₀ = ω_N := 1/2 and
ω_n := 1 for 0 < n < N,

    Ĉ^N_na := ⌊2 ω_n ω_a ĉ(n(N − a), N)/N⌋_B,       Ĉ^(x,M)_nk := ⌊2 ω_n ω_k ĉ(nk, M)/M⌋_B   (0 ≤ n, a, k ≤ N or M).

They map values at increasing nodes −ĉ(a, N) and at the angular nodes to Chebyshev coefficients (the discrete cosine
transform of the first kind).

#### The seed at a point {#sec:appc-rule-seed}

**Definition {#def:appc-rule-seed}** (The seed at a point.) For (ξ, v) ∈ 𝔽² put u₁ := â ⊙ sinh ξ, u := u₁ − 1 and

    H := v − 2u + log(u₁ ⊘ (u₁ − 2)).

Let r₀ := 1 + 2^(−32) and r₁ := max(H, 0) ⊘ 2 + 3, and repeat eighty times: q := (r₀ + r₁) ⊘ 2; if
2q + log((q − 1) ⊘ (q + 1)) < H then r₀ := q, otherwise r₁ := q. Then put R := r₀ and repeat six times

    R := R − (2R + log((R − 1) ⊘ (R + 1)) − H) ⊘ (2 + 2 ⊘ (R ⊙ R − 1)).

With f := 1 − 1 ⊘ (R ⊙ R) and g := 1 − 1 ⊘ (u ⊙ u), the seed's values at the point are

    R_s := R,   ∂_vR_s := f ⊘ 2,   ∂_uR_s := −(f ⊘ g),   Ω_s² := f ⊘ (2g),   ∂_vW_s := 1 ⊘ (2 (R ⊙ R ⊙ R)),
    and   u_ξ := â ⊙ cosh ξ.                                                                     {#eq:appc-rule-seed}

These stand for the seed's R, its derivatives and Ω² of [[lem:tl5-seed]] and [[eq:appc-seed-jets]], and for du/dξ.

#### The grid {#sec:appc-grid}

**Definition {#def:appc-grid}** (The grid of cells.) Let n_c, n_r, p_ξ, p_v and the segments be the parameters of the
case ([[sec:appc-parameters]]), and ξ_e and v_e the largest right ends of the ξ-boxes and the v-boxes of its layout
([[def:appc-layouts]]). The breakpoints are

    ξ^(i) := ξ̂₀ + (i (ξ_e − ξ̂₀)) ⊘ n_c  (0 ≤ i ≤ n_c),       v^(j) := 1/2 + (j (v_e − 1/2)) ⊘ n_r  (0 ≤ j ≤ n_r),

and cell (i, j), 0 ≤ i < n_c, 0 ≤ j < n_r, is [ξ^(i), ξ^(i+1)] × [v^(j), v^(j+1)]. A segment is a set of consecutive
columns i; each segment has its own angular degree M and iteration counts N_o, N_i, and a cell takes those of its
segment. In cell (i, j) put h_ξ := (ξ^(i+1) − ξ^(i)) ⊘ 2 and h_v := (v^(j+1) − v^(j)) ⊘ 2, and let its nodes be

    ξ_a := ξ^(i) + h_ξ ⊙ (τ^L_a + 1)  (0 ≤ a ≤ p_ξ),       v_b := v^(j) + h_v ⊙ (τ_b + 1)  (0 ≤ b ≤ p_v),

and x_k (0 ≤ k ≤ M), where τ^L are the Lobatto nodes of degree p_ξ, and τ_b := τ^R_b, the Radau nodes of degree p_v, in
row j = 0 and τ_b := τ^L_b, the Lobatto nodes of degree p_v, in rows j ≥ 1. At each v-node put ε := v_b − 1/2,
e₂ := ε ⊙ ε, e₃ := e₂ ⊙ ε and e₄ := e₃ ⊙ ε, and in rows j ≥ 1 also η := v^(j) − 1/2 and η₄ := η ⊙ η ⊙ η ⊙ η. The
cell's matrices are Q_ξ and D_ξ of the Lobatto family of degree p_ξ; Q_v and D_v of its v-family (Radau in row 0,
Lobatto otherwise); W and V of the Radau family (row 0) and QQ_v of the Lobatto family (rows j ≥ 1), all of degree p_v;
and D¹, D² of the angular family of its M.

The seed's values of [[def:appc-rule-seed]] are taken at each node (ξ_a, v_b) of each cell.

#### The data on N₁ {#sec:appc-rule-data}

**Definition {#def:appc-rule-data}** (The data on the cone u = −10.) In each row j, at each v-node v_b of that row and
each angular node x_k of the first segment, let r, ∂_vW_s be the seed's values R_s, ∂_vW_s at (ξ̂₀, v_b), put
ε, e₂, e₃, e₄ as in [[def:appc-grid]], x := x_k, and

    z := (π̂ ⊙ ε) ⊘ 3,   q₁ := (π̂ ⊘ 3) ⊙ (sin z ⊘ z),   q₂ := q₁ ⊙ q₁,   q₃ := q₂ ⊙ q₁,   q₄ := q₂ ⊙ q₂,
    θ := v_b ⊘ λ̂,   h := √(2 ⊘ (1 + x ⊙ x)),   κ := ((h ⊙ λ̂) ⊘ 2) ⊙ (1 ⊘ (r ⊙ √r)),   f_r := 1 − 1 ⊘ (r ⊙ r),
    G_m := κ ⊙ q₄ ⊙ cos θ,      G_n := κ ⊙ q₄ ⊙ sin θ,
    α₁ := −(((3 f_r) ⊘ 4) ⊘ r ⊙ ε ⊙ q₄),   α₂ := ((4π̂) ⊘ 3) ⊙ q₃ ⊙ cos z,   α₃ := (ε ⊙ q₄) ⊘ λ̂,
    m₃ := κ ⊙ ((α₁ + α₂) ⊙ cos θ − α₃ ⊙ sin θ),      n₃ := κ ⊙ ((α₁ + α₂) ⊙ sin θ + α₃ ⊙ cos θ),
    P₃ := ((2(1 + x)) ⊙ m₃ − (1 − x) ⊙ n₃) ⊘ 3,      Q₃ := ((2(1 − x)) ⊙ n₃ − (1 + x) ⊙ m₃) ⊘ 3,
    σ₆ := P₃ ⊙ P₃ + Q₃ ⊙ Q₃ + (P₃ + Q₃) ⊙ (P₃ + Q₃).                                             {#eq:appc-rule-cone}

(Here ε > 0, since the Radau nodes exclude −1, so z ≠ 0.) In exact arithmetic G_m and G_n are m and n of [[eq:cone-data]]
divided by (v − 1/2)⁴, with env(v) = sin⁴(π(v − 1/2)/3) for every v (also beyond 7/2), and m₃, n₃ are ∂_v m and ∂_v n
divided by (v − 1/2)³; σ₆ (v − 1/2)⁶ is the shear |∂_vP|² + |∂_vQ|² + |∂_v(P + Q)|² of the data. The function G_R of the
row is defined by N_Ray sweeps of the Raychaudhuri equation: starting from

    G_R := 0  (j = 0),       G_R := (η₄ ⊙ Γ_k + (v_b − v^(j)) ⊙ Υ_k) ⊘ e₄  (j ≥ 1),

each sweep forms g := (D_v ⋆_b G_R) ⊙ (1 ⊘ h_v), Δ := 4 (e₃ ⊙ G_R) + e₄ ⊙ g, R_t := r + e₄ ⊙ G_R and

    ρ := 2 (∂_vW_s ⊙ Δ) − (R_t ⊙ σ₆ ⊙ e₄ ⊙ e₂) ⊘ 3,                                                {#eq:appc-rule-ray}

and replaces G_R by V ⋆_b (ρ ⊙ (1 ⊘ e₂)) in row 0 and by (η₄ ⊙ Γ_k + (v_b − v^(j)) ⊙ Υ_k + (h_v ⊙ h_v) ⊙ (QQ_v ⋆_b ρ))
⊘ e₄ in rows j ≥ 1. After the last sweep, with ρ that of the last sweep, the row passes to row j + 1 the values
Γ_k := G_R at b = p_v and Υ_k := Υ′_k + h_v ⊙ ⟨((Q_v)_(p_v b))_b, (ρ_(bk))_b⟩, where Υ′_k is the value Υ_k that the
row received from row j − 1 (Υ′_k := 0 in row 0). The left edge of the cells (0, j) is
(G^R, G^m, G^n, G^W) := (G_R, G_m, G_n, 0) at the nodes (v_b, x_k): W equals the seed's on the cone.

In exact arithmetic the sweep is the Picard iteration of ∂_v² D_R = 2 ∂_vW_s ∂_v D_R − (R_s + D_R) σ₆ (v − 1/2)⁶/3 for
D_R := R − R_s = (v − 1/2)⁴ G_R along the row, the equation of [[eq:cone-raychaudhuri]].

