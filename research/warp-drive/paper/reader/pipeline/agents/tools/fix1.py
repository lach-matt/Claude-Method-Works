import re,sys
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-CIVP3.md'
src=open(p,encoding='utf-8').read()
body,sep,tail=src.partition('\n### Placement')
blocks=body.split('\n\n')
def isprose(b):
    ls=b.split('\n')
    return not(any(l.startswith('    ') for l in ls) or any(l.startswith('#') for l in ls) or not b.strip())
norm=[(' '.join(l.strip() for l in b.split('\n')) if isprose(b) else b) for b in blocks]
T='\n\n'.join(norm)
R=[]
def r(o,n): R.append((o,n))
# minor 2
r("axes* if the field of symmetric forms [[eq:loc-double-null]] that they define at the points of D × S³ off the axes extends to a smooth field on D × S³.",
  "axes* if the field of symmetric forms [[eq:loc-double-null]] that they define at the points of D × S³ off the axes extends to a smooth field of Lorentzian forms on D × S³.")
# nit 12
r("transported. By (b) and (c) the solution on Q1′ × S³ depends only on the data on the two edges of Q1′;",
  "transported. Decreasing ε_0 so that Cε_0 ≤ ε_2, by (b) and (c) the solution on Q1′ × S³ depends only on the data on the two edges of Q1′;")
# nit 14
r("(b) Let ln Ω, a smooth family γ̂ of G-invariant Riemannian metrics on S³ with dvol_γ̂ = dvol_1, and q_in ≥ 0 be given",
  "(b) Let ln Ω, a smooth family γ̂ of G-invariant Riemannian metrics on S³ with dvol_γ̂ = dvol_1, and q_in, of either sign, be given")
# minor 3a
r("through the axes on N_o and N_i, in the normalised gauge, of size at most Cε in C^(m_0); ε_0 and C depend only on k,",
  "through the axes on N_o and N_i, in the normalised gauge, of size at most Cε in C^(m_0) and equal to the background's at the points of every G-invariant open set of S³ at which the given data are; ε_0 and C depend only on k,")
# minor 3b
r("and b is at most Cε in C^(p−3) = C^(m_0). The extended functions satisfy (i) and (ii) of [[def:loc-cone-data]]",
  "and b is at most Cε in C^(p−3) = C^(m_0). At the points of a G-invariant open set of S³ at which the given data are the background's, every v-derivative of f − f̊ at v = v_1 vanishes, so f̃ = f̊ there, γ̃ is not changed by its renormalisation, and the equations of (b) have the background's coefficients and initial values there, so that their solutions are the background's. The extended functions satisfy (i) and (ii) of [[def:loc-cone-data]]")
# nit 15
r("(the terms in ∂_v²δX enter E(L̲, ∂_v) only, through ∂_v²δg_uu and ∂_v²δg_ua, with no further derivative)",
  "(the terms in ∂_v²δX cancel: they enter E(L̲, ∂_v) only, through ∂_v²(δg_uu + 2b^a δg_ua + b^a b^b δg_ab) = 0)")
# minor 4a
r("with 𝔪 linear, with smooth G-invariant coefficients, its first two components free of ∇̊Z. So 𝔏(Z) = 0 is a linear",
  "with 𝔪 linear, with smooth G-invariant coefficients, its first two components free of ∇̊Z and of Z_b, since off the axes these two components of 𝐄 hold no u-derivative of b ((Ψ1) of the proof of [[lem:loc-cone-jets]]) and their coefficients are continuous. So 𝔏(Z) = 0 is a linear")
# minor 4b
r("is −(4Ω²)⁻¹ γ(L̲Z_b, ·) plus terms without derivatives of Z, the others being",
  "is −(4Ω²)⁻¹ γ(L̲Z_b, ·) plus terms in Z_b without derivatives, by (Ψ3) of the proof of [[lem:loc-cone-jets]] and continuity, the others being")
# nit 13
r("and Lorentzian when γ̂ := γ_e + Δ_γ is positive definite and Ω̂ > 0, which holds when ‖Δ‖_(C⁰) is small.",
  "and Lorentzian when its metric γ_e + Δ_γ on the spheres is positive definite, which holds when ‖Δ‖_(C⁰) is small.")
# minor 1
r("axis, and σ_A[V] at a point is 2|p_A^Σ| σ_L − p_A(n)(K_Σ(e_r, e_r) − K_Σ(e_2, e_2)) for the leaf through it, σ_L of [[eq:class-leaf-volterra]] and e_r the unit tangent",
  "axis, and σ_A[V] at a point is ±2|p_A^Σ| σ_L − p_A(n)(K_Σ(e_r, e_r) − K_Σ(e_2, e_2)) for the leaf through it, the sign that of p_A(∂_z), σ_L of [[eq:class-leaf-volterra]], taken for the normal ν of [[lem:class-leaf]] (b), and e_r the unit tangent")
# nit 19
r("for ů at a point p of axis 2 with ρ1(p) > 0, δ decreased so that 8C_Lδ ≤ 1 and the A-leaves of",
  "for ů at a point p of axis 2 with ρ1(p) > 0, δ decreased, depending only on 𝔅′ and the chart, so that 8C_Lδ ≤ 1, that ξ ∈ [1/2, 2] in step (1) of the proof, and that the A-leaves of")
# nit 10
r("These constants hold the C¹ norms of H_L[V], which hold p_A, Θ_A and first derivatives of the metric, and the C² norms of γ3,",
  "These constants hold the C¹ norms of H_L[V], which hold first derivatives of p_A and Θ_A and second derivatives of the metric, and the C² norms of γ3,")
# nit 11
r("The map 𝒯 of that proof is C¹ in (p, z0) and a contraction uniformly in z0, so z0 ↦ h_V(z0, ·) is C¹, and w := ∂_(z0)h_V solves r ∂_r w(r) = ∫_0^r (∂_zG_V w + ∂_pG_V ∂_r w) dρ with w(0) = 1. So |∂_r w| ≤ C r sup |w| on [0, 2δ] and |w − 1| ≤ C δ² sup |w|, and after decreasing δ, w ∈ [1/2, 2] and |∂_(z0) q_V| = |∂_r w|/r ≤ C.",
  "The map 𝒯 of that proof is C¹ in (p, z0) and a contraction uniformly in z0, and the equation is regular for r > 0, so z0 ↦ h_V(z0, ·) is C¹ on [0, 2δ], and ξ := ∂_(z0)h_V solves r ∂_r ξ(r) = ∫_0^r (∂_zG_V ξ + ∂_pG_V ∂_r ξ) dρ with ξ(0) = 1. So |∂_r ξ| ≤ C r sup |ξ| on [0, 2δ] and |ξ − 1| ≤ C δ² sup |ξ|, and after decreasing δ, ξ ∈ [1/2, 2] and |∂_(z0) q_V| = |∂_r ξ|/r ≤ C.")
# nit 5 display
r("    |σ_A[U](x) − σ_A[U′](x)| ≤ C (|U − U′|(x) + |Δq(r)| + |q_(U′)(z0, r) − q_(U′)(z0′, r)|) ≤ C (|U − U′|(x) + |Δq(r)| +\n    |Δh(r)|).",
  "    |σ_A[U](x) − σ_A[U′](x)| ≤ C (|U − U′|(x) + |Δq(r)| + |q_(U′)(z0, r) − q_(U′)(z0′, r)|)\n                             ≤ C (|U − U′|(x) + |Δq(r)| + |Δh(r)|).")
# nit 7
r("for s > τ_c it meets both,","for τ_c < s ≤ s* + 1 it meets both,")
# nit 1
r("take Δ of [[lem:loc-axis-jets]] (c) with δ_e := δ_c/8, so that Δ vanishes near Σ_init,",
  "take Δ of [[lem:loc-axis-jets]] (c) with δ_e := δ_c/8, extended by 0 to Q^♯, smoothly, as it vanishes outside {|u| ≤ 2δ_e} ∪ {|v| ≤ 2δ_e} and 2δ_e < δ_1, so that Δ vanishes near Σ_init,")
# nit 20
r("as in step (6) of the proof of [[lem:loc-lens-dependence]]","as in step (4) of the proof of [[lem:loc-lens-dependence]]")
# nit 2
r("Put Φ(τ, Z) := χ (F_0(x, 𝐔) − A^μ(x, 𝐔̊ + ϒ(Z)) ∂_μ𝐔̊) + F̃.",
  "Put Φ(τ, Z) := χ (F_0(x, 𝐔) − A^μ(x, 𝐔̊ + ϒ(Z)) ∂_μ𝐔̊) + (1 − χ) B_♭Z + F̃, with F_0(x, 𝐔) the right side of the first-order form of 𝒜^ax, its local terms evaluated at 𝐔̊ + ϒ(Z) and its term in σ_A at 𝐔.")
# nit 9
r("For ε ≤ η_ρ ρ/(2C_2) the continuation of [[thm:class-kato]] (a) gives τ_m > s*.",
  "For ε ≤ η_ρ ρ/(2C_2) the continuation of [[thm:class-kato]] (a) extends the solution to [τ_init, s*].")
# nit 8
r("the degree argument there gives Ψ(𝔗(s*)) ⊃ Q1","the contraction argument there gives Ψ(𝔗(s*)) ⊃ Q1")
# nit 3 + Major 1
r("constants of [[lem:class-leaf-differences]] and [[lem:loc-axis-shear]] for ů := U_1 in this chart, uniform near the points",
  "constants of [[lem:class-leaf-differences]] and [[lem:loc-axis-shear]] for ů := U_1 in this chart (their proofs use of ů only that it is a smooth G-invariant state whose p_A are minus the differentials of null phases and whose Θ_A are div P_A, which U_1 is on 𝒪), uniform near the points")
M_old_start="U_2 − U_1 is smooth and vanishes with all derivatives on R′ ∩ {t ≤ t*}, on the past faces by hypothesis;"
M_old_end="for ϵ′ small it lies in 𝒩_(θ/2) ⊂ 𝒪, so U_2 solves"
M_new=("U_2 − U_1 is smooth and vanishes with all derivatives on 𝒦 := R′ ∩ {t ≤ t*}, on the past faces by hypothesis. For θ ∈ "
"(0, 1] let 𝒩_θ be the set of the points of 𝒪 whose coordinates (ũ, ṽ) lie within θ of those of a point of 𝒦. 𝒦 is convex "
"in (ũ, ṽ), so for θ small each point of 𝒩_θ is joined to its nearest point of 𝒦, with the same ω̃, by a segment in 𝒩_θ ⊂ "
"𝒪, and Taylor's formula along it bounds the derivatives of order at most k of U_2 − U_1 on 𝒩_θ by Cθ^(k+1), C not "
"depending on θ. Let χ_θ be a G-invariant cut-off equal to 1 on 𝒩_(θ/2) and supported in 𝒩_θ, whose derivatives of order "
"j are at most Cθ^(−j), and W := U_1 + χ_θ (U_2 − U_1); by Leibniz's rule the derivatives of order at most k of W − U_1 "
"are at most Cθ, so for θ small W ∈ 𝔅′ on the slices. Let s ∈ [t*, t* + θ/8] and let x ∈ O_s lie near an axis. R′ is "
"star-shaped about (0, 0) in (ũ, ṽ), and the point (t*/s)(ũ, ṽ)(x) lies in 𝒦 within √2 (s − t*) of (ũ, ṽ)(x); so O_s ⊂ "
"𝒩_(θ/4), and the arc of the leaf of U_1 through x lies in 𝒩_(θ/4), O_s being a union of its leaves. While the arc of the "
"leaf of W through x stays in 𝒩_(θ/2), where W = U_2, it lies within Cθ² of that one in C¹, U_2 − U_1 being at most Cθ² "
"in C¹ there; for θ small, Cθ² < θ/4, so it stays in 𝒩_(θ/2), and by the uniqueness in [[lem:class-volterra]] it is the "
"arc of the leaf of U_2, and σ_A[W] = σ_A[U_2] on O_s. Likewise the level set through x, in O_s, of the phase of family A "
"of U_2, whose differential is within Cθ² of that of U_1 on 𝒩_θ, is from the axis to x a graph within Cθ² in C¹ of the "
"sphere through x, which lies in 𝒩_(θ/4); for θ small it lies in 𝒩_(θ/2) ⊂ 𝒪, so U_2 solves")
# nit 6
r("a wave map, now in the chart","a wave map, here in the chart")
# nit 4
r("ln((u + δ′)(v + δ′)), and 𝒲 := 𝔗(s*) ∩ {α ≥ ι, ϑ ≤ α}; τ_1 is smooth on F. Its lateral boundary",
  "ln((u + δ′)(v + δ′)), and 𝒲 := 𝔗(s*) ∩ {α ≥ ι, ϑ ≤ α}; τ_1 is smooth on F. In the (u, v)-plane {τ ≤ s} and {α ≥ ι} are the sets below the graphs of decreasing smooth functions of u, so every 𝒲 ∩ {τ ≤ s} lies below the graph of their minimum, a Lipschitz function, and is a Lipschitz domain, as [[lem:loc-axis-energy]] needs, also where the face {α = ι} touches a slice, as it does at the points of Q1 with u = v. Its lateral boundary")
# energy lemma: no transversality
r("[[lem:loc-cone-energy]] holds in every chart (t, x) whose slices are spacelike for the systems concerned, with t in place of τ, and with 𝐀^μ ∂_μ z = Mz + 𝔫 in place of 𝐀^μ ∂_μ z = Mz,",
  "[[lem:loc-cone-energy]] holds in every chart (t, x) whose slices are spacelike for the systems concerned, with t in place of τ, without the condition that the pieces of B_1 meet the slices transversally, and with 𝐀^μ ∂_μ z = Mz + 𝔫 in place of 𝐀^μ ∂_μ z = Mz,")
r("*Proof.* In the proof of [[lem:loc-cone-energy]], ∂_μ V^μ gains the term 2⟨𝔫, z⟩,",
  "*Proof.* The proof of [[lem:loc-cone-energy]] uses of the boundary only that every 𝒟_s is a Lipschitz domain, for the divergence theorem. In it ∂_μ V^μ gains the term 2⟨𝔫, z⟩,")
# minor 5
r("the constraints of [[lem:loc-axis-constraints]] (b) need only Y > 0. Smallness enters in three places: Û must lie in the ball 𝔅′ about Ů, through ‖Δ‖_(C^(k+3)) ≤ Cε ([[lem:loc-axis-jets]] (c)); the solution must stay, over the whole interval [τ_init, s*], in the ball 𝒟_ρ about the background in H^k on which the term in σ_A is defined, which the bound of [[lem:loc-axis-system]] (e) gives ([[lem:loc-axis-cauchy]]); and the extension of the data beyond u_1 and v_1 must keep Y positive ([[lem:loc-axis-constraints]] (c)), as must the constraints in [[cor:loc-axis-cones]]. The radius ρ,",
  "the constraints of [[lem:loc-axis-constraints]] (b) need only Y > 0. In the existence proof smallness enters in four places: Û must lie in the ball 𝔅′ about Ů, through ‖Δ‖_(C^(k+3)) ≤ Cε ([[lem:loc-axis-jets]] (c)); the solution must stay, over the whole interval [τ_init, s*], in the ball 𝒟_ρ about the background in H^k on which the term in σ_A is defined, which the bound of [[lem:loc-axis-system]] (e) gives ([[lem:loc-axis-cauchy]]); Ψ of [[lem:loc-axis-gauge]] must be close enough to the identity for its image to contain Q1 × S³; and the extension of the data beyond u_1 and v_1 must keep Y positive ([[lem:loc-axis-constraints]] (c)), as must the constraints in [[cor:loc-axis-cones]]. The uniqueness of [[lem:loc-axis-unique]] needs ε and ε_2 small for its wave map. The radius ρ,")
for o,n in R:
    c=T.count(o)
    if c!=1: sys.exit('count %d for: %s'%(c,o[:80]))
    T=T.replace(o,n)
a=T.index(M_old_start); b=T.index(M_old_end)+len(M_old_end)
assert T.count(M_old_start)==1 and T.count(M_old_end)==1 and a<b
T=T[:a]+M_new+T[b:]
assert 'ϵ′' not in T, 'epsilon prime left'
open(p,'w',encoding='utf-8').write(T+sep+tail)
print('ok')
