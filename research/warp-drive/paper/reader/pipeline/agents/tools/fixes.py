import sys
root = sys.argv[1]
F81 = root + '/chapters/81-class-system.md'
F83 = root + '/chapters/83-localised-data.md'
R = []
# Major 1: the lens site, delta := 1/2 (83:447-450)
R.append((F83,
"""where σ is the planar shear of the level sets of u_in in the slices {t = s}. Fix δ := 1/2 and the points p_i of axis 2
in a slice with ρ1(p_i) = 3.4, 3.8, …, 5.8; then δ ≤ ρ1(p_i)/4, and [[lem:class-leaf-differences]], for the background
and the ingoing family, holds near each p_i, with balls 𝔅, 𝔅′ and a constant C common to these points and to
0 ≤ s ≤ t1. Let χ_Z be a G-invariant function of ρ2 equal to 1 for ρ2 ≤ 1/8 and to 0 for ρ2 ≥ 1/4. Then on 𝒟,""",
"""where σ is the planar shear of the level sets of u_in in the slices {t = s}. At the points p of axis 2 in these slices
with 3.39 ≤ ρ1(p) ≤ 5.86, 0 ≤ s ≤ t1, take the radius r_* := 1/2 ≤ ρ1(p)/4 in [[lem:class-leaf-differences]], for the
background and the ingoing family; its number δ_0, its balls and its constants depend only on ρ1(p), r_* and bounds of
the background on the sets 𝒰_(r_*)(p), which are uniform over these points and times. Fix δ ∈ (0, 1/8], at most δ_0 at
all of them, and finitely many such points p_i whose intervals (ρ1(p_i) − δ, ρ1(p_i) + δ) cover [3.39, 5.86]; then
[[lem:class-leaf-differences]] holds near each p_i, with balls 𝔅, 𝔅′ and a constant C common to these points and to
0 ≤ s ≤ t1. Let χ_Z be a G-invariant function of ρ2 equal to 1 for ρ2 ≤ δ/2 and to 0 for ρ2 ≥ δ. Then on 𝒟,"""))
R.append((F83,
"""([[eq:class-shear-leaf]]); so σ[Ŭ](y) = σ(y), and likewise σ[ů] = σ̊. The sets 𝒰_δ(p_i) cover {ρ2 ≤ 1/4} ∩ 𝒟_s, where
3.39 ≤ ρ1 ≤ 5.86, and [[lem:class-leaf-differences]] (b) gives""",
"""([[eq:class-shear-leaf]]); so σ[Ŭ](y) = σ(y), and likewise σ[ů] = σ̊. The sets 𝒰_δ(p_i) cover {ρ2 < δ} ∩ 𝒟_s, where
3.39 ≤ ρ1 ≤ 5.86 and outside which χ_Z = 0, and [[lem:class-leaf-differences]] (b) gives"""))
# minor: Steps 5 and 6 one induction; R_j top-order terms absorbed
R.append((F81,
"""with 3C_2 (1 + C_0) δ_1 + 9C δ_1² ≤ 1/2. By (P), and by induction on j, ‖R_j‖ ≤ C (Ω_j + 𝒩_k(U)) for j ≤ k, the factors
of R_j other than δs, η and ω ∘ Λ_U being bounded in the norms of order j by Step 4 and (Q), and ‖R_j‖ ≤ C_m (Ω_j +
𝒩_k(U)) for k < j ≤ m. By (Q), ‖T^j(ω ∘ Λ_U)‖ ≤ C (Ω_j + 𝒩_k(U) ‖T^j η‖) plus terms bounded by (P) and the derivatives
of η of order below j. With ∂_y η = δs y and Ω_j ≤ C 𝒩_j(U), induction on j gives, on Q̂,""",
"""with 3C_2 (1 + C_0) δ_1 + 9C δ_1² ≤ 1/2. Steps 5 and 6 are one induction on the order: at the order j this step uses
[[eq:class-leaf-elliptic]] at j − 1, and Step 6 at the order n uses this step at orders at most n. The operator bounds
above hold on every disc 𝔻_ρ, ρ ≤ 3δ, so the bounds of this step hold on the set Q̂_(j−1) of Step 6, Q̂_(−1) := Q̂.
In R_j the coefficients a_1, a_2, a_3 carry the derivatives that δs, η and ω ∘ Λ_U do not. A term in which all j fall
on a coefficient has δs, η or ω ∘ Λ_U as a factor without derivatives, at most C 𝒩_k(U) ≤ 2C r″, times at most C (1 +
‖T^j δs‖ + ‖T^j η‖ + ‖T^j(ω ∘ Λ_U)‖), by (Q) for the coefficients; the other terms are covered by (P), whose norms of
order below j are bounded by [[eq:class-leaf-elliptic]] at j − 1 and by Step 4. So ‖R_j‖ ≤ C (Ω_j + 𝒩_k(U)) + C r″
(‖T^j δs‖ + ‖T^j η‖ + ‖T^j(ω ∘ Λ_U)‖) for j ≤ k, and the same with C_m in place of C for k < j ≤ m. By (Q),
‖T^j(ω ∘ Λ_U)‖ ≤ C (Ω_j + 𝒩_k(U) ‖T^j η‖) plus terms bounded by (P) and the derivatives of η of order below j. With
∂_y η = δs y and Ω_j ≤ C 𝒩_j(U), the terms in r″ being absorbed for r″ small, induction on j gives, on Q̂_(j−1),"""))
R.append((F81,
"""and ů, and 𝔅 := {𝒩_k ≤ r″}, with r″ ∈ (0, r′/2] fixed in Steps 4 and 6 below; let 0 < δ ≤ δ_0.""",
"""and ů, and 𝔅 := {𝒩_k ≤ r″}, with r″ ∈ (0, r′/2] fixed in Steps 4, 5 and 6 below; let 0 < δ ≤ δ_0."""))
# minor: eq:class-leaf-compose for omega_g at order n+1 excludes T^(n+1)
R.append((F81,
"""with Jacobian at least 1/2, gives ‖(D^β F) ∘ Λ_U‖ ≤ √2 ‖D^β F‖ on Q_(4δ). With F := ω, and F := ω_g at the order n + 1,
the term in which all of D^α falls on h_U being multiplied by sup |Dω| ≤ C 𝒩_k(U),

    ‖ω ∘ Λ_U‖_n + ‖ω_g ∘ Λ_U‖_(n+1) ≤ C (Ω_n + 𝒩_k(U) (‖η‖_n + ‖∂_y η‖_n)).                      {#eq:class-leaf-compose}""",
"""with Jacobian at least 1/2, gives ‖(D^β F) ∘ Λ_U‖ ≤ √2 ‖D^β F‖ on Q_(4δ). With F := ω, and F := ω_g at the order n + 1,
the term in which all of D^α falls on h_U being multiplied by sup |Dω| ≤ C 𝒩_k(U), and with ‖·‖′_(n+1) the sum of the
norms of the derivatives of order at most n + 1 other than the T^(n+1), for which that term would hold T^(n+1) η,

    ‖ω ∘ Λ_U‖_n + ‖ω_g ∘ Λ_U‖′_(n+1) ≤ C (Ω_n + 𝒩_k(U) (‖η‖_n + ‖∂_y η‖_n)).                     {#eq:class-leaf-compose}"""))
# minor: Step 2 comparison for components of invariant tensors
R.append((F81,
"""ρ1(p)/2. Below, D denotes the derivatives in (z0, y), or in (z, y), and, for a family, also in τ; T denotes ∂_(z0) and,""",
"""ρ1(p)/2. The same holds for each component in the chart x of a G-invariant tensor field: its components in the frame
(∂_z, ρ1⁻¹K1, ∂_(x3), ∂_(x4)) are functions of (ρ1, x3, x4), equal to its components in the chart x at the points of M3,
and they are obtained from those by a change of frame with bounded derivatives of every order where ρ1 ≥ ρ1(p)/2.
Below, D denotes the derivatives in (z0, y), or in (z, y), and, for a family, also in τ; T denotes ∂_(z0) and,"""))
# minor: lem:class-leaf-reference definitions (item 2 widened)
R.append((F81,
"""ρ1(p)/4]; norms and bounds below are taken on 𝒰_(r_*). A *state* is a G-invariant U = (g, p_A, Θ_A, q_A) on 𝒰_(r_*), with
g of class C², p_A and Θ_A of class C¹, g Lorentzian, Σ_τ spacelike for g and p_A(∂_z) ≠ 0 on the axis. Its function
H_L[U] is that defined before [[lem:class-leaf-states]], its *leaves* are the solutions h(·; z0) of
[[eq:class-leaf-volterra]] with H_L(ρ) := H_L[U](h(ρ), ρ) and h(0) = z0, its planar shear σ[U] at a point is
[[eq:class-shear-leaf]] for the leaf
through that point, with |p_A^Σ| in place of |∇_M3 u| and p_A(n) in place of n(u), and for a state V, 𝒩_k^V(U) is
[[eq:class-energy]] with V in place of ů. Let V be a smooth state with |p_V(∂_z)| ≥ c > 0 on the axis near p.""",
"""ρ1(p)/4]; norms and bounds below are taken on 𝒰_(r_*). States, their functions H_L[U], their *leaves* h(·; z0) and their
planar shear σ[U] are those defined before [[lem:class-leaf-states]] for this radius; for a state V, 𝒩_k^V(U) is
[[eq:class-energy]] with V in place of ů. Let V be a smooth state on a neighbourhood of the closure of 𝒰_(r_*) such
that |p_V(∂_z)| ≥ c > 0 on the axis near p."""))
# minor: (o) and (b') lower bounds
R.append((F81,
"""(o) (Foliation.) There are r_V ∈ (0, r_*/2] and C_V, depending only on r_*, c, lower bounds for A3, B3 and det₂ of the
metric γ3 of V and bounds for the C² norms of g_V and the C¹ norms of p_V and Θ_V, such that for |z0 − z(p)| ≤ r_V the""",
"""(o) (Foliation.) There are r_V ∈ (0, r_*/2] and C_V, depending only on r_*, c, lower bounds for A3, B3 and det₂ of the
metric γ3 of V, for −g_V⁻¹(dτ, dτ) and for g_V on TΣ_τ, and bounds for the C² norms of g_V and the C¹ norms of p_V
and Θ_V, such that for |z0 − z(p)| ≤ r_V the"""))
R.append((F81,
"""(b′) (Leaf by leaf.) Let 𝔐 ≥ 1 bound the C³ norms of g and the C¹ norms of p_A and Θ_A of two states U and U′, the
inverses of lower bounds for A3, B3, det₂ of their metrics γ3 and the inverse of a lower bound for |p_A^Σ|, and
let |p_A(∂_z)| ≥ c on the axis for both. There are δ_𝔐 ∈ (0, r_*/16] and C, depending only on r_*, 𝔐 and c, such that for""",
"""(b′) (Leaf by leaf.) Let 𝔐 ≥ 1 bound the C³ norms of g and the C¹ norms of p_A and Θ_A of two states U and U′, the
inverses of lower bounds for A3, B3, det₂ of their metrics γ3, for −g⁻¹(dτ, dτ) and for g on TΣ_τ, and the inverse of
a lower bound for |p_A^Σ|, and let |p_A(∂_z)| ≥ c on the axis for both. There are δ_𝔐 ∈ (0, r_*/16] and C, depending
only on r_*, 𝔐 and c, such that for"""))
R.append((F81,
"""being balls about V and its norm 𝒩_k at most 𝒩_k^V. For U in its ball 𝔅′, decreased if necessary, the C³ norms of g and
the C¹ norms of p_A and Θ_A are within C 𝒩_(k−1)^V(U) of those of V, by Sobolev's embedding ([[thm:std-bh-embedding]])
and k − 1 ≥ 5, and so are |p_A^Σ|, |p_A(∂_z)| and the lower bounds for A3, B3 and det₂; so U has the bounds of (b′) for
2𝔐_V and c/2.""",
"""being balls about V and its norm 𝒩_k at most twice 𝒩_k^V. For U in its ball 𝔅′, decreased if necessary, the C³ norms of
g and the C¹ norms of p_A and Θ_A are within C 𝒩_(k−1)^V(U) of those of V, by Sobolev's embedding
([[thm:std-bh-embedding]]) and k − 1 ≥ 5, and so are |p_A^Σ|, |p_A(∂_z)| and the lower bounds for A3, B3, det₂,
−g⁻¹(dτ, dτ) and g on TΣ_τ; so U has the bounds of (b′) for 2𝔐_V and c/2."""))
# minor: Tier 3 pointer (83:2714-2715)
R.append((F83,
"""p_A(n) in place of Θ, ∇_Σu and n(u), and with the plane Π fixed by p_A. This is how H_L[Θ_A] of
[[lem:class-leaf-differences]] is read: a function of the point, as [[lem:class-volterra]] requires, which for a""",
"""p_A(n) in place of Θ, ∇_Σu and n(u), and with the plane Π fixed by p_A. This is H_L[V] as defined before
[[lem:class-leaf-states]]: a function of the point, as [[lem:class-volterra]] requires, which for a"""))
# nit: 81:1137
R.append((F81,
"""perturbation perturbs. The next section carries the recovery of (b) over to curved metrics.""",
"""perturbation perturbs. The next section carries the recovery of (b) over to curved metrics, for σ in L² and for σ² in
every H^k."""))
for f, old, new in R:
    t = open(f, encoding='utf-8').read()
    n = t.count(old)
    # whole-line check
    ok = n == 1 and (t.find(old) == 0 or t[t.find(old)-1] == '\n') and t[t.find(old)+len(old)] == '\n'
    print(f.split('/')[-1], 'hits', n, 'wholeline', ok, '|', old[:50].replace('\n',' '))
    if n == 1:
        t = t.replace(old, new); open(f, 'w', encoding='utf-8').write(t)
    for x in new.split('\n'):
        if len(x) > 121: print('   LONG', len(x), x[:40])
        import re
        if re.match(r'^(\+ |- |\* |> |#|=|\|)', x): print('   BADSTART', x[:40])
