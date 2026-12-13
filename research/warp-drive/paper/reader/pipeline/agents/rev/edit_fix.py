import sys
sys.path.insert(0, '.')
from wrap import wrap
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:90]); s = s.replace(old, new)
def par_of(anchor):
    assert s.count(anchor) == 1, anchor[:80]
    i = s.index(anchor); a = s.rfind('\n\n', 0, i) + 2; b = s.find('\n\n', i)
    return a, b
def par_edit(anchor, pairs):
    global s
    a, b = par_of(anchor); p = s[a:b]
    assert not any(l.startswith('    ') for l in p.split('\n')), anchor
    t = ' '.join(p.split('\n'))
    for o, n in pairs:
        assert t.count(o) == 1, (o[:80], t.count(o)); t = t.replace(o, n)
    s = s[:a] + wrap(t) + s[b:]
W = wrap
# F2: D_s defined with the data
par_edit('so they are defined by g_N.', [('so they are defined by g_N.',
    'so they are defined by g_N. For s ∈ (1/2, v*] we put D_s := [−10, u*] × [1/2, s] × S³.')])
par_edit('**Theorem {#thm:tl5-cip}**', [('With D_s := [−10, u*] × [1/2, s] × S³, call', 'With D_s as in [[def:tl5-cip-data]], call')])
# N7: the shift lemma states C^(m+1)
par_edit('**Lemma {#lem:tl5-cip-shift}**', [('it is G-invariant, smooth in y and of class C^m in v, and smooth if γ and W are.',
    'it is G-invariant, smooth in y and of class C^(m+1) in v, and smooth if γ and W are.')])
par_edit('Then ∂_vb^A = 4e^(2W) γ^(AB) ζ_B determines b', [('uniquely, and with the regularity stated.',
    'uniquely, and of class C^(m+1) in v, as ζ and γ are C^m.')])
# N4: the converse of lem:tl5-cip-form (b) at the axes
rep('one dφ_i, so it is invariant under G there, and on the whole box by continuity. ∎',
    'one dφ_i, so it is invariant under G there, and on the whole box by continuity; it is in double-null form on {|x| < 1}\n'
    'by (a), and at the axes by continuity, γ being positive semi-definite there and nondegenerate, as a vector X tangent to\n'
    'a leaf with γ(X, ·) = 0 has g(X, ·) = 0. ∎')
# N1
par_edit('Step 3 (harmonic coordinates).', [('a connected open neighbourhood Σ₀ of p in Σ, and',
    'a connected open neighbourhood Σ₀ of p in Σ inside the domain of ξ, and')])
# N2
par_edit('Step 4 (the coordinates agree', [('By [[lem:tl5-cip-causal]] (a) a past directed causal curve from a point near p meets Σ near p, inside Σ₀;',
    'By [[lem:tl5-cip-causal]] (a), along a causal curve near p the coordinates y change by at most a constant times the '
    'change of u + v, and from a point q near p with τ(q) ≥ T the function u + v decreases by at most τ(q) − T before τ '
    'reaches T; a past inextendible causal curve from q, which cannot stay in a compact subset of a chart without an end '
    'point, therefore meets Σ near p, inside Σ₀;')])
# N3
par_edit('and f̂[G₂, ∂G₂] − f̂[G₁, ∂G₁] = 𝒜₀δ', [('for (z₂(U₂), G₂). δ vanishes with all derivatives on z₁(𝒜̄ ∩ V_p), which contains z₁(Σ′) for a '
    'connected open neighbourhood Σ′ of p in Σ, an acausal spacelike hypersurface for G₂.',
    'for (z₁(U₁) ∩ z₂(U₂), G₂). δ vanishes with all derivatives on z₁(𝒜̄ ∩ V_p), which contains z₁(Σ′) = z₂(Σ′) for a '
    'connected open neighbourhood Σ′ of p in Σ, the image under the isometry z₂ of a hypersurface acausal and spacelike '
    'for ĝ₂.')])
# N6, N9: the chart lemma (1)
par_edit('(1) The function v.', [('Let σ(y) be its affine parameter at the point where u = u*, and Ξ(d, t, y) := '
    'exp_(ι(−10, d, y))(t K(d, y)) for d ∈ [1/2, 1/2 + δ] and t ∈ [−δ, σ(y) + δ]; for δ > 0 small these geodesics exist '
    'in M̃, being close to the generators of ι(N₀) continued slightly beyond their ends, and Ξ is smooth.',
    'Let t_*(y) be its affine parameter at the point where u = u*, and Ξ(d, t, y) := exp_(ι(−10, d, y))(t K(d, y)) for '
    'd ∈ [1/2, 1/2 + δ] and t ∈ [−δ, t_*(y) + δ]; for δ > 0 small these geodesics exist in M̃, being close to the '
    'generators of ι(N₀) continued slightly beyond their ends, and with t = (t_*(y) + 2δ)t′ − δ, Ξ is a smooth map of '
    '(d, t′, y) on the box [1/2, 1/2 + δ] × [0, 1] × S³.'), ('null geodesics, ∂_t g̃(J, ∂_tΞ)', 'null geodesics, ∂_t\u00a0g̃(J, ∂_tΞ)')])
# F1 (i): the extension lemma, before the paragraph on the use of the theorem
ext = "\n\n".join([
W("**Lemma {#lem:tl5-cip-data-extend}** (Extending the data.) Let g_N be data in the gauge on N satisfying "
"[[eq:tl5-cip-constraints]]. There are η > 0 with u* + η < 0 and data in the gauge on "
"N′ := ([−10, u* + η] × {1/2} × S³) ∪ ({−10} × [1/2, v* + η] × S³), in the sense of [[def:tl5-cip-data]] with u* + η "
"and v* + η in place of u* and v*, that satisfy [[eq:tl5-cip-constraints]] and whose restriction to N is g_N."),
W("*Proof.* On N₁ put Ω := (det γ/det γ₀)^(1/6), with γ₀ the round metric of the proof of [[lem:tl5-cip-axis]], and "
"γ̂ := Ω⁻²γ, so that det γ̂ = det γ₀ in every chart. Then χ_A^B = (∂_vΩ/Ω) δ_A^B + χ̂_A^B, where χ̂_AB := ∂_vγ̂_AB/2 and "
"the index is raised with γ̂, and χ̂ has trace zero, as det γ̂ does not depend on v; so trχ = 3∂_vΩ/Ω and "
"|χ|² = 3(∂_vΩ/Ω)² + |χ̂|², |χ̂|² taken with γ̂, and the first line of [[eq:tl5-cip-ricci]] reads"),
"    Ric(e₄, e₄) = −(3/Ω) (∂_v²Ω − 2∂_vW ∂_vΩ + |χ̂|² Ω/3).",
W("Extend W and γ̂ beyond v = v* by the operator of [[lem:tl5-cip-extend]] (a), multiply the extended γ̂ by "
"(det γ₀/det γ̂)^(1/3), so that its determinant is again that of γ₀, and let Ω solve "
"∂_v²Ω − 2∂_vW ∂_vΩ + |χ̂|² Ω/3 = 0 along each generator, with its value and first derivative at v = 1/2. On [1/2, v*] "
"it is the given Ω, by uniqueness for this linear equation, as Ric(e₄, e₄) = 0 there; it is smooth in (v, y), and for "
"η > 0 small it is positive and the extended γ̂ is positive definite on [1/2, v* + η], by continuity, as both "
"hold on the compact set {−10} × [1/2, v*] × S³. Put γ := Ω²γ̂ there; then "
"Ric(e₄, e₄) = 0 on {−10} × [1/2, v* + η] × S³. [[lem:tl5-cip-shift]], with the given b and ζ on S, gives a smooth b "
"on [1/2, v* + η] with Ric(e₄, ∂_A) = 0, by its uniqueness the given one on [1/2, v*]."),
W("On N₀ let ψ_u be the flow of the field b(u, ·) on S³ from u = −10, so that the curves u ↦ (u, ψ_u(ỹ)) are the "
"integral curves of e₃ in N₀ and (u, ỹ) are coordinates on N₀ in which e₃ = ∂_u. As "
"∂_u(ψ_u*γ) = ψ_u*(∂_uγ + ℒ_bγ), ℒ_b the Lie derivative on S³, the field γ̃ := ψ_u*γ has ∂_uγ̃ = 2ψ_u*χ̲, so in these "
"coordinates the second line of [[eq:tl5-cip-ricci]] is the first with u in place of v. Extend W and b beyond u = u* "
"by the operator of [[lem:tl5-cip-extend]] (a), so that ψ_u is defined for u ≤ u* + η; extend γ̃ as γ was extended on "
"N₁, with u in place of v, γ₀ taken in the coordinates ỹ and the conformal factor's value and first derivative at "
"u = −10; and put γ := (ψ_u⁻¹)*γ̃. Then Ric(e₃, e₃) = 0 on [−10, u* + η] × {1/2} × S³."),
W("The operator of [[lem:tl5-cip-extend]] (a) acts on u and v alone and so commutes with G, γ₀ and the equations are "
"G-invariant, and ψ_u commutes with G as b is G-invariant; so the extended data are G-invariant. They are smooth on "
"each of the two hypersurfaces, agree on S, equal g_N on N, and are in double-null form at every point, γ being "
"positive definite. ∎"),
])
# F1 (ii): the use of the theorem and the development
a, b = par_of('We use [[thm:std-ctg-neighbourhood]] in the following form')
assert s[a:b].rstrip().endswith('Its uniqueness is not used.')
use = "\n\n".join([
W("We use [[thm:std-ctg-neighbourhood]] in the following form: smooth data in the gauge satisfying "
"[[eq:tl5-cip-constraints]] have a development. The characteristic data of that theorem are those of the theorem of "
"Rendall that [CTG23, Section 1, p. 2] recalls, in the formulation of [CP12, Theorem 2.1, p. 5] "
"([[thm:std-cp-rendall]], and the passages quoted with [[thm:std-ctg-neighbourhood]]): on each hypersurface a family "
"of Riemannian metrics on the sections, given up to a conformal factor, in coordinates in which the generators are "
"affinely parametrized, and on the intersection the conformal factor and its derivatives along the two hypersurfaces, "
"g₁₂ and the torsion. The data g_N determine these: the metrics γ, in the angular coordinates y on N₁ and, on N₀, in "
"those that are constant along the integral curves of e₃; the affine parameters, which by (b) are the functions with "
"derivative a constant times e^(2W) along ∂_v on N₁ and along e₃ on N₀; and on S the values in (c). The conformal "
"factor that the theorem determines from them by the Raychaudhuri equations, with the value 1 and the derivatives 0 on "
"S, is the one of γ, as g_N satisfies Ric(e₄, e₄) = 0 on N₁ and Ric(e₃, e₃) = 0 on N₀; so the metric of the theorem "
"satisfies (a)–(c)."),
W("To obtain a development we apply the theorem to the data on N′ ⊃ N of [[lem:tl5-cip-data-extend]], on the two "
"hypersurfaces without their far ends {u = u* + η} and {v = v* + η}. By its proof (the passages quoted with "
"[[thm:std-ctg-neighbourhood]]), the solution g is defined in a double-null coordinate system (p, q, z), z ∈ S³, in "
"which the two hypersurfaces are {q = 0} and {p = 0}, each parametrised as [0, ∞) × S³, and g^(pp) = g^(qq) = 0: for "
"all a₀, a₀′ > 0 there are a₁, a₁′ > 0 such that the coordinates cover B := [0, a₀] × [0, a₁] × S³ and "
"B′ := [0, a₁′] × [0, a₀′] × S³, and g is smooth on B and on B′ up to their boundaries, as the metric of "
"[[thm:std-cp-rendall]] is on the closed region {x¹ ≥ 0, x² ≥ 0}. Let ι be the identification of N with its image, "
"choose a₀ and a₀′ with ι(N₀) ⊂ {p < a₀} and ι(N₁) ⊂ {q < a₀′}, and then a₁ ≤ a₀′ and a₁′ ≤ a₀, as we may, and put "
"M₀ := ([0, a₀] × [0, a₁/2] ∪ [0, a₁′/2] × [0, a₀′]) × S³. Extend the components of g⁻¹ from B and from B′ by "
"[[lem:tl5-cip-extend]] (a), and glue the two extensions with a smooth function of (p, q) that is 1 near the points of "
"M₀ outside B′ and 0 on {q ≥ a₁}. The result is a smooth field equal to g⁻¹ on M₀, and its components (pp) and (qq) "
"vanish, as the extension operator is linear. Near ι(N) it is defined and nondegenerate and its component (pq) is "
"negative, as g⁻¹ has these properties on ι(N). Let M̃ be a connected open neighbourhood of ι(N) in "
"{p < a₀, q < a₀′} ∩ ({q < a₁/2} ∪ {p < a₁′/2}) on which they hold, g̃ its inverse there, Lorentzian as M̃ is "
"connected and g̃ = g on ι(N), and M := M₀ ∩ M̃, a closed subset of M̃ on which Ric(g̃) = Ric(g) = 0. On M̃, ∇p and ∇q "
"are null and nonzero, and g̃(∇p, ∇q) = g̃^(pq) < 0, so ∇p + ∇q is timelike; we time-orient M̃ so that ∇p + ∇q is past "
"directed, which on M is the time orientation of the development, in which p and q increase towards the future. As "
"g̃(∇p, ∇p + ∇q) and g̃(∇q, ∇p + ∇q) equal g̃^(pq) < 0, ∇p and ∇q are past directed. Then (a)–(c) hold, as g̃ = g on "
"M, and (d) holds with U := M̃: for a future directed causal vector X, dp(X) = g̃(∇p, X) ≥ 0 and dq(X) ≥ 0, so a "
"future directed causal curve in M̃ from ι(N) stays in {p ≥ 0, q ≥ 0} ∩ M̃, which is contained in M. The uniqueness of the "
"development is not used."),
])
s = s[:a] + ext + "\n\n" + use + s[b:]
open(P, 'w', encoding='utf-8').write(s)
print('fix applied')
