import json
R = []
def r(a, b): R.append((a, b))

# minor 5: line 9
r("Its function H_L[U] is that of [[lem:class-leaf-differences]], its *leaves*",
  "Its function H_L[U] is that of [[lem:class-leaf-differences]], read with p_A(n) in place of n(u) and the sign of "
  "p_A(∂_z), its *leaves*")

# r_*: the lemma's domain
r("Near a point p of axis 2 with ρ1(p) > 0, on a slice Σ_τ, fix a family A and use the coordinates (z, y) of "
  "[[lem:class-leaf]]. A *state* is a G-invariant U = (g, p_A, Θ_A, q_A) near the orbit of p,",
  "Near a point p of axis 2 with ρ1(p) > 0, on a slice Σ_τ, fix a family A, use the coordinates (z, y) of "
  "[[lem:class-leaf]] and fix r_* ∈ (0, ρ1(p)/4]; norms and bounds below are taken on 𝒰_(r_*). A *state* is a "
  "G-invariant U = (g, p_A, Θ_A, q_A) on 𝒰_(r_*),")

r("(o) (Foliation.) There are r_V ∈ (0, ρ1(p)/4] and C_V, depending only on c, on lower bounds for A3, B3 and det₂ of "
  "the metric γ3 of V and on bounds for the C² norms of g_V and the C¹ norms of p_V and Θ_V near the orbit of p, such that",
  "(o) (Foliation.) There are r_V ∈ (0, r_*/2] and C_V, depending only on r_*, c, lower bounds for A3, B3 and det₂ of "
  "the metric γ3 of V and bounds for the C² norms of g_V and the C¹ norms of p_V and Θ_V, such that")

# (a), (b) statement
r("(a), (b) The conclusions (a) and (b) of [[lem:class-leaf-differences]] hold with ů replaced by V, 𝒩_k by 𝒩_k^V and "
  "δ ≤ r_V/8, the balls 𝔅 and 𝔅′ being balls about V; the balls and C depend only on k, δ, c, r_V and bounds for the "
  "C^(k+2) norms of V near the orbit of p.",
  "(a), (b) The conclusions (a) and (b) of [[lem:class-leaf-differences]] hold with ů replaced by V, 𝒩_k by 𝒩_k^V and "
  "0 < δ ≤ δ_V, the balls 𝔅 and 𝔅′ being balls about V. Here δ_V := min(r_V/8, δ_𝔐), δ_𝔐 the number of (b′) below "
  "for 2𝔐_V in place of 𝔐 and c/2 in place of c, 𝔐_V ≥ 1 a bound for V as in (b′); the balls and C depend only on k, "
  "δ, r_*, c, r_V, 𝔐_V and bounds for the C^(k+2) norms of V.")

r("(b′) (Leaf by leaf.) Let 𝔐 ≥ 1 bound, on 𝒰_(ρ1(p)/4), the C³ norms of g",
  "(b′) (Leaf by leaf.) Let 𝔐 ≥ 1 bound the C³ norms of g")
r("There are δ_𝔐 ∈ (0, ρ1(p)/16] and C, depending only on 𝔐 and c, such that",
  "There are δ_𝔐 ∈ (0, r_*/16] and C, depending only on r_*, 𝔐 and c, such that")

# proof of (o): r_*
r("so |p_V^Σ| ≥ c (sup A3)^(−1/2)/2 on a neighbourhood of the axis whose size depends only on c and the C¹ bounds,",
  "so |p_V^Σ| ≥ c (sup A3)^(−1/2)/2 on a neighbourhood of the axis whose size depends only on c, r_* and the C¹ bounds,")
r("[[lem:class-volterra]] applies at every z0 with |z0 − z(p)| ≤ r_1, r_1 depending only on these bounds,",
  "[[lem:class-volterra]] applies at every z0 with |z0 − z(p)| ≤ r_1, r_1 ≤ r_*/2 depending only on these bounds and "
  "r_*,")
r("Put r_V := min(r0, r_1, 1/(8C_1), 1/C_0, ρ1(p)/4) and C_V := C_0.",
  "Put r_V := min(r0, r_1, 1/(8C_1), 1/C_0, r_*/2) and C_V := C_0; the leaves over [0, r_V] lie in 𝒰_(r_*), as "
  "|h_V − z(p)| ≤ r_V + C_0 r_V²/2 ≤ 3r_V/2.")

# (a), (b) proof
r("(a), (b) The proof of [[lem:class-leaf-differences]] holds with the following changes; it uses no equation satisfied "
  "by ů.",
  "(a) The proof of [[lem:class-leaf-differences]] (a) holds with the following changes; it uses no equation satisfied "
  "by ů.")
r("(v) The balls are about V; the sup norms of the coefficients of L_U on 𝔅′ are bounded by [[lem:sobolev]] and by "
  "step (3) of the proof of [[lem:class-planar-shear]], with sup |∂h| ≤ C r from [[lem:class-volterra]] for U in place "
  "of the bound through −∂_y u/∂_z u. For U ∈ 𝔅′ the leaves of U exist and foliate 𝒰_(r_V/8) by (o) for U, the C² "
  "norms of g and the C¹ norms of p_A, Θ_A being within C 𝒩_(k−1)^V(U) of those of V by [[lem:sobolev]] (k − 4 ≥ 2).",
  "(v) The balls are about V; the sup norms of the coefficients of L_U on 𝔅 are bounded by [[lem:sobolev]] and by "
  "step (3) of the proof of [[lem:class-planar-shear]], with sup |∂h| ≤ C r from [[lem:class-volterra]] for U in place "
  "of the bound through −∂_y u/∂_z u. For U ∈ 𝔅′ the leaves of U exist and foliate 𝒰_(r_V/8) by Steps 1–3 of the "
  "proof of (o) for U, which use only its C² and C¹ bounds, the C³ norms of g and the C¹ norms of p_A, Θ_A being within "
  "C 𝒩_(k−1)^V(U) of those of V by [[lem:sobolev]] (k − 4 ≥ 2); so for 𝔅′ small, U has the bounds of (b′) for 2𝔐_V "
  "and c/2. (vi) The term ‖δh‖_(L²(𝔻_(2δ))) on the right of [[lem:class-interior-regularity]] is bounded by the radial "
  "form: the two leaves have the same axis point, so δh(0) = 0, and the step *One leaf* of the proof of (b′), with "
  "(U, U′) := (U, V), gives |δh(r)| ≤ √2 r ‖F‖_(L²(r dr; [0,2δ])) with |F| ≤ C |U − V| along the leaf of U; the same "
  "bound and [[eq:class-leaf-lipschitz]] control the shift z0^U(x) − z0^V(x) of (iv). (vii) The bounds along the leaves "
  "are integrated over their axis points z0, with the Jacobian ∂_(z0) h_V ∈ [1/2, 3/2] of (iii) and the weight 2π ρ1, "
  "ρ1 ∈ [ρ1(p)/2, 2ρ1(p)], of the L² norms of G-invariant functions, as in the step *All leaves* of the proof of (b′); "
  "this gives the bounds in L²(𝒰_δ), the zero-order terms being at most C ‖U − V‖_(L²(𝒰_(2δ))) ≤ C 𝒩_k^V(U).\n\n"
  "(b) This is (b′) with D := Σ_τ, which contains the leaves through all its points: for U, U′ ∈ 𝔅′ the C³ norms of g "
  "and the C¹ norms of p_A and Θ_A are bounded by the Sobolev inequality of [[lem:sobolev]] at the order k − 4 ≥ 2, and "
  "|p_A^Σ|, |p_A(∂_z)| and the lower bounds for A3, B3 and det₂ are those of V up to a factor 2, by (v); so U and U′ "
  "have the bounds of (b′) for 2𝔐_V and c/2, and δ ≤ δ_V ≤ δ_𝔐. The bound needs the first derivatives of g among the "
  "components of U.")

# minor 2
r("In addition |∂_z G(r, z, q)| ≤ C_3 (r + |q|³) for |q| ≤ δ_p, for G built from either state: G(0, z, q) = −A3 q³/B3 "
  "by the proof of [[lem:class-volterra]], so ∂_z G(0, z, q) = −∂_z(A3/B3) q³, and ∂_r ∂_z G is bounded by the C³ norms "
  "of g and the C¹ norms of p_A, Θ_A. Along a leaf |q| = |h′| ≤ C_0 r, so there |∂_z G| ≤ C_4 r",
  "In addition |∂_z G(r, z, q)| ≤ C_3 (r + |q|³) for |q| ≤ δ_p, for G built from either state: ∂_z G = r ∂_z(H/a_L) − "
  "∂_z E_L, where ∂_z(H/a_L) is bounded by the C² norms of g and the C¹ norms of p_A, Θ_A; E_L(0, z, q) = A3 q³/B3 by "
  "the proof of [[lem:class-volterra]], so ∂_z E_L(0, z, q) = ∂_z(A3/B3) q³; and ∂_r∂_z E_L, which holds derivatives of "
  "the metric of order at most three, is bounded by its C³ norms. Along a leaf |q| = |h′| ≤ C_0 r, so there |∂_z G| ≤ "
  "C_4 r")

# minor 1
r("T_1 ω(r) := r⁻² ∫_0^r ρ² ∫_0^ρ t ω dt dρ,", "T_1 ω(r) := r⁻² ∫_0^r ρ ∫_0^ρ t ω dt dρ,")
r("so |T_1 ω(r)| ≤ (r²/(3√2)) ‖ω‖ and ‖T_1 ω‖ ≤ R³ ‖ω‖. With C_4 (R/2 + R³) ≤ 1/2,",
  "so |T_1 ω(r)| ≤ (r/(3√2)) ‖ω‖ and ‖T_1 ω‖ ≤ R² ‖ω‖. With C_4 (R/2 + R²) ≤ 1/2,")
r("Let δ_𝔐 := min(R_0/2, r_V/8, 1/(3C_0), ρ1(p)/16) with C_4 (R_0/2 + R_0³) ≤ 1/2,",
  "Let δ_𝔐 := min(R_0/2, r_V/8, 1/(3C_0)) with C_4 (R_0/2 + R_0²) ≤ 1/2,")

# nit 2
r("K_Σ(e2, e2)) with σ_L = ½ H_L − k_φ,",
  "K_Σ(e2, e2)) for p_A(∂_z) > 0, and with the factor −1 on the first term otherwise, where σ_L = ½ H_L − k_φ,")

json.dump(R, open('rA.json', 'w', encoding='utf-8'), ensure_ascii=False)
