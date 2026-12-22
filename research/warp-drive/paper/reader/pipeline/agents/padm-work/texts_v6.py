# New texts for P-ADM. Each item: (key, file, start, end, expect_prefix, new_text, title)
# Old text = lines start..end (1-based, inclusive) of the current chapter file.

DEF_BLOCK = """**Definition {#def:vi-c-admissible}** (Admissible points of the damping and gauge parameters.) Let
(v_C, e_C, C_0) := (½, 1/102400, 100), let c_C be the damping 1-form of [[sec:iv4-0]], and let c_Υ = ζ(|x|)|x|⁻¹dt and
c_(Υ,H) = −½χ(|x|)d|x| be the gauge 1-forms of row u1. For 𝗉 = (h, γ_(Υ,H), e_Υ, γ_Υ) ∈ (0, ∞)⁴ put γ_C := h⁻¹,
s_C := (1 − e_C)(1 − v_C)γ_C and z_Υ := 4e_Υγ_Υ², and let □^C_b, □^Υ_b and L_b be the operators of [[eq:iii-e-1-1]],
[[sec:iii-d-1]] and [[eq:iii-f-1-1]] with the damping (c_C, e_C, γ_C) and the gauge modification
E_Υ = (c_Υ, e_Υ, γ_Υ; c_(Υ,H), γ_(Υ,H)). The point 𝗉 is *admissible* if:

(AP0) s_C > 100, e_Υ < 1 and γ_Υ < ¼, and for every b in a neighbourhood of b₀ the indicial roots of □^C_b satisfy (C1)
of [[sec:iii-f1-1]];

(AP1) for every b in a neighbourhood of b₀, □^C_b has the properties (1) and (2) of [[thm:iii-e-1-1]]: mode stability
for σ ≠ 0, and the invertibility of P^C_b, with (H1)–(H4) and ½ + ϑ_ℋ < −C_0;

(AP2) the indicial roots of □^C_b satisfy (C4′) of [[sec:iii-f1-1]]: every non-real one with |ι − 1| ≤ 50 has non-integer
real part;

(AP3) there is a neighbourhood ℬ(γ_(Υ,H)) of b₀ (depending on 𝗉) such that for every b ∈ ℬ(γ_(Υ,H)) and every σ with Im
σ ≥ 0, (□^Υ_b)^(σ) is invertible, as a map 𝒳_σ → 𝒴_σ when σ ≠ 0, and as a map 𝒳_0 → 𝒴_0 for every s > 3/2 and every α
with α + 2 ∈ (0, ι^Υ_(s1,2)) when σ = 0 (the spaces of [[sec:iii-d1-1]]); this is the conclusion of [[prop:iii-d1-4-1]];

(AP4) Λ_tf(γ_Υ, e_Υ) < 1 ([[eq:tf-lambda]]), and for every b in a neighbourhood of b₀, (□^C_b)^(·) is tf-admissible
([[def:i-c-5-1]]) with every weight in (1, 2), as (4) of [[thm:iii-e-1-1]] asserts with every weight in [−C_0, 2).

Each condition is a property of 𝗉 alone, and [[thm:settling]] holds at every admissible point ([[thm:vi-c-adm-holds]]).
By (AP0), γ_C > 2s_C > 200, so γ_Cv_C > 100 and (C5) of [[sec:iii-g2-1]], γ_Cv_C ≥ ½, holds; z_Υ ∈ (0, ¼), so the results
of [[ch:s13]] and [[ch:s15]] stated for z ∈ (0, ½] apply; 2γ_Υ < ½ < s_C and γ_Υ < ⅜, so γ_Υ < min(½s_C, ⅜)
([[lem:iii-g1-1-1]]); and δ_♯ := (1 − e_Υ)γ_Υ lies in (0, ¼). (C1) and (C4) imply (C4′). By (AP0) and (AP4), L_b^(·) is
tf-admissible with every weight in (0, 1] for b near b₀ ([[prop:iii-f1-3-3]]); Λ_tf(γ_Υ, e_Υ) < 1 holds whenever e_Υ ≤ ½,
and at (γ_Υ, e_Υ) = (1/100, 1/100) it is below 1.0111·10⁻⁴ ([[prop:tf-gauge-explicit]]).

Each condition is used, and the proof of [[thm:vi-c-adm-holds]] says where: s_C > 100 in its item (f), directly and
through γ_Cv_C > 100 and γ_Υ < ½s_C; (C1) in its item (b), which lists its uses, among them the hypothesis of
[[prop:iii-f1-2-3]] on which (c) and (d) rest, and in (j) as a hypothesis of [[prop:iii-f1-3-3]]; e_Υ < 1 and γ_Υ < ¼ in
(l), directly and through z_Υ ∈ (0, ¼) and γ_Υ < ⅜, and in (j); (AP1) in (a); (AP2) in (c); (AP3) in (i); and (AP4) in
(e) and (j).

s_C > 100 and (C1) hold whenever h ≤ 10⁻⁶: then s_C ≥ (1 − e_C)·10⁶/2 > 100, and (C1) holds by [[lem:iv4-1-3]] (a).
The definition does not ask h ≤ 10⁻⁶, h ∈ 𝖧 ([[eq:iv4-0-1]]), the gauge parameters below the thresholds of
[[prop:iii-d1-4-1]] or of [[lem:iii-d-7-1]] (b), or z_Υ ∉ Z_exc ([[prop:iii-f1-2-3]] (e)): the proofs use those
requirements only through (AP0)–(AP4), and the simplicity of indicial roots of L̂_b(0) only where (AP0) gives it
([[prop:iii-f1-2-3]] (g)). [[thm:ec-lb-proved]] and the bounds that rest on it assume h ≤ 10⁻⁶ in addition.
[[rem:ec-point-outside]] records which conditions are decided at the computational point.

**Proposition {#prop:vi-c-adm-exist}** (Admissible points exist.) Let h ∈ 𝖧 ([[eq:iv4-0-1]]) and γ_C := h⁻¹; let
γ_(Υ,H) ∈ (0, ϵ_0], with ϵ_0 of [[prop:iii-d1-4-1]] and its ϵ_1 and ℬ(γ_(Υ,H)) at this γ_(Υ,H); and let
e_Υ ∈ (0, min(ϵ_1, ½)] and γ_Υ ∈ (0, min(ϵ_1, ¼)). Then the point (h, γ_(Υ,H), e_Υ, γ_Υ) is admissible, with the
neighbourhood ℬ(γ_(Υ,H)) of [[prop:iii-d1-4-1]], intersected with the ball ℬ_VI of [[thm:vi-b1-5-1]], in (AP3). Such
points exist, with h, e_Υ and γ_Υ arbitrarily small; they include the points that satisfy in addition 4e_Υγ_Υ² ∉ Z_exc
([[prop:iii-f1-2-3]] (e)), and those with e_Υ and γ_Υ below the threshold of [[lem:iii-d-7-1]] (b).

*Proof.* (AP0): h ∈ 𝖧 gives h < 10⁻⁶, so s_C > (1 − e_C)·10⁶/2 > 100, and (C1) holds by [[lem:iv4-1-3]] (a); e_Υ ≤ ½
and γ_Υ < ¼ by the choice. (AP1), (AP2) and the second half of (AP4): at h ∈ 𝖧, [[thm:iii-e-1-1]] holds for every b near
b₀ ([[thm:iv4-2-1]], [[thm:iv6-4-1]]); its (1) and (2) are those of (AP1), its (4) contains the tf-admissibility of
(AP4), and the clauses of its (3) include (C1) and (C4) of [[sec:iii-f1-1]], which give (C4′). (AP3): (Dyn) holds for b
near b₀ ([[thm:vi-a-6-1]], [[thm:vi-b1-5-1]]), and γ_(Υ,H) ∈ (0, ϵ_0], e_Υ ∈ [0, ϵ_1] and 0 < γ_Υ < ϵ_1; so
[[prop:iii-d1-4-1]] gives the invertibility of (AP3) for b ∈ ℬ(γ_(Υ,H)), and (Dyn) holds on its intersection with ℬ_VI.
The first half of (AP4): e_Υ ≤ ½ and γ_Υ < ¼ give Λ_tf(γ_Υ, e_Υ) ≤ 41/64 ([[prop:tf-gauge-explicit]]). Existence:
𝖧 = (0, h_*) ∖ 𝖹 with h_* > 0 and 𝖹 countable, so 𝖧 contains points arbitrarily close to 0; and ϵ_0 and ϵ_1 are positive,
so the conditions on γ_(Υ,H), e_Υ and γ_Υ define non-empty intervals with left end point 0. The further conditions of the
last sentence are upper bounds on e_Υ and γ_Υ and, at fixed e_Υ, the exclusion from an open interval of the countable set
{γ > 0 : 4e_Υγ² ∈ Z_exc}, which leaves points. ∎"""

C1_ROW = """**c1.** (v_C, e_C, C_0) = (½, 1/102400, 100), the point at which [[thm:iii-e-1-1]] is proved ([[eq:iv4-0-1]],
[[sec:iii-k-0]]). Threshold: none."""

A1_ROW = """**a1.** (h, γ_(Υ,H), e_Υ, γ_Υ), with γ_C = h⁻¹: an admissible point ([[def:vi-c-admissible]]), that is (AP0) s_C > 100,
0 < e_Υ < 1, 0 < γ_Υ < ¼ and (C1) of [[sec:iii-f1-1]], with (AP1)–(AP4): the properties (1)–(2) of [[thm:iii-e-1-1]],
(C4′) of the same section, the conclusion of [[prop:iii-d1-4-1]], and Λ_tf(γ_Υ, e_Υ) < 1 with the tf-admissibility of
□^C_b at the weights in (1, 2) ([[sec:iii-f-1]], [[sec:iii-g2-1]], [[sec:iii-i10-1]], [[eq:iii-c-1-1]], [[sec:iii-k-0]],
[[prop:iii-f1-3-3]]). Threshold: c1, u1; every condition is a property of the point alone."""

STEPS = """(1) The damping and the gauge (row a1). (v_C, e_C, C_0) := (½, 1/102400, 100), and an admissible point
(h, γ_(Υ,H), e_Υ, γ_Υ) of [[def:vi-c-admissible]], γ_C := h⁻¹. Admissible points exist ([[prop:vi-c-adm-exist]]),
and at each the results of the stability theory hold ([[thm:vi-c-adm-holds]] (1)).

(2) The numbers the point fixes. By (AP0), 0 < e_Υ < 1, 0 < γ_Υ < ¼, z_Υ := 4e_Υγ_Υ² ∈ (0, ¼), s_C > 100 and (C1), and
γ_Cv_C = γ_C/2 > s_C > 100, so that (C5) holds; by (AP0) and (AP4), L_b^(·) is tf-admissible with every weight in (0, 1]
([[prop:iii-f1-3-3]]). The point fixes δ_♯ := (1 − e_Υ)γ_Υ ∈ (0, ¼), the set σ_Υ, the constant ε_Υ of [[sec:iii-d2-1]], a
constant ε_ind ∈ (0, 1] with [[eq:iii-f1-2-2]] ([[prop:iii-f1-2-3]] (f), under (AP2)), and the neighbourhood ℬ(γ_(Υ,H))
of (AP3). [[prop:iii-d-6-3]] (the invertibility of the spectral family of □^Υ_b for σ with |σ| ≥ c_σ) is implied, for
every c_σ and b ∈ ℬ(γ_(Υ,H)), by (AP3), which gives it for every σ with Im σ ≥ 0; so it imposes no further condition."""

THM_BLOCK = """**Theorem {#thm:vi-c-adm-holds}** (The stability theory at an admissible point.) Let 𝗉 = (h, γ_(Υ,H), e_Υ, γ_Υ) be
an admissible point ([[def:vi-c-admissible]]), with γ_C = h⁻¹, the constants of row c1, the 1-forms of row u1 and the
neighbourhood ℬ(γ_(Υ,H)) of its condition (AP3).

(1) Every result of [[ch:s13]] from [[sec:iii-d2-1]] on, [[lem:iii-d1-5-1]], every result of [[ch:s14]] from
[[sec:iii-e-2]] to [[sec:iii-e1-3]], and every result of [[ch:s15]] to [[ch:s29]] holds at 𝗉, with its proof.

(2) [[thm:vi-c-2-1]] holds with its step (1) made at 𝗉, and [[thm:iii-k-4-3]], [[cor:s27-rate]],
[[thm:settling-precise]] and [[thm:settling]] hold with the parameters so chosen.

*Proof.* (1) We list every way in which these proofs use the damping and gauge parameters, and show that each is
available at 𝗉.

*The damping.* (a) The properties (1) and (2) of [[thm:iii-e-1-1]]: in [[prop:iii-f2-3-1]], [[prop:iii-f3-4-1]], Step 4
of the proof of [[prop:iii-f4-5-1]] and [[lem:iii-e-2-1]], and through the last in [[prop:iii-e-3-1]] and
[[prop:iii-e1-3-1]]. These are (AP1). (b) The clause (C1): in the list of [[prop:iii-f1-2-3]] and its parts (a)–(d) and
(g), in [[lem:iii-e-2-1]] (2), in [[thm:iii-g-5-1]], and in the settings of [[ch:s16]], [[sec:iii-f3-1]],
[[sec:iii-g2-1]] and [[sec:iii-h-1]]. It is part of (AP0). (c) The clause (C4): only through [[prop:iii-f1-2-3]] (f),
which assumes only (C4′), that is (AP2). (d) The clauses (C2)–(C3) and the condition z_Υ ∉ Z_exc: only through
[[prop:iii-f1-2-3]] (e), whose conclusion, the simplicity of the roots of L̂_b(0), is used only for roots with real part
in (−3, 0]: the root 0 in [[lem:iii-f1-2-5]] and [[lem:iii-g1-1-3]] (b), through (c) of [[prop:iii-f1-2-3]]; the root −2
at the types s2, v2 and t2 in [[sec:iii-f4-5]]; and the roots of 𝒲(ℓ_K), ℓ_K < ℓ_K^max ≤ 3, in [[lem:iii-g2-1-2]],
[[thm:iii-g2-3-1]], [[lem:iii-g4-1-1]] (2), [[lem:iii-g4-3-4]], [[thm:iii-g4-3-1]], [[prop:iii-g4-5-1]]
(through the residues Π_μ) and [[lem:iii-i12-2-3]]. By (c) and (g) of [[prop:iii-f1-2-3]], which use only z_Υ ∈ (0, ½]
and (C1), every root with real part in [−101, 0] is real and simple at 𝗉, and these proofs cite (c), the list or (g) for
it. No other proof uses the simplicity of a root of L̂_b(0); those that meet roots of real part below −101 or above 1
allow them any finite multiplicity ([[lem:iii-g1-1-3]], [[def:iii-i10-1-1]]). (e) The property (4) of [[thm:iii-e-1-1]]:
only in Step 4 of the proof of [[prop:iii-f1-3-3]], at the weights in (1, 2), which is in (AP4). (f) The inequality
s_C > 100: in [[sec:iii-f-1]], [[eq:iii-i1-1-1]], [[sec:iii-c1-0]], [[sec:iv2-0]], [[sec:iii-k-0]] and row d2, and
through the bound ℓ_I < 3/2 + s_C in [[thm:iii-g1-3-1]], [[eq:iii-g3-1-2]] and [[sec:iii-i10-1]]; and (C5), in
[[sec:iii-g2-1]] and [[sec:iii-i10-1]]. These follow from (AP0): s_C > 100 is part of it, and γ_Cv_C = γ_C/2 > s_C. (g)
The horizon threshold of [[lem:iii-f2-1-1]] and the bound of [[cor:iii-f2-1-2]] hold for every γ_C. (h) The set 𝖧, the
thresholds h_0 and h_tf and the sets 𝖹, 𝖹₁, 𝖹₂ and 𝖹₃ enter only through [[thm:iii-e-1-1]] and through
[[prop:np-10-52]] (ii)–(iii), whose conclusions are those of [[prop:iii-f1-2-3]] (e)–(f) at z = 4·10⁻⁶; so only through
(a)–(f). The bound h < 10⁻⁶ that h ∈ 𝖧 contains enters these proofs only through s_C > 100 and (C1)
([[lem:iv4-1-3]] (a)), which (AP0) asks directly.

*The gauge.* (i) The mode stability of □^Υ_b: in the setting of [[sec:iii-d2-1]] and in [[lem:iii-d1-5-1]]
(the invertibility of (□^Υ_b)^(0)), in [[prop:iii-f2-3-1]], [[rem:iii-f3-2-3]] and [[prop:iii-f3-4-1]] (kernels of □^Υ),
and through ℬ(γ_(Υ,H)) in row b2; [[prop:iii-d-6-3]] is implied by it. This is (AP3). (j) The tf-admissibility of L_b: in
[[cor:iii-f1-3-4]], [[prop:iii-g-3-2]], [[sec:iii-g-4-1]], [[lem:iii-g-4-5]], [[thm:iii-g-5-1]], [[sec:iii-h-1]],
[[thm:iii-h1-1-3]] and [[thm:iii-h2-2-1]]. [[prop:iii-f1-3-3]] gives it at 𝗉: its hypotheses (C1), 0 < e_Υ < 1, γ_Υ > 0,
z_Υ ≤ ½ and Λ_tf(γ_Υ, e_Υ) < 1 hold by (AP0) and (AP4), and its proof uses besides only (AP4) (in Step 4),
[[lem:tf-lin-reduction]] and [[prop:tf-gauge-explicit]]. (k) The threshold of [[lem:iii-d-7-1]] (b) is used only in the
proof of [[prop:iii-d1-4-1]] ([[sec:iii-d1-1]]), outside the results of (1); elsewhere [[lem:iii-d-7-1]] enters through
its part (a) or through its proof at γ_Υ = 0. (l) The inequalities 0 < e_Υ < 1 and 0 < γ_Υ < ¼: in [[eq:iii-c-1-1]],
[[prop:np-10-38]], the opening of [[ch:s19]], [[sec:s20-setting]], [[sec:iii-i9-1]], [[sec:iii-c1-0]] and row d1;
γ_Υ < min(½s_C, ⅜): in [[lem:iii-g1-1-1]], [[thm:iii-g1-3-1]], [[sec:iii-g2-1]], [[sec:iii-g3-1]] and [[lem:iii-g3-1-2]];
and z_Υ ∈ (0, ½]: in [[lem:iii-d-4-1]], in the constant ε_Υ of [[sec:iii-d2-1]], in (R1)–(R5) of [[sec:iii-d3-1]] with
[[prop:np-10-29]] and [[prop:np-10-30]], in [[prop:iii-f1-2-3]] and in [[lem:iii-g1-1-3]]. These follow from (AP0), as
[[def:vi-c-admissible]] records; so do the other uses of these inequalities, of s_C > 100 and of the bound
ℓ_I < 3/2 + s_C of row d2 in [[ch:s17]] to [[ch:s27]].

*Continuity and the rest.* [[lem:iii-d-5-1]], [[prop:iii-d-6-1]], [[lem:iii-f2-1-1]], [[cor:iii-f2-1-2]],
[[lem:iii-f1-2-4]] and [[lem:iii-f1-3-2]] hold for parameters in a compact set and are applied with the compact set
{𝗉}. Every other smallness in [[ch:s18]] to [[ch:s29]] concerns the metric perturbation, the data, neighbourhoods of
b₀, the thresholds of the Nash–Moser theorem, the cut-off time or the gluing; none of these involves 𝗉 except through
the numbers s_C, z_Υ, δ_♯, σ_Υ, ε_ind, ε_Υ and Λ and the neighbourhoods of b₀ that 𝗉 fixes.

(2) In [[thm:vi-c-2-1]], steps (0) and (3)–(6) and their thresholds see 𝗉 only through the numbers and the
neighbourhood of its step (2) and through results that hold at 𝗉 by (1), so its proof applies. [[thm:iii-k-4-3]],
[[prop:vii-3-2]], [[cor:s27-rate]] and [[cor:vii-2-3]] are results of (1) at the parameters so chosen.
[[thm:settling-precise]] is proved in [[ch:settling-proof]] from these and from results that do not involve the
damping and gauge parameters, and [[thm:settling]] is deduced from it there. ∎"""

C4P = """(C4) Every indicial root of □^C_b whose real part is an integer in [3, 51] is real.

(C4′) Every non-real indicial root ι of □^C_b with |ι − 1| ≤ 50 has non-integer real part. Under (C1), (C4) implies
(C4′): such a root has |Re ι − 1| ≤ 50, so Re ι ≥ 2 by (C1), and Re ι = 2 only at the real root ι = 2; so an integer
real part would lie in [3, 51], where (C4) would make the root real."""

G_PROOF = """would make ι^C_(·,+) = ι + 1 non-real, with |ι^C_(·,+) − 1| = |ι| ≤ 50 and real part n + 1 ∈ [3, 51], against
(C4′). The minimum of d(Re ι, ℤ) over this finite set is positive, and ε_ind is any number in (0, 1] not exceeding it.

*(g)* By (d), the entries before the semicolons that come from □^C have real part < −C_0 − 1; this includes the root
−2 − 2γ_Cv_C at v1, which is ι^C_(v1,≪) − 1 by [[lem:iii-f1-2-2]] and (C1). By (b), the entries after the semicolons
have real part > 1. So a root with real part in [−C_0 − 1, 0] is one of the following entries, all real
([[lem:iii-d-4-1]]): at s0, 2 − ι^Υ_(s0,2) and 0; at s1, 2 − ι^Υ_(s1,3), 2 − ι^Υ_(s1,2) and −1; at sl, l ≥ 2, −l,
2 − ι^Υ_(sl,l+2), 2 − ι^Υ_(sl,l+1) and 2 − l; at v1, −1; at vl, l ≥ 2, −l and 1 − l; at tl, −l. At each type and
degree these entries are pairwise distinct, by the bounds above: at s0, 2 − ι^Υ_(s0,2) ∈ [−z/3, 0); at s1,
−5/4 < 2 − ι^Υ_(s1,3) < −1 < −¼ < 2 − ι^Υ_(s1,2) < 0; at sl, the chain of the proof of (e),
−l − ¼ < 2 − ι^Υ_(sl,l+2) < −l < 1 − l − ¼ < 2 − ι^Υ_(sl,l+1) < 1 − l < 2 − l; and at vl, −l < 1 − l. So each such
root occurs once in the list of each type and degree at which it is a root. The list gives the zeros of det N_L at
that type and degree with multiplicity ([[lem:iii-f1-2-1]] and the first paragraph of this proof), so each is a
simple zero. Only z ∈ (0, ½], (C1) and [[lem:iii-f1-2-2]] were used. ∎"""

REM_EC = """**Remark {#rem:ec-point-outside}** (The computational point and the proved set.) [[thm:settling]] holds at every
admissible point of the gauge and damping parameters ([[def:vi-c-admissible]], [[thm:vi-c-adm-holds]]); no threshold and
no exceptional set in that definition excludes the computational point. Completed by any γ_(Υ,H) > 0, it satisfies (AP0):
s_C = 499995.1171875 > 100, (C1) holds at h = 10⁻⁶ ([[lem:iv4-1-3]] (a)), and e_Υ = γ_Υ = 1/100 < ¼; in (AP1), the
hypotheses (H1)–(H4) with ½ + ϑ_ℋ < −C_0 contained in (2) of [[thm:iii-e-1-1]], by [[lem:iv4-1-5]] and
[[lem:iv4-1-6]]; (AP2), by [[prop:s14-damping-distance]], since the indicial roots of □^C_b are the roots of P_l, P_0 and
p_(v); and, in (AP4), Λ_tf(γ_Υ, e_Υ) < 1.0111·10⁻⁴ ([[eq:tf-lambda-point]]). Three conditions are not decided. First, in
(AP1), the mode stability (1) of [[thm:iii-e-1-1]] and the invertibility of P^C_b in its (2), at γ_C = 10⁶ and b near
b₀: [[thm:iv4-2-1]] proves them only for h below a threshold of [[thm:iv5-7-3]] whose existence is proved and whose
value is not determined. Second, in (AP4), the tf-admissibility of □^C_b at γ_C = 10⁶ with the weights in (1, 2), which
[[thm:iv6-4-1]] proves only for h below the threshold h_tf of [[thm:iv6-3-1]]. Third, (AP3): the invertibility of
(□^Υ_b)^(σ) for every σ with Im σ ≥ 0 at (e_Υ, γ_Υ) = (1/100, 1/100), for some γ_(Υ,H) > 0 and every b near b₀, which
[[prop:iii-d1-4-1]] gives only for γ_(Υ,H) ≤ ϵ_0 and e_Υ, γ_Υ below a threshold ϵ_1 that depends on γ_(Υ,H), both proved
to exist with values not determined. As [[lem:iii-d-7-1]] (a) gives the tf-admissibility of σ ↦ (□^Υ_b)^(σ) at these
parameters for every b and every γ_(Υ,H), (AP3) follows from its case b = b₀ by the argument of Step 2 of the proof of
[[prop:iii-d1-4-1]]. [[def:ec-point]] does not fix γ_(Υ,H), and no number of this chapter depends on it: the horizon
thresholds that enter do not involve it ([[lem:iii-d-5-1]], and [[lem:iii-f2-1-1]], where y = 0 for the 1-form
c_(Υ,H) = −½χ dr), and the indicial roots of (□^Υ_b)^(0), which fix ℳ and ε_Υ, do not depend on the horizon modification
([[sec:iii-d2-1]]). The definition asks no simplicity of the indicial roots of L̂_b(0) beyond what (AP0) gives
([[prop:iii-f1-2-3]] (g)); at the point every root of real part in [−101, 5] is simple ([[prop:is-mult]]), and the point
also avoids the countable exclusions of [[eq:iv4-0-1]] and [[prop:iii-f1-2-3]] (e), which the definition does not ask:
h = 10⁻⁶ ∉ 𝖹, and Z_exc is empty at h = 10⁻⁶ ([[thm:t49-point]]). So the computational point is a point at which the
formulas of the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown to hold. Every
number of this chapter that depends on the point is stated at it. At every admissible point with
(e_Υ, γ_Υ) = (1/100, 1/100) and h ≤ 10⁻⁶ the theorems use only 0 < ε_ind(h) ≤ δ_50 ((AP2) and [[prop:iii-f1-2-3]] (f) for
the first inequality, [[prop:np-10-52]] (iii) for the second), and the lower bound of [[thm:loss-d]] uses besides
only ε_Υ < 1.46214·10⁻¹⁰, which holds at every h, ε_Υ being fixed by (γ_Υ, e_Υ) ([[lem:ec-gauge-gap]],
[[prop:ec-rounds]]). At every point of the proved set with h ≤ 10⁻⁶ a lower bound for d holds as an explicit function of
z = 4e_Υγ_Υ² and h, with no threshold evaluated, through bounds for ε_Υ and ε_ind(h) that hold at every such point
([[lem:ec-lb-gauge]], [[lem:ec-lb-ind]], [[thm:ec-lb-proved]])."""

ITEMS = [
 # chapter 34
 ("34a", "34-s15-linearised.md", 76, 77, "fixed in [[sec:iv4-0]], for which",
"""fixed in [[sec:iv4-0]], for which (1 − e_C)(1 − v_C)γ_C > 100 and the constraint propagation operator □^C_b of
[[eq:iii-e-1-1]] has the properties of [[thm:iii-e-1-1]]. Every result below holds as well, with the same proof, at
every admissible point of the parameters ([[def:vi-c-admissible]], [[thm:vi-c-adm-holds]]). The *linearised
gauge-fixed Einstein operator* is""",
  "[[sec:iii-f-1]], the paragraph that fixes the parameters"),
 ("34b", "34-s15-linearised.md", 295, 295, "(C4) Every indicial root", C4P,
  "[[sec:iii-f1-1]], the clause (C4)"),
 ("34c", "34-s15-linearised.md", 443, 443, "determined by the roots of □^C_b, such that",
"""determined by the roots of □^C_b, such that for z ∉ Z_exc every root is simple. (f) If (C4′) holds, then for every R > 0""",
  "[[prop:iii-f1-2-3]] (f), its hypothesis"),
 ("34d", "34-s15-linearised.md", 454, 454, "ε_ind enters only through",
"""ε_ind enters only through [[eq:iii-f1-2-2]], never as a number of order one. (g) Every root with real part in
[−C_0 − 1, 0] is real, and at each type and degree at which it is a root it occurs once in the list, so that it is a
simple zero of the determinant of the indicial matrix N_L there; this needs neither (C2)–(C3) nor z ∉ Z_exc, and it
covers the roots with real part in (−3, 0] that the later chapters use.""",
  "[[prop:iii-f1-2-3]], the clause (g) added to the statement"),
 ("34e", "34-s15-linearised.md", 498, 499, "would make ι^C_(·,+) non-real", G_PROOF,
  "the proof of [[prop:iii-f1-2-3]], the end of (f) and the proof of (g)"),
 # chapter 35
 ("35a", "35-s16-iota-plus.md", 1423, 1426, "g_b, b near b_0, by",
"""g_b, b near b_0, by [[thm:vi-a-6-1]] and [[thm:vi-b1-5-1]]; the parameters of [[prop:iii-f1-3-3]] with
γ_Υ < min(½s_C, ⅜) ([[lem:iii-g1-1-1]]); and (C1) of [[sec:iii-f1-1]], with z_Υ = 4e_Υγ_Υ² ∈ (0, ½]. Then every
indicial root μ of L̂_b(0) with −101 ≤ Re μ ≤ 0 is real and simple ([[prop:iii-f1-2-3]] (g)); the roots used below
lie in (−3, 0]. We fix""",
  "[[sec:iii-g2-1]], the standing hypotheses"),
 ("35b", "35-s16-iota-plus.md", 1435, 1436, "ℓ_K^max = 3. The choice of parameters",
"""ℓ_K^max = 3. The choice of parameters in [[thm:vi-c-2-1]] satisfies (C5): at every admissible point
([[def:vi-c-admissible]]) v_C = ½ and s_C > 100, so γ_Cv_C > 100. Without (C5) every statement below holds with
ℓ_K^max = 2 + 2γ_Cv_C, which still serves every graft at""",
  "[[sec:iii-g2-1]], the sentence after (C5)"),
 ("35c", "35-s16-iota-plus.md", 1493, 1494, "determinant has μ as a simple zero",
"""determinant has μ as a simple zero ([[prop:iii-f1-2-3]] (g), as −3 < μ ≤ 0). So its kernel is one-dimensional for
each Y in a basis of 𝒴_τ, and depends linearly on Y. The leading term h̄ = ρ^μφ(ω) of the state lies in the kernel.
Indeed it satisfies""",
  "the proof of [[lem:iii-g2-1-2]]"),
 ("35d", "35-s16-iota-plus.md", 1636, 1637, "N(A_0, z)c_(z,J−1) + J∂_zN",
"""N(A_0, z)c_(z,J−1) + J∂_zN(A_0, z)c_(z,J) = 0. Hence z = −μ for a root μ with α < −Re μ < ℓ_K, so −3 < Re μ ≤ 0
([[prop:iii-f1-2-3]] (a)), and μ is real and simple ([[prop:iii-f1-2-3]] (g)); so z = z_0. As μ is a simple root,
∂_zN(A_0, z) maps ker N(A_0, z) injectively into a complement of the range of N(A_0, z). So Jc_(z,J) = 0, J = 0,""",
  "the proof of [[thm:iii-g2-3-1]], *The lowest term*"),
 ("35e", "35-s16-iota-plus.md", 53, 54, "near infinity. Throughout, condition (C1) of [[sec:iii-f1-1]",
"""near infinity. Throughout, condition (C1) of [[sec:iii-f1-1]] is assumed, which [[thm:iii-e-1-1]] (3) provides for h ∈ 𝖧
and (AP0) of [[def:vi-c-admissible]] at every admissible point, and γ_Υ is as in [[prop:iii-f1-3-3]].""",
  "its opening paragraph, the last sentence"),
 # chapter 36
 ("36a", "36-s17-null-infinity.md", 1138, 1138, "[[sec:iii-g2-1]]; in particular z_Υ ∉ Z_exc",
"""[[sec:iii-g2-1]]; in particular every indicial root μ of L̂_b(0) with −101 ≤ Re μ ≤ 0 is real and simple
([[prop:iii-f1-2-3]] (g)).""",
  "[[sec:iii-g4-1]], *The operator*"),
 ("36b", "36-s17-null-infinity.md", 1154, 1155, "û(λ) := ∫ r̂^(−λ)u dr̂/r̂) is N₀(λ)",
"""û(λ) := ∫ r̂^(−λ)u dr̂/r̂) is N₀(λ) = 𝒩(−λ), its roots are −μ for the roots μ of L̂_b(0), and at each −μ with
−101 ≤ Re μ ≤ 0 the inverse N₀(λ)⁻¹ has a simple pole whose residue Π_μ has range ker 𝒩(μ).
(3) N_tf(2L̂_b, ±1) = 2N_tf ([[eq:i-c-4-1]]).""",
  "[[lem:iii-g4-1-1]] (2), the statement"),
 ("36c", "36-s17-null-infinity.md", 1162, 1164, "(2) The first statement is the definition.",
"""(2) The first statement is the definition. A root μ with −101 ≤ Re μ ≤ 0 is simple ([[prop:iii-f1-2-3]] (g)), so on
each isotypic component (type and harmonic) at which it is a root the determinant of the matrix polynomial 𝒩(λ) has a
simple zero at μ, and 𝒩(λ)⁻¹ = adj 𝒩(λ)/det 𝒩(λ) has a simple pole with residue adj 𝒩(μ)/(det 𝒩)′(μ). Its range
lies in ker 𝒩(μ), as 𝒩(μ) adj 𝒩(μ) = 0, and it is non-zero, as the""",
  "the proof of [[lem:iii-g4-1-1]] (2)"),
 ("36d", "36-s17-null-infinity.md", 1359, 1360, "continues ℳR meromorphically",
"""continues ℳR meromorphically to {Re λ < b̃}. In the strip {b < Re λ < b̃}, of width at most 1, the poles are at the
roots −μ in it, which have −3 < Re μ ≤ 0, as −1 < b < b̃ ≤ w₀ < 3 ([[prop:iii-f1-2-3]] (a)), and so are simple poles
([[lem:iii-g4-1-1]] (2)), and at the at most one z_j(α) in it, also simple; for D small none is on the""",
  "the proof of [[lem:iii-g4-3-4]]"),
 ("36e", "36-s17-null-infinity.md", 1423, 1423, "as each root is simple. ∎",
"""as each root of 𝒲(w₀) is simple ([[prop:iii-f1-2-3]] (g)). ∎""",
  "the end of the proof of [[thm:iii-g4-3-1]]"),
 # chapter 41
 ("41a", "41-s22-kerr-face.md", 124, 124, "[[thm:iii-g2-4-2]] is no restriction",
"""[[thm:iii-g2-4-2]] is no restriction, as s_C > 100 ([[sec:iii-f-1]]).""",
  "[[sec:iii-i10-1]], after (H4)"),
 ("41b", "41-s22-kerr-face.md", 1204, 1206, "logarithm can occur only where",
"""logarithm can occur only where a root meets a lower one plus an integer, so the lowest exponent carries none, the roots
of real part in (a, 1) lying in (−3, 0] ([[prop:iii-f1-2-3]] (a)) and being simple ([[prop:iii-f1-2-3]] (g)). Let μ_0
be the least real part of an exponent of X, and suppose μ_0 ≤ 0. As the roots of real part μ_0 > −3 are simple, the
argument of the proof of [[thm:iii-g2-3-1]] (the lowest term) applies: the top logarithm at μ_0""",
  "the proof of [[lem:iii-i12-2-3]], *The reduction*"),
 # chapter 42
 ("42a", "42-s23-augmentation.md", 559, 560, "ℓ_I > 3 + ε_+ ((H4) of",
"""ℓ_I > 3 + ε_+ ((H4) of [[sec:iii-i10-1]]), and [[eq:iii-g3-1-2]] holds, as s_C > 100 ([[sec:iii-f-1]]). K_ι(λ)
denotes the order of the pole of [[eq:iii-g3-2-2]] at λ (K(λ) in [[prop:iii-g3-3-7]] and in [[eq:iii-g3-3-6]]). Also
from""",
  "the setting (the paragraph that opens with \"Everything of [[sec:iii-i14-1]] is kept\")"),
 ("71o", "71-explicit-constants.md", 18, 21, "threshold is non-negative ([[lem:ec-theta-in]], [[thm:loss-d",
"""threshold is non-negative ([[lem:ec-theta-in]], [[thm:loss-d]]), make d_acc, and so d, larger than
3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²) at every point of the set on which [[thm:settling]] is proved at which
γ_C ≥ 10⁶, where z = 4e_Υγ_Υ² and γ_C are the gauge and damping parameters and g(z) = z/27360 + z²/1088; so d is
unbounded on that set ([[thm:ec-lb-proved]]). At one parameter point of the gauge and damping parameters they make d_acc,
and so d, larger""",
  "the opening paragraph, the lower bound on the proved set"),
 ("71p", "71-explicit-constants.md", 1484, 1485, "bound rises to 3R > 1.2497 × 10²⁴ ([[cor:uc-two-offsets]]).",
"""bound rises to 3R > 1.2497 × 10²⁴ ([[cor:uc-two-offsets]]). At every point of the set on which [[thm:settling]] is proved
at which h ≤ 10⁻⁶, d_acc ≥ 3R > 3(1 − 2·10⁻⁵) max(g(z)⁻², (13γ_C/40)²), where R is the number of rounds at that point,""",
  "the paragraph after [[thm:loss-d]]"),
 ("71q", "71-explicit-constants.md", 1535, 1536, "As d ≥ d_acc, the bound of [[thm:loss-d]] (ii) gives, at the",
"""As d ≥ d_acc, the bound of [[thm:loss-d]] (ii) gives, at the computational point, log₁₀ δ < −1.351 × 10²¹; at every
point of the proved set with h ≤ 10⁻⁶, [[cor:ec-lb-delta]] bounds log₁₀ δ by a function of the gauge and damping
parameters.""",
  "[[prop:ec-delta-cap]], the sentence after the display"),
 # chapter 46
 ("46a", "46-s27-nonlinear.md", 89, 93, "*Parameters* ([Hin26, Section 13.1, Step 1]).",
"""*Parameters* ([Hin26, Section 13.1, Step 1]). The constraint damping E_C has v_C = ½, e_C = 1/102400 and C_0 = 100
([[eq:iv4-0-1]]), and γ_C = h⁻¹. The gauge modification E_Υ = (c_Υ, e_Υ, γ_Υ; c_(Υ,H), γ_(Υ,H)) has c_Υ and c_(Υ,H) as in
[[sec:iii-d-1]] and [[lem:iii-d1-3-1]]. The point (h, γ_(Υ,H), e_Υ, γ_Υ) is admissible ([[def:vi-c-admissible]]):
s_C := (1 − e_C)(1 − v_C)γ_C > 100, the indicial roots of □^C_b satisfy (C1) of [[sec:iii-f1-1]], 0 < e_Υ < 1 and
0 < γ_Υ < ¼; □^C_b has the properties (1)–(2) of [[thm:iii-e-1-1]], (C4′) of [[sec:iii-f1-1]] and tf-admissibility with
the weights in (1, 2); □^Υ_b has the mode stability of [[prop:iii-d1-4-1]]; and Λ_tf(γ_Υ, e_Υ) < 1, so that L_b has the
tf-admissibility of [[prop:iii-f1-3-3]]. Such points exist: h ∈ 𝖧 ([[eq:iv4-0-1]]) with γ_(Υ,H) ∈ (0, ϵ_0],
e_Υ ∈ (0, min(ϵ_1, ½)] and γ_Υ ∈ (0, min(ϵ_1, ¼)) ([[prop:vi-c-adm-exist]]). The data index set ℰ_0 and the weight ℓ_0
satisfy""",
  "[[sec:iii-k-0]], *Parameters*"),
 ("46b", "46-s27-nonlinear.md", 1706, 1711, "made. m₀ > 0 is fixed",
"""made. m₀ > 0 is fixed and R₁ := m₀^(1/2). Conditions that only restate a choice made in another row are omitted. The
constants v_C, e_C and C_0 of the damping are fixed once, in [[eq:iv4-0-1]] (row c1), and γ_C = h⁻¹ is fixed with the
gauge parameters at an admissible point (row a1); no result varies them, and every result that names them uses that
point. The class parameter of [[sec:iii-i-1]], the e3b-weight at ℐ⁺ of the admissible operators, is a number in
(0, ½) fixed once and for all; it carries no threshold and depends on no other choice. [[ch:s19]] writes it ℓ_I as
well; in the rows below, ℓ_I is the b-weight at ℐ⁺ of the data class of [[thm:iii-c1-3-1]].""",
  "[[sec:vi-c-1]], the opening paragraph"),
 ("46c", "46-s27-nonlinear.md", 1713, 1724, "**c1.** (v_C, e_C, C_0)",
  DEF_BLOCK + "\n\n" + C1_ROW,
  "[[sec:vi-c-1]], rows c1–c4"),
 ("46d", "46-s27-nonlinear.md", 1730, 1741, "**u2.** γ_(Υ,H) ∈ (0, ε_0]", A1_ROW,
  "[[sec:vi-c-1]], rows u2–u5"),
 ("46e", "46-s27-nonlinear.md", 1745, 1748, "**b2.** b ∈ ℬ(γ_(Υ,H))",
"""**b2.** b ∈ ℬ(γ_(Υ,H)), the neighbourhood of (AP3) of [[def:vi-c-admissible]]; with the low-frequency radius c_0 of
[[cor:iii-h-4-3]], written c_σ in this section and the next to distinguish it from the constant c_0 of [[sec:iii-k-3]],
b ∈ ℬ(c_σ) ([[prop:iii-f2-4-1]]) and in the neighbourhood of [[cor:iii-h-4-3]]–[[cor:iii-h-4-4]]; and b near b₀ as
(AP1), (AP4) and [[sec:iii-j-1]] ask. Threshold: c1, u1, a1.""",
  "[[sec:vi-c-1]], row b2"),
 ("46f", "46-s27-nonlinear.md", 1751, 1751, "condition on ℬ_* there; b4 shrinks it further.",
"""condition on ℬ_* there; b4 shrinks it further. Threshold: b2, u1, a1.""",
  "[[sec:vi-c-1]], the threshold of row b3"),
 ("46g", "46-s27-nonlinear.md", 1767, 1767, "Threshold: u1–u5, d1–d2.",
"""Threshold: u1, a1, d1–d2.""",
  "[[sec:vi-c-1]], the threshold of row w1"),
 ("46h", "46-s27-nonlinear.md", 1774, 1774, "([[thm:iii-c1-3-1]], [[sec:iii-k-0]], (H4) of",
"""([[thm:iii-c1-3-1]], [[sec:iii-k-0]], (H4) of [[sec:iii-i10-1]]). Threshold: a1.""",
  "[[sec:vi-c-1]], the threshold of row d1"),
 ("46i", "46-s27-nonlinear.md", 1780, 1780, "[[prop:iii-i1-3-1]], [[sec:iii-i10-1]]). Threshold: c1–c2",
"""[[prop:iii-i1-3-1]], [[sec:iii-i10-1]]). Threshold: c1, a1, d1.""",
  "[[sec:vi-c-1]], the threshold of row d2"),
 ("46j", "46-s27-nonlinear.md", 1791, 1801, "(1) (v_C, e_C, C_0) := (½, 1/102400, 100) and h ∈ 𝖧", STEPS,
  "[[thm:vi-c-2-1]], steps (1)–(2)"),
 ("46k", "46-s27-nonlinear.md", 1825, 1828, "row of [[sec:vi-c-1]] records",
"""row of [[sec:vi-c-1]] records that no threshold depends on a later choice. In steps (1)–(2) every condition is a
property of the point (h, γ_(Υ,H), e_Υ, γ_Υ) alone (row a1), every number of step (2) is fixed by it, and the results
that the later steps use hold at it ([[thm:vi-c-adm-holds]] (1)). The only low-frequency radius that depends on the
gauge is the c_σ of [[cor:iii-h-4-3]], and it is used only after the gauge is fixed, through [[prop:iii-f2-4-1]],
whose neighbourhood is then chosen. In step (5), each neighbourhood of rows b2 and""",
  "the proof of [[thm:vi-c-2-1]]"),
 ("46l", "46-s27-nonlinear.md", 1834, 1834, "σ ∈ Σ_0, |σ| ≤ c_σ, by [[cor:iii-h-4-3]]",
  "σ ∈ Σ_0, |σ| ≤ c_σ, by [[cor:iii-h-4-3]]; its neighbourhood is one of row b2, so it holds on ℬ̄_*.\n\n" + THM_BLOCK,
  "[[sec:vi-c-2]], after the paragraph that follows the proof of [[thm:vi-c-2-1]]"),
 # chapter 71
 ("71a", "71-explicit-constants.md", 26, 28, "most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below",
"""most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter
point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at
it bound what this proof's choices produce, not the optimal loss. The""",
  "the opening paragraph, the computational point"),
 ("71b", "71-explicit-constants.md", 55, 77, "**Remark {#rem:ec-point-outside}**", REM_EC,
  "[[rem:ec-point-outside]]"),
 ("71c", "71-explicit-constants.md", 5286, 5294, "positive by the proof of [[thm:settling]]. Explicit values stop",
"""positive by the proof of [[thm:settling]]. Explicit values stop first upstream of every constant: the proof fixes the
gauge and damping parameters only at admissible points ([[def:vi-c-admissible]]), which it exhibits only below thresholds
whose existence it proves ([[prop:vi-c-adm-exist]]; the conditions of tf-admissibility on the gauge are explicit,
[[prop:tf-gauge-explicit]]), and the cut-offs and orders of its function spaces only up to admissibility, so explicit
constants need those choices made with numbers, which this chapter does only at a point not shown to lie in the proved
set: [[def:ec-point]] for the gauge and damping parameters, and [[def:uc-choice]] and [[def:cs-choices]] for the
weights, orders and inner products on which d depends. The lower bound for d of [[thm:ec-lb-proved]] needs no such
choice: it holds at every point of the proved set with h ≤ 10⁻⁶ as an explicit function of the gauge and damping
parameters, and it tends to infinity as z tends to 0 or γ_C to infinity, so that no upper bound for d holds on all of
that set ([[rem:ec-lb-unbounded]]). Among the inputs""",
  "[[rem:ec-not-evaluated]]"),
 ("71d", "71-explicit-constants.md", 1555, 1562, "The lower bound of [[thm:loss-d]] (ii) is stated at the computational point",
"""The lower bound of [[thm:loss-d]] (ii) is stated at the computational point, which is not shown to lie in the set on
which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section proves a lower bound for d_acc, and so for d_NM
and N_NM, and an upper bound for δ, at every point of that set with h ≤ 10⁻⁶, in terms of the gauge parameter
z = 4e_Υγ_Υ² and of h = γ_C⁻¹, γ_C being the damping parameter. The proof of [[prop:ec-rounds]] uses the point only
through upper bounds for ε_g, ε_K and η_2. Here ε_Υ is bounded at every z ∈ (0, ½] ([[lem:ec-lb-gauge]]) and ε_ind at
every h ∈ (0, 10⁻⁶] ([[lem:ec-lb-ind]]), and the count of [[prop:ec-rounds]] is run with general bounds
([[lem:ec-lb-rounds]]); [[thm:ec-lb-proved]] assembles them, and [[rem:ec-lb-conditions]] lists the conditions that the
proof uses. Throughout, (v_C, e_C) = (1/2, 1/102400) as in [[eq:iv4-0-1]], and e := e_C.""",
  "[[sec:ec-lb-proved]], the opening paragraph"),
 ("71e", "71-explicit-constants.md", 1716, 1718, "**Theorem {#thm:ec-lb-proved}**",
"""**Theorem {#thm:ec-lb-proved}** (The loss at every point of the proved set with h ≤ 10⁻⁶.) Let the admissible point
(h, γ_(Υ,H), e_Υ, γ_Υ) of row a1 of [[sec:vi-c-1]], with h ≤ 10⁻⁶ and γ_C = h⁻¹, the constants ε_Υ and ε_ind, and the
weights be chosen as in [[thm:settling]], that is, so that the conditions of [[sec:vi-c-1]] hold ([[thm:vi-c-2-1]]).
Put z := 4e_Υγ_Υ², let g be the function of""",
  "[[thm:ec-lb-proved]], the title and the first sentence"),
 ("71f", "71-explicit-constants.md", 1736, 1739, "*Proof.* *The gaps.* By rows c1–c2",
"""*Proof.* *The gaps.* By row c1 of [[sec:vi-c-1]], (v_C, e_C) = (1/2, 1/102400); h ≤ 10⁻⁶ by hypothesis; and
z ∈ (0, ¼) ⊂ (0, ½] by (AP0) of [[def:vi-c-admissible]]. [[sec:iii-d2-1]] fixes ε_Υ below half the least distance between
distinct points of ℳ, so ε_Υ < g(z) by [[lem:ec-lb-gauge]]. (C1) holds by (AP0), and ε_ind is a constant with
[[eq:iii-f1-2-2]] ([[eq:iii-i9-1-1]]); so ε_ind < 40h/13 by [[lem:ec-lb-ind]].""",
  "the proof of [[thm:ec-lb-proved]], *The gaps*"),
 ("71g", "71-explicit-constants.md", 1774, 1782, "**Remark {#rem:ec-lb-conditions}**",
"""**Remark {#rem:ec-lb-conditions}** (What the bound uses.) The proof of [[thm:ec-lb-proved]] uses exactly the following
conditions, each of which, except h ≤ 10⁻⁶, holds at every point of the proved set:

- (v_C, e_C) = (1/2, 1/102400) (row c1 of [[sec:vi-c-1]]), through v = 1/2 and e in P_2 and [[eq:s14-f-two]];
- h ≤ 10⁻⁶, the hypothesis of the theorem, for [[lem:ec-lb-ind]] and for 6Θ_η < 2·10⁻⁵;
- (C1), part of (AP0) of [[def:vi-c-admissible]], to read ι₂(h) − 1 as an indicial root of L_b^(0);
- (C4′) of [[sec:iii-f1-1]] ((AP2)), only through the existence of the constant ε_ind ([[prop:iii-f1-2-3]] (f));
- z ∈ (0, ½], which (AP0) gives, for [[lem:ec-lb-gauge]];""",
  "[[rem:ec-lb-conditions]], the opening sentence and the bullets on the parameter point"),
 ("71h", "71-explicit-constants.md", 1788, 1792, "It uses none of the thresholds that define the proved set",
"""It uses no other condition: of (AP0) only (C1) and z ∈ (0, ½]; not (AP1), (AP3) or (AP4); not h < h_0, h < h_tf, h ∉ 𝖹,
γ_(Υ,H) ≤ ϵ_0, e_Υ ≤ ϵ_1, γ_Υ < ϵ_1 or z ∉ Z_exc, by which [[prop:vi-c-adm-exist]] exhibits admissible points; not (C2),
(C3) or (C5), nor (C4) beyond (C4′); not (G) beyond ε_K < ε_Υ, nor (G⁺), (Ex1)–(Ex4) or (A_J); and not the data classes
(rows d1–d2), the parameter set ℬ_* (rows b1–b4) or the smallness of row n1. So the bound holds at every point of the
proved set with h ≤ 10⁻⁶ without any threshold being evaluated. It holds as well at every (h, z) ∈ (0, 10⁻⁶] × (0, ½] at
which the constructions of [[sec:ec-floor]] are run""",
  "[[rem:ec-lb-conditions]], the paragraph after the bullets"),
 ("71i", "71-explicit-constants.md", 1796, 1804, "**Remark {#rem:ec-lb-unbounded}**",
"""**Remark {#rem:ec-lb-unbounded}** (No upper bound holds on all of the proved set.) Admissible points exist with h
arbitrarily close to 0 ([[prop:vi-c-adm-exist]]), and at each of them [[thm:vi-c-2-1]] completes the choice of the
parameters; at those with h ≤ 10⁻⁶ [[thm:ec-lb-proved]] gives d_NM > 0.3168γ_C² = 0.3168h⁻². So d_NM is unbounded on the
proved set, and an explicit upper bound for it can hold at points of that set but not on all of it; in particular d_NM
exceeds 1.57157·10⁵⁰, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ 4.48·10⁻²⁶. Likewise, at
a fixed h ∈ 𝖧 the points of [[prop:vi-c-adm-exist]] have e_Υ and γ_Υ arbitrarily small, so z takes values arbitrarily
close to 0, where the first bound of [[eq:ec-lb-numbers]] grows like z⁻². If (h, γ_(Υ,H), 1/100, 1/100) is an admissible
point for some h ≤ 10⁻⁶ and some γ_(Υ,H), the theorem gives d_NM > 1.4032·10²⁰ there, as at the computational point, and
the larger bound d_NM > 0.3168γ_C² when h < 4.75·10⁻¹¹. The bound 1.2497·10²⁴ of [[cor:uc-two-offsets]] rests on the gap""",
  "[[rem:ec-lb-unbounded]]"),
 ("71r", "71-explicit-constants.md", 4925, 4927, "([[prop:uc-data-order]]). The count holds at every choice of",
"""([[prop:uc-data-order]]). The count holds at every choice of the parameters of [[thm:vi-c-2-1]]. The numbers that follow
from it use the bounds for d at the computational point, which is not shown to lie in the set on which [[thm:settling]]
is proved ([[rem:ec-point-outside]]).""",
  "[[sec:uc-data-order]], the end of its opening paragraph"),
 ("71s", "71-explicit-constants.md", 5225, 5227, "smaller orders may serve. It gives no number on the set wher",
"""smaller orders may serve. It gives no number on the set where [[thm:settling]] is proved, on which d is not evaluated,
and at whose points with h ≤ 10⁻⁶ it is bounded only from below ([[thm:ec-lb-proved]]); the numbers of its part (d) are
those of the computational point, which is not shown to lie in that set ([[rem:ec-point-outside]]). L_0 and J depend on
ℓ_0 and ℓ_I, on the gauge parameters through""",
  "[[rem:uc-data-order-limits]]"),
 # chapter 70
 ("70a", "70-resolvent-bounds.md", 1695, 1697, "those parameters. This point lies outside",
"""those parameters. This point is not shown to lie in the set on which [[thm:settling]] is proved
([[rem:ec-point-outside]]): γ_C = 10⁶ is not of the form h⁻¹ with h as in [[eq:iv4-0-1]], where h < 10⁻⁶, so
[[thm:iii-e-1-1]] is not proved there, and the invertibility (AP3) of [[def:vi-c-admissible]] is not shown at
(γ_Υ, e_Υ) = (1/100, 1/100), the thresholds of [[prop:iii-d1-4-1]] being proved to exist without a value.""",
  "[[sec:rb-scalar-blocks]], the paragraph that fixes the parameters"),
 ("63a", "63-own-data.md", 70, 71, "quadratic in d_1 ([[prop:uc-data-order]]); d is bounded abov",
"""quadratic in d_1 ([[prop:uc-data-order]]); d is bounded above only at the computational point of [[def:ec-point]], which
is not shown to lie in the set where the theorem is proved. The order k_P is what the subtracted""",
  "the paragraph after [[thm:own-data]]"),
 # front matter, chapters 1, 3, 90
 ("00a", "00-front.md", 33, 36, "proof applies the Nash–Moser theorem, a lower bound at every",
"""proof applies the Nash–Moser theorem, a lower bound at every point of the set on which settling is proved at which the
damping parameter is at least 10⁶, which grows like the inverse square of the gauge parameter and like the square of the
damping parameter, so that d is unbounded on that set, and, at a parameter point not shown to lie in it, for one
admissible choice of the weights, orders and inner products and the index sets as the proofs construct them,
1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰; at equality, μ0 = √72 l5², timelike""",
  "the abstract"),
 ("01a", "01-introduction.md", 152, 156, "theorem. At every point of the set on which that theorem is",
"""theorem. At every point of the set on which that theorem is proved at which γ_C ≥ 10⁶, d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻²
and d > 0.3168 γ_C², z = 4e_Υγ_Υ² and γ_C being the gauge and damping parameters of [[ch:s13]] and [[ch:s14]]
([[thm:ec-lb-proved]]), so that d is unbounded on that set. At a point of the gauge and damping parameters not shown to
lie in it, d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them,
and d < 1.57157 × 10⁵⁰ at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]). A""",
  "[[sec:introduction-scope]]"),
 ("03k", "03-theorems.md", 314, 316, "explicit number of derivatives. d is not evaluated on the se",
"""explicit number of derivatives. d is not evaluated on the set where [[thm:settling]] is proved; at its points with
γ_C ≥ 10⁶ it is bounded below by explicit functions of the gauge and damping parameters ([[thm:ec-lb-proved]]). At the
computational point of [[def:ec-point]], which is not shown to lie in that set ([[rem:ec-point-outside]]), and at one
admissible choice of the""",
  "[[sec:settling-statement]], the paragraph on the order K"),
 ("03a", "03-theorems.md", 359, 365, "  the proof assigns to the tame estimates, and its regularit",
"""  the proof assigns to the tame estimates, and its regularity N_NM = 21d + 6, with explicit lower bounds at every point
  of the proved set at which γ_C ≥ 10⁶, as functions of the gauge parameter z = 4e_Υγ_Υ² and the damping parameter γ_C
  that grow like z⁻² and γ_C² ([[thm:ec-lb-proved]]); at a parameter point that is not shown to lie in the proved set,
  explicit lower bounds ([[thm:loss-d]]) and explicit upper bounds for d and N_NM at one admissible choice of the
  weights, orders and inner products ([[thm:uc-integer]]); through the lower bounds, upper bounds for δ and for the
  modulus of the initial family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini
  ([[ch:resolvent-bounds]]); and where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).""",
  "[[sec:further-results]], the item on the constants"),
 ("90c", "90-scope.md", 66, 70, "iterations of the construction ([[thm:loss-d]] (i)). At every",
"""iterations of the construction ([[thm:loss-d]] (i)). At every point of the set on which [[thm:settling]] is proved
at which γ_C ≥ 10⁶, with z = 4e_Υγ_Υ² and γ_C the gauge and damping parameters, d > 2.2456 × 10⁹ z⁻²(1 + 25.15z)⁻²,
d > 0.3168 γ_C², N_NM > 4.7158 × 10¹⁰ z⁻²(1 + 25.15z)⁻² and N_NM > 6.654 γ_C², so that
log₁₀ δ < −2.163 × 10¹⁰ z⁻²(1 + 25.15z)⁻² and log₁₀ δ < −3.052 γ_C² ([[thm:ec-lb-proved]], [[cor:ec-lb-delta]]); these
bounds tend to infinity as z or γ_C⁻¹ tends to 0, so that no upper bound for d holds on all of that set
([[rem:ec-lb-unbounded]]). At the""",
  "[[sec:scope-constants]], the lower bound on the proved set"),
 ("90a", "90-scope.md", 79, 81, "computational point is a point at which",
"""computational point is a point at which the formulas of the proof can be evaluated, and it is not shown to lie in the
set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]). No result of [[ch:explicit-constants]] is used in
the proof of any theorem outside that chapter; the explicit indices of [[prop:ii-a1-2-4]] and [[lem:ii-a-8-5]], which""",
  "[[sec:scope-constants]], the computational point"),
 ("90b", "90-scope.md", 85, 88, "Explicit values stop upstream",
"""Explicit values stop upstream of every constant of [[thm:settling]]: the proof fixes the gauge and damping parameters
only at admissible points, which it exhibits only below thresholds whose existence it proves (the conditions of
tf-admissibility on the gauge are explicit: e_Υ ≤ ½ and γ_Υ ≤ ¼ suffice, [[prop:tf-gauge-explicit]]), and the cut-offs
and orders of its function spaces only up to admissibility; arguments by contradiction, compactness and defect measures
give constants without a value; and the""",
  "[[sec:scope-constants]], the paragraph on explicit values"),
 ("33c", "33-s14-constraint-damping.md", 126, 126, "Every result of this chapter that names (v_C, e_C, C_0, γ_C)",
"""Every result of this chapter that names (v_C, e_C, C_0, γ_C) uses these values, and so do all later chapters; the results
that [[thm:vi-c-adm-holds]] (1) lists hold as well with γ_C = h⁻¹ at every admissible point ([[def:vi-c-admissible]]).
The""",
  "[[sec:iv4-0]], the sentence after the 1-form c_C"),
 ("33d", "33-s14-constraint-damping.md", 3130, 3130, "(iii) defines ε_ind; it does not lie in the set 𝖧 of [[eq:iv",
"""(iii) defines ε_ind; it does not lie in the set 𝖧 of [[eq:iv4-0-1]] on which [[thm:iii-e-1-1]] is stated, and""",
  "[[sec:s14-pa]], the opening paragraph"),
 ("33e", "33-s14-constraint-damping.md", 3532, 3534, "**Remark {#rem:s14-eps-ind-scope}** (The point h = 10⁻⁶ and ",
"""**Remark {#rem:s14-eps-ind-scope}** (The point h = 10⁻⁶ and the set 𝖧.) [[thm:iii-e-1-1]] and [[prop:vi-c-adm-exist]]
take h in 𝖧 = (0, h_*) ∖ 𝖹 ([[eq:iv4-0-1]]), and h_* = min(10⁻⁶, h_0, h_tf) ≤ 10⁻⁶; so h = 10⁻⁶ is not in 𝖧.
[[prop:s14-damping-distance]] and [[cor:s14-eps-ind-point]] are used by no step of the proof of [[thm:settling]]; the
first shows that (AP2) of [[def:vi-c-admissible]] holds at h = 10⁻⁶ ([[rem:ec-point-outside]]). For h ∈ 𝖧 the theorems
use only 0 < ε_ind(h) ≤ δ_50, which""",
  "[[rem:s14-eps-ind-scope]], its first sentence"),
 ("33a", "33-s14-constraint-damping.md", 3582, 3582, "(d) Z_exc ([[prop:iii-f1-2-3]] (e)), written 𝖹_exc in row u5",
"""(d) Z_exc ([[prop:iii-f1-2-3]] (e)) is defined at an h at which (C2) and""",
  "[[rem:t49-sets]], its part (d)"),
 ("33b", "33-s14-constraint-damping.md", 3866, 3872, "**Remark {#rem:t49-scope}** (What this decides.) At the damping",
"""**Remark {#rem:t49-scope}** (What this decides.) At the damping point the exclusions of [[eq:iv4-0-1]] and
[[prop:iii-f1-2-3]] (e) are met, although [[def:vi-c-admissible]] does not ask them: h = 10⁻⁶ ∉ 𝖹, (C1)–(C4) hold, and
Z_exc = ∅ at h = 10⁻⁶, so z = 4·10⁻⁶ ∉ Z_exc ([[thm:t49-point]]); every indicial root of L̂_b(0) at the computational
point is simple. The computational point is not in 𝖧, because 𝖧 ⊂ (0, h_*) and h_* ≤ 10⁻⁶, and whether it is admissible
is decided by the conditions that [[rem:ec-point-outside]] lists as open. Away from the point, 𝖹₂ is empty and (C3) holds
at every h ∈ (0, 10⁻⁶], and Z_exc is empty at every h at which (C2) holds ([[thm:t49-uniform]]); so 𝖹 = 𝖹₁ ∪ 𝖹₃. The set
𝖹 meets I""",
  "[[rem:t49-scope]], from its first line through the sentence on the order of choices"),
]
