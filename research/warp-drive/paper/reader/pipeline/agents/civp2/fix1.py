import re, sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/civp2')
from reflow import reflow
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-CIVP2.md'
s = open(P, encoding='utf-8').read()
body, place = s.split('### Placement', 1)

def W(t):
    return '\n'.join(reflow(t.split()))

def paras(text):
    return text.split('\n\n')

def replace_para(text, start, new):
    ps = text.split('\n\n')
    hits = [i for i, p in enumerate(ps) if p.lstrip('\n').startswith(start)]
    assert len(hits) == 1, (start, len(hits))
    ps[hits[0]] = W(new)
    return '\n\n'.join(ps)

def sub_in_para(text, start, pairs, rewrap=True):
    ps = text.split('\n\n')
    hits = [i for i, p in enumerate(ps) if p.lstrip('\n').startswith(start)]
    assert len(hits) == 1, (start, len(hits))
    p = ' '.join(ps[hits[0]].split())
    for a, b in pairs:
        assert p.count(a) == 1, (start, a, p.count(a))
        p = p.replace(a, b)
    ps[hits[0]] = W(p) if rewrap else p
    return '\n\n'.join(ps)

# --- intro (nit 3) and T3 paragraph
intro = """This section develops the cone data of [[prop:loc-cones]] without smallness; for data near the background's the
development is [[pending:civp-tier1-theorem]]. For cone data of any size that equal the background's outside a band away
from the axes, with or without dust, a development in the gauge [[eq:loc-double-null]] exists on a neighbourhood
{min(u, v) ≤ δ} of the two cones, which contains {uv ≤ δ²}; it equals the background outside a slightly wider band, and
it is unique in the gauge among solutions that equal the background near the axes ([[thm:civp-large]]). The number δ
depends on the data. The route is that of Cabet, Chruściel and Tagne Wafo [CCTW16]. Off the axes, [[prop:reduction]]
turns the class system into a three-dimensional one for the conformal orbit metric h, two waves ψ and ω and the two
densities. In three dimensions the curvature is determined by the Ricci tensor, and the reduction expresses the Ricci
tensor through the densities and the first derivatives of ψ and ω. So in a double-null frame of h the connection
coefficients obey transport equations along the two null directions with no angular derivative of an unknown on the
right, and the waves become first-order systems of the same kind ([[lem:civp-large-frame]]). The resulting evolution
system has the doubly-null form of [CCTW16, (2.7)–(2.8)] ([[prop:civp-large-system]]), and once it is localised in angle
their theorem ([[thm:std-cctw-existence]], [[thm:std-cctw-strips]]) gives a solution on two strips along the cones. That
this solution solves the Einstein equations is shown by the device of the proof of [CCTW16, Theorem 5.3, pp. 55–56],
which builds the development up in the time u + v; where that proof solves Cauchy and mixed problems, the local
developments here are those near corner spheres ([[prop:civp-large-corner]]), each of which coincides with the strip
solution by an energy estimate ([[lem:civp-large-energy]])."""
T3 = """*The small-data theorem.* [[pending:civp-tier1-theorem]] is used only for comparison, in [[rem:civp-large-domain]]
and [[rem:civp-large-beyond]], and what is used of it is the following statement: for cone data in the sense of
[[def:civp-large-data]] near the background's, with Ω the background's on 𝒞_out, there is a class solution in the gauge
[[eq:loc-double-null]] on the explicit past set {uv ≤ δ_*²} ∩ Q1, times S³, that induces the data and equals
(g0, q̊_in, q̊_out) at the points with ϑ ∉ [η′, π/2 − η′] for some η′ > 0; it comes with an estimate of the solution, and
its uniqueness is stated near the background only."""
ps = body.split('\n\n')
i = [k for k, p in enumerate(ps) if p.lstrip('\n').startswith('This section develops')]
assert len(i) == 1
ps[i[0]] = W(intro) + '\n\n' + W(T3)
body = '\n\n'.join(ps)

# --- class solution in the gauge (minor 2, minor 3)
body = sub_in_para(body, 'A set D ⊂ Q1 is a *past set*', [
 ("with N_f = 2, phases u_1 = v and u_2 = u and densities q_1 = q_in and q_2 = q_out, whose metric has the form "
  "[[eq:loc-double-null]] with Ω, γ_ϑ, b, A_c, A_s smooth functions of (u, v, ϑ) on D × [0, π/2] (the axes being "
  "regular points of the metric, as for g0).",
  "with N_f = 2, the phase v carrying the density q_in and the phase u the density q_out, whose metric has the form "
  "[[eq:loc-double-null]] off the axes with Ω, γ_ϑ, b, A_c, A_s smooth functions of (u, v, ϑ) on D × (0, π/2), the "
  "metric extending smoothly to the axes, as g0 does.")])

# --- definition (minor 2)
body = sub_in_para(body, '**Definition {#def:civp-large-data}**', [
 ("of (v, ϑ) on 𝒞_out ∩ (Q1 × S³), and Ω > 0, γ_ϑ > 0, A_c, A_s and q_out ≥ 0 of (u, ϑ) on 𝒞_in ∩ (Q1 × S³),",
  "of (v, ϑ) ∈ [0, v1] × (0, π/2) on 𝒞_out, and Ω > 0, γ_ϑ > 0, A_c, A_s and q_out ≥ 0 of (u, ϑ) ∈ [0, u1] × (0, π/2) "
  "on 𝒞_in,")])

# --- T2 paragraph
body = replace_para(body, '[[prop:loc-cones]] and its analogue on 𝒞_in', """[[prop:loc-cones]] and its analogue on 𝒞_in
with b = 0 there ([[pending:civp-tier1-cin-cones]]) produce cone data from free data (ℓ_1, ℓ_2, ℓ_3, q_in) on 𝒞_out and
(ℓ_1, ℓ_2, ℓ_3, q_out) on 𝒞_in whenever the conformal factors e^ϕ that they determine stay positive on [0, v1] and on
[0, u1]; no smallness is needed for that. The analogue on 𝒞_in is the statement: for free data (ℓ_1, ℓ_2, ℓ_3, q_out)
on 𝒞_in ∩ {u ≤ u1} that agree with those on 𝒞_out at S and equal the background's outside a compact subset of
[0, u1] × (ϑ_a, ϑ_b), with b = 0 and Ω the background's on 𝒞_in, the constraint Ric(∂_u, ∂_u) = q_out determines γ_ϑ,
A_c, A_s on every generator on which e^ϕ stays positive, and the result is the background's at every ϑ outside the band.
No step of the proof of [[thm:civp-large]] uses it, the theorem taking cone data as given. Data with q_in = q_out = 0
are vacuum data.""")

# --- nit 1
a = "The first ten lines have ∂_v and govern f₄, the last seven have D_3 and govern f₃."
assert body.count(a) == 1
body = body.replace(a, "The equations of the first five lines have ∂_v and govern f₄; those of the last four have D_3 and govern f₃.")

# --- prop system: nit 2, nit 13
body = sub_in_para(body, '**Proposition {#prop:civp-large-system}**', [
 ("on R² × Y,", "on ℝ² × Y,")])
body = sub_in_para(body, 'in the splitting f = (f₃, f₄), where', [
 ("A^v_ψψ = I₁₃ > 0, the scalar product and the connection preserving the splitting.",
  "A^v_ψψ = I₁₃ > 0, the scalar product, and the flat connection as both ∇ and ∇̊, preserving the splitting.")])
# minor 1 in (b)
body = sub_in_para(body, '(b) conversely, let f be a smooth solution', [
 ("[[eq:civp-large-m]]. Then g :=", "[[eq:civp-large-m]]; and let q_in, q_out ≥ 0 on U. Then g :=")])
# nit 4
body = sub_in_para(body, 'The equations for χ, η, ϖ̲, χ̲, η̲, ϖ are', [
 ("ℓ and ω in the roles of e3 and e4. The equations",
  "ℓ and ω in the roles of e3 and e4; there the first equations of (4.48) and (4.50) are misprinted, and with "
  "ϕ0 = ψ0 = h they read ℓ(ϕ0) = ψ₋ and ω(ψ0) = ϕ₊, the forms used here. The equations")])
# nit 12
body = sub_in_para(body, '**Lemma {#lem:civp-large-data}**', [
 ("on N_o the f₃-components other than χ̲ are given by [[eq:civp-large-coefficients]] in the functions on N_o,",
  "on N_o the f₃-components other than χ̲ are the functions on N_o and their derivatives along N_o, ϖ and η̲ through "
  "[[eq:civp-large-coefficients]],"),
 ("on N_i the f₄-components other than η and χ are given by [[eq:civp-large-coefficients]] in the functions on N_i, "
  "and η and χ solve (F5) and (F4)",
  "on N_i the f₄-components other than η and χ are the functions on N_i and their derivatives along N_i, ϖ̲ through "
  "[[eq:civp-large-coefficients]], and η and χ solve (F5) (with η̲ = 2e1α − η) and (F4)")])

# --- T1 paragraph and prop corner (minor 2, nit 14 kappa)
ps = body.split('\n\n')
i = [k for k, p in enumerate(ps) if p.lstrip('\n').startswith('#### Local developments')]
assert len(i) == 1
T1 = """*What is required of [[pending:civp-tier1-local]].* [[prop:civp-large-corner]] is the one result of this section
whose proof is not written out here: it is the local form, without smallness, of the construction of
[[pending:civp-tier1-local]], and that construction must provide it exactly as stated, with its regularity index m
defined there. Each of the following features is used in the continuation of the proof of [[thm:civp-large]]: the
corner anywhere in Q1, not only at S, and any lengths of the edges; Ω arbitrary on both edges and b arbitrary on N_o,
with b = 0 on N_i; densities q_in, q_out ≥ 0; no smallness of the data; and σ depending only on Λ, κ, m and the
background on a neighbourhood of Q1 × S³, uniformly in the corner and in the lengths of the edges."""
ps[i[0]] = ps[i[0]] + '\n\n' + W(T1)
body = '\n\n'.join(ps)
body = replace_para(body, '**Proposition {#prop:civp-large-corner}**', """**Proposition {#prop:civp-large-corner}**
(Developments near a corner sphere, without smallness.) Let m be the regularity index of [[pending:civp-tier1-local]]
and κ ∈ (0, π/8]. For every Λ > 0 there is σ > 0 with the following property. Let 𝒬 = [u_c, u_c + l_u] × [v_c, v_c +
l_v] ⊂ Q1, N_o := {u_c} × [v_c, v_c + l_v] and N_i := [u_c, u_c + l_u] × {v_c}. Let smooth functions Ω > 0, γ_ϑ > 0, b,
A_c, A_s and q_in ≥ 0 of (v, ϑ) ∈ [v_c, v_c + l_v] × (0, π/2), and Ω > 0, γ_ϑ > 0, A_c, A_s and q_out ≥ 0 of (u, ϑ) ∈
[u_c, u_c + l_u] × (0, π/2), with b = 0 on N_i, be given that agree on the corner sphere, satisfy Ric(∂_v, ∂_v) = q_in
and Ric(∂_v, ∂_ϑ) = 0 on N_o and Ric(∂_u, ∂_u) = q_out on N_i, equal the background's at the points with
ϑ ∉ [2κ, π/2 − 2κ], and whose differences from the background's, with ln Ω, ln γ_ϑ in place of Ω, γ_ϑ, have C^m norms
at most Λ. Then there is a class solution in the gauge on [u_c, u_c + min(l_u, σ)] × [v_c, v_c + min(l_v, σ)] × S³
that induces these functions on the two edges and equals (g0, q̊_in, q̊_out) at the points with ϑ ∉ [κ, π/2 − κ].""")
body = sub_in_para(body, '*Proof.* This is the development theorem of', [
 ("hence only on Λ, η, m and the background", "hence only on Λ, κ, m and the background"),
 ("solution equals the background at the points with ϑ ∉ [η, π/2 − η] once σ is small in terms of Λ and η.",
  "solution equals the background at the points with ϑ ∉ [κ, π/2 − κ] once σ is small in terms of Λ and κ.")])

# --- theorem (d) nit 6
body = sub_in_para(body, '(d) *The neighbourhood.*', [
 ("they are given by the constants a*, b* of [[thm:std-cctw-strips]] for the localised system "
  "[[eq:civp-large-localised]] with the data of [[lem:civp-large-data]] and by three suprema of its solution, and they "
  "depend on the cone data through these.",
  "they are given by constants a*, b* that [[thm:std-cctw-strips]] provides for the localised system "
  "[[eq:civp-large-localised]] with the data of [[lem:civp-large-data]], for any choice of the cut-off and the "
  "extension in its definition, and by three suprema of its solution, and they depend on the cone data through these.")])

# --- step 1 nit 5
body = sub_in_para(body, 'It has the form (2.7)–(2.8) of [CCTW16]:', [
 ("for this system are the restrictions of [[eq:civp-large-localised]] to {v = 0} and {u = 0}.",
  "for this system are its f₃-equations restricted to {v = 0} and its f₄-equations restricted to {u = 0}.")])
# --- step 2 nit 13
body = sub_in_para(body, '*Step 2: the strip solution.*', [
 ("the form (2.7)–(2.8) with the scalar product and the flat connection preserving the splitting,",
  "the form (2.7)–(2.8) with the scalar product, and the flat connection as both ∇ and ∇̊, preserving the splitting,")])
# --- step 3 minor 1
body = sub_in_para(body, 'Define F on 𝒮_δ × (0, π/2) by F := f on J0', [
 ("f₄-components are f̄₄ and its f₃-components the solution of [[lem:civp-large-data]] (b) (i), b vanishing there.",
  "f₄-components are f̄₄ and its f₃-components the solution of [[lem:civp-large-data]] (b) (i), b vanishing there. Its "
  "components q_in and q_out are nonnegative: they solve D_3q_in = −e^α χ̲ q_in and ∂_vq_out = −e^α χ q_out; 𝒮_δ is a "
  "past set, and the integral curves of D_3 = ∂_u + b∂_ϑ in a line {v = const} stay in (0, π/2), b vanishing off "
  "[ϑ_a − η0, ϑ_b + η0]; so q_in at a point is q_in at the point of {u = 0} on its integral curve, which is the data's "
  "and nonnegative, times a positive factor, and q_out is likewise the data's at v = 0 along {u = const, ϑ = const}.")])
# --- step 4 constants kappa
body = sub_in_para(body, '*Constants.* F is smooth on', [("for this Λ and η := η0,", "for this Λ and κ := η0,")])
# --- corner step: note b on N_o
body = sub_in_para(body, '*The corner step.*', [
 ("it is the identity on N_o, and after it b = 0 on N_i.",
  "it is the identity on N_o, and after it b = 0 on N_i, while b on N_o becomes b − b(u_c, v_c, ·).")])
# --- remark domain nit 7 and rem domain dependence on choices
body = sub_in_para(body, '**Remark {#rem:civp-large-domain}**', [
 ("theorem asserts their existence, independent of ℓ, and gives no bound for them.",
  "theorem asserts their existence and gives no bound for them (a* does not depend on ℓ by "
  "[[thm:std-cctw-existence]], nor b* by that theorem with u and v exchanged)."),
 ("depends on the data, on the band through η0 and on u1, v1,",
  "depends on the data, on the band through η0, on u1, v1 and on the choice of the cut-off and the extension,")])
# --- remark beyond minor 4, nit 8
body = sub_in_para(body, '**Remark {#rem:civp-large-beyond}**', [
 ("have developments without any smallness: among them every perturbation of the shell on 𝒞_out ∩ {3 < v < 4.5} and "
  "of the packet on 𝒞_in ∩ {5.7 < u < 7.2}, of any amplitude, and every density added in the band, when v1 > 4.5 and "
  "u1 > 7.2. The development contains the strip {u ≤ δ} along all of 𝒞_out^(v1) and the strip {v ≤ δ} along all of "
  "𝒞_in^(u1), so the dust on the cones lies in it;",
  "have developments without any smallness: among them, when the background is defined in the gauge on Q1 for some "
  "v1 > 4.5 and u1 > 7.2, every perturbation of the shell on 𝒞_out ∩ {3 < v < 4.5} and of the packet on "
  "𝒞_in ∩ {5.7 < u < 7.2}, of any amplitude for which the factors e^ϕ stay positive on [0, v1] and on [0, u1], and "
  "every such density added in the band. The development contains the strip {u ≤ δ} along all of 𝒞_out ∩ {v ≤ v1} "
  "and the strip {v ≤ δ} along all of 𝒞_in ∩ {u ≤ u1}, so the dust on the cones lies in it;"),
 ("gives a vacuum development of any size;", "gives a vacuum development for data of any size;")])

# --- renames in the body: rectangle R -> 𝒬, spread k -> w, u1/v1 -> u_1/v_1
def rename_rect(t):
    t = re.sub(r'(?<![\w(^])R(?= ×| =| :=|×J|_p\b| with)', '𝒬', t)
    t = t.replace('(u′, v′) ∈ R with', '(u′, v′) ∈ 𝒬 with')
    return t
# only within lemma data, energy lemma, prop corner, theorem proof: apply to whole body but protect known R uses
body = rename_rect(body)
# spread k -> w within energy lemma and step 3
ps = body.split('\n\n')
def is_energy(p):
    return ('k(u, v)' in p) or ('k(u′, v′)' in p) or ('ϑ₋ + k' in p) or ('k = c1u' in p) or ('so k ≤' in p)
for j, p in enumerate(ps):
    if is_energy(p):
        q = p
        q = q.replace('k(u, v) :=', 'w(u, v) :=').replace('k(u, v)', 'w(u, v)').replace('k(u′, v′)', 'w(u′, v′)')
        q = q.replace('since k increases', 'since w increases').replace('ϑ₊ − k', 'ϑ₊ − w').replace('ϑ₋ + k', 'ϑ₋ + w')
        q = q.replace('k = c1u + c2v', 'w = c1u + c2v').replace('so k ≤', 'so w ≤')
        ps[j] = q
body = '\n\n'.join(ps)
body = re.sub(r'\bu1\b', 'u_1', body)
body = re.sub(r'\bv1\b', 'v_1', body)
# nit 11 is in placement
s = body + '### Placement' + place
open(P, 'w', encoding='utf-8').write(s)
print('ok')
