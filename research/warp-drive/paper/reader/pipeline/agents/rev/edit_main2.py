import sys
sys.path.insert(0, '.')
from wrap import wrap
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/proofs/P-F123.md'
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)
def para_between(start, end):
    i = s.index(start); j = s.index(end, i) + len(end)
    return s[i:j]

# rem:tl5-cip-axes: add the axis lemma
old = para_between('**Remark {#rem:tl5-cip-axes}**', 'β = −2e^(2W) g⁻¹(dv, dx) and dx = 0 there.')
body = ' '.join(old.split('\n'))
new = wrap(body + " By [[lem:tl5-cip-axis]] (a), the functions R, P, Q, W and β of a solution are smooth functions of "
"(u, v, x) up to the axes.")
rep(old, new)

# regularity remark and the new subsection before it
old = para_between('**Remark {#rem:tl5-cip-regularity}**', 'data in the gauge satisfying the constraints, and [[thm:tl5-cip]] applies to them.')
staged = "\n\n".join([
"#### The problem at 10 l5 in two stages {#sec:tl5-cip-staged}",
wrap("The data of [[def:tl5-problem]] are not smooth on N, but they are smooth on the parts of N on which env is the "
"restriction of an analytic function, and for u* < u₀, with u₀ as in [[lem:tl5-seed]] (a), the seed covers "
"[−10, u*] × [0, 1/2] × S³ and solves the problem there. So the problem splits into the seed and two characteristic problems with smooth data, to "
"which [[thm:tl5-cip]] applies. Below, g_N denotes the field on N, in the sense of [[def:tl5-cip-data]], that has in the "
"variables of [[lem:tl5-cip-form]] (b) the data's R, P, Q, W and β; it is G-invariant and in double-null form, smooth on "
"N ∩ {v ≤ 1/2}, on N ∩ {1/2 ≤ v ≤ 7/2} and on N ∩ {v ≥ 7/2}, and of class C³ in v on N (the paragraph after "
"[[lem:tl5-cip-shift]])."),
wrap("**Corollary {#cor:tl5-cip-staged}** (The problem at 10 l5 in two stages.) Fix a seed and u* ∈ (−10, u₀), with u₀ as in "
"[[lem:tl5-seed]] (a), and let g_N be as above."),
wrap("(a) For v* ∈ (1/2, 7/2], the field equal to the seed on N₀ = [−10, u*] × {1/2} × S³ and to g_N on "
"N₁ = {−10} × [1/2, v*] × S³ is smooth characteristic data in the gauge satisfying [[eq:tl5-cip-constraints]]. So "
"(F1)–(F3) of [[thm:tl5-cip]] hold for it; its solutions are called solutions of the first stage."),
wrap("(b) Let g₁ be a solution of the first stage on D_(7/2), and v* > 7/2. The field equal to g₁ on "
"[−10, u*] × {7/2} × S³ and to g_N on {−10} × [7/2, v*] × S³ is, after the translation v ↦ v − 3, smooth characteristic "
"data in the gauge satisfying [[eq:tl5-cip-constraints]]. So (F1)–(F3) hold for it; its solutions, translated back to "
"regions [−10, u*] × [7/2, s] × S³, are called solutions of the second stage."),
wrap("(c) Let s ∈ (1/2, 7/2] and g₁ be a solution of the first stage on D_s. The metric equal to the seed on "
"[−10, u*] × [0, 1/2] × S³ and to g₁ on D_s is a solution of [[def:tl5-problem]] on [−10, u*] × [0, s] × S³; it is of "
"class C³, with Lipschitz derivatives of order 3, and smooth on each of the two pieces, and its R, P, Q, W and β are C³ "
"functions of (u, v, x). If s = 7/2 and g₂ is a solution of the second stage on [−10, u*] × [7/2, s₂] × S³, the metric "
"equal to g₂ there and to the former one on [−10, u*] × [0, 7/2] × S³ is a solution on [−10, u*] × [0, s₂] × S³ with "
"the same properties. Conversely, let g′ be a solution of [[def:tl5-problem]] on [−10, u*] × [0, s′] × S³, s′ > 1/2, "
"whose restrictions to [−10, u*] × [0, 1/2] × S³, to [−10, u*] × [1/2, min(s′, 7/2)] × S³ and, if s′ > 7/2, to "
"[−10, u*] × [7/2, s′] × S³ are smooth. Then g′ is the seed on the first of these sets, a solution of the first stage on "
"the second and a solution of the second stage on the third; by (F2), there is at most one such g′ for each s′."),
wrap("*Proof.* (a) By [[lem:tl5-seed]] (a), every (u, v) with −10 ≤ u ≤ u* and 0 ≤ v ≤ 1/2 lies in D_seed: for u ≤ −1 "
"every v ≥ 0 does, and for −1 < u ≤ u* those with v < 2u + ln((1 − u)/(1 + u)) do, a bound that exceeds 1/2 as u < u₀. "
"So the seed, real-analytic on D_seed × S³ ([[lem:tl5-seed]] (b), (c)), is a smooth vacuum metric of the class in the "
"gauge on [−10, u*] × [0, 1/2] × S³, G-invariant and in double-null form ([[lem:tl5-cip-form]] (b)), and the field is "
"smooth on N₀; on N₁ it is smooth, as stated above. The two agree on S: by [[lem:tl5-seed]] (d), the seed induces on "
"{u = −10, 0 ≤ v ≤ 1/2} the data's W, P and Q, with R = r, which is r_s = R(r_s, x) at v = 1/2, and β = 0, which is the "
"data's β at v = 1/2; so W, b and γ agree on S, and with them the fields ([[lem:tl5-cip-form]] (a)). On N₁, "
"Ric(e₄, e₄) = Ric_vv is on {|x| < 1} the right side of [[eq:cone-raychaudhuri]] ([[lem:cone-raychaudhuri]]), which "
"vanishes by [[prop:cone-exact]], and it vanishes at x = ±1 by continuity; Ric(e₄, ∂_A) = 0 on N₁ by the choice of β "
"([[lem:tl5-cip-shift]]); and on N₀, Ric(e₃, e₃) is determined by the field on N₀, which the seed induces, so it "
"vanishes, the seed being vacuum."),
wrap("(b) g₁ is smooth on D_(7/2), G-invariant and in double-null form, so the field is smooth on [−10, u*] × {7/2} × S³; "
"on {−10} × [7/2, v*] × S³ it is smooth, as stated above. The two agree on {−10} × {7/2} × S³, as g₁ induces g_N on "
"N₁ ∩ D_(7/2). The constraints hold as in (a), with g₁, which is vacuum, in place of the seed. The translation "
"v ↦ v − 3 preserves the class, the gauge and the vacuum equations, and maps these hypersurfaces to N₀ and N₁ of "
"[[def:tl5-cip-data]] with v* − 3 in place of v*."),
wrap("(c) Write g for the glued metric, H := [−10, u*] × {1/2} × S³ and Z := {−10} × {1/2} × S³. The seed is smooth on "
"[−10, u*] × [0, 1/2] × S³ by (a), g₁ is smooth on D_s, and the two agree at every point of H, as g₁ induces the seed's "
"values on N₀. On Z the derivatives ∂_v^k of their W, b and γ are those of g_N along N, from below and from above "
"v = 1/2, since both induce g_N on their parts of N; as g_N is C³ in v on N, they agree for k ≤ 3. By "
"[[lem:tl5-cip-jets]] (a) with m = 3, I₁ = [0, 1/2] and I₂ = [1/2, s], the derivatives ∂_v^k of W, b and γ of the two "
"agree on H for k ≤ 3; so do the derivatives of these along H, and so all partial derivatives of order at most 3. By "
"[[lem:tl5-cip-extend]] (b), the components of g in charts of S³ are C³ on [−10, u*] × [0, s] × S³; their derivatives "
"of order 3 are Lipschitz on compact convex sets of a chart, being smooth on each piece, as a segment meets "
"{v = 1/2} at most once or lies in it. So g is a G-invariant metric of class C³ in double-null form, and Ric(g), "
"which is continuous, vanishes on both pieces and hence everywhere. The functions R, P, Q, W and β of g₁ are smooth on "
"[−10, u*] × [1/2, s] × [−1, 1] by [[lem:tl5-cip-axis]] (a), and those of the seed are smooth on "
"[−10, u*] × [0, 1/2] × [−1, 1], P, Q and β being 0 and R and W not depending on x. For |x| < 1 their partial "
"derivatives of order at most 3 from the two sides of v = 1/2 are the same expressions in those of the components of g "
"in the chart (x, φ1, φ2), so they agree, and at x = ±1 they agree by continuity; by [[lem:tl5-cip-extend]] (b) in the "
"variables (u, v, x), they are C³. Finally g induces the data on C₀ and on N ∩ {v ≤ 1/2} ([[lem:tl5-seed]] (d) and the "
"sentence after [[def:tl5-problem]]) and on N ∩ {1/2 ≤ v ≤ s}; so it is a solution of [[def:tl5-problem]]. The second "
"gluing is the same argument at v = 7/2, with g₁ and g₂ in place of the seed and g₁, I₁ = [1/2, 7/2] and "
"I₂ = [7/2, s₂]."),
wrap("Conversely, the restrictions of g′ are G-invariant vacuum metrics in double-null form ([[lem:tl5-cip-form]] (b)). "
"On {v = 0} and on N ∩ {v ≤ 1/2}, g′ and the seed have the data's R, P, Q, W and β, which determine the metric on "
"{|x| < 1} and by continuity everywhere; so by [[prop:tl5-cip-unique]], after the translation v ↦ v + 1/2 and with "
"s = v* = 1, g′ is the seed on [−10, u*] × [0, 1/2] × S³. Then its restriction to [−10, u*] × [1/2, min(s′, 7/2)] × S³ "
"induces the data of the first stage and so is a solution of the first stage; and if s′ > 7/2, its restriction to "
"[−10, u*] × [7/2, s′] × S³ is a solution of the second stage for the restriction of g′ to D_(7/2). By (F2) for each "
"stage, g′ is determined by s′. ∎"),
wrap("**Remark {#rem:tl5-cip-regularity}** (Regularity.) [[thm:tl5-cip]] is proved for smooth data, and smoothness "
"enters at three places: [[thm:std-ctg-neighbourhood]] is a theorem about smooth data; the common extension in the "
"proof of [[prop:tl5-cip-unique]] uses derivatives of all orders, and the linear theory of [[thm:std-bgp-cauchy]] is for "
"smooth coefficients; and the gluing in (F3) uses derivatives of all orders. The data of [[def:tl5-problem]] are C³ and "
"not C⁴ in v at v = 1/2 and v = 7/2, as env is ([[rem:envelope-regularity]]), but they are smooth on each stage, and "
"[[cor:tl5-cip-staged]] applies the theorem stage by stage. Only the gluing across v = 1/2 and v = 7/2 is done in finite "
"regularity, by [[lem:tl5-cip-jets]] (a) with m = 3, and the solutions of [[cor:tl5-cip-staged]] (c) are of class C³ and "
"not C⁴, since the fourth derivatives in v of P and Q on N jump at v = 1/2 and v = 7/2. No theorem of finite regularity "
"is used, and the regularity of the data is no obstruction to existence on a given region: what "
"[[lem:tl5-continuation]] needs beyond [[thm:tl5-cip]] is (H1)–(H3) ([[rem:tl5-beyond]]). For an envelope that is "
"smooth on ℝ and vanishes outside [1/2, 7/2], the data on N would be smooth, and the theorem would apply in one stage, "
"posed on {v = 0} and N after a translation in v, as long as the R of the Raychaudhuri constraint stays positive."),
])
rep(old, staged)
open(P, 'w', encoding='utf-8').write(s)
print('done')
