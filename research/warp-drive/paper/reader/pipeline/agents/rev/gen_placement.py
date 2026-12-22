import re, sys
sys.path.insert(0, '.')
from wrap import wrap
R = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
P = R + 'proofs/P-F123.md'
def lines(ch, a, b):
    L = open(R + 'chapters/' + ch, encoding='utf-8').read().split('\n')
    return '\n'.join(L[a-1:b])

def block(ch, a, b):
    src = open(R + 'chapters/' + ch, encoding='utf-8').read()
    assert src.count(a) == 1, (ch, a)
    i = src.index(a); i = src.rfind('\n', 0, i) + 1
    j = src.index(b, i) + len(b)
    assert src[j] == '\n', (ch, b)
    l0 = src[:i].count('\n') + 1; l1 = l0 + src[i:j].count('\n')
    return src[i:j], l0, l1
def rng(l0, l1):
    return '%d–%d' % (l0, l1)
c87 = '87-ten-l5.md'; c90 = '90-scope.md'; c01 = '01-introduction.md'; c03 = '03-theorems.md'; c00 = '00-front.md'
s = open(P, encoding='utf-8').read()
i0 = s.index('### Placement'); i1 = s.index('### Crosswalk rows')
pl = s[i0:i1]
ms = list(re.finditer(r'(?m)^\*(\d+)\. ', pl))
head = pl[:ms[0].start()]
items = {}
for k, m in enumerate(ms):
    e = ms[k+1].start() if k + 1 < len(ms) else len(pl)
    items[int(m.group(1))] = pl[m.start():e].rstrip('\n')
def renum(t, n):
    return re.sub(r'^\*\d+\. ', '*%d. ' % n, t, count=1)
def oldnew(title, pairs):
    out = [title]
    for (lab_old, old, lab_new, new) in pairs:
        out.append(lab_old); out.append(old); out.append(lab_new); out.append(new)
    return '\n\n'.join(out)
W = wrap
out = []
# 1
it1 = items[1]
it1 = it1.replace('eq:tl5-cip-form, lem:tl5-cip-causal', 'eq:tl5-cip-form, lem:tl5-cip-axis, lem:tl5-cip-causal')
it1 = it1.replace('def:tl5-cip-development, lem:tl5-cip-chart', 'def:tl5-cip-development, lem:tl5-cip-data-extend, lem:tl5-cip-dn-form, lem:tl5-cip-chart')
it1 = it1.replace('rem:tl5-cip-axes and rem:tl5-cip-regularity', 'rem:tl5-cip-axes, sec:tl5-cip-staged, cor:tl5-cip-staged and rem:tl5-cip-regularity')
it1 = it1.replace('which item 13 adds', 'which item 16 adds')
assert 'lem:tl5-cip-axis' in it1 and 'item 16' in it1 and 'cor:tl5-cip-staged' in it1
NUMS = open('nums.txt', encoding='utf-8').read().strip() if __import__('os').path.exists('nums.txt') else 'NUMBERS'
it1j = ' '.join(it1.split('\n'))
o = ' No number already printed changes.'
assert it1j.count(o) == 1
it1j = it1j.replace(o, ' The results after the insertion point in [[ch:ten-l5]], and the entries of [[app:standard-results]] '
    'after [[thm:std-ctg-neighbourhood]], are renumbered at assembly (' + NUMS + '); no numerical value changes.')
it1 = W(it1j + ' The proof of [[thm:ten-l5]] (b) cites [[cor:tl5-cip-staged]], and [[def:tl5-problem]] cites '
        '[[lem:tl5-cip-shift]], both of which come later in the chapter, as (c) of the theorem already cites '
        '[[prop:tl5-leaves]]; there is no circularity, as the corollary does not use [[thm:ten-l5]] and the lemma does '
        'not use [[def:tl5-problem]].')
out.append(it1)
# 2
B2 = block(c87, 'The chapter proves the following.', 'kept as remarks.')
out.append(oldnew('*2. [[ch:ten-l5]], the second paragraph of the opening (lines %s).* Old:' % rng(B2[1], B2[2]), [('', B2[0], 'New:', W(
"The chapter proves the following. The problem has a solution where the solution is the seed and, for u* < u₀ (u* and "
"u₀ as in [[def:tl5-problem]] and [[lem:tl5-seed]] (a)), also on a strip 1/2 ≤ v ≤ s beyond it, whose width is not "
"estimated; that solution is smooth beyond the seed and of class C³ ([[thm:ten-l5]]). Wherever a vacuum solution exists "
"in the gauge with the seed's transverse derivative of R on the seed's cone, its leaves inside the seed's horizon "
"generator are outer trapped, and its T²-invariant marginally outer trapped sections lie at or outside that generator "
"and, under a condition on the generators through them, in an explicit band ([[prop:tl5-leaves]], [[cor:tl5-mots]]). "
"On the data cone the outgoing constraint has exact solutions, and an explicit approximant satisfies it up to an "
"explicit residual ([[sec:cone-approximant]]). Two explicit metrics of the class on a region beyond the seed have "
"explicit residual bounds ([[sec:tl5-residuals]]). For smooth data the characteristic problem in the gauge has local "
"existence, uniqueness and continuation ([[thm:tl5-cip]]); the data at 10 l5 are smooth on two stages, to each of which "
"it applies ([[cor:tl5-cip-staged]]), and a continuation lemma states what existence on a given region beyond the seed "
"would further need ([[lem:tl5-continuation]]). No existence is proved beyond the strip, and [[rem:tl5-beyond]] says "
"why. Numerical observations, which no proof uses, are kept as remarks."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 3
out.append(renum(items[3], 3))
# 4
B4 = block(c87, '**Definition {#def:tl5-problem}**', 'D ∩ N are the data.')
out.append(oldnew('*4. [[def:tl5-problem]] (lines %s).* Old:' % rng(B4[1], B4[2]), [('', B4[0], 'New:', W(
"**Definition {#def:tl5-problem}** (The characteristic problem at 10 l5.) Fix a seed and u* ∈ (−10, 0), and let "
"C₀ := {v = 0, −10 ≤ u ≤ u*} and N := {u = −10, v ≥ 0}. The data on C₀ are those of the seed: R = −u, P = Q = β = 0 "
"and e^(2W) = 1/2. The data on N are W, P and Q of [[eq:cone-data]], with r the parameter of [[eq:cone-v]], and the R "
"of [[prop:cone-exact]]; on N ∩ {v ≤ 1/2} the shift is β = 0, and beyond it is the solution of the constraint "
"Ric_vx = 0 with β = ∂_vβ = 0 at v = 1/2, which exists, is unique, is smooth in x and of class C⁴ in v, and is smooth "
"on N ∩ {1/2 ≤ v ≤ 7/2} and on N ∩ {v ≥ 7/2} ([[lem:tl5-cip-shift]] and the paragraph after it). A solution on a set "
"D ⊂ {−10 ≤ u ≤ u*, v ≥ 0} × S³ is a T²-invariant vacuum metric of the class in the gauge on D, whose R, P, Q, W and β "
"are C² functions of (u, v, x) on D and whose values on D ∩ C₀ and D ∩ N are the data."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 5
B5 = block(c87, '(b) the characteristic problem of [[def:tl5-problem]] has a solution', 'the data on D⁰ ∩ C₀ and on D⁰ ∩ N;')
B5b = block(c87, 'No existence is asserted for v > 1/2:', 'do not provide it.')
t5 = '\n\n'.join([
'*5. [[thm:ten-l5]], its part (b) (lines %s) and the sentence after its statement (lines %s).* Old (lines %s):' % (rng(B5[1], B5[2]), rng(B5b[1], B5b[2]), rng(B5[1], B5[2])), B5[0], 'New:', W(
"(b) the characteristic problem of [[def:tl5-problem]] has a solution where the solution is the seed: on "
"D⁰ := ({−10 ≤ u ≤ u*, 0 ≤ v ≤ 1/2} ∩ D_seed) × S³, which is all of {−10 ≤ u ≤ u*, 0 ≤ v ≤ 1/2} × S³ when u* < u₀ "
"([[lem:tl5-seed]] (a)), the seed of [[lem:tl5-seed]] is a smooth vacuum metric of the class in the gauge that induces "
"the data on D⁰ ∩ C₀ and on D⁰ ∩ N; and when u* < u₀ the problem also has a solution beyond the seed: for some "
"s ∈ (1/2, 7/2] there is a solution on {−10 ≤ u ≤ u*, 0 ≤ v ≤ s} × S³ that is the seed for v ≤ 1/2 and smooth for "
"v ≥ 1/2, of class C³, and no other solution there has smooth restrictions to {v ≤ 1/2} and to {v ≥ 1/2};"),
'Old (lines %s):' % rng(B5b[1], B5b[2]), B5b[0], 'New:', W(
"Existence beyond v = 1/2 is asserted only on the strip of (b), whose width s − 1/2 is not estimated: "
"[[lem:tl5-continuation]] states what existence on a given region would need, and [[rem:tl5-beyond]] why the bounds "
"proved in this chapter do not provide it.")])
t5 = t5.replace('Old (lines\n', 'Old (lines ')
out.append(W(t5.split('\n\n')[0]) + '\n\n' + '\n\n'.join(t5.split('\n\n')[1:]))
# 6
B6 = block(c87, '*Proof.* (a) is [[prop:tl5-scales]].', 'outer trapped section. ∎')
out.append(oldnew('*6. The proof of [[thm:ten-l5]] (lines %s).* Old:' % rng(B6[1], B6[2]), [('', B6[0], 'New:', W(
"*Proof.* (a) is [[prop:tl5-scales]]. (b) D⁰ ⊂ D_seed × S³, so by [[lem:tl5-seed]] (b) and (c) the seed is a smooth "
"vacuum metric of the class in the gauge on D⁰, and by [[lem:tl5-seed]] (d) and the sentence after [[def:tl5-problem]] "
"it induces the data on D⁰ ∩ C₀ and D⁰ ∩ N. When u* < u₀, [[cor:tl5-cip-staged]] (a) and (F1) of [[thm:tl5-cip]] give "
"s ∈ (1/2, 7/2] and a solution of the first stage on [−10, u*] × [1/2, s] × S³, and by [[cor:tl5-cip-staged]] (c) it "
"continues the seed to a solution of class C³ on {−10 ≤ u ≤ u*, 0 ≤ v ≤ s} × S³, the only one there with smooth "
"restrictions to {v ≤ 1/2} and to {v ≥ 1/2}. (c) is [[prop:tl5-leaves]] and [[cor:tl5-mots]] (b) and (c), since "
"θ_S = 0 on a marginally outer trapped section. ∎"))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 7, 8 (old 5, 6)
out.append(renum(items[5], 7)); out.append(renum(items[6], 8))
# 9
B9 = block(c87, '(F1)–(F3) are the local existence, uniqueness and continuation', 'No proof in this paper uses the lemma.')
out.append(oldnew('*9. The paragraph after [[lem:tl5-continuation]] (lines %s).* Old:' % rng(B9[1], B9[2]), [('', B9[0], 'New:', W(
"The proof uses three properties of the characteristic problem in the gauge, for the data of the lemma: (F1) there are "
"s ∈ (1/2, v*] and a solution on D_s; (F2) two solutions on the same D_s coincide; (F3) a solution on D_s with s < v* "
"is the restriction of a solution on D_(s′) for some s′ ∈ (s, v*]. For smooth data satisfying the constraints these "
"are [[thm:tl5-cip]]. Its proof does not use the uniqueness of a maximal development, which [CP12, Section 4.3, p. 16] "
"and the proof of [CCTW16, Theorem 5.3, p. 55] leave aside: [[thm:std-ctg-neighbourhood]] is used only for the "
"existence of one development, on which double-null coordinates cover a region D_s ([[lem:tl5-cip-chart]]), uniqueness "
"is proved in the gauge, for vacuum metrics in double-null form on the regions D_s, axes included "
"([[prop:tl5-cip-unique]]), and the symmetry of the class follows from the uniqueness. For the problem of "
"[[def:tl5-problem]] with u* < u₀ the lemma applies stage by stage: to the data of the first stage of "
"[[cor:tl5-cip-staged]] (a), with v* ≤ 7/2, and, given a solution on the whole first stage, to the data of its second "
"stage, translated by v ↦ v − 3 ([[cor:tl5-cip-staged]] (b)); with the seed, the solutions it gives form a solution of "
"[[def:tl5-problem]] of class C³ ([[cor:tl5-cip-staged]] (c)). No proof in this paper uses the lemma."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 10 (old 8)
out.append(renum(items[8], 10))
# 11
B11 = block(c87, '**Remark {#rem:tl5-beyond}**', 'no existence beyond v = 1/2 is claimed.')
out.append(oldnew('*11. [[rem:tl5-beyond]] (lines %s).* Old:' % rng(B11[1], B11[2]), [('', B11[0], 'New:', W(
"**Remark {#rem:tl5-beyond}** (Why existence beyond the seed is claimed only on a strip.) [[lem:tl5-continuation]] "
"concerns smooth data, for which (F1)–(F3) hold ([[thm:tl5-cip]]). The data of [[def:tl5-problem]] are not smooth: env "
"is C³ and not C⁴ at v = 1/2 and v = 7/2 ([[rem:envelope-regularity]]), and so are the fields P and Q on N there. But "
"for u* < u₀ the problem splits into the seed and two stages with smooth data, whose solutions glue in class C³ "
"([[cor:tl5-cip-staged]]); so the regularity of the data is no obstruction: (F1) gives the strip of [[thm:ten-l5]] (b), "
"and the lemma applies stage by stage. What is missing for a given region D is (H1)–(H3). (H1) is an estimate on all of "
"D, axes included. An estimate for the linearised problem on a truncated domain of dependence that avoids the axes "
"would not give (H1): no such domain contains a region of the form D_s, since D_s contains the axes. The residual "
"bounds of [[sec:tl5-residuals]] hold at points and on boxes of the region Π of [[eq:tl5-region]], which is not of the "
"form D_s, and are not bounds of a norm over a region D_s. So (H1)–(H3) are established in this paper for no region D "
"with v* > 1/2, and no existence is claimed beyond the strip of [[thm:ten-l5]] (b), whose width is not estimated."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 12
B12 = block(c90, 'Posed as a characteristic initial value problem in double-null gauge', '([[rem:tl5-constants]]).')
out.append(oldnew('*12. [[ch:scope]], [[sec:scope-ten-l5]], its second paragraph (lines %s).* Old:' % rng(B12[1], B12[2]), [('', B12[0], 'New:', W(
"Posed as a characteristic initial value problem in double-null gauge, the problem at 10 l5 has a solution where the "
"solution is the seed, v ≤ 1/2 in units of the horizon radius, and, when the ingoing data cone ends at u* < u₀, where "
"−0.7698 < u₀ < −0.7697, also on a strip 1/2 ≤ v ≤ s beyond it, whose width is not estimated, smooth there and of "
"class C³; and wherever a vacuum solution exists in the gauge with the seed's transverse derivative of R on the seed's "
"cone, its leaves inside the seed's horizon generator are outer trapped, and its T²-invariant marginally outer trapped "
"sections lie at or outside that generator ([[thm:ten-l5]]). For smooth data the characteristic problem in the gauge "
"has local existence, uniqueness and continuation, uniqueness holding for vacuum metrics in double-null form on regions "
"that contain the axes ([[thm:tl5-cip]], [[prop:tl5-cip-unique]]); the data at 10 l5 are C³ and not smooth, but they "
"are smooth on two stages, to each of which it applies, and the solutions of the stages glue in class C³ "
"([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. No existence is claimed beyond the strip: "
"the continuation lemma, which applies stage by stage, needs an a priori estimate on a whole region, the axes included, "
"and a closing condition, and the residual bounds proved hold at points and on boxes of a region not of that form "
"([[lem:tl5-continuation]], [[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of "
"its constraint ([[lem:tl5-cip-shift]]). The size of the constant of a linear estimate on a numerical solution at the "
"first seed, and with it how far the closing condition of the continuation lemma lies from the residual bounds proved, "
"is a numerical observation that no proof uses ([[rem:tl5-constants]])."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 13
B13 = block(c01, 'high-frequency theorem, whose expansion parameter', 'collects these statements.')
out.append(oldnew('*13. [[ch:introduction]], [[sec:introduction-scope]] (lines %s).* Old:' % rng(B13[1], B13[2]), [('', B13[0], 'New:', W(
"high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a "
"prescribed wavelength of 10 l5; there existence holds where the solution is the seed and on a strip beyond it whose "
"width is not estimated ([[thm:ten-l5]]). [[ch:scope]] collects these statements."))]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 14
b = W("the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5 "
      "there is no separation of scales, and existence holds where the solution is the seed and on a strip beyond it whose "
      "width is not estimated ([[thm:ten-l5]]).", 118)
b = '\n'.join('  ' + l for l in b.split('\n'))
B14 = block(c03, "  the first stage's mean correction there ([[prop:lambda0]]", 'where the solution is the seed ([[thm:ten-l5]]).')
out.append(oldnew('*14. [[ch:theorems]], [[sec:further-results]] (lines %s).* Old:' % rng(B14[1], B14[2]), [('', B14[0], 'New:', b)]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 15
B15 = block(c00, 'curves of g_λ cross the boundary in a layer', 'existence holding where the solution is the seed.')
out.append(oldnew('*15. The abstract (lines %s of the front matter).* Recommended for consistency with [[thm:ten-l5]] (b). Old:' % rng(B15[1], B15[2]),
    [('', B15[0], 'New:',
      "curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5\n"
      "there is no separation of scales, existence holding where the solution is the seed and on a strip beyond it.")]).replace('Old:\n\n\n\n', 'Old:\n\n'))
# 16, 17 (old 13, 14)
it16 = renum(items[13], 16)
B16 = block('95-standard-results.md', '**Theorem {#thm:std-seeley}**', 't > 0."')
assert B16[0] in it16 and it16.count('(lines 730–734)') == 1
it16 = it16.replace('(lines 730–734)', '(lines %s)' % rng(B16[1], B16[2]))
src95 = open(R + 'chapters/95-standard-results.md', encoding='utf-8').read().split('\n')
L471 = [k for k, l in enumerate(src95, 1) if l == 'suitable Sobolev spaces" (p. 3).']
assert len(L471) == 1
i = it16.index('(ii) A new entry')
cp = '\n\n'.join([
W(("(ii) The entry [[thm:std-ctg-neighbourhood]] receives, after its last line, which ends \"(p. 3).\" (line %d), the "
  "following text, continuing its paragraph (the numbers [2] and […] are the sources' own):") % L471[0]),
W("The data are those of the theorem the authors recall in their Section 1 (p. 2): \"A classical theorem of Rendall […] "
  "shows that characteristic initial data for the vacuum Einstein equations on two three-dimensional characteristic "
  "hypersurfaces intersecting transversally at a submanifold S lead to a vacuum spacetime that covers a future "
  "neighborhood of S. The result has been extended to higher dimensions in [2]\", [2] being [CBCM10]. Their proof "
  "(Section 4, p. 10) is the argument of [CCTW16, Theorem 5.3], which recalls (p. 53) that \"in Rendall's scheme the "
  "starting point is an initial data symmetric tensor field γ = γ_AB(r, x^C)dx^A dx^B which is assumed to form a "
  "one-parameter family of Riemannian metrics r ↦ γ(r, x^A) on the level sets of r\" and that \"the characteristic data on "
  "each of N^± have to be complemented by certain data on N⁺ ∩ N⁻\". That proof (p. 55) begins: \"As shown in Section "
  "4.1.1, without loss of generality we can parameterise each of N^± as [0, ∞) × Y. Symmetry under interchange of u and "
  "v, together with the argument presented in Remark 3.12 shows that it suffices to establish that given b₀ > 0 there "
  "exists a∗ > 0 and a solution of the vacuum Einstein equations defined in a doubly-null coordinate system covering the "
  "set [0, a∗] × [0, b₀] × Y\", Y being N⁺ ∩ N⁻, and it works on \"a neighborhood V₀ of N in U on which we can introduce "
  "a coordinate system (u, v, x^A) comprising a pair of null coordinates u and v\" (p. 55). Their own proof, in every "
  "dimension, uses \"a coordinate system (x^μ) ≡ (u, v, x^A), A ∈ {2, . . . , n}, where ∇u and ∇v are null\" (p. 9)."),
W("(iii) A new entry, inserted after [[thm:std-ctg-neighbourhood]] as extended by (ii), with one blank line before:"),
W("**Theorem {#thm:std-cp-rendall}** ([CP12, Theorem 2.1, p. 5; pp. 3–4].) \"Theorem 2.1 (Rendall) Consider two smooth "
  "hypersurfaces N₁ and N₂ in an (n + 1)-dimensional manifold with transverse intersection along a smooth submanifold S "
  "in adapted null coordinates. Let γ_AB be a smooth family of Riemannian metrics on N₁ ∪ N₂, continuous at S. Moreover, "
  "let Ω, ∂₁Ω, ∂₂Ω, f and f_A, A = 3, …, n + 1, be smooth fields on S, where we assume Ω and f to be nowhere vanishing on "
  "S. Then there exists an open neighbourhood U of S in the region {x¹ ≥ 0, x² ≥ 0}, a unique function Ω on "
  "(N₁ ∪ N₂) ∩ U and a unique smooth Lorentz metric g_μν on U such that (i) g_μν satisfies the vacuum Einstein "
  "equations, (ii) ḡ_AB = Ω²γ_AB, (iii) Ω induces the given data on S, g₁₂|_S = f and ζ_A = f_A.\" In the adapted "
  "coordinates (p. 3) N₁ is {x¹ = 0} and N₂ is {x² = 0}, \"an overbar over a quantity denotes restriction to the initial "
  "data surface N₁ ∪ N₂\", and \"Rendall assumes moreover that x² is an affine parameter along the curves "
  "{x¹ = 0, x^A = const_A}, and that x¹ is an affine parameter along the curves {x² = 0, x^A = const_A}\". By (13), p. 4, "
  "\"Let L and L̲ be two null normals to a codimension-two spacelike hypersurface S satisfying g(L, L̲) = −2. "
  "Christodoulou […] defines the torsion one-form of S by the formula ζ(X) = (1/2) g(∇_X L, L̲)\"."),
W("No other entry changes. [[thm:std-bgp-causal]], [[thm:std-bgp-development]], [[def:std-normally-hyperbolic]], "
  "[[thm:std-bgp-cauchy]] and [[thm:std-cbcm-reduced]] are used as they stand."),
])
it16 = it16[:i] + cp
out.append(it16)
B17 = block('98-references.md', '- [CCTW16] A. Cabet', 'arXiv:1406.3009v2')
assert 'Dissertationes Math. 515 (2016), 1–67.' in B17[0]
B17b = block('98-references.md', '- [CTG23] P. T. Chruściel', 'arXiv:2305.07306v1')
assert B17b[0].count('in higher dimension*') == 1
out.append('\n\n'.join([
W("*17. The bibliography.* No new entry: [CP12], [CTG23], [CCTW16], [See64], [BGP] and [CBCM10] are present. (i) "
  "[CCTW16] (lines %s) already gives volume 515 and pages 1–67, as the publisher prints them; another merge applied "
  "them, and nothing changes here. (ii) [CTG23] (lines %s): the title on the title page of arXiv:2305.07306v1 ends "
  "\"characteristic Cauchy problem in higher dimensions\", where the entry has \"dimension\". Old:"
  % (rng(B17[1], B17[2]), rng(B17b[1], B17b[2]))),
B17b[0], 'New:', B17b[0].replace('in higher dimension*', 'in higher dimensions*')]))
newpl = head + '\n\n'.join(out) + '\n\n'
s = s[:i0] + newpl + s[i1:]
open(P, 'w', encoding='utf-8').write(s)
print('ok')
