# New texts of P-UB3. Paragraphs are single long lines (wrapped at 121 characters by gen3.py); lines that start with
# four spaces are displays, kept as written (a trailing {#eq:..} label is padded). <<NAME>> is filled from vals3.
C71 = "chapters/71-explicit-constants.md"
BLOCKS = []
def B(key, f, a, b, new, place):
    BLOCKS.append(dict(key=key, file=f, a=a, b=b, new=new, place=place))
def BS(key, f, a, b, subs, place):
    BLOCKS.append(dict(key=key, file=f, a=a, b=b, subs=subs, place=place))

# ---------------------------------------------------------------- chapter 71: the opening
B("U1", C71, 22, 28, """
and so d, larger than 1.403 × 10²⁰ and N_NM larger than 2.946 × 10²¹ ([[thm:loss-d]]), and, for the index sets as the proofs construct them, larger than 1.2250 × 10²⁷ and 2.5725 × 10²⁸ ([[cor:is-lower]]). At that point, at one admissible choice of the index sets ([[thm:is-flat-serves]]), of the weights and of the free orders and inner products ([[def:uc-choice]], [[def:cs-choices]]), d_acc is at most an integer below <<DACCxx>>, and d_NM, the d of [[thm:iii-k-3-2]], at least d_acc and the orders at which its lemmas ask U small ([[prop:uc-d-small]]), is at most an integer below <<DNMxx>>, and N_NM at most one below <<NNMxx>> ([[thm:uc-integer]]). That parameter point is not shown to lie in the set on which [[thm:settling]] is proved
""", "the chapter opening, second paragraph: the bounds at the computational point")

B("U2", C71, 30, 31, """
it bound what this proof's choices produce, not the optimal loss. At the admissible parameter points with the same gauge values and other values h ∈ (0, 10⁻⁶) of the damping parameter, for the index sets as the proofs construct them, d_acc and d_NM exceed 2.0517 × 10¹⁰/μ(h), μ(h) the least
""", "the chapter opening, second paragraph: the lower bound at other h, for the index sets as constructed")

B("U3", C71, 40, 40, """
being an explicit number of derivatives; at the computational point K is at most an integer below <<Kxx>>
""", "the chapter opening, second paragraph: the order K")

# ---------------------------------------------------------------- rem:ec-point-outside (the transfer, for the index sets as constructed)
B("U3a", C71, 93, 97, """
4.76·10⁻¹¹ ≤ h < 10⁻⁶ outside a set of h of total length below 1.7·10⁻¹¹, and for the index sets as constructed, the inputs that depend on h enter the proof of [[thm:uc-integer]], run with these index sets ([[prop:uc-dependence]]), as at the computational point, except the roots of real part below 3 of the damping polynomials, through which the gap of (G) and the count N_Λ move with h; at the admissible points among these at which the degrees l with hl(l + 2) > 70 have no root of real part in [2, 3 + ε_Υ), a condition decided only at h = 10⁻⁶, the bounds of [[prop:uc-dependence]] hold with the gap and the count at h ([[thm:tr-transfer]]).
""", "rem:ec-point-outside, the last sentence: for the index sets as constructed")

# ---------------------------------------------------------------- thm:loss-d
B("U4", C71, 1504, 1506, """
The bounds (ii) are lower bounds for the loss that this proof's choices produce, not for the least loss with which the tame estimates hold; for the index sets as the proofs construct them, (G) asks ε_K < μ_Z ([[thm:is-gap]]), and the lower bound rises to 3R > 1.2250 × 10²⁷ ([[cor:is-lower]]), while for the smaller index sets of [[def:uc-choice]] (G) asks only ε_K < μ♭_Z, a number above ε_Υ ([[cor:is-flat]]). At every point of the set on which [[thm:settling]] is proved
""", "thm:loss-d, the paragraph after (iii): the index sets")

B("U5", C71, 1511, 1514, """
the index sets. At the computational point [[thm:uc-integer]] evaluates every number of steps and every such count, and [[lem:uc-small-orders]] and [[prop:uc-d-small]] the orders at which the proof of [[thm:iii-k-3-2]] asks U small: d_acc is at most an integer below <<DACCxx>>, d_NM at most one below <<DNMxx>>, and N_NM at most one below <<NNMxx>>.
""", "thm:loss-d, the paragraph after (iii): the upper bounds")

# ---------------------------------------------------------------- rem:ec-lb-unbounded
B("U6", C71, 1825, 1825, """
exceeds <<DNMx>>, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ <<H0>>. Likewise, at
""", "rem:ec-lb-unbounded")

B("U6a", C71, 1832, 1834, """
only. At the admissible points with (e_Υ, γ_Υ) = (1/100, 1/100) and other h ≤ 10⁻⁶ the second is replaced, for the same index sets, by d_NM > 2.0517·10¹⁰/μ(h), with the least excess μ(h) of [[def:tr-excess]] ([[thm:tr-transfer]]); as h decreases to a point h_μ ∈ (5·10⁻⁷, 10⁻⁶), μ(h) tends to 0 and this bound to infinity ([[prop:tr-mu-small]]).
""", "rem:ec-lb-unbounded, the last sentence: for the index sets as constructed")

# ---------------------------------------------------------------- rem:ec-upper-point
B("U7", C71, 2224, 2234, """
**Remark {#rem:ec-upper-point}** (The upper bound at the computational point.) At the computational point ε_g ≤ ε_Υ < 1.46214·10⁻¹⁰ ([[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]]). For the index sets as the proofs construct them every ε_K with which (G) holds lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]); for the smaller index sets of [[def:uc-choice]], which omit the offset 𝔡₀, (G) holds for every ε_K < ε_Υ ([[cor:is-flat]]). The levels are less than ε_K apart, and the first line of [[eq:ec-upper]] is of the order 3/(ε_Kε_g), the order of the lower bound 3R of [[prop:ec-rounds]]. [[prop:uc-explicit]] evaluates it at the admissible choice of [[def:uc-choice]], with ε_K = <<EPSK>> and ε_g = ε_Υ = 1.4619·10⁻¹⁰: it is less than <<DE>>, of which less than <<WINX>> comes from the window loops at ι⁺ (bounded there through ε^ι_ind = 𝔡₁, [[lem:uc-gaps]]), and less than <<RATIO>> times the lower bound 3R > <<R3x>> at the same choice ([[thm:uc-integer]]). The losses c(β_k), c_b and c′_b of single steps enter the second line with the multiplicities K, N_b and N_b + 1, and c_0 once: at most <<LLT>> levels lie in (2, 3), where c(β_k) ≤ 497, at most <<LGT>> in (3, α], where c(β_k) ≤ C_lev < <<CLEVx>> ([[lem:cs-levels]]), and N_b < <<RB>> ([[prop:uc-explicit]]); [[prop:cs-cstar]] bounds c_0 by C_* < <<CSx>>.
""", "rem:ec-upper-point, the whole remark")

# ---------------------------------------------------------------- rem:ec-upper-open
B("U8", C71, 2236, 2263, """
**Remark {#rem:ec-upper-open}** (The inputs of the upper bound.) Four inputs separate [[prop:ec-upper]] from an integer; at the computational point all four are bounded: (1), (2) and (4) are evaluated, and (3) through the numbers C_lev and C_*, which [[lem:cs-levels]] and [[prop:cs-cstar]] bound. (1) ε_K, N_Λ, k̄_0 and l_*: (G) asks that no element of the set Λ of [[def:iii-i10-1-1]] have real part in (2, 2 + ε_K] or in (3, 3 + ε_K], and that no λ + d_c0 or λ + d_c1, λ ∈ Λ, have real part in (2, 2 + ε_K]. [[prop:gap-sums]] and [[rem:gap-sums]] settle the three windows for ε_K < 5.019·10⁻⁸ on the part of Λ built from 2, 3, λ_♯ and the offsets 𝔡₁, 1 + 𝔡₀, 1 + δ₂, 1 + δ′₁. With ℰ_ind as the proofs construct it, 𝔡₀ and 𝔡₁ are themselves increments, which asks ε_K < 1.6417·10⁻¹⁴ ([[cor:uc-two-offsets]]), and with the generators 1 + 𝒵 of Λ (G) holds exactly for ε_K < μ_Z, where μ_Z < 1.6747859·10⁻¹⁷ ([[thm:is-gap]], [[eq:is-mu-z]]). The index sets of [[def:uc-choice]] ([[def:is-flat-set]]) omit 𝔡₀ and serve as well ([[thm:is-flat-serves]]); with them (G) holds exactly for ε_K < μ♭_Z, where μ♭_Z > ε_Υ, [[cor:is-flat]] gives N_Λ ≤ 3,683,190,611, [[thm:is-flat-serves]] and [[cor:sp-lstar]] give k̄_0 = 3, J_* = 15,000,015 and the admissible l_* = 50, and [[prop:uc-explicit]] gives the numbers of levels, rounds, applications and windows at an admissible choice. (2) ℓ⁺_tf = 1 at the choices of [[lem:ec-tf-loss]] with s = 1 ([[prop:uc-ltf]]). (3) The single-step losses c(β), c_b, c′_b and c_0: each is a finite composition of the elementary losses of [[lem:ec-closed-forms]] and [[rem:ec-other-losses]] and of the forward loss, at most 20,180 ([[thm:fwd-loss]], [[cor:fwd-near-b0]]) and 20,183 at the backgrounds h + h_rem(q) + h_tot(p⃗) ([[lem:cs-elem]] (e)), charged at each forward solution they apply; they contain the counts n(E, β) of the index sets entering [[eq:ec-fourier-loss]], which [[lem:uc-n-iota]] bounds through N_Λ, k̄_0, l_* and J_*; c_0 contains, besides, the iterations of Steps 4′ and 4 at the top level, each bounded as in [[lem:ec-counts]], and the loss of [[thm:iii-j-2-4]], which its proof takes as the sum of the losses of its steps over the exponents of Λ ∩ {Re < 3 + ε_+} ([[lem:uc-phi-loss]]). The c(β) of the levels above 3 are at most C_lev < <<CLEVx>> ([[lem:cs-levels]]), and these levels, at most <<LGT>> of them, carry the bound of [[thm:uc-integer]]; c_0 enters once, and [[prop:cs-cstar]] bounds it by C_* < <<CSx>>. (4) d_BG = 11 serves ([[prop:uc-dbg]]); it enters c(β), c_b, c′_b and c_0 through the charge max(2, d_BG). For d_NM, and so for N_NM, the losses of [[lem:iii-k-2-2]] and [[prop:iii-j2-4-3]] are at most 62N_Λ + 10 ≤ <<DPHI8>> ([[lem:uc-phi-loss]], [[lem:uc-lambda]]), that of [[lem:iii-k-2-3]] satisfies [[eq:ec-upper]] in the form of [[lem:uc-dr]], and [[lem:uc-small-orders]] and [[prop:uc-d-small]] bound the orders at which these results ask U small, and with them d_NM ([[thm:uc-integer]]). Given ε_K, the explicit part of [[eq:ec-upper]] is of the order 1/(ε_Kε_g), the order of the lower bound of [[prop:ec-rounds]]; ℓ⁺_tf multiplies terms of that order, c(β) enters at most N_< + N_> times, about 2/ε_K, and c_b and c′_b at most about 1/ε_K times each. All these numbers depend on the point through z, which fixes ε_Υ ([[rem:ec-gauge-gap]]), and through the index sets.
""", "rem:ec-upper-open, the whole remark")

# ---------------------------------------------------------------- sec:uc-close
B("U9", C71, 2267, 2286, """
This section takes the inputs that [[prop:ec-upper]] leaves free, evaluates them at the computational point, and assembles the bound. Two are fixed by general statements of this paper. The loss of the inverse of the transition face model is 1 at the weights at which the construction may use it, so ℓ_tf = 1 ([[prop:uc-ltf]]); and the order of the background terms may be taken to be d_BG = 11 ([[prop:uc-dbg]]). The others are fixed by the index sets that define the set Λ of [[def:iii-i10-1-1]] and by the orders of the poles of N_ι⁺(L̄, ·)⁻¹: the admissible ε_K of the gap condition (G), the counts n(E, β) of the index sets entering the Fourier steps of the levels ([[lem:uc-fourier-count]]), and the loss of the map Φ of [[thm:iii-j-2-4]], which governs the other two losses ([[lem:uc-phi-loss]]). Memberships and least real parts of the index sets alone fix no admissible ε_K ([[prop:uc-no-eps]]); if both offsets of the class roots are increments of Λ, as they are for the index sets that the proofs construct, every admissible ε_K lies below 1.6417·10⁻¹⁴ ([[cor:uc-two-offsets]]), and the generators 1 + 𝒵 of Λ put it below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]). [[sec:is]] lists the exponents of the index sets as constructed, and [[sec:sp]] the poles of N_ι⁺(L̄, ·)⁻¹ at real part at most 5, all simple. With them (G) holds exactly for ε_K < μ_Z ([[thm:is-gap]]), and N_Λ, k̄_0, l_* and J_* are explicit ([[prop:is-count]], [[cor:sp-lstar]]). Smaller index sets, which omit the offset 𝔡₀, serve as well ([[thm:is-flat-serves]]); with them (G) holds for every ε_K < ε_Υ, and N_Λ ≤ 3,683,190,611 ([[cor:is-flat]]). [[sec:uc-eval]] fixes an admissible choice of these index sets and of the weights, evaluates every count of [[eq:ec-upper]] at it, and proves [[thm:uc-integer]]: d_acc and d_R are at most an integer D_acc < <<DACCx>>, and d_NM at most an integer D_NM < <<DNMx>>, the single-step losses being at most C_lev < <<CLEVx>> at the levels above 3 ([[lem:cs-levels]]) and at most C_* < <<CSx>> in all ([[prop:cs-cstar]]), and the orders of smallness being bounded in [[sec:cs-small]], against the lower bound 3R > <<R3x>> at that choice ([[thm:uc-integer]]); [[prop:uc-dependence]] gives D_acc and D_NM as functions of the inputs of the choice, and [[rem:uc-missing]] states what the bound rests on. Throughout we work at the computational point of [[def:ec-point]], so z = 4·10⁻⁶ = 1/250000 and λ_♯ = 15099/10000, and 𝔡₀ = d_c0, 𝔡₁ = d_c1 are the offsets of [[sec:ec-gap-sums]].
""", "sec:uc-close, the opening paragraph")

# ---------------------------------------------------------------- lem:uc-fourier-count (consistency with P-D0)
B("U10", C71, 2535, 2536, """
least 1 + n_ι. (For the index sets as constructed and for those of [[def:uc-choice]], η_0 = 𝔡₁ and J_* = 15,000,015 ([[prop:is-count]] (c), [[thm:is-flat-serves]]), and at that choice [[lem:uc-n-iota]] gives a sharper bound for n_ι.)
""", "lem:uc-fourier-count, the last sentence of the statement")

# ---------------------------------------------------------------- def:uc-choice, lem:uc-admissible (P-D0 T6-T9 new texts)
B("U11", C71, 2614, 2614, """
    ε_Υ := 1.4619·10⁻¹⁰,     ε_K := <<EPSK>>,     ε_+ := <<EPSP>>,     l_* := 50,     k̄_0 := 3.
""", "def:uc-choice, the display eq:uc-choice (P-D0's T6)")

B("U12", C71, 2631, 2631, """
    Δβ_0 := 0.999²ε_K = <<DB0>>,     Δτ_0 := 0.999ε_Υ = 1.4604381·10⁻¹⁰.     {#eq:uc-deltas}
""", "lem:uc-admissible, the display eq:uc-deltas (P-D0's T7)")

B("U13", C71, 2637, 2642, """
0 < ε_K < ε_+ < min(δ_♯, ε_ind), and <<EPSK>> < <<EPSP>> < 1.9413·10⁻⁸ < δ_50, while δ_♯ = λ_♯ − 3/2 = 0.0099. *(G).* By [[cor:is-flat]], for the set Λ that [[def:iii-i10-1-1]] builds from the index sets of [[def:uc-choice]], (G) holds if and only if ε_K < μ♭_Z, and μ♭_Z > 3.548125563·10⁻¹⁰ > <<EPSK>> = ε_K. Also ε_K < ε_Υ, as [[def:iii-i10-1-3]] asks. *(G⁺) and the exactness conditions.* By [[cor:is-flat]] and its proof, μ♭_Z is the least excess above 3 of the real parts of the elements of Λ, and ε_+ = <<EPSP>> < μ♭_Z; so no λ ∈ Λ has real part in (3, 3 + ε_+], which is (G⁺) of
""", "lem:uc-admissible, proof: the constants, (G) and (G⁺) (P-D0's T8)")

B("U14", C71, 2652, 2654, """
δ₄ + ℓ_3 + 2ε < ε_g, where ℓ_3 = α − 4 − ε < ε_K; it exists, as ε_K + ε ≤ <<EPSK>> + 1.4619·10⁻¹³ < ε_g. Also ε_K < 0.998ε_Υ ≤ ε_g − 2ε, as 0.998 · 1.4619·10⁻¹⁰ = 1.4589762·10⁻¹⁰; the bases of [[lem:cs-rest]] and [[sec:cs-small]] use this. *α.* An admissible α ≥ 3 is a number in (4 + ε_K − ε′_0, 4 + ε_K], ε′_0 = ½ min(ε_K, ε_+ − ε_K) = ½(ε_+ − ε_K) = <<EPS0>>, off a finite set ([[def:iii-i10-1-3]]), and (A_J), (Ex3) and (Ex4) exclude finitely many more
""", "lem:uc-admissible, proof: ε and α (P-D0's T9)")

# ---------------------------------------------------------------- lem:uc-lambda (P-D0 T12 new text)
B("U15", C71, 2691, 2708, """
**Lemma {#lem:uc-lambda}** (The numbers of [[def:iii-i10-1-1]].) At the choice of [[def:uc-choice]]:

(a) N_Λ = #(Λ ∩ {Re < 3 + ε_+}) is an integer with N_Λ ≤ N̄_Λ := <<NL>>;

(b) k̄_0 = 3, l_* = 50, η_0 = 𝔡₁ and J_* = 15,000,015, so that J′ := (J_* + 1)(l_* + 1) = 765,000,816;

(c) listed in an order of non-decreasing real part as λ_1, …, λ_(N_Λ), the elements of Λ ∩ {Re < 3 + ε_+} have n(λ_i) ≤ i − 1 and k̄(λ_i) ≤ k̄_0 + J′i ≤ k̄_max := k̄_0 + J′N̄_Λ = <<KMAX>>;

(d) d_Φ = 62N_Λ + 2 ≤ d̄_Φ := 62N̄_Λ + 2 = <<DPHI>>, and d_FM, d_Ψ ≤ 62N̄_Λ + 10 = <<DPHI8>>.

*Proof.* (a) is [[cor:is-flat]], as ε_+ < μ♭_Z ([[lem:uc-admissible]]). (b) [[thm:is-flat-serves]] gives that k̄_0 = 3, η_0 = 𝔡₁, J_* = 15,000,015 and l_* = 50 are admissible; and 15,000,016 · 51 = 765,000,816. (c) The λ′ ∈ Λ with Re λ′ < Re λ_i lie in Λ ∩ {Re < 3 + ε_+} and come before λ_i in the list, so n(λ_i) ≤ i − 1; then [[def:iii-i10-1-1]] gives k̄(λ_i) = k̄_0 + J′(n(λ_i) + 1) ≤ k̄_0 + J′i, and i ≤ N_Λ ≤ N̄_Λ. (d) is [[lem:uc-phi-loss]] with (a), as 62 · <<NL>> = <<NL62>>. ∎
""", "lem:uc-lambda, the whole lemma (P-D0's T12)")

# ---------------------------------------------------------------- lem:uc-n-iota
B("U16", C71, 2716, 2716, """
and N_ι = <<NI>> < <<NIx>>. In particular the count n_ι of
""", "lem:uc-n-iota, the value of N_ι")

B("U17", C71, 2722, 2725, """
(k̄_0 + 1)N_Λ + J′N_Λ(N_Λ + 1)/2, which increases with N_Λ; at N_Λ = N̄_Λ = <<NL>>, where (N̄_Λ + 1)/2 = <<NLp1h>>, it equals

    4 · <<NL>> + 765,000,816 · <<NL>> · <<NLp1h>> = N_ι.
""", "lem:uc-n-iota, proof: the evaluation")

# ---------------------------------------------------------------- prop:uc-explicit
B("U18", C71, 2734, 2777, """
Then at most L_< of the levels β_1, …, β_K lie in (2, 3) and at most L_> in (3, α], so that K ≤ L_< + L_>; the number N_b of [[lem:ec-counts]] (f) satisfies N_b < R_b; and L_< = <<LLT>>, L_> = <<LGT>> and R_b = <<RB>>. In [[lem:ec-counts]], [[eq:ec-upper-counts]] and [[eq:uc-t2-w]],

    N_<, N_>, N_b < <<NX>>,   T_<, T_> < <<TX>>,   T_2 < <<T2X>>,   W < 1,470,302.27,    {#eq:uc-counts}

and every window loop has at most 1,470,302 windows. The first line of [[eq:ec-upper]], with ℓ⁺_tf = 1, r_ι ≤ 16 and the T_2 and W of [[eq:uc-t2-w]], is less than D_e := <<DE>>; of it, the window loops at ι⁺ contribute less than <<WINX>>.

*Proof.* *The levels.* By [[eq:uc-deltas]], Δβ_0 = 0.999²ε_K = <<DB0>> = <<DB0A>>·10<<DB0E>>, and

    <<DB0A>> · <<LLT>> = <<ALLT>>,
    <<DB0A>> · <<LLTp1>> = <<ALLT1>>,
    <<DB0A>> · <<LGT>> = <<ALGT1>>,

while <<TENE>>(1 + ε_K) = <<ONEPLUS>>; so ⌊1/Δβ_0⌋ = <<LLT>> and ⌊(1 + ε_K)/Δβ_0⌋ = <<LGTm1>>. By [[lem:ec-counts]] (a), at most N_< = (3 − α_1)/Δβ ≤ 1/Δβ_0 of the levels lie in (2, 3), as α_1 > 2 and Δβ ≥ Δβ_0 ([[lem:uc-admissible]]), and at most N_> = (α − 3)/Δβ + 1 ≤ (1 + ε_K)/Δβ_0 + 1 in (3, α], as α ≤ 4 + ε_K; these numbers of levels are integers, so they are at most L_< and L_>. Every level exceeds α_1 > 2 and none equals 3, so K ≤ L_< + L_>. By [[eq:ec-upper-counts]], N_b ≤ 1/Δβ_0 + 1 < L_< + 2 = R_b.

*The counts.* By [[eq:uc-deltas]] and the lower bound for 𝔡₁ of [[lem:is-offsets]] (b),

    1/Δβ_0 < <<U8>>,     1/Δτ_0 < 6.847261·10⁹,     1/(2Δβ_0Δτ_0) < <<Y8>>,
    1/𝔡₁ < 3.0000026·10⁶,     0.4901/𝔡₁ < 1,470,301.27,

each by multiplying out (for instance <<DB0M>> · <<U8M>> > 10, and 3.333330462964850822194855 · 1.47030127 > 4.901). By [[eq:ec-upper-counts]], N_< ≤ 1/Δβ_0, and N_>, N_b ≤ (1 + ε_K)/Δβ_0 + 1 < 1/Δβ_0 + 3, as ε_K/Δβ_0 = 1/0.998001 < 2; so all three are less than <<NX>>. As (1 + Δβ_0/2)² < 1 + <<SQ1>>, (1 + ε_K + Δβ_0/2)² < 1 + <<SQ2>>, 1/Δβ_0 < <<UB1>> and 2(1 + ε_K)/Δβ_0 + 2 < <<UB2>>,

    T_< < <<Y8>> · (1 + <<SQ1>>) + <<UB1>> < <<TX>>,
    T_> < <<Y8>> · (1 + <<SQ2>>) + <<UB2>> < <<TX>>.

As η_2 − η_1 < ε_+ < 10⁻⁹, (1 + η_2 − η_1)/𝔡₁ + 2 < (1 + 10⁻⁹) · 3.0000026·10⁶ + 2 < 3.000005·10⁶, and so T_2 < <<NX>> · 3.000005·10⁶ < <<T2X>>. W = 0.4901/𝔡₁ + 1 < 1,470,302.27, and the number of windows of a loop, an integer at most W ([[lem:uc-gaps]]), is at most 1,470,302. In the first line of [[eq:ec-upper]], 1/Δτ ≤ 1/Δτ_0, so 4(1/Δτ + 2) < 4(6.847261·10⁹ + 2) < 2.74·10¹⁰; N_< + N_> + N_b + 3 < 3 · <<NX>> + 3 < <<S3X>>, so r_ιW(N_< + N_> + N_b + 3) < 16 · 1,470,302.27 · <<S3X>> < <<WINX>>, and so is the contribution of the window loops, each of at most 1,470,302 windows. Hence the first line is less than

    3 · (2 · <<TX>> + <<T2X>>) + 2.74·10¹⁰ + <<WINX>>
        < <<FL1>> + <<WINX>> + 2.74·10¹⁰ < <<DE>>. ∎
""", "prop:uc-explicit, from the second paragraph of the statement to the end of the proof")

# ---------------------------------------------------------------- thm:uc-integer
B("U19", C71, 2798, 2831, """
**Theorem {#thm:uc-integer}** (The loss d at the computational point.) At the computational point, with the index sets of [[def:uc-choice]], the admissible choice of the weights there and the free orders and inner products of [[def:cs-choices]], let c_* be the largest of the numbers c(β_k) (1 ≤ k ≤ K), c_b, c′_b and c_0 defined before [[prop:ec-upper]] and c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]]: the largest loss that [[def:ec-accounted-loss]] assigns to a single step outside the long iterations. Then c_* ≤ C_* < <<CSx>> ([[prop:cs-cstar]]); at a level β ∈ (3, α], 1 + n_ι ≤ c(β) ≤ C_lev = 2N_ι + N̄_Λ + 529 < <<CLEVx>>, with N_ι of [[eq:uc-n-iota]] and N̄_Λ of [[lem:uc-lambda]] ([[lem:cs-levels]]); and

    d_acc ≤ d_R ≤ D_acc,     d_NM ≤ D_NM,     N_NM = 21d_NM + 6 ≤ 21D_NM + 6,            {#eq:uc-integer}

where D_acc := D_♭ of [[eq:cs-sharp]] and D_NM := D_♭ + D′_* + d̄_Φ, with D′_* of [[rem:uc-small-reading]] and d̄_Φ of [[lem:uc-lambda]] (d):

    D_acc = <<DACC>> < <<DACCx>>,
    D_NM = <<DNM>> < <<DNMx>>,
    21D_NM + 6 = <<NNM>> < <<NNMx>>.

For the fixed seminorms of [[lem:uc-small-orders]] (d) also d_NM ≤ D_acc + D_* + d̄_Φ < <<DBx>> ([[prop:uc-d-small]] (b)). The losses of [[lem:iii-k-2-2]] and [[prop:iii-j2-4-3]] satisfy d_Ψ, d_FM ≤ 62N̄_Λ + 10 = <<DPHI8>>. Against these, every admissible choice of the weights gives d_NM ≥ d_acc > 1.403·10²⁰ ([[thm:loss-d]] (ii)), and, for the index sets as constructed ([[cor:is-lower]]),

    d_NM ≥ d_acc ≥ 3R > 1.2250·10²⁷,     N_NM > 2.5725·10²⁸,                               {#eq:uc-lower}

while at the choice of [[def:uc-choice]], 3R > <<R3x>>, so that D_e < <<RATIO>> · 3R.

*Proof.* By [[prop:cs-cstar]], c_* ≤ C_*. The bounds at the levels above 3 are [[lem:uc-fourier-count]] and [[lem:cs-levels]] (b). By [[lem:cs-sharp]], d_acc ≤ D_♭ = D_acc and d_R ≤ D_acc, and d_R ≥ d_acc ([[thm:loss-d]]). By [[prop:uc-d-small]] (c) and (d), d_NM ≤ D_♭ + D′_* + d̄_Φ = D_NM for the fixed seminorms of [[lem:uc-small-orders]] (d) and for those of [[rem:uc-small-reading]], and (b) there gives the bound with D_*; the integers are those of [[eq:cs-sharp]] and [[prop:uc-d-small]] (c). N_NM = 21d_NM + 6 by [[thm:loss-d]], so N_NM ≤ 21D_NM + 6. The bounds for d_FM and d_Ψ are [[lem:uc-lambda]] (d). The bound 1.403·10²⁰ is [[thm:loss-d]] (ii), and [[eq:uc-lower]] is [[cor:is-lower]]. At the choice of [[def:uc-choice]], [[prop:ec-rounds]] gives R > (1 − 3ε_K − 2δ̂ − δ̄)/(ε_Kδ̂), where 3ε_K + 2δ̂ + δ̄ < <<NUMB>> and ε_Kδ̂ = <<EKD>> < <<EKDU>>; so 3R > 3(1 − <<NUMB>>)/(<<EKDU>>) > <<R3x>>, and <<RATIO>> · <<R3x>> > <<DE>> = D_e. ∎
""", "thm:uc-integer, the whole theorem and its proof")

# ---------------------------------------------------------------- prop:uc-dependence
B("U20", C71, 2833, 2871, """
**Proposition {#prop:uc-dependence}** (The bound as a function of the choice.) Let a choice be made as in [[def:uc-choice]], with the index sets there or with the index sets as constructed ([[sec:is]]), except that ε_K and ε_+ are any numbers with 0 < ε_K < ε_+ and ε_K < 0.998ε_Υ for which it is admissible and the hypotheses of [[prop:ec-upper]] and of [[eq:ec-upper-counts]] hold with Δβ_0 := 0.999²ε_K and Δτ_0 := 0.999ε_Υ, as [[lem:uc-admissible]] shows at the choice of [[def:uc-choice]], and let N̄_Λ ≥ N_Λ, k̄_0, J_* and l_* be integers with which [[lem:uc-lambda]] (c) holds, with J′ := (J_* + 1)(l_* + 1). Put L_<, L_> and R_b as in [[eq:uc-levels]], N_ι as in [[eq:uc-n-iota]], k̄_max := k̄_0 + J′N̄_Λ, d̄_Φ := 62N̄_Λ + 2, C_lev := 2N_ι + N̄_Λ + 529, I_lev := 34,268,829,852, I_base := 935R_b + 466 + 23,524,832(R_b + 3), R_base := 22,097 + I_base, T_11 := C_lev + I_lev + R_base + 22, T_12 := C_lev + I_lev + 4k̄_max + 24,

    F_1 := 3((1 + Δβ_0/2)² + (1 + ε_K + Δβ_0/2)²)/(2Δβ_0Δτ_0) + 3(3 + 2ε_K)/Δβ_0 + 6 + 4/Δτ_0 + 8
           + 3((1 + ε_K)/Δβ_0 + 1)((1 + ε_+)/𝔡₁ + 2) + 16(0.4901/𝔡₁ + 1)((3 + ε_K)/Δβ_0 + 5),
    C_* := 6N_ι + 3N̄_Λ + 3I_lev + 8k̄_max + I_base + d̄_Φ + (N̄_Λ + 2)(d̄_Φ + 30) + 45,862,
    D′_* := max(T_11, T_12) + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base,
    D_acc := D_e + 497L_< + L_>C_lev + 935R_b + 466 + C_*,     D_NM := D_acc + D′_* + d̄_Φ,

with D_e any number at least F_1. Then d_acc ≤ d_R ≤ D_acc, d_NM ≤ D_NM and N_NM ≤ 21D_NM + 6. If T_11 < T_12, that is, if 4k̄_max + 24 > I_base + 22,119, then D′_* is the number of [[rem:uc-small-reading]] for these inputs; at the choice of [[def:uc-choice]] the inequality holds ([[lem:uc-small-orders]] (e)), and, with D_e of [[prop:uc-explicit]], D_acc, D′_* and D_NM are the integers of [[thm:uc-integer]]. Each of N_ι, k̄_max, d̄_Φ, C_lev, I_base, R_base, T_11, T_12, C_* and D_acc − D_e is a polynomial with non-negative coefficients in N̄_Λ, k̄_0, J′, L_<, L_> and R_b, and so is D′_* with max(T_11, T_12) replaced by either of T_11 and T_12; L_<, L_> and R_b are non-increasing in ε_K, and F_1 is non-increasing in ε_K and non-decreasing in ε_+. So, with D_e := F_1, D_acc and D_NM are non-decreasing in N̄_Λ, k̄_0, J′ and ε_+ and non-increasing in ε_K. Moreover D_acc = L_>C_lev + D_e + 497L_< + 935R_b + 466 + C_*, and L_>C_lev > J′N̄_Λ(N̄_Λ + 1)(1 + ε_K)/Δβ_0: the bound is at least quadratic in N̄_Λ and of the order 1/ε_K.

*Proof.* The proofs of [[prop:uc-explicit]], [[lem:cs-levels]], [[lem:cs-base]], [[lem:cs-iterations]], [[lem:cs-rest]], [[prop:cs-cstar]], [[lem:cs-sharp]], [[lem:uc-small-orders]], [[rem:uc-small-reading]] and [[prop:uc-d-small]] use, of the index sets, only the least ℰ^C_I, which is the same for both choices ([[prop:is-ci-pp]] (a)), min Re ℰ_ind = min Re ℰ^ι_ind = η_0 = 𝔡₁, which holds for both choices ([[lem:uc-gaps]]), and, in [[lem:cs-fourier]] (b), the reality of the elements of Λ of real part at most 2.514, which holds for both ([[prop:is-lambda]], and Λ^φ ⊂ Λ by [[thm:is-flat-serves]]). Of the numbers of [[def:uc-choice]] and [[lem:uc-lambda]] they use only N_Λ ≤ N̄_Λ, k̄(λ_i) ≤ k̄_0 + J′i, Δβ ≥ Δβ_0, a♭_K − 2 ≥ Δβ_0, Δτ ≥ Δτ_0, ε_K < ε_+, the bounds of [[lem:is-offsets]] (b), and three facts, which hold here. (1) η_2 − η_1 < ε_+ < 10⁻⁷, for the bounds (1 + η_2 − η_1)/𝔡₁ + 2 < 3.000005·10⁶ of [[prop:uc-explicit]] and 3,000,004 of [[lem:cs-iterations]]: admissibility gives ε_+ < ε_ind ≤ δ_50 < δ̄ < 10⁻⁷ ([[eq:iii-i9-1-1]], [[prop:np-10-52]] (iii), [[def:ec-point]]), and (1 + 10⁻⁷) · 3.0000026·10⁶ + 2 < 3.000005·10⁶. (2) ε_K + ε < ε_g, for the δ₄ of Step 4 of the proof of [[prop:iii-i11-3-1]] ([[lem:uc-admissible]]), and ε_K < ε_g − 2ε, by which the level steps of the bases of [[lem:cs-rest]] and [[sec:cs-small]] have no transition face round: as ε_g = ε_Υ and ε ≤ 10⁻³ε_g, both follow from ε_K < 0.998ε_Υ. (3) In Steps 4′ and 4 of the proof of [[lem:uc-small-orders]] (d) the reads are charged at most C_lev − 11 + I_lev + X_12 < T_12 and T_11 ([[lem:cs-rest]]), so at most max(T_11, T_12), and a condition read at a reference point (0, p⃗_b) with b ≠ b₀ has order at most C_lev + I_lev + R_base + 5 < T_11 + 14 (the proof of its (e)); that proof and [[rem:uc-small-reading]] use T_11 < T_12 only to write T_12 for max(T_11, T_12), and without it they hold with max(T_11, T_12) in place of T_12. So every order of the smallness conditions is at most max(2R_base + 16, max(T_11, T_12) + 14) for the fixed seminorms of [[lem:uc-small-orders]] (d) (the proof of its (e)), and at most D′_* for those of [[rem:uc-small-reading]]; both are at most D′_*, and they give d_acc, d_R ≤ D_acc and d_NM ≤ D_NM with the expressions above. F_1 is the bound for the first line of [[eq:ec-upper]] that [[eq:ec-upper-counts]], [[eq:uc-t2-w]], ℓ⁺_tf = 1, r_ι ≤ 16 and η_2 − η_1 < ε_+ give, with N_< ≤ 1/Δβ_0, N_> ≤ (1 + ε_K)/Δβ_0 + 1 and N_b ≤ 1/Δβ_0 + 1 ([[eq:ec-upper-counts]]): 3(T_< + T_> + T_2) + 4(1/Δτ + 2) + 16W(N_< + N_> + N_b + 3), 1/Δτ ≤ 1/Δτ_0, written out; 1/𝔡₁ may be replaced by any upper bound. C_* is the right side of [[eq:cs-c0]] written out (1,587 + 44,227 + 48 = 45,862 and 2X_12 = 8k̄_max + 48), I_base is that of [[eq:cs-iterations]] (469R_b + 466(R_b + 1) = 935R_b + 466 and 16 · 1,470,302 = 23,524,832), 22,097 = 20,183 + 1,914, and T_11 and T_12 are those of [[lem:cs-rest]]. These are sums of products of N̄_Λ, k̄_0, J′, L_<, L_>, R_b and positive constants, so they do not decrease when one of these integers increases, and neither does the larger of two of them. As ε_K increases, Δβ_0 increases, and 1/Δβ_0 and (1 + ε_K)/Δβ_0 = 1/Δβ_0 + 1/0.998001 decrease, and so do their integer parts; each term of F_1 is non-increasing in ε_K, as x ↦ (1 + cx)²/x decreases on (0, 1/c) and (1 + ε_K)/Δβ_0 and (3 + ε_K)/Δβ_0 decrease, and ε_+ enters F_1 only through the factor 1 + ε_+. Finally C_lev > 2N_ι ≥ J′N̄_Λ(N̄_Λ + 1) and L_> > (1 + ε_K)/Δβ_0. ∎
""", "prop:uc-dependence, the whole proposition and its proof")

# ---------------------------------------------------------------- rem:uc-missing
B("U21", C71, 2894, 2895, """
([[lem:cs-fourier]]). So the levels above 3 carry the bound: at most L_> = <<LGT>> of them, each charged at most C_lev < <<CLEVx>>, make all of D_acc but less than <<RESTD>> ([[lem:cs-sharp]]), far above D_e. C_lev counts
""", "rem:uc-missing, second paragraph")

# ---------------------------------------------------------------- cor:is-lower (the clause on the former choice)
B("U22", C71, 3583, 3583, """
N_NM = 21d_NM + 6 > 2.5725·10²⁸.
""", "cor:is-lower, statement: the clause on the former choice ε_K = 1.6747·10⁻¹⁷ removed")

B("U22b", C71, 3589, 3590, """
(ii), d_NM ≥ d_acc ≥ 3R > 1.2250·10²⁷, so N_NM > 21 · 1.2250·10²⁷ = 2.5725·10²⁸. ∎
""", "cor:is-lower, proof: the sentence on the former choice ε_K = 1.6747·10⁻¹⁷ removed")

# ---------------------------------------------------------------- sec:cs
B("U23", C71, 4601, 4602, """
N̄_Λ + 529 ([[lem:cs-levels]], [[lem:cs-base]]), and c_0, whose bound counts three runs of the top level, less than 6N_ι + <<CSREST>> ([[lem:cs-rest]]). So c_* ≤ C_* < <<CSx>> ([[prop:cs-cstar]]), and the levels above 3 give the
""", "sec:cs, the opening paragraph")

B("U24", C71, 4914, 4914, """
    c(β_k) ≤ C_lev := 2N_ι + N̄_Λ + 529 = <<CLEV>>.    {#eq:cs-clev}
""", "lem:cs-levels, the display eq:cs-clev")

B("U25", C71, 4988, 4989, """
    I_base := 469 R_b + 466 (R_b + 1) + 16 · 1,470,302 · (R_b + 3)
            = <<IBASE>>.    {#eq:cs-iterations}
""", "lem:cs-iterations, the display eq:cs-iterations")

B("U26", C71, 5071, 5072, """
*The map U ↦ Φ(U)* has the loss d_Φ of [[lem:uc-phi-loss]], at most d̄_Φ = <<DPHI>> ([[lem:uc-lambda]] (d)).
""", "lem:cs-rest, proof: the map Φ")

B("U27", C71, 5091, 5120, """
**Proposition {#prop:cs-cstar}** (The largest single-step loss.) At the computational point, with the choices of [[def:uc-choice]] and [[def:cs-choices]],

    c_* ≤ C_* := 6N_ι + 3N̄_Λ + <<REST7>>
             = <<CS>> < <<CSx>>.       {#eq:cs-cstar}

*Proof.* By [[lem:cs-levels]] and [[lem:cs-base]], c(β_k), c^Ψ(β_k) ≤ max(497, C_lev) = C_lev and c_b, c^Ψ_b ≤ 469, c′_b, c′^Ψ_b ≤ 466. By [[lem:cs-rest]], c_0 and c^Ψ_0 are at most the right side of [[eq:cs-c0]]. With C_lev = 2N_ι + N̄_Λ + 529, this is

    2 · 20,183 + 2 · 1,914 + 33 + 3C_lev + 3I_lev + 2X_12 + I_base + d_Φ + (N̄_Λ + 2)(d_Φ + 30)
        ≤ 6N_ι + 3N̄_Λ + 1,587 + 44,227 + 102,806,489,556 + <<X12_2>>
          + <<IBASE>> + <<DPHI>> + <<PROD>>,

with 3I_lev = 102,806,489,556, 2X_12 = 8k̄_max + 48 = <<X12_2>>, d_Φ ≤ d̄_Φ and (N̄_Λ + 2)(d_Φ + 30) ≤ <<NLP2>> · <<DPHI30>> = <<PROD>>. The seven numbers after 6N_ι + 3N̄_Λ add up to <<REST7>>, and with 6N_ι = <<SIXNI>> and 3N̄_Λ = <<THREENL>> the sum is the integer of [[eq:cs-cstar]]. This bound exceeds C_lev, 469 and 466, so it bounds c_*. ∎

**Remark {#rem:cs-sharpness}** (What the bound counts.) Of the bound of [[eq:cs-cstar]], all but less than <<CSREST>> is 6N_ι: two counts of the logarithmic terms of Λ below 3 + ε_+ in each of the three runs of the top level counted in the bound for c_0, each count being taken at the bound k̄(λ) of [[def:iii-i10-1-1]] for the logarithmic orders. The next term, (N̄_Λ + 2)(d̄_Φ + 30) < <<PRODx>>, comes from Step 2 of the proof of [[thm:iii-j1-2-1]], whose chain passes through every exponent of Λ_* and composes the map Φ at each. A level step above 3 is charged at most C_lev, about C_*/3, and c_0 enters the second line of [[eq:ec-upper]] once; the at most L_> levels above 3 carry the bound, L_>C_lev being all of D_acc but less than <<RESTD>> ([[lem:cs-sharp]]). The bound is crude in another way as well: n_ι and n_K count every pair (λ, k) with k ≤ k̄(λ), while the logarithmic orders that the constructions produce are bounded in this paper only by k̄(λ). Through N_ι, C_lev is quadratic in N̄_Λ and linear in J′ ([[eq:uc-n-iota]]), and L_> is about 1/(0.998001ε_K) ([[eq:uc-levels]]); [[prop:uc-dependence]] states the dependence.
""", "prop:cs-cstar and rem:cs-sharpness")

# ---------------------------------------------------------------- sec:cs-small
B("U28", C71, 5138, 5138, """
    R_base := 20,183 + 1,914 + I_base = <<RBASE>>.
""", "sec:cs-small, the display of R_base")

B("U29", C71, 5153, 5154, """
    d_acc ≤ D_♭,     d_R ≤ D_♭,     D_♭ := D_e + 497L_< + L_>C_lev + 469R_b + 466(R_b + 1) + C_*,
    D_♭ = <<DACC>> < <<DACCx>>.    {#eq:cs-sharp}
""", "lem:cs-sharp, the display eq:cs-sharp")

B("U30", C71, 5166, 5170, """
*The integer.* L_>C_lev = <<ALC>>, 497L_< = <<A497>>, and 469R_b + 466(R_b + 1) = <<A469>> + <<A466>> = <<A469466>>. Adding these, D_e = <<DEint>> and C_* = <<CS>> gives the integer of [[eq:cs-sharp]], with leading digits <<DACClead>>. ∎
""", "lem:cs-sharp, proof: the integer")

B("U31", C71, 5179, 5180, """
**Lemma {#lem:uc-small-orders}** (The orders of the smallness conditions.) At the computational point, with the choices of [[def:uc-choice]] and [[def:cs-choices]]:
""", "lem:uc-small-orders, the opening")

B("U32", C71, 5185, 5185, """
(b) in [[eq:s20-d]] one may take k_1 = 10 and k_0 = k̂_0 := 20,602 + 466R_b = <<K0S>>, and so the d of
""", "lem:uc-small-orders (b)")

B("U33", C71, 5202, 5202, """
    D_* := T_12 + 14 = <<DSTAR>> < <<DSTARx>>,    {#eq:uc-small}
""", "lem:uc-small-orders (e), the display eq:uc-small")

B("U34", C71, 5317, 5322, """
*(e)* The orders of (a)–(c) are at most 2R_base + 16 = <<RBASE216>>, which is less than T_12. Those of (d) are at most ρ + 14 < T_12 + 14, or ρ + R_base + 16. Of the conditions of (d), one read at a reference point (0, p⃗_b) with b ≠ b₀ occurs only at a level, where ρ ≤ C_lev − 11 + I_lev: Step 4′ is a step of [[thm:iii-i14-3-1]], at b₀, and at a rotating b [[prop:iii-i15-2-5]] has no Step 4′ ([[sec:s23-base-points]]), its rotation coordinates being the A_b read at the levels. So ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 < T_12 + 14, as X_12 = <<X12>> exceeds R_base + 22, so that also T_11 < T_12 in (d). The convention "h small" of
""", "lem:uc-small-orders, proof of (e): the numbers")

B("U35", C71, 5329, 5329, """
T_12 = C_lev + I_lev + X_12 = <<T12>>, and D_* = T_12 + 14. ∎
""", "lem:uc-small-orders, proof of (e): the integer")

B("U36", C71, 5346, 5351, """
    D′_* := T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base
         = <<DP>> < <<DPx>>,

and d_* ≤ D′_*. Here 20,565,308,337L_< = <<PLT>> and (C_lev + I_lev − 9)L_> = <<PGT>>, to which T_12 + 18 = <<T1218>> and 2R_base = <<RBASE2>> are added.
""", "rem:uc-small-reading, the display and the last sentence")

B("U37", C71, 5354, 5354, """
with the choices of [[def:uc-choice]] and [[def:cs-choices]], let d_F be the number
""", "prop:uc-d-small, the opening")

B("U38", C71, 5365, 5371, """
(b) for the fixed seminorms of [[lem:uc-small-orders]] (d), d_NM ≤ D_♭ + D_* + d̄_Φ = <<DB>>, so d_NM < <<DBx>>, and N_NM = 21d_NM + 6 ≤ <<NNMB>> < <<NNMBx>>;

(c) for those of [[rem:uc-small-reading]], d_NM ≤ D_♭ + D′_* + d̄_Φ = <<DNM>> < <<DNMx>>, and N_NM ≤ <<NNM>> < <<NNMx>>;
""", "prop:uc-d-small (b) and (c)")

B("U39", C71, 5396, 5403, """
(b) By [[lem:cs-sharp]], d_F ≤ d_R ≤ D_♭; by [[lem:uc-small-orders]] (e), d_* ≤ D_*; and d_Φ ≤ d̄_Φ = <<DPHI>> ([[lem:uc-lambda]] (d)). So both terms of [[eq:uc-d-small]] are at most D_♭ + D_* + d̄_Φ, the integer printed: D_♭ + D_* = <<DACCDSTAR>>, and adding d̄_Φ gives it. Its leading digits are <<DBlead>>, and 21 times it plus 6 is the integer printed, with leading digits <<NNMBlead>>.

(c) is (b) with D′_*: D_♭ + D′_* = <<DACCDP>>, and adding d̄_Φ gives the integer printed, with leading digits <<DNMlead>>; 21 times it plus 6 is the integer printed, with leading digits <<NNMlead>>.
""", "prop:uc-d-small, proof of (b) and (c)")

# ---------------------------------------------------------------- prop:uc-data-order (d)
B("U40", C71, 5609, 5618, """
(d) At the computational point, with the choices of [[def:uc-choice]] and [[def:cs-choices]], J ≤ 8; so L_P ≤ 39 in the class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. With D_NM of [[thm:uc-integer]],

    K ≤ 22D_NM + 345
      = <<K>> < <<Kx>>,

d_1 ≤ 22D_NM + 331 and N ≤ 22D_NM + 348. For the fixed seminorms of [[lem:uc-small-orders]] (d), K < <<KBx>>; and K > 22d > <<K22>>. In the class ℰ_0^½, k1 ≤ 22D_NM + 340 and <<KSTARlo>> < K*(a, M, k1) < <<KSTARx>> for every a ∈ (ℓ0 − 1, 3).
""", "prop:uc-data-order (d)")

B("U41", C71, 5700, 5709, """
22d + 306 + L_P ≤ 22d + 345. Here d is the d_NM of [[prop:uc-d-small]], and d_NM ≤ D_NM ([[thm:uc-integer]]); 22D_NM = <<22DNM>>, which with 345 added is the integer printed, with leading digits <<Klead>>. d_1 = K − 14 and N = K + 3 give the next two bounds. By [[prop:uc-d-small]] (b), for the fixed seminorms of [[lem:uc-small-orders]] (d), d_NM is at most D_b := <<DB>>, and 22D_b + 345 = <<KB>> < <<KBx>>. At the choice of [[def:uc-choice]], d ≥ d_acc ≥ 3R > <<R3x>> ([[thm:uc-integer]]), so K > 22d > <<K22>>. In the class ℰ_0^½, d_1 ≤ 22d + 336 and k1 = d_1 + 4 ≤ 22D_NM + 340 =: k̄, and by (c) K*(a, M, k1) < k̄ + 4 + (4k̄ + 35)(k̄ + 3) = 4k̄² + 48k̄ + 109. As k̄ > <<KBE>>, 48k̄ + 109 < <<KBF>>k̄², and as k̄ < <<KBAR>>, k̄² < <<KBAR2>>; so K*(a, M, k1) < (4 + <<KBF>>) · <<KBAR2>> < <<KSTARx>>. And K*(a, M, k1) > (4/3)k1², with k1 > 22d > <<K22>>, so K*(a, M, k1) > (4/3) · <<K22SQ>> > <<KSTARlo>>. ∎
""", "prop:uc-data-order, proof of (d)")

# ---------------------------------------------------------------- sec:tr
B("U41a", C71, 5726, 5728, """
[[thm:uc-integer]] bounds d at the computational point, which is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]). This section keeps the gauge parameters (γ_Υ, e_Υ) = (1/100, 1/100) and the index sets as constructed ([[sec:is]]), and lets h run through [h_m, 10⁻⁶), h_m := 4.76·10⁻¹¹; this paper shows that the smaller index sets of [[def:is-flat-set]], which [[thm:uc-integer]] takes, serve at the computational point ([[thm:is-flat-serves]]), and does not treat them at other h. In the proof of [[thm:uc-integer]], run with the index sets as constructed ([[prop:uc-dependence]]), h enters through five inputs: (a) the number
""", "sec:tr, the opening paragraph: the index sets")

B("U42", C71, 0, 0, """
[[prop:uc-dependence]] at k̄_0 := 3, J_* := 15,000,015, l_* := 50 and N̄_Λ := N̄(h).
""", "thm:tr-transfer (iii), its last line: N̄_Λ := N̄(h), N₁ removed")

B("U43", C71, 5823, 5824, """
[[prop:tr-inputs]] (b), can fail, and where ε_ind(h) < <<TFAIL>> the bounds of [[thm:uc-integer]] fail for every admissible choice ([[prop:tr-fail]]). The lower bounds of (ii) use only admissibility, and, like [[prop:tr-mu-small]], which uses 𝔡₀ as an increment, they are proved for the index sets as constructed; for the smaller index sets of [[def:is-flat-set]], which [[thm:uc-integer]] takes, this paper proves [[thm:is-flat-serves]] at the computational point only.
""", "rem:tr-scope: the threshold, and the index sets")

B("U43a", C71, 5806, 5806, """
**Remark {#rem:tr-scope}** (What the theorem assumes.) [[thm:tr-transfer]] (iii), which concerns the index sets as constructed, is conditional three times. First, it
""", "rem:tr-scope, the first sentence: the index sets")

B("U44", C71, 6333, 6334, """
(c) holds with N̄_Λ, k̄_0 = 3, J_* and l_* as stated; and ε_K < μ(h) ≤ μ_G < 0.998ε_Υ ([[eq:is-mu]]), as [[prop:uc-dependence]] asks. Of the
""", "proof of thm:tr-transfer (iii): the hypotheses of prop:uc-dependence")

B("U44a", C71, 6327, 6327, """
part below 2 is unchanged. The proof of [[lem:uc-admissible]] applies at h with these ε_K and ε_+ and with the index sets as constructed: (G) and (G⁺) hold, as
""", "proof of thm:tr-transfer (iii): lem:uc-admissible with the index sets as constructed")

B("U45", C71, 6345, 6345, """
[[prop:uc-dependence]] applies at h, with the index sets as constructed, N̄_Λ := N̄(h), k̄_0 = 3, J_* = 15,000,015 and l_* = 50, and gives the
""", "proof of thm:tr-transfer (iii): the last sentence")

BS("U46", C71, 6386, 6398, [("1.99·10⁻²⁸", "<<TFAIL>>"), ("7.5755·10⁵⁵", "<<XFAIL>>"), ("1.986·10⁻³⁴", "<<HFAIL>>"),
                             ("10⁻²⁷ + δ̄", "10⁻¹⁸ + δ̄")],
   "prop:tr-fail, statement and proof: the numbers (line breaks kept)")

B("U47", C71, 6422, 6422, """
d_NM > 0.3168h⁻², which exceeds <<DNMx>> for h ≤ <<H0>> ([[rem:ec-lb-unbounded]]).
""", "sec:tr-exceptional, the paragraph after prop:tr-mu-small")

# ---------------------------------------------------------------- chapters 00, 01, 03, 90
B("U48", "chapters/00-front.md", 36, 37, """
admissible choice of the index sets, weights, orders and inner products, 1.403 × 10²⁰ < d < <<DNMxx>>; at equality, μ0 = √72 l5², timelike
""", "the front matter")

B("U49", "chapters/01-introduction.md", 155, 157, """
lie in it, d > 1.403 × 10²⁰ at every admissible choice of the weights ([[thm:loss-d]]) and d > 1.2250 × 10²⁷ for the index sets as the proofs construct them ([[cor:is-lower]]), while d < <<DNMxx>> at one admissible choice of the index sets, weights, orders and inner products ([[thm:uc-integer]]). A
""", "the introduction")

B("U50", "chapters/03-theorems.md", 316, 319, """
computational point of [[def:ec-point]], which is not shown to lie in that set ([[rem:ec-point-outside]]), and at one admissible choice of the index sets, weights, orders and inner products, d is at most an integer below <<DNMxx>> ([[thm:uc-integer]]), and K at most one below <<Kxx>>.
""", "the theorems chapter, after the main theorem")

B("U50a", "chapters/03-theorems.md", 363, 367, """
  explicit lower bounds ([[thm:loss-d]]) and explicit upper bounds for d and N_NM at one admissible choice of the index sets, weights, orders and inner products ([[thm:uc-integer]]), and at the other damping parameters h = 1/γ_C ∈ (0, 10⁻⁶) with the same gauge parameters, for the index sets as the proofs construct them, lower bounds that are unbounded near some γ_C ∈ (10⁶, 2 × 10⁶), and, for γ_C ≤ 2.1 × 10¹⁰ outside a set of h of total length below 1.7 × 10⁻¹¹, upper bounds under a condition decided only at γ_C = 10⁶ ([[thm:tr-transfer]], [[prop:tr-mu-small]]); through the lower bounds, upper bounds for δ and for the
""", "the theorems chapter, the item on the constants: the transfer, for the index sets as constructed")

B("U51", "chapters/90-scope.md", 73, 77, """
([[thm:loss-d]] (ii), [[prop:ec-delta-cap]]), and d > 1.2250 × 10²⁷ and N_NM > 2.5725 × 10²⁸ at every admissible choice of the weights, for the index sets as the proofs construct them ([[cor:is-lower]]). These are lower bounds for the loss that this proof's choices produce, not for the least loss with which the tame estimates hold ([[thm:loss-d]]). At that point, at one admissible choice of smaller index sets, which serve as well ([[thm:is-flat-serves]]), of the weights and of the free orders and inner products, d is at most an integer below <<DNMxx>> and N_NM at most one below <<NNMxx>> ([[thm:uc-integer]]). The order of
""", "the scope chapter: the upper bound")

B("U52", "chapters/90-scope.md", 79, 79, """
so that at that point K is at most an integer below <<Kxx>> ([[prop:uc-data-order]]). The
""", "the scope chapter: the order K")

B("U53", "chapters/90-scope.md", 82, 83, """
gauge values and other values h ∈ (0, 10⁻⁶) of the damping parameter, and for the index sets as the proofs construct them, d > 2.0517 × 10¹⁰/μ(h), μ(h) the least excess above 3 that the roots of real part below 3 of the damping polynomials give to the exponents of the construction, which tends
""", "the scope chapter: the lower bound at other h, for the index sets as constructed")
