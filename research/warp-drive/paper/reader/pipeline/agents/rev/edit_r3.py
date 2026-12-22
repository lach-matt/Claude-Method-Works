import sys
sys.path.insert(0, '.')
from wrap import wrap
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
s = open(P, encoding='utf-8').read()
W = wrap
def par_of(anchor):
    assert s.count(anchor) == 1, anchor[:80]
    i = s.index(anchor); a = s.rfind('\n\n', 0, i) + 2; b = s.find('\n\n', i)
    return a, b
def replace_par(anchor, new):
    global s
    a, b = par_of(anchor); s = s[:a] + new + s[b:]
# lem:tl5-cip-extend (d): statement after (c), proof of (c) from (d)
a, b = par_of('(c) Let 𝒪 := (−10 − ε, u*)')
s = s[:b] + '\n\n' + W(
"(d) Let O be an open subset of ℝⁿ, for instance the image of a chart, F ⊂ O a relatively closed set with interior F°, "
"and h a function on O that vanishes on O ∖ F°, is smooth on F°, and whose partial derivatives on F° all extend "
"continuously to F, with the value 0 on F ∖ F°. Then h is smooth on O, and all its partial derivatives vanish on "
"O ∖ F°.") + s[b:]
replace_par('(c) The same argument, with the pieces h on', "\n\n".join([
W("(c) In the charts (u, v, y), 𝒪 ∩ D_s is relatively closed in 𝒪, the points of it that are not interior are those of "
  "N ∩ 𝒪, and the partial derivatives of h on 𝒪 ∩ D_s are continuous and vanish on N ∩ 𝒪; so (c) is a case of (d)."),
W("(d) For a multi-index α let f_α be ∂^α h on F° and 0 on O ∖ F°; it is continuous on O by the hypothesis. Let z ∈ O "
  "and e a coordinate direction. If z ∈ F°, or z ∉ F, then f_α = ∂^α h, respectively f_α = 0, near z, and f_α has the "
  "partial derivative f_(α + e) at z. Let z ∈ F ∖ F°, so that f_α(z) = 0 = f_(α + e)(z), and let t ≠ 0 be small. If "
  "f_α(z + te) ≠ 0, then z + te lies in an interval I of the segment from z to z + te that is contained in F° and has "
  "an end point z′ not in F°, the one nearer to z, where f_α(z′) = 0; on I, f_α is differentiable along e with "
  "derivative f_(α + e), so by the mean value theorem |f_α(z + te)| ≤ |t| sup |f_(α + e)|, the supremum over the "
  "segment. This is o(|t|) as f_(α + e) is continuous and vanishes at z; so f_α has the partial derivative "
  "0 = f_(α + e)(z). Hence every f_α has the continuous partial derivatives f_(α + e), and h = f_0 is smooth. ∎"),
]))
# lem:tl5-cip-dn-form before lem:tl5-cip-chart
dn = "\n\n".join([
W("**Lemma {#lem:tl5-cip-dn-form}** (Double-null form from null coordinate functions.) Let g_N be data in the gauge on "
  "N satisfying [[eq:tl5-cip-constraints]], u₁ ∈ (−10, u*], v₁ ∈ (1/2, v*], D′ := [−10, u₁] × [1/2, v₁] × S³ and "
  "N′ := N ∩ D′, and let g be a smooth time-oriented Lorentzian metric on D′, with ∇ its gradient in the coordinates "
  "(u, v, y)."),
W("(a) If g⁻¹(du, du) = g⁻¹(dv, dv) = 0 and ∂_v = f∇u with f < 0, ∂_v being future directed, then g is in double-null "
  "form."),
W("(b) If g is in double-null form and vacuum, and (a)–(c) of [[def:tl5-cip-development]] hold on N′ with (D′, g) in "
  "place of (M̃, g̃) and the inclusion of N′ in place of ι, then g = g_N at every point of N′."),
W("*Proof.* (a) ∂_v = f∇u gives g(∂_v, ∂_v) = f² g⁻¹(du, du) = 0, g(∂_v, ∂_A) = f du(∂_A) = 0 and "
  "g(∂_u, ∂_v) = f\u00a0du(∂_u) = f < 0, and g⁻¹(dv, dv) = 0 is assumed. ∇u and ∇v are null and independent, so they span a "
  "timelike plane, and the tangent space of a leaf, the common kernel of du and dv, is its orthogonal complement, hence "
  "spacelike; so γ is positive definite."),
W("(b) On N₀ ∩ D′, (a) of [[def:tl5-cip-development]] gives g = g_N on pairs of vectors tangent to N₀; by "
  "[[eq:tl5-cip-form]] these values are γ_AB, −γ_AB b^B and γ_AB b^A b^B, so g and g_N have the same γ and b there, and "
  "likewise the same γ on N₁ ∩ D′. So they have the same e₄ = ∂_v on N₁ and the same e₃ = ∂_u + b^A∂_A on N₀. For a "
  "metric in double-null form ∇_(e₄)e₄ = 2∂_vW e₄ and ∇_(e₃)e₃ = 2e₃(W) e₃ ([[eq:tl5-cip-connection]]); with (b) of "
  "[[def:tl5-cip-development]], the functions W of g and of g_N have the same derivative along the generators of N₁ and "
  "along the integral curves of e₃ in N₀, which start on S, and at S they agree by the first part of (c). So W agrees "
  "on N′. By [[eq:tl5-cip-connection]], g(∇_X e₄, e₃) = −X(e^(2W)) − γ(X, ∂_vb)/2 for X tangent to S, so the second "
  "part of (c) gives the same ζ on S. Finally g satisfies Ric(e₄, ∂_A) = 0 on N₁ ∩ D′, being vacuum, and g_N does by "
  "[[eq:tl5-cip-constraints]]; by [[lem:tl5-cip-shift]], with v₁ in place of v*, the same γ and W on N₁ ∩ D′, the same "
  "b on S and the same ζ on S, the two have the same b on N₁ ∩ D′. As W, b and γ determine all components, g = g_N on "
  "N′. ∎"),
])
i = s.index('**Lemma {#lem:tl5-cip-chart}**')
s = s[:i] + dn + "\n\n" + s[i:]
# steps (4) and (5) of the chart lemma
replace_par('(4) The double-null form. In the coordinates', W(
"(4) The double-null form. In the coordinates (u, v, y) the field ∂_v is tangent to the generators of the C_u, so it is "
"a multiple f∇u of ∇u, and g⁻¹(du, du) = 0 by (2) and g⁻¹(dv, dv) = 0 by (1). ∂_v = ∂_λΘ/∂_λv is future directed, and "
"∇u is past directed, since g̃(∇u, V̲) = du(V̲) = du(e₃) = 1 > 0 with V̲ future directed; so f < 0. By "
"[[lem:tl5-cip-dn-form]] (a), g is in double-null form, and it is vacuum as Φ(D_s) ⊂ M."))
replace_par('(5) The data. On N₀, dΦ = dι', W(
"(5) The data. Φ = ι on N ∩ D_s, so dΦ = dι on vectors tangent to N₀ and to N₁, and Φ is an isometry of (D_s, g) onto "
"its image; so (a)–(c) of [[def:tl5-cip-development]] hold on N ∩ D_s with (D_s, g) in place of (M̃, g̃) and the "
"inclusion in place of ι, and [[lem:tl5-cip-dn-form]] (b), with u₁ = u* and v₁ = s, gives g = g_N at every point of "
"N ∩ D_s. ∎"))
open(P, 'w', encoding='utf-8').write(s)
print('r3 applied')
