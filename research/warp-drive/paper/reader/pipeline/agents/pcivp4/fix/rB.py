import json
R = []
def r(a, b): R.append((a, b))

r("and those of [[pending:tier3-section]] take data near the background's.",
  "and those of [[sec:loc-axis]] take data near the background's.")
r("Rendall's reduction is carried out with chapter 81's closure at the axes,",
  "Rendall's reduction is carried out with the closure of [[ch:class-system]] at the axes,")

# minor 7 / converse paragraph
r("Conversely the metric of a class solution in the gauge of [[sec:civp-large]] is in this form: Ω² = −g(∂_u, ∂_v)/2, γ "
  "is the restriction of g to the sections and γ(b, ·) = −g(∂_u, ·) on their tangent vectors, all smooth on D × S³ "
  "because g and the coordinate fields of the product are.",
  "Conversely a smooth G-invariant metric on D × S³ that has the form [[eq:loc-double-null]] off the axes, among them "
  "the metric of a class solution in the gauge of [[sec:loc-cone-setting]], is in this form. Indeed g(∂_v, ∂_v) and "
  "g(∂_v, X), X tangent to the sections, vanish off the axes and so everywhere; Ω² := −g(∂_u, ∂_v)/2, the restriction "
  "γ of g to the sections and b with γ(b, ·) = −g(∂_u, ·) on their tangent vectors are smooth on D × S³, because g and "
  "the coordinate fields of the product are; Ω² > 0 and γ is positive definite at the axes too, since ∂_v is null and "
  "orthogonal to the sections and g is nondegenerate of Lorentzian signature; and the two sides of "
  "[[eq:civp-axes-form]] agree off the axes, hence everywhere.")
r("act on the plane of the K2-directions without fixed vector,",
  "act on the plane normal to the axis without fixed vector,")

r("A *class solution in the gauge* on D × S³, for a set D of the (u, v)-plane, is as in [[sec:civp-large]]: a smooth "
  "class solution (g, v, u, q_in, q_out) of [[eq:class-system]] with N_f = 2, v the phase of the density q_in and u that "
  "of q_out, whose metric is in natural double-null form. It *induces* cone data on edges contained in D if its "
  "functions Ω, b, γ and the densities restrict to them.",
  "A *class solution in double-null form* on D × S³, for a set D of the (u, v)-plane, is a smooth class solution (g, v, "
  "u, q_in, q_out) of [[eq:class-system]] with N_f = 2, v the phase of the density q_in and u that of q_out, whose "
  "metric is in natural double-null form: a class solution in the gauge of [[sec:loc-cone-setting]] without the "
  "condition that it equal the background near the axes. It *induces* cone data on edges contained in D if its "
  "functions Ω, b, γ and the densities restrict to them. By the paragraph after [[eq:civp-axes-form]], for D ⊂ F these "
  "are the class solutions in the gauge through the axes of [[def:loc-axis-data]].")

# Major 1 (1)
r("the corresponding components with u and v exchanged on N_i, and the conservation laws vanish to infinite order on "
  "N. Moreover:",
  "the corresponding components with u and v exchanged on N_i, and the conservation laws vanish to infinite order on "
  "N, and E(L̲, ·) vanishes on N_i. Moreover:")
r("The same holds on N_i, in the form of [[lem:civp-axes-principal]] with u and v exchanged. No Riccati term",
  "The same holds on N_i, in the form of [[lem:civp-axes-principal]] with u and v exchanged, where in addition the shift "
  "of that form at v = 0, which carries the first derivative of b across N_i, solves a linear ordinary differential "
  "equation along the generators. No Riccati term")

# minor 11
r("(iv) (Solutions.) Every class solution in the gauge on D × S³, D ⊃ N a past set relative to (0, 0) containing a "
  "neighbourhood of N in it, that induces the data has ∂_u^j (Ω, b, γ) = a_j on N_o and ∂_v^k (Ω, b, γ) = b_k on N_i, "
  "and the corresponding densities.",
  "(iv) (Solutions.) Every class solution in the gauge on D × S³, D a past set relative to (0, 0) whose interior is "
  "dense in it, that induces the data on N ∩ D has ∂_u^j (Ω, b, γ) = a_j on N_o ∩ D and ∂_v^k (Ω, b, γ) = b_k on N_i ∩ "
  "D, and the corresponding densities.")

# Major 1 (2)
r("*On N_i* the same, in the form with u and v exchanged given before the lemma, with the generators of N_i, the "
  "integral curves of ∂_u (b = 0 there), and the initial values at u = 0 the v-derivatives of the data of N_o at the "
  "corner; the change of form is smooth through the axes, ψ commuting with G.",
  "*On N_i* the same, in the form with u and v exchanged given before the lemma, with the generators of N_i, the "
  "integral curves of ∂_u (b = 0 there), and the initial values at u = 0 the v-derivatives of the data of N_o at the "
  "corner, after one step that has no analogue on N_o. In that form the shift b̃ at v = 0 is not a datum of N_i: there "
  "ψ = id and ∂_u∂_vψ = ∂_v b, so b̃ = −∫_0^u ∂_v b du′ at v = 0, the first derivative of b across N_i. It is fixed by "
  "E(L̲, ·) = 0 on N_i, which in that form is the constraint E(∂_u, X) = 0 of the edge: as for Ric(∂_v, X) = 0 on N_o "
  "(the paragraph after [[def:civp-axes-data]]), a linear first-order equation for ∂_u b̃ along the generators, with "
  "coefficients built from Ω and γ on N_i, which we solve with b̃ = 0 and ∂_u b̃ = −∂_v b at the corner, the latter a "
  "derivative along N_o of the data of N_o. The induction for k ≥ 1 then runs with this b̃ in the zeroth jet. The change "
  "of form is smooth through the axes, ψ commuting with G, and the v-derivatives of (Ω, b, γ) and of (Ω̃, b̃, γ̃) at v = "
  "0 determine one another, those of order k of the first through those of order at most k of Ω̃, γ̃ and k − 1 of b̃ "
  "and their derivatives along N_i, so the bounds of (iii) pass from one to the other with the loss counted there.")

r("(iv) Such a solution satisfies E = 0 and the conservation laws on D, hence their derivatives of every order on N by "
  "continuity; its derivatives across N are invariant and solve the systems above with the same initial values.",
  "(iv) Such a solution satisfies E = 0 and the conservation laws on D, hence, the interior of D being dense in it, their "
  "derivatives of every order on N ∩ D by continuity; its derivatives across N ∩ D are invariant and solve the systems "
  "above with the same initial values, on the parts of the generators that lie in D, which are intervals from the "
  "corner, D being a past set.")

# nit 14
r("On the given edges ỹ = (μ_γ/μ_γ̊)^(1/3) ≥ κ^(1/2) and |∂ ln ỹ| ≤ C(Λ), so the Gronwall bound there keeps ỹ ≥ ỹ(λ)/2 "
  "on [λ, λ + ℓ] for ℓ depending only on m, Λ and κ; with ỹ ≤ C(Λ), γ = ỹ² γ̂ and the C¹ bound of γ̂, γ ≥ κ′ γ̊ after "
  "decreasing ℓ.",
  "On the given edges ỹ = (μ_γ/μ_γ̊)^(1/3) ≥ κ^(1/2) and |∂ ln ỹ| ≤ C(Λ, κ), so the Gronwall bound there keeps ỹ ≥ "
  "ỹ(λ)/2 on [λ, λ + ℓ] for ℓ depending only on m, Λ and κ; and γ̂ ≥ Λ⁻² γ̊ on the extension, since μ_γ̂ = μ_γ̊ and "
  "γ̂ ≤ Λ γ̊, so γ = ỹ² γ̂ ≥ κ′ γ̊ with κ′ := κ/(4Λ²).")
# (c) length of the extensions
r("be extended to smooth invariant families on [0, λ + 1] (λ the length of the edge)",
  "be extended to smooth invariant families on [0, λ + 1/2] (λ the length of the edge)")
r("There are ℓ ∈ (0, 1], C and κ′ > 0, depending only on m, Λ and κ,",
  "There are ℓ ∈ (0, 1/2], C and κ′ > 0, depending only on m, Λ and κ,")

# minor 8, nit 10, minor 10, Major 1 (3)
r("r := k + 3, ε_0 := δ_e and γ_0 := 1,", "r := k + 3, ε_B := δ_e and γ_0 := 1,")
r("and b vanishes on N_i and on N_o at v = 0, so b_0 = 0 and |a_0^b(v)| ≤ Λ |v|. (c) X_0 equals the data on N, so |X_0 "
  "− X| ≤ Λ (|u| + |v|) with X the data at the nearest point of N, Λ being replaced by the bound of the extended a_0 and "
  "b_0 in C^1, and Ω ≥ e^(−Λ), γ ≥ κ γ̊ there; with (b) this gives (c) for d a small multiple, depending only on these "
  "bounds, of min(1, κ, e^(−Λ)). (d) The evolution components and the conservation laws vanish to infinite order on N by "
  "[[lem:civp-axes-jets]]. The other components of E vanish to infinite order on N by the proof of "
  "[[prop:loc-cone-formal]] (c), which uses the contracted Bianchi identity in the form [[eq:loc-cone-bianchi]] and the "
  "constraints of the data and is local in ϑ: it applies off the axes, and at the axes by continuity, E being a smooth "
  "tensor field. ∎",
  "and b vanishes on N_i and on N_o at v = 0, so the shift component of b_0 vanishes and |a_0^b(v)| ≤ Λ′ |v|, Λ′ the "
  "bound of the extended a_0 and b_0 in C¹. (c) In the notation of the proof of [[lem:loc-cone-borel]], every term of "
  "the two sums vanishes at u = 0 and at v = 0: those of f_1 as ã_j(0) = c_(j0) = 0, those of the second as d_k = 0 for "
  "u ≤ 0 and d_0 = 0; and their first derivatives are bounded as in (b), independently of δ_e. So |X̂ − X_0| ≤ C_b "
  "min(|u|, |v|) on 𝒮_e, and min(|u|, |v|) ≤ dist(·, N). X_0 equals the data on N, so |X_0 − X| ≤ 2Λ′ dist(·, N), X "
  "the data at the nearest point of N, where Ω ≥ e^(−Λ) and γ ≥ κ γ̊; this gives (c) for d a small multiple, depending "
  "only on C_b, Λ′, Λ and κ, of min(1, κ, e^(−Λ)), the points with |u|, |v| ≤ d lying within distance √2 d of N. (d) "
  "The evolution components and the conservation laws vanish to infinite order on N by [[lem:civp-axes-jets]]. The other "
  "components of E vanish to infinite order on N by the proof of [[prop:loc-cone-formal]] (c), which uses the contracted "
  "Bianchi identity in the form [[eq:loc-cone-bianchi]] and the constraints and is local in ϑ: on N_o as written there, "
  "with the constraints Ric(∂_v, ∂_v) = q_in and Ric(∂_v, X) = 0 of the data and E(L̲, L̲) = 0 on N_i; on N_i in the "
  "form with u and v exchanged, the evolution components being those of [[lem:civp-axes-jets]] on N_i and the "
  "constraints E(L̲, L̲) = 0 of the data and E(L̲, ·) = 0 of that lemma, with E(∂_v, ∂_v) = 0 on N_o. It applies off the "
  "axes, and at the axes by continuity, E being a smooth tensor field. ∎")

json.dump(R, open('rB.json', 'w', encoding='utf-8'), ensure_ascii=False)
