import sys
R='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/'
def lines(ch,a,b):
    L=open(R+'chapters/'+ch).read().split('\n')
    return '\n'.join(L[a-1:b])
c87='87-ten-l5.md'; c90='90-scope.md'; c01='01-introduction.md'; c03='03-theorems.md'; c95='95-standard-results.md'
c98='98-references.md'
out=[]
A=out.append
A("""### Placement

This part and the crosswalk rows below are instructions for merging; they are not chapter text. Line numbers are those
of the chapter sources at the time of writing and serve only to find the place; each old text is quoted exactly, and
each new text replaces it as a whole, with the line breaks shown.

*1. Where the section goes.* The section above, from its heading through [[rem:tl5-cip-regularity]], is inserted in
[[ch:ten-l5]] after the paragraph that ends [[rem:tl5-how-checked]], whose last line is "one these rules give;
[[sec:tab-d-tables]] says where they differ." (line 1146), and before the heading "### Continuation beyond the seed
{#sec:tl5-beyond}" (line 1148), with one blank line before and one after. It defines sec:tl5-cip, sec:tl5-cip-form,
def:tl5-cip-null, lem:tl5-cip-form, eq:tl5-cip-form, lem:tl5-cip-causal, lem:tl5-cip-frame, eq:tl5-cip-ricci,
eq:tl5-cip-connection, sec:tl5-cip-data, def:tl5-cip-data, eq:tl5-cip-constraints, lem:tl5-cip-shift,
eq:tl5-cip-shift, sec:tl5-cip-uniqueness, lem:tl5-cip-extend, lem:tl5-cip-wave, lem:tl5-cip-jets,
prop:tl5-cip-unique, sec:tl5-cip-existence, def:tl5-cip-development, lem:tl5-cip-chart, thm:tl5-cip,
rem:tl5-cip-axes and rem:tl5-cip-regularity, none of which is defined elsewhere. It cites only labels that the chapters
define, and thm:std-cp-rendall, which item 13 adds to [[app:standard-results]]. No number already printed changes.

*2. [[ch:ten-l5]], the opening paragraph (lines 17–19).* Old:
""")
A(lines(c87,17,19))
A("""
New:
""")
A("""have explicit residual bounds ([[sec:tl5-residuals]]). For smooth data the characteristic problem in the gauge has local
existence, uniqueness and continuation ([[thm:tl5-cip]]), and a continuation lemma states what existence beyond the
seed would further need ([[lem:tl5-continuation]]). No existence is proved beyond the seed, and [[rem:tl5-beyond]] says
why. Numerical observations, which no proof uses, are kept as remarks.""")
A("""
*3. [[prop:cone-exact]], the paragraph after its statement (lines 446–447).* Old:
""")
A(lines(c87,446,447))
A("""
New:
""")
A("""The data (R, P, Q, W) therefore satisfy the Raychaudhuri constraint exactly: Ric_vv[R] = 0 on the whole cone, by
[[eq:cone-ricvv]]. The constraint Ric_vx determines the shift on the cone; [[lem:tl5-cip-shift]] solves it.""")
A("""
*4. [[def:tl5-problem]] (lines 568–575).* Old:
""")
A(lines(c87,568,575))
A("""
New:
""")
A("""**Definition {#def:tl5-problem}** (The characteristic problem at 10 l5.) Fix a seed and u* ∈ (−10, 0), and let
C₀ := {v = 0, −10 ≤ u ≤ u*} and N := {u = −10, v ≥ 0}. The data on C₀ are those of the seed: R = −u, P = Q = β = 0
and e^(2W) = 1/2. The data on N are W, P and Q of [[eq:cone-data]], with r the parameter of [[eq:cone-v]], and the R
of [[prop:cone-exact]]; on N ∩ {v ≤ 1/2} the shift is β = 0, and beyond it is the solution of the constraint
Ric_vx = 0 with β = ∂_vβ = 0 at v = 1/2, which exists, is unique, and is smooth in x and of class C² in v
([[lem:tl5-cip-shift]] and the paragraph after it). A solution on a set D ⊂ {−10 ≤ u ≤ u*, v ≥ 0} × S³ is a
T²-invariant vacuum metric of the class in the gauge on D, whose R, P, Q, W and β are C² functions of (u, v, x) on D
and whose values on D ∩ C₀ and D ∩ N are the data.""")
A("""
*5. [[sec:tl5-beyond]], its first paragraph (lines 1150–1151).* Old:
""")
A(lines(c87,1150,1151))
A("""
New:
""")
A("""The following lemma reduces existence beyond the seed to an a priori estimate on the whole region and a closing
condition; the local existence, uniqueness and continuation of the characteristic problem in the gauge that it uses are
[[thm:tl5-cip]].""")
A("""
*6. [[lem:tl5-continuation]], its statement (lines 1153–1178).* Old:
""")
A(lines(c87,1153,1178))
A("""
New:
""")
A("""**Lemma {#lem:tl5-continuation}** (Existence by continuity.) Let u* ∈ (−10, 0) and v* > 1/2, and let smooth
characteristic data in the gauge ([[def:tl5-cip-data]]) be given on N₀ := {v = 1/2, −10 ≤ u ≤ u*} × S³ and
N₁ := {u = −10, 1/2 ≤ v ≤ v*} × S³, satisfying the characteristic constraints [[eq:tl5-cip-constraints]]. Put
D := {−10 ≤ u ≤ u*, 1/2 ≤ v ≤ v*} × S³ and D_s := D ∩ {v ≤ s}, and call a solution on D_s a smooth T²-invariant
vacuum metric of the class on D_s, in the gauge, that induces the data. Suppose that to every solution g on a D_s and
every σ ∈ [1/2, s] a number y_σ(g) ≥ 0 is assigned, depending only on the restriction of g to D_σ and continuous in σ,
and that there are A, B > 0 such that:

(H1) y_s(g) ≤ A + B y_s(g)² for every solution g on every D_s;

(H2) for every k ≥ 0 there is C_k such that every solution g on a D_s with y_σ(g) ≤ 2A for all σ ∈ [1/2, s] has its
components and their derivatives of order at most k, and the components of g⁻¹, bounded by C_k on D_s, in a fixed
finite atlas of [−10, u*] × [1/2, v*] × S³;

(H3) 4AB < 1, and y_(1/2)(g) ≤ A for every solution g.

Then there is a solution g on D, and y_σ(g) ≤ 2A for every σ ∈ [1/2, v*].""")
A("""
*7. The paragraph after [[lem:tl5-continuation]] (lines 1180–1195).* Old:
""")
A(lines(c87,1180,1195))
A("""
New:
""")
A("""The proof uses three properties of the characteristic problem in the gauge, for the data of the lemma: (F1) there
are s ∈ (1/2, v*] and a solution on D_s; (F2) two solutions on the same D_s coincide; (F3) a solution on D_s with
s < v* is the restriction of a solution on D_(s′) for some s′ ∈ (s, v*]. For smooth data satisfying the constraints
these are [[thm:tl5-cip]]. Its proof does not use the uniqueness of a maximal development, which [CP12, Section 4.3,
p. 16] and the proof of [CCTW16, Theorem 5.3, p. 55] leave aside: [[thm:std-ctg-neighbourhood]] is used only for the
existence of one development, on which double-null coordinates cover a region D_s ([[lem:tl5-cip-chart]]), uniqueness
is proved in the gauge, for vacuum metrics in double-null form on the regions D_s, axes included
([[prop:tl5-cip-unique]]), and the symmetry of the class follows from the uniqueness. No proof in this paper uses the
lemma.""")
A("""
*8. The proof of [[lem:tl5-continuation]] (lines 1204, 1208–1209 and 1212).* Old (line 1204):
""")
A(lines(c87,1204,1204))
A("""
New (line 1204, followed by line 1205 unchanged):
""")
A("""I is not empty. By (F1) of [[thm:tl5-cip]] there is a solution g on some D_(s₁); y_(1/2)(g) ≤ A < 2A by (H3), and
y_σ(g) is continuous in""")
A("""
and line 1205 becomes "σ, so y_σ(g) ≤ 2A on [1/2, s₂] for some s₂ ∈ (1/2, s₁], and s₂ ∈ I." unchanged; the paragraph may
be refilled. Old (lines 1208–1209):
""")
A(lines(c87,1208,1209))
A("""
New:
""")
A("""is a solution on D_σ, so (H1) and y_σ(g) ≤ 2A give y_σ(g) ≤ A + 4A²B < 2A; at σ = 1/2, y_(1/2)(g) ≤ A by (H3). By
(F3) of [[thm:tl5-cip]], g is the restriction of a solution g′ on some D_(s′), s′ > s, and since y_σ(g′) is continuous
in σ and""")
A("""
Old (line 1212):
""")
A(lines(c87,1212,1212))
A("""
New:
""")
A("""I is closed. Let s_n ∈ I increase to s̄ ≤ v*, with solutions g_n on D_(s_n). By (F2) of [[thm:tl5-cip]], g_m
restricted to D_(s_n)""")
A("""
(the paragraphs may be refilled; no other word of the proof changes).

*9. [[rem:tl5-beyond]] (lines 1229–1238).* Old:
""")
A(lines(c87,1229,1238))
A("""
New:
""")
A("""**Remark {#rem:tl5-beyond}** (Why no existence is claimed beyond the seed.) [[lem:tl5-continuation]] concerns smooth
data, for which (F1)–(F3) hold ([[thm:tl5-cip]]). The data of [[def:tl5-problem]] are not smooth: env is C³ and not C⁴
at v = 1/2 and v = 7/2 ([[rem:envelope-regularity]]), and so are the fields P and Q on N there. [[thm:tl5-cip]] is
proved for smooth data, and no result quoted in [[app:standard-results]] gives (F1) for data of this regularity
([[rem:tl5-cip-regularity]]); a version of [[thm:tl5-cip]] or of [[lem:tl5-continuation]] for data of finite
regularity is not stated in this paper. Whatever the data, (H1) is an estimate on all of D, axes included. An estimate
for the linearised problem on a truncated domain of dependence that avoids the axes would not give (H1): no such domain
contains a region of the form D_s, since D_s contains the axes. The residual bounds of [[sec:tl5-residuals]] hold at
points and on boxes of the region Π of [[eq:tl5-region]], which is not of the form D_s, and are not bounds of a norm
over a region D_s. So (H1)–(H3) are established in this paper for no region D with v* > 1/2, and no existence beyond
v = 1/2 is claimed.""")
A("""
*10. [[ch:scope]], [[sec:scope-ten-l5]], its second paragraph (lines 212–223).* Old:
""")
A(lines(c90,212,223))
A("""
New:
""")
A("""Posed as a characteristic initial value problem in double-null gauge, the problem at 10 l5 has a solution where the
solution is the seed, v ≤ 1/2 in units of the horizon radius; and wherever a vacuum solution exists in the gauge with the
seed's transverse derivative of R on the seed's cone, its leaves inside the seed's horizon generator are outer trapped,
and its T²-invariant marginally outer trapped sections lie at or outside that generator ([[thm:ten-l5]]). For smooth
data the characteristic problem in the gauge has local existence, uniqueness and continuation, uniqueness holding for
vacuum metrics in double-null form on regions that contain the axes ([[thm:tl5-cip]], [[prop:tl5-cip-unique]]). No
existence is claimed for v > 1/2: the continuation lemma concerns smooth data, the data at 10 l5 are C³ and not smooth,
and no result quoted here gives even local existence for them, its a priori estimate is one on a whole region, the axes
included, and the residual bounds proved hold at points and on boxes of a region not of that form ([[thm:ten-l5]],
[[lem:tl5-continuation]], [[rem:tl5-beyond]], [[rem:tl5-cip-regularity]]). Beyond v = 1/2 the shift on the outgoing
data cone is the solution of its constraint ([[lem:tl5-cip-shift]]). The size of the constant of a linear estimate on a
numerical solution at the first seed, and with it how far the closing condition of the continuation lemma lies from the
residual bounds proved, is a numerical observation that no proof uses ([[rem:tl5-constants]]).""")
A("""
*11. [[ch:introduction]] (lines 155–157).* No change is needed: the sentence states existence where the solution is
the seed, which stands. If the local theory is to be named there, old:
""")
A(lines(c01,155,157))
A("""
New:
""")
A("""high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a
prescribed wavelength of 10 l5; there existence holds where the solution is the seed ([[thm:ten-l5]]), and for smooth
data the characteristic problem in the gauge is solved locally ([[thm:tl5-cip]]). [[ch:scope]]
collects these statements.""")
A("""
*12. [[ch:theorems]] (lines 380–381).* No change is needed, for the same reason. If wanted, old:
""")
A(lines(c03,380,381))
A("""
New:
""")
A("""  the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5
  there is no separation of scales, existence holds where the solution is the seed ([[thm:ten-l5]]), and for smooth
  data the characteristic problem in the gauge has local existence, uniqueness and continuation ([[thm:tl5-cip]]).""")
A("""
*13. [[app:standard-results]].* (i) The entry [[thm:std-seeley]] (lines 730–734) is extended by the construction that
the proof of [[lem:tl5-cip-extend]] (a) uses, read in [See64] on p. 625. Old:
""")
A(lines(c95,730,734))
A("""
New:
""")
A("""**Theorem {#thm:std-seeley}** ([See64, Theorem and Lemma, p. 625].) For x ∈ ℝⁿ and t ∈ ℝ, let S₊ = ℝⁿ × {t > 0} and
"D₊ = {f : f ∈ C^∞(S₊), f and all its derivatives have continuous limits as t → 0+}". D₊ "has the topology of uniform
convergence of each derivative on compact subsets of the closure of S₊ in ℝ^(n+1), and C^∞(ℝ^(n+1)) has a corresponding
topology". "There is a continuous linear extension operator E : D₊ → C^∞(ℝ^(n+1)) such that Ef(x, t) = f(x, t) for
t > 0." The proof takes sequences with "(i) b_k < 0 (ii) Σ|a_k||b_k|^n < ∞ for n = 0, 1, 2, …, (iii)
Σ_0^∞ a_k(b_k)^n = 1 for n = 0, 1, 2, …, and (iv) b_k → −∞", and "a C^∞ function [φ] on ℝ¹ with φ(t) = 1 for
0 ≤ t ≤ 1, φ(t) = 0 for t ≥ 2", and sets "For t < 0 define (Ef)(x, t) = Σ_0^∞ a_k φ(b_k t) f(x, b_k t)"; "because
b_k → −∞, the sum is finite for each t < 0; because Σ|a_k||b_k|^n < ∞, all derivatives of Ef converge as t → 0−, and
uniformly in each bounded set {|x| ≤ R}; because Σ_0^∞ a_k(b_k)^n = 1, these limits agree with those for t → 0+".""")
A("""
(ii) A new entry, inserted after [[thm:std-ctg-neighbourhood]] (after its last line, "suitable Sobolev spaces" (p. 3).,
line 471, with one blank line before):
""")
A("""**Theorem {#thm:std-cp-rendall}** ([CP12, Theorem 2.1, p. 5; (13), p. 4].) "Theorem 2.1 (Rendall) Consider two smooth
hypersurfaces N₁ and N₂ in an (n + 1)-dimensional manifold with transverse intersection along a smooth submanifold S in
adapted null coordinates. Let γ_AB be a smooth family of Riemannian metrics on N₁ ∪ N₂, continuous at S. Moreover, let
Ω, ∂₁Ω, ∂₂Ω, f and f_A, A = 3, …, n + 1, be smooth fields on S, where we assume Ω and f to be nowhere vanishing on S.
Then there exists an open neighbourhood U of S in the region {x¹ ≥ 0, x² ≥ 0}, a unique function Ω on (N₁ ∪ N₂) ∩ U
and a unique smooth Lorentz metric g_μν on U such that (i) g_μν satisfies the vacuum Einstein equations, (ii)
g_AB = Ω²γ_AB, (iii) Ω induces the given data on S, g₁₂|_S = f and ζ_A = f_A." Here, by (13), "Let L and L̲ be two
null normals to a codimension-two spacelike hypersurface S satisfying g(L, L̲) = −2. Christodoulou [13] defines the
torsion one-form of S by the formula ζ(X) = (1/2) g(∇_X L, L̲)", and in the approach that the theorem summarises the
coordinate along the generators of each hypersurface is an affine parameter (p. 4).""")
A("""
No other entry changes. [[thm:std-ctg-neighbourhood]], [[thm:std-bgp-causal]], [[thm:std-bgp-development]],
[[def:std-normally-hyperbolic]], [[thm:std-bgp-cauchy]] and [[thm:std-cbcm-reduced]] are used as they stand.

*14. [[ch:references]].* No new entry: [CP12], [CTG23], [CCTW16], [See64], [BGP] and [CBCM10] are present. The entry
[CCTW16] (lines 26–28) may receive its volume, "Dissertationes Math. 515 (2016), 72 pp.", as the journal prints it.
""")
sys.stdout.write('\n'.join(out))
