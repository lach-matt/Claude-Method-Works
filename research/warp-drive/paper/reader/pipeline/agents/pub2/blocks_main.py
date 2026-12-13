# New texts of the main set. Paragraphs are single long lines (wrapped by gen.py at 121 characters); lines that start
# with four spaces are displays and are kept as written. <<NAME>> is filled from vals.values().
C71 = "chapters/71-explicit-constants.md"

MAIN = []
def B(key, f, a, b, new, note=""):
    MAIN.append(dict(key=key, file=f, a=a, b=b, new=new, note=note))

B("M1", C71, 23, 28, """
than 1.403 × 10²⁰ and N_NM larger than 2.946 × 10²¹ ([[thm:loss-d]]), and larger than 1.2250 × 10²⁷ and 2.5725 × 10²⁸ for the index sets as the proofs construct them ([[cor:is-lower]]). At that point, at one admissible choice of the weights and of the free orders and inner products ([[def:uc-choice]], [[def:cs-choices]]), d_acc is at most an integer below <<DACCxx>>, and d_NM, the d of [[thm:iii-k-3-2]], at least d_acc and the orders at which its lemmas ask U small ([[prop:uc-d-small]]), is at most an integer below <<DNMxx>>, and N_NM at most one below <<NNMxx>> ([[thm:uc-integer]]). That parameter point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at
""", "chapter summary")

B("M2", C71, 33, 33, """
being an explicit number of derivatives; at the computational point K is at most an integer below <<Kxx>>
""", "chapter summary")

B("M3", C71, 1497, 1499, """
the index sets. At the computational point [[thm:uc-integer]] evaluates every number of steps and every such count, and [[lem:uc-small-orders]] and [[prop:uc-d-small]] the orders at which the proof of [[thm:iii-k-3-2]] asks U small: d_acc is at most an integer below <<DACCxx>>, d_NM at most one below <<DNMxx>>, and N_NM at most one below <<NNMxx>>.
""", "thm:loss-d, last sentence of the statement")

B("M4", C71, 1810, 1810, """
exceeds <<DNMx>>, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ <<H0>>. Likewise, at
""", "rem:ec-lb-unbounded")

B("M5", C71, 2206, 2215, """
**Remark {#rem:ec-upper-point}** (The upper bound at the computational point.) At the computational point ε_g ≤ ε_Υ < 1.46214·10⁻¹⁰ ([[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]]), and for the index sets as the proofs construct them every ε_K with which (G) holds lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]). The levels are then less than 1.6747859·10⁻¹⁷ apart, and the first line of [[eq:ec-upper]] is of the order 3/(ε_Kε_g), the order of the lower bound 3R of [[prop:ec-rounds]]. [[prop:uc-explicit]] evaluates it at the admissible choice of [[def:uc-choice]], with ε_K = <<EPSK>> and ε_g = ε_Υ = 1.4619·10⁻¹⁰: it is less than <<DE>>, of which less than <<WINX>> comes from the window loops at ι⁺ (bounded there through ε^ι_ind = 𝔡₁, [[lem:uc-gaps]]), and less than <<RATIO>> times the lower bound 3R > <<R3x>> at the same choice ([[thm:uc-integer]]). The losses c(β_k), c_b and c′_b of single steps enter the second line with the multiplicities K, N_b and N_b + 1, and c_0 once: at most <<LLT>> levels lie in (2, 3), where c(β_k) ≤ 497, at most <<LGT>> in (3, α], where c(β_k) ≤ C_lev < <<CLEVx>> ([[lem:cs-levels]]), and N_b < <<RB>> ([[prop:uc-explicit]]); [[prop:cs-cstar]] bounds c_0 by C_* < <<CSx>>.
""", "rem:ec-upper-point")

B("M6", C71, 2217, 2242, """
**Remark {#rem:ec-upper-open}** (The inputs of the upper bound.) Four inputs separate [[prop:ec-upper]] from an integer; at the computational point all four are bounded: (1), (2) and (4) are evaluated, and (3) through the numbers C_lev and C_*, which [[lem:cs-levels]] and [[prop:cs-cstar]] bound. (1) ε_K, N_Λ, k̄_0 and l_*: (G) asks that no element of the set Λ of [[def:iii-i10-1-1]] have real part in (2, 2 + ε_K] or in (3, 3 + ε_K], and that no λ + d_c0 or λ + d_c1, λ ∈ Λ, have real part in (2, 2 + ε_K]. [[prop:gap-sums]] and [[rem:gap-sums]] settle the three windows for ε_K < 5.019·10⁻⁸ on the part of Λ built from 2, 3, λ_♯ and the offsets 𝔡₁, 1 + 𝔡₀, 1 + δ₂, 1 + δ′₁. With ℰ_ind as the proofs construct it, 𝔡₀ and 𝔡₁ are themselves increments, which asks ε_K < 1.6417·10⁻¹⁴ ([[cor:uc-two-offsets]]), and with the generators 1 + 𝒵 of Λ (G) holds exactly for ε_K < μ_Z, where μ_Z < 1.6747859·10⁻¹⁷ ([[thm:is-gap]], [[eq:is-mu-z]]); [[prop:is-count]] and [[cor:sp-lstar]] give N_Λ ≤ <<NL>>, k̄_0 = 3, J_* = 15,000,015 and the admissible l_* = 50, and [[prop:uc-explicit]] the numbers of levels, rounds, applications and windows at an admissible choice. (2) ℓ⁺_tf = 1 at the choices of [[lem:ec-tf-loss]] with s = 1 ([[prop:uc-ltf]]). (3) The single-step losses c(β), c_b, c′_b and c_0: each is a finite composition of the elementary losses of [[lem:ec-closed-forms]] and [[rem:ec-other-losses]] and of the forward loss, at most 20,180 ([[thm:fwd-loss]], [[cor:fwd-near-b0]]) and 20,183 at the backgrounds h + h_rem(q) + h_tot(p⃗) ([[lem:cs-elem]] (e)), charged at each forward solution they apply; they contain the counts n(E, β) of the index sets entering [[eq:ec-fourier-loss]], which [[lem:uc-n-iota]] bounds through N_Λ, k̄_0, l_* and J_*; c_0 contains, besides, the iterations of Steps 4′ and 4 at the top level, each bounded as in [[lem:ec-counts]], and the loss of [[thm:iii-j-2-4]], which its proof takes as the sum of the losses of its steps over the exponents of Λ ∩ {Re < 3 + ε_+} ([[lem:uc-phi-loss]]). The c(β) of the levels above 3 are at most C_lev < <<CLEVx>> ([[lem:cs-levels]]), and these levels, at most <<LGT>> of them, carry the bound of [[thm:uc-integer]]; c_0 enters once, and [[prop:cs-cstar]] bounds it by C_* < <<CSx>>. (4) d_BG = 11 serves ([[prop:uc-dbg]]); it enters c(β), c_b, c′_b and c_0 through the charge max(2, d_BG). For d_NM, and so for N_NM, the losses of [[lem:iii-k-2-2]] and [[prop:iii-j2-4-3]] are at most 62N_Λ + 10 ≤ <<DPHI8>> ([[lem:uc-phi-loss]], [[lem:uc-lambda]]), that of [[lem:iii-k-2-3]] satisfies [[eq:ec-upper]] in the form of [[lem:uc-dr]], and [[lem:uc-small-orders]] and [[prop:uc-d-small]] bound the orders at which these results ask U small, and with them d_NM ([[thm:uc-integer]]). Given ε_K, the explicit part of [[eq:ec-upper]] is of the order 1/(ε_Kε_g), the order of the lower bound of [[prop:ec-rounds]]; ℓ⁺_tf multiplies terms of that order, c(β) enters at most N_< + N_> times, about 2/ε_K, and c_b and c′_b at most about 1/ε_K times each. All these numbers depend on the point through z, which fixes ε_Υ ([[rem:ec-gauge-gap]]), and through the index sets.
""", "rem:ec-upper-open")

B("M7", C71, 2246, 2263, """
This section takes the inputs that [[prop:ec-upper]] leaves free, evaluates them at the computational point, and assembles the bound. Two are fixed by general statements of this paper. The loss of the inverse of the transition face model is 1 at the weights at which the construction may use it, so ℓ_tf = 1 ([[prop:uc-ltf]]); and the order of the background terms may be taken to be d_BG = 11 ([[prop:uc-dbg]]). The others are fixed by the index sets that define the set Λ of [[def:iii-i10-1-1]] and by the orders of the poles of N_ι⁺(L̄, ·)⁻¹: the admissible ε_K of the gap condition (G), the counts n(E, β) of the index sets entering the Fourier steps of the levels ([[lem:uc-fourier-count]]), and the loss of the map Φ of [[thm:iii-j-2-4]], which governs the other two losses ([[lem:uc-phi-loss]]). Memberships and least real parts of the index sets alone fix no admissible ε_K ([[prop:uc-no-eps]]); if both offsets of the class roots are increments of Λ, as they are for the index sets that the proofs construct, every admissible ε_K lies below 1.6417·10⁻¹⁴ ([[cor:uc-two-offsets]]), and the generators 1 + 𝒵 of Λ put it below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]). [[sec:is]] lists the exponents of the index sets as constructed, and [[sec:sp]] the poles of N_ι⁺(L̄, ·)⁻¹ at real part at most 5, all simple. With them (G) holds exactly for ε_K < μ_Z ([[thm:is-gap]]), and N_Λ, k̄_0, l_* and J_* are explicit ([[prop:is-count]], [[cor:sp-lstar]]). [[sec:uc-eval]] fixes an admissible choice of the weights, evaluates every count of [[eq:ec-upper]] at it, and proves [[thm:uc-integer]]: d_acc and d_R are at most an integer D_acc < <<DACCx>>, and d_NM at most an integer D_NM < <<DNMx>>, the single-step losses being at most C_lev < <<CLEVx>> at the levels above 3 ([[lem:cs-levels]]) and at most C_* < <<CSx>> in all ([[prop:cs-cstar]]), and the orders of smallness being bounded in [[sec:cs-small]], against the lower bound 1.2250·10²⁷ ([[cor:is-lower]]); [[prop:uc-dependence]] gives D_acc and D_NM as functions of the inputs of the choice, and [[rem:uc-missing]] states what the bound rests on. Throughout we work at the computational point of [[def:ec-point]], so z = 4·10⁻⁶ = 1/250000 and λ_♯ = 15099/10000, and 𝔡₀ = d_c0, 𝔡₁ = d_c1 are the offsets of [[sec:ec-gap-sums]].
""", "sec:uc-close, opening paragraph")

B("M8", C71, 2559, 2564, """
(iii) N_Λ, k̄_0, l_*, J_* and the admissible ε_K (through (G)) are fixed by the exponents and logarithmic orders of the index sets of [[sec:uc-index-sets]] and by the orders of the poles of N_ι⁺(L̄, ·)⁻¹ at real part at most 5. For the index sets as constructed and the least ℰ^C_I, (G) holds exactly for ε_K < μ_Z, where 1.6747856·10⁻¹⁷ < μ_Z < 1.6747859·10⁻¹⁷ ([[thm:is-gap]], [[eq:is-mu-z]]); N_Λ ≤ <<NL>>, k̄_0 = 3 is the least admissible bound and J_* = 15,000,015 ([[prop:is-count]]); and l_* = 50 is admissible ([[cor:sp-lstar]]). Memberships and least real parts alone fix no admissible ε_K ([[prop:uc-no-eps]]).
""", "thm:uc-reduction (iii)")

B("M9", C71, 2662, 2680, """
**Lemma {#lem:uc-lambda}** (The numbers of [[def:iii-i10-1-1]].) At the choice of [[def:uc-choice]]:

(a) N_Λ = #(Λ ∩ {Re < 3 + ε_+}) is an integer with N_Λ ≤ N̄_Λ := <<NL>>;

(b) k̄_0 = 3, l_* = 50, η_0 = 𝔡₁ and J_* = 15,000,015, so that J′ := (J_* + 1)(l_* + 1) = 765,000,816;

(c) listed in an order of non-decreasing real part as λ_1, …, λ_(N_Λ), the elements of Λ ∩ {Re < 3 + ε_+} have n(λ_i) ≤ i − 1 and k̄(λ_i) ≤ k̄_0 + J′i ≤ k̄_max := k̄_0 + J′N̄_Λ = <<KMAX>>;

(d) d_Φ = 62N_Λ + 2 ≤ d̄_Φ := 62N̄_Λ + 2 = <<DPHI>>, and d_FM, d_Ψ ≤ 62N̄_Λ + 10 = <<DPHI8>>.

*Proof.* (a) is [[prop:is-count]] (a). (b) [[prop:is-count]] (b), (c) give k̄_0 = 3 as the least admissible bound, η_0 = 𝔡₁ and J_* = 15,000,015; l_* = 50 is admissible by [[cor:sp-lstar]] (a); and 15,000,016 · 51 = 765,000,816. (c) The λ′ ∈ Λ with Re λ′ < Re λ_i lie in Λ ∩ {Re < 3 + ε_+} and come before λ_i in the list, so n(λ_i) ≤ i − 1; then [[def:iii-i10-1-1]] gives k̄(λ_i) = k̄_0 + J′(n(λ_i) + 1) ≤ k̄_0 + J′i, and i ≤ N_Λ ≤ N̄_Λ. (d) is [[lem:uc-phi-loss]] with (a), as 62 · <<NL>> = <<62NL>>. ∎
""", "lem:uc-lambda")

B("M10", C71, 2682, 2700, """
**Lemma {#lem:uc-n-iota}** (The counts of the Fourier steps.) At the choice of [[def:uc-choice]], let E be an index set with π_1(E ∩ {Re < 3 + ε_+}) ⊂ Λ whose logarithmic order at each λ ∈ Λ with Re λ < 3 + ε_+ is at most k̄(λ); by [[prop:iii-i10-3-1]] (c), ℰ^♭ is one. Then for every w < 3 + ε_+,

    n(E, w) ≤ (k̄_0 + 1)N_Λ + J′N_Λ(N_Λ + 1)/2 ≤ N_ι := (k̄_0 + 1)N̄_Λ + J′N̄_Λ(N̄_Λ + 1)/2,       {#eq:uc-n-iota}

and N_ι = <<NI>> < <<NIx>>. In particular the count n_ι of [[lem:uc-fourier-count]] is at most N_ι, and the Fourier step of Step 0 of the proof of [[prop:iii-i11-3-1]] at a level β ∈ (3, α] loses at most 9 + N_ι.

*Proof.* A pair (z, m) ∈ E with Re z ≤ w has z ∈ Λ ∩ {Re < 3 + ε_+}, so z = λ_i for some i ≤ N_Λ, and m ≤ k̄(λ_i) ≤ k̄_0 + J′i ([[lem:uc-lambda]] (c)); at z = λ_i there are at most k̄_0 + 1 + J′i such pairs. Summing over i, n(E, w) ≤ (k̄_0 + 1)N_Λ + J′N_Λ(N_Λ + 1)/2, which increases with N_Λ; at N_Λ = N̄_Λ = <<NL>>, where <<HALFDESC>>, it equals

    <<KB0P1>> · <<NL>> + <<JP>> · <<PAIR>> = N_ι.

By [[lem:uc-fourier-count]], n_ι counts the pairs (λ, k) ∈ ℰ^♭ with Re λ ≤ 3 + ε_+ − ε, so n_ι = n(ℰ^♭, 3 + ε_+ − ε) ≤ N_ι, and the loss [[eq:uc-fourier-count]] is 1 + n_ι + 2⌊β − ε⌋ ≤ 1 + N_ι + 8, as β − ε < α ≤ 4 + ε_K < 5. ∎
""", "lem:uc-n-iota")

B("M11", C71, 2702, 2738, """
**Proposition {#prop:uc-explicit}** (The counts of the long iterations.) At the choice of [[def:uc-choice]] put

    L_< := ⌊1/Δβ_0⌋,     L_> := ⌊(1 + ε_K)/Δβ_0⌋ + 1,     R_b := L_< + 2.                               {#eq:uc-levels}

Then at most L_< of the levels β_1, …, β_K lie in (2, 3) and at most L_> in (3, α], so that K ≤ L_< + L_>; the number N_b of [[lem:ec-counts]] (f) satisfies N_b < R_b; and L_< = <<LLT>>, L_> = <<LGT>> and R_b = <<RB>>. In [[lem:ec-counts]], [[eq:ec-upper-counts]] and [[eq:uc-t2-w]],

    N_<, N_>, N_b < <<NX>>,   T_<, T_> < <<TX>>,   T_2 < <<T2X>>,   W < 1,470,302.27,   {#eq:uc-counts}

and every window loop has at most 1,470,302 windows. The first line of [[eq:ec-upper]], with ℓ⁺_tf = 1, r_ι ≤ 16 and the T_2 and W of [[eq:uc-t2-w]], is less than D_e := <<DE>>; of it, the window loops at ι⁺ contribute less than <<WINX>>.

*Proof.* *The levels.* By [[eq:uc-deltas]], Δβ_0 = 0.999²ε_K = <<DB0>> = <<DB0A>>·10⁻<<DB0E>>, and

    <<DB0A>> · <<LLT>> = <<ALLT>>,
    <<DB0A>> · <<LLTp1>> = <<ALLT1>>,
    <<DB0A>> · <<LGT>> = <<ALGT1>>,

while <<TENE>>(1 + ε_K) = <<ONEPLUS>>; so ⌊1/Δβ_0⌋ = <<LLT>> and ⌊(1 + ε_K)/Δβ_0⌋ = <<LGTm1>>. By [[lem:ec-counts]] (a), at most N_< = (3 − α_1)/Δβ ≤ 1/Δβ_0 of the levels lie in (2, 3), as α_1 > 2 and Δβ ≥ Δβ_0 ([[lem:uc-admissible]]), and at most N_> = (α − 3)/Δβ + 1 ≤ (1 + ε_K)/Δβ_0 + 1 in (3, α], as α ≤ 4 + ε_K; these numbers of levels are integers, so they are at most L_< and L_>. Every level exceeds α_1 > 2 and none equals 3, so K ≤ L_< + L_>. By [[eq:ec-upper-counts]], N_b ≤ 1/Δβ_0 + 1 < L_< + 2 = R_b.

*The counts.* By [[eq:uc-deltas]] and the lower bound for 𝔡₁ of [[lem:is-offsets]] (b),

    1/Δβ_0 < <<U8>>,     1/Δτ_0 < 6.847261·10⁹,     1/(2Δβ_0Δτ_0) < <<Y8>>,
    1/𝔡₁ < 3.0000026·10⁶,     0.4901/𝔡₁ < 1,470,301.27,

each by multiplying out (for instance <<DB0M>> · <<U8M>> > 10, and 3.333330462964850822194855 · 1.47030127 > 4.901). By [[eq:ec-upper-counts]], N_< ≤ 1/Δβ_0, and N_>, N_b ≤ (1 + ε_K)/Δβ_0 + 1 < 1/Δβ_0 + 3, as ε_K/Δβ_0 = 1/0.998001 < 2; so all three are less than <<NX>>. As (1 + Δβ_0/2)² < 1 + 2·10⁻¹⁷, (1 + ε_K + Δβ_0/2)² < 1 + 6·10⁻¹⁷, 1/Δβ_0 < 6·10¹⁶ and 2(1 + ε_K)/Δβ_0 + 2 < 1.3·10¹⁷,

    T_< < <<Y8>> · (1 + 2·10⁻¹⁷) + 6·10¹⁶ < <<TX>>,
    T_> < <<Y8>> · (1 + 6·10⁻¹⁷) + 1.3·10¹⁷ < <<TX>>.

As η_2 − η_1 < ε_+ < 10⁻¹³, (1 + η_2 − η_1)/𝔡₁ + 2 < (1 + 10⁻¹³) · 3.0000026·10⁶ + 2 < 3.000005·10⁶, and so T_2 < <<NX>> · 3.000005·10⁶ < <<T2X>>. W = 0.4901/𝔡₁ + 1 < 1,470,302.27, and the number of windows of a loop, an integer at most W ([[lem:uc-gaps]]), is at most 1,470,302. In the first line of [[eq:ec-upper]], 1/Δτ ≤ 1/Δτ_0, so 4(1/Δτ + 2) < 4(6.847261·10⁹ + 2) < 2.74·10¹⁰; N_< + N_> + N_b + 3 < 3 · <<NX>> + 3 < <<S3X>>, so r_ιW(N_< + N_> + N_b + 3) < 16 · 1,470,302.27 · <<S3X>> < <<WINX>>, and so is the contribution of the window loops, each of at most 1,470,302 windows. Hence the first line is less than

    3 · (2 · <<TX>> + <<T2X>>) + 2.74·10¹⁰ + <<WINX>>
        < <<FL1>> + <<WINX>> + 2.74·10¹⁰ < <<DE>>. ∎
""", "prop:uc-explicit")

B("M12", C71, 2759, 2796, """
**Theorem {#thm:uc-integer}** (The loss d at the computational point.) At the computational point, with the index sets as constructed, the admissible choice of the weights of [[def:uc-choice]] and the free orders and inner products of [[def:cs-choices]], let c_* be the largest of the numbers c(β_k) (1 ≤ k ≤ K), c_b, c′_b and c_0 defined before [[prop:ec-upper]] and c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]]: the largest loss that [[def:ec-accounted-loss]] assigns to a single step outside the long iterations. Then c_* ≤ C_* < <<CSx>> ([[prop:cs-cstar]]); at a level β ∈ (3, α], 1 + n_ι ≤ c(β) ≤ C_lev = 2N_ι + N̄_Λ + 529 < <<CLEVx>>, with N_ι of [[eq:uc-n-iota]] and N̄_Λ of [[lem:uc-lambda]] ([[lem:cs-levels]]); and

    d_acc ≤ d_R ≤ D_acc,     d_NM ≤ D_NM,     N_NM = 21d_NM + 6 ≤ 21D_NM + 6,                         {#eq:uc-integer}

where D_acc := D_♭ of [[eq:cs-sharp]] and D_NM := D_♭ + D′_* + d̄_Φ, with D′_* of [[rem:uc-small-reading]] and d̄_Φ of [[lem:uc-lambda]] (d):

    D_acc = <<DACC>> < <<DACCx>>,
    D_NM = <<DNM>> < <<DNMx>>,
    21D_NM + 6 = <<NNM>> < <<NNMx>>.

For the fixed seminorms of [[lem:uc-small-orders]] (d) also d_NM ≤ D_acc + D_* + d̄_Φ < <<DBx>> ([[prop:uc-d-small]] (b)). The losses of [[lem:iii-k-2-2]] and [[prop:iii-j2-4-3]] satisfy d_Ψ, d_FM ≤ 62N̄_Λ + 10 = <<DPHI8>>. Against these, for every admissible choice of the weights,

    d_NM ≥ d_acc ≥ 3R > 1.2250·10²⁷,     N_NM > 2.5725·10²⁸,                                               {#eq:uc-lower}

and at the choice of [[def:uc-choice]], 3R > <<R3x>>, so that D_e < <<RATIO>> · 3R.

*Proof.* By [[prop:cs-cstar]], c_* ≤ C_*. The bounds at the levels above 3 are [[lem:uc-fourier-count]] and [[lem:cs-levels]] (b). By [[lem:cs-sharp]], d_acc ≤ D_♭ = D_acc and d_R ≤ D_acc, and d_R ≥ d_acc ([[thm:loss-d]]). By [[prop:uc-d-small]] (c) and (d), d_NM ≤ D_♭ + D′_* + d̄_Φ = D_NM for the fixed seminorms of [[lem:uc-small-orders]] (d) and for those of [[rem:uc-small-reading]], and (b) there gives the bound with D_*; the integers are those of [[eq:cs-sharp]] and [[prop:uc-d-small]] (c). N_NM = 21d_NM + 6 by [[thm:loss-d]], so N_NM ≤ 21D_NM + 6. The bounds for d_FM and d_Ψ are [[lem:uc-lambda]] (d). [[eq:uc-lower]] is [[cor:is-lower]]. At the choice of [[def:uc-choice]], [[prop:ec-rounds]] gives R > (1 − 3ε_K − 2δ̂ − δ̄)/(ε_Kδ̂), where 3ε_K + 2δ̂ + δ̄ < 1.98·10⁻⁸ and ε_Kδ̂ = <<EKD>> < <<EKDU>>; so 3R > 3(1 − 1.98·10⁻⁸)/(<<EKDU>>) > <<R3x>>, and <<RATIO>> · <<R3x>> > <<DE>> = D_e. ∎

**Proposition {#prop:uc-dependence}** (The bound as a function of the choice.) Let a choice be made as in [[def:uc-choice]], except that ε_K and ε_+ are any numbers with 0 < ε_K < ε_+ < 10⁻¹³ for which it is admissible and the hypotheses of [[prop:ec-upper]] and of [[eq:ec-upper-counts]] hold with Δβ_0 := 0.999²ε_K and Δτ_0 := 0.999ε_Υ, as [[lem:uc-admissible]] shows at the choice of [[def:uc-choice]], and let N̄_Λ ≥ N_Λ, k̄_0, J_* and l_* be integers with which [[lem:uc-lambda]] (c) holds, with J′ := (J_* + 1)(l_* + 1). Put L_<, L_> and R_b as in [[eq:uc-levels]], N_ι as in [[eq:uc-n-iota]], k̄_max := k̄_0 + J′N̄_Λ, d̄_Φ := 62N̄_Λ + 2, C_lev := 2N_ι + N̄_Λ + 529, I_lev := 34,268,829,852, I_base := 935R_b + 466 + 23,524,832(R_b + 3), T_12 := C_lev + I_lev + 4k̄_max + 24, R_base := 22,097 + I_base,

    F_1 := 3((1 + Δβ_0/2)² + (1 + ε_K + Δβ_0/2)²)/(2Δβ_0Δτ_0) + 3(3 + 2ε_K)/Δβ_0 + 6 + 4/Δτ_0 + 8
           + 3((1 + ε_K)/Δβ_0 + 1)((1 + ε_+)/𝔡₁ + 2) + 16(0.4901/𝔡₁ + 1)((3 + ε_K)/Δβ_0 + 5),
    C_* := 6N_ι + 3N̄_Λ + 3I_lev + 8k̄_max + I_base + d̄_Φ + (N̄_Λ + 2)(d̄_Φ + 30) + 45,862,
    D′_* := T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base,
    D_acc := D_e + 497L_< + L_>C_lev + 935R_b + 466 + C_*,     D_NM := D_acc + D′_* + d̄_Φ,

with D_e any number at least F_1, and suppose that 4k̄_max + 24 > I_base + 22,119. Then d_acc ≤ d_R ≤ D_acc, d_NM ≤ D_NM and N_NM ≤ 21D_NM + 6. Each of N_ι, k̄_max, d̄_Φ, C_lev, I_base, T_12, R_base, C_*, D′_* and D_acc − D_e is a polynomial with non-negative coefficients in N̄_Λ, k̄_0, J′, L_<, L_> and R_b; L_<, L_> and R_b are non-increasing in ε_K, and F_1 is non-increasing in ε_K and non-decreasing in ε_+. So, with D_e := F_1, D_acc and D_NM are non-decreasing in N̄_Λ, k̄_0, J′ and ε_+ and non-increasing in ε_K. Moreover D_acc = L_>C_lev + D_e + 497L_< + 935R_b + 466 + C_*, and L_>C_lev > J′N̄_Λ(N̄_Λ + 1)(1 + ε_K)/Δβ_0: the bound is at least quadratic in N̄_Λ and of the order 1/ε_K.

*Proof.* The proofs of [[prop:uc-explicit]], [[lem:cs-levels]], [[lem:cs-base]], [[lem:cs-iterations]], [[lem:cs-rest]], [[prop:cs-cstar]], [[lem:cs-sharp]], [[lem:uc-small-orders]], [[rem:uc-small-reading]] and [[prop:uc-d-small]] use, of the numbers of [[def:uc-choice]] and [[lem:uc-lambda]], only N_Λ ≤ N̄_Λ, k̄(λ_i) ≤ k̄_0 + J′i, Δβ ≥ Δβ_0, a♭_K − 2 ≥ Δβ_0, Δτ ≥ Δτ_0, ε_K < ε_+ < 10⁻¹³ and the bounds of [[lem:is-offsets]] (b), and, in Steps 4′ and 4 of [[lem:uc-small-orders]] (d) and in [[rem:uc-small-reading]], T_11 < T_12 ([[lem:cs-rest]]), which is the inequality supposed. With it every order of the smallness conditions is at most max(2R_base + 16, T_12 + 14, C_lev + I_lev + R_base + 5) ≤ D′_* for the fixed seminorms of [[lem:uc-small-orders]] (d) (the proof of its (e)), and at most D′_* for those of [[rem:uc-small-reading]]; so they give d_acc, d_R ≤ D_acc and d_NM ≤ D_NM with the expressions above. F_1 is the bound for the first line of [[eq:ec-upper]] that [[eq:ec-upper-counts]], [[eq:uc-t2-w]], ℓ⁺_tf = 1, r_ι ≤ 16 and η_2 − η_1 < ε_+ give, with N_< ≤ 1/Δβ_0, N_> ≤ (1 + ε_K)/Δβ_0 + 1 and N_b ≤ 1/Δβ_0 + 1 ([[eq:ec-upper-counts]]): 3(T_< + T_> + T_2) + 4(1/Δτ + 2) + 16W(N_< + N_> + N_b + 3), 1/Δτ ≤ 1/Δτ_0, written out; 1/𝔡₁ may be replaced by any upper bound. C_* is the right side of [[eq:cs-c0]] written out (1,587 + 44,227 + 48 = 45,862 and 2X_12 = 8k̄_max + 48), I_base is that of [[eq:cs-iterations]] (469R_b + 466(R_b + 1) = 935R_b + 466 and 16 · 1,470,302 = 23,524,832), and 22,097 = 20,183 + 1,914. These are sums of products of N̄_Λ, k̄_0, J′, L_<, L_>, R_b and positive constants, so they do not decrease when one of these integers increases. As ε_K increases, Δβ_0 increases, and 1/Δβ_0 and (1 + ε_K)/Δβ_0 = 1/Δβ_0 + 1/0.998001 decrease, and so do their integer parts; each term of F_1 is non-increasing in ε_K, as x ↦ (1 + cx)²/x decreases on (0, 1/c) and (1 + ε_K)/Δβ_0 and (3 + ε_K)/Δβ_0 decrease, and ε_+ enters F_1 only through the factor 1 + ε_+. Finally C_lev > 2N_ι ≥ J′N̄_Λ(N̄_Λ + 1) and L_> > (1 + ε_K)/Δβ_0. ∎
""", "thm:uc-integer, and a new proposition after it")

B("M13", C71, 2798, 2823, """
**Remark {#rem:uc-missing}** (What the integer bound rests on.) The counts of [[prop:ec-upper]] need two statements at the computational point, and both are established. (IS): the exponents of real part at most 5 of ℰ_ind (with its enlargements in [[sec:iii-i8-1]] and [[sec:iii-i9-1]]), ℰ^ι_ind and the least ℰ^C_I, and those of the least ℰ_++ below 2λ_♯, as the constructions of [[sec:uc-index-sets]] give them, with bounds for their logarithmic orders, the multiplicities of the indicial roots of L̂_b(0), and the indicial roots of L̂_b(0) of real part in (0, 3), which enter Λ through the generators 1 + 𝒵 ([[prop:is-ind]], [[prop:is-logs]], [[prop:is-iota]], [[prop:is-ci-pp]], [[prop:is-mult]], [[prop:is-lambda]]). (SP): the orders of the poles of N_ι⁺(L̄, ·)⁻¹ at real part at most 5, all equal to 1 ([[thm:sp-spectrum]], [[cor:sp-lstar]]). With them (G), N_Λ, k̄_0, l_*, J_* and every number of steps of the long iterations are explicit ([[thm:is-gap]], [[prop:is-count]], [[lem:uc-lambda]], [[prop:uc-explicit]]), and so is a bound for the count n(E, w) of every index set whose exponents below 3 + ε_+ lie in Λ with the logarithmic orders k̄(λ) ([[lem:uc-n-iota]]), which [[lem:iii-i10-1-2]] (c) and [[lem:iii-i13-1-3]] (b) assert of every exponent that the level steps produce.

The single-step losses are bounded in [[sec:cs]], which lists the factors of each composition: for the level steps those of [[lem:iii-i8-3-2]] and [[lem:iii-i13-2-2]], with the steps of [[prop:iii-i10-3-1]], [[prop:iii-i11-3-1]] and [[prop:iii-i13-2-1]] outside the long iterations, and the background terms of Step 2 of the proof of [[thm:iii-i14-3-1]] ([[lem:cs-levels]]); one round of [[prop:iii-i5-2-1]] and one step of [[prop:iii-i2-5-1]] ([[lem:cs-base]]); and Steps 0, 1, 3, 4′ and 4 of that proof, U ↦ Φ(U) and Steps 1–3 of the proof of [[thm:iii-j1-2-1]], with their counterparts for ℛ(U) ([[lem:cs-rest]]). The closed forms are evaluated at the free choices of [[def:cs-choices]]: the regularity order s_c = 3 > ½ + ϑ_ℋ and the inner products in which ϑ_in = 0 and ϑ_ℋ < 9/4 ([[lem:cs-transforms]]). The count of the K⁺-exponents in the application of [[prop:iii-a-4-2]] (2) in Step 7 of the proof of [[prop:iii-i11-3-1]] is at most N_ι + N_Λ ([[lem:cs-fourier]]). So the levels above 3 carry the bound: at most L_> = <<LGT>> of them, each charged at most C_lev < <<CLEVx>>, make all of D_acc but less than <<RESTD>> ([[lem:cs-sharp]]), far above D_e. C_lev counts every logarithmic term that k̄(λ) allows, and a bound for it of a smaller order needs the logarithmic orders that the level steps produce, which this paper bounds only by k̄(λ) ([[rem:cs-sharpness]]). The bound for d_NM rests in addition on the orders of the smallness conditions, which [[lem:uc-small-orders]] bounds for the fixed seminorms of its (d), and [[rem:uc-small-reading]] for the larger ones that [[sec:iii-i8-1]] describes ([[prop:uc-d-small]]).
""", "rem:uc-missing")

B("M14", C71, 4094, 4112, """
[[thm:uc-integer]] bounds d_acc and d_R through the numbers c(β_k), c_b, c′_b and c_0 defined before [[prop:ec-upper]] and their counterparts c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]], and through c_*, the largest of them. Each of these numbers is assigned by [[def:ec-accounted-loss]] to a finite composition of elementary families. This section lists, step by step, the families that each of them composes, bounds the charge of every one of them at the choice of [[def:uc-choice]], and adds the charges. Two counts of index sets dominate the result: the count n_ι of the Fourier transform in Step 0 of the proof of [[prop:iii-i11-3-1]], at most N_ι by [[lem:uc-n-iota]], and the count n_K of the K⁺-exponents of the inverse transform in its Step 7, at most N_ι + N_Λ ([[lem:cs-fourier]]). A level step below 3 is charged at most 497, a round and a step of the base at most 469 and 466, a level step above 3 at most C_lev = 2N_ι + N̄_Λ + 529 ([[lem:cs-levels]], [[lem:cs-base]]), and c_0, whose bound counts three runs of the top level, less than 6N_ι + <<CSREST>> ([[lem:cs-rest]]). So c_* ≤ C_* < <<CSx>> ([[prop:cs-cstar]]), and the levels above 3 give the bound of [[lem:cs-sharp]].

Throughout, N̄_Λ, J′, k̄_max and d̄_Φ are the numbers of [[lem:uc-lambda]], so that N_Λ ≤ N̄_Λ and k̄(λ) ≤ k̄_max for every λ ∈ Λ with Re λ < 3 + ε_+, N_ι is the number of [[eq:uc-n-iota]], and L_<, L_> and R_b are those of [[eq:uc-levels]]. Weights, levels and the loss ε are those of [[def:uc-choice]]; in particular 3 + ε_+ < ℓ_I < 3.5, α ≤ 4 + ε_K, and ε ≤ 10⁻³ε_g < 10⁻¹².
""", "sec:cs, opening paragraphs")

B("M15a", C71, 4396, 4398, """
[[lem:iii-i13-1-3]] (b)). As the elements of Λ of real part at most 2.514 are real ([[prop:is-lambda]]), as Λ meets {2 < Re ≤ 2 + ε_K} in no point ((G)), and as the roots of the table are real, and those with −1 < μ < 0 have −μ ≥ ε_ind > ε_K by [[eq:iii-f1-2-2]] ([[sec:iii-g4-1]], [[eq:iii-i9-1-1]]), a term of real part below
""", "lem:cs-fourier (b), proof, first place")

B("M15b", C71, 4402, 4406, """
of E_K − 1 of real part below 1 + ε_K is (λ − 2, m) with λ ∈ Λ, 2 ≤ Re λ < 3 + ε_+, and m ≤ k̄(λ) + 1, where at degree 1 we use k̄(2) ≤ k̄(3) and 2, 3 ∈ Λ. The ℕ₀-shifts add nothing below 1 + ε_K except at the degree 0 + 1 = 1, as every other degree has real part above ε_K. Hence, with λ_1, …, λ_(N_Λ) as in [[lem:uc-lambda]] (c),

    n_K ≤ Σ_(i≤N_Λ) (k̄(λ_i) + 2) ≤ N_Λ + (k̄_0 + 1)N_Λ + J′N_Λ(N_Λ + 1)/2 ≤ N_Λ + N_ι
""", "lem:cs-fourier (b), proof, second place")

B("M16", C71, 4417, 4417, """
    c(β_k) ≤ C_lev := 2N_ι + N̄_Λ + 529 = <<CLEV>>.      {#eq:cs-clev}
""", "lem:cs-levels (b), the display")

B("M17", C71, 4488, 4492, """
**Lemma {#lem:cs-iterations}** (Iterations charged in full.) With R_b of [[eq:uc-levels]] put

    I_lev := 16 · 1,470,302 + 3 + 3 · 3,000,004 + 5 · 6,847,261,001 = 34,268,829,852,
    I_base := 469 R_b + 466 (R_b + 1) + 16 · 1,470,302 · (R_b + 3)
            = <<IBASE>>.                                                          {#eq:cs-iterations}
""", "lem:cs-iterations, statement")

B("M18", C71, 4524, 4524, """
with d_Φ = 62N_Λ + 2 ≤ d̄_Φ ([[lem:uc-lambda]] (d)), and the same bound holds for c^Ψ_0 and at a rotating black hole parameter.
""", "lem:cs-rest, statement")

B("M19", C71, 4573, 4573, """
*The map U ↦ Φ(U)* has the loss d_Φ of [[lem:uc-phi-loss]], at most d̄_Φ = <<DPHI>> ([[lem:uc-lambda]] (d)).
""", "lem:cs-rest, proof")

B("M20", C71, 4592, 4622, """
**Proposition {#prop:cs-cstar}** (The largest single-step loss.) At the computational point, with the index sets as constructed and the choices of [[def:uc-choice]] and [[def:cs-choices]],

    c_* ≤ C_* := 6N_ι + 3N̄_Λ + <<REST7>>
             = <<CS>> < <<CSx>>.                                {#eq:cs-cstar}

*Proof.* By [[lem:cs-levels]] and [[lem:cs-base]], c(β_k), c^Ψ(β_k) ≤ max(497, C_lev) = C_lev and c_b, c^Ψ_b ≤ 469, c′_b, c′^Ψ_b ≤ 466. By [[lem:cs-rest]], c_0 and c^Ψ_0 are at most the right side of [[eq:cs-c0]]. With C_lev = 2N_ι + N̄_Λ + 529, this is

    2 · 20,183 + 2 · 1,914 + 33 + 3C_lev + 3I_lev + 2X_12 + I_base + d_Φ + (N̄_Λ + 2)(d_Φ + 30)
        ≤ 6N_ι + 3N̄_Λ + 1,587 + 44,227 + 102,806,489,556 + <<X12_2>>
          + <<IBASE>> + <<DPHI>> + <<PROD>>,

with 3I_lev = 102,806,489,556, 2X_12 = 8k̄_max + 48 = <<X12_2>>, d_Φ ≤ d̄_Φ and (N̄_Λ + 2)(d_Φ + 30) ≤ <<NLP2>> · <<DPHI30>> = <<PROD>>. The seven numbers after 6N_ι + 3N̄_Λ add up to <<REST7>>, and with 6N_ι = <<SIXNI>> and 3N̄_Λ = <<THREENL>> the sum is the integer of [[eq:cs-cstar]]. This bound exceeds C_lev, 469 and 466, so it bounds c_*. ∎

**Remark {#rem:cs-sharpness}** (What the bound counts.) Of the bound of [[eq:cs-cstar]], all but less than <<CSREST>> is 6N_ι: two counts of the logarithmic terms of Λ below 3 + ε_+ in each of the three runs of the top level counted in the bound for c_0, each count being taken at the bound k̄(λ) of [[def:iii-i10-1-1]] for the logarithmic orders. The next term, (N̄_Λ + 2)(d̄_Φ + 30) < <<PRODx>>, comes from Step 2 of the proof of [[thm:iii-j1-2-1]], whose chain passes through every exponent of Λ_* and composes the map Φ at each. A level step above 3 is charged at most C_lev, about C_*/3, and c_0 enters the second line of [[eq:ec-upper]] once; the at most L_> levels above 3 carry the bound, L_>C_lev being all of D_acc but less than <<RESTD>> ([[lem:cs-sharp]]). The bound is crude in another way as well: n_ι and n_K count every pair (λ, k) with k ≤ k̄(λ), while the logarithmic orders that the constructions produce are bounded in this paper only by k̄(λ). Through N_ι, C_lev is quadratic in N̄_Λ and linear in J′ ([[eq:uc-n-iota]]), and L_> is about 1/(0.998001ε_K) ([[eq:uc-levels]]); [[prop:uc-dependence]] states the dependence.
""", "prop:cs-cstar and rem:cs-sharpness")

B("M21", C71, 4635, 4640, """
Throughout, the point, the index sets and the choices are those of [[thm:uc-integer]]; N_ι, N̄_Λ, k̄_max, C_lev, L_<, L_>, R_b, I_lev, I_base, X_12, T_11 and T_12 are the numbers of [[sec:cs]]; d_T = 20,180 is the loss of [[thm:iii-i-5-3]] at every b ∈ ℬ̄_* ([[thm:fwd-loss]], [[cor:fwd-near-b0]]); ‖β‖_j = ‖h‖_(𝒳^j) + |p⃗| + ‖q‖_(𝒬^j) is the background norm of [[sec:iii-j2-1]]; and

    R_base := 20,183 + 1,914 + I_base = <<RBASE>>.
""", "sec:cs-small, the notation")

B("M22", C71, 4652, 4683, """
**Lemma {#lem:cs-sharp}** (The single-step losses summed level by level.) With D_e, L_<, L_> and R_b of [[prop:uc-explicit]] and C_* of [[prop:cs-cstar]],

    d_acc ≤ D_♭,     d_R ≤ D_♭,     D_♭ := D_e + 497L_< + L_>C_lev + 469R_b + 466(R_b + 1) + C_*,
    D_♭ = <<DACC>> < <<DACCx>>.                              {#eq:cs-sharp}

*Proof.* *The bound.* By [[lem:uc-admissible]] and [[lem:uc-gaps]], [[prop:ec-upper]] holds with the T_2 and W of [[eq:uc-t2-w]], and its first line is less than D_e ([[prop:uc-explicit]]). Its second line is Σ_k c(β_k) + N_b c_b + (N_b + 1)c′_b + c_0. Of the levels β_1, …, β_K, at most L_< lie in (2, 3), where c(β_k) ≤ 497, and at most L_> in (3, α], where c(β_k) ≤ C_lev ([[prop:uc-explicit]], [[lem:cs-levels]]); every level lies in one of the two intervals, as all exceed α_1 > 2 and none equals 3. So Σ_k c(β_k) ≤ 497L_< + L_>C_lev. Further c_b ≤ 469 and c′_b ≤ 466 ([[lem:cs-base]]), N_b < R_b ([[prop:uc-explicit]]), and c_0 ≤ C_* ([[lem:cs-rest]], [[prop:cs-cstar]]). Hence the second line is at most 497L_< + L_>C_lev + 469R_b + 466(R_b + 1) + C_*, and d_acc ≤ D_♭. By [[lem:uc-dr]], d_R satisfies [[eq:ec-upper]] with the same first line and with c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 in place of c(β_k), c_b, c′_b and c_0; these satisfy the same bounds ([[lem:cs-levels]], [[lem:cs-base]], [[lem:cs-rest]]), so d_R ≤ D_♭.

*The integer.* L_>C_lev = <<ALC>>, 497L_< = <<A497>>, and 469R_b + 466(R_b + 1) = <<A469>> + <<A466>> = <<A469466>>. Adding these, D_e = <<DEint>> and C_* = <<CS>> gives the integer of [[eq:cs-sharp]], whose leading digits are <<DACClead>>. ∎
""", "lem:cs-sharp")

B("M23a", C71, 4698, 4700, """
(b) in [[eq:s20-d]] one may take k_1 = 10 and k_0 = k̂_0 := 20,602 + 466R_b = <<K0S>>, and so the d of [[eq:s20-d]] equal to k̂_0 + 2; the conditions of [[ch:s20]] then have order k̂_0 + 2, and k̂_0 + 5 at the backgrounds h + h_rem(q) + h_tot(p⃗);
""", "lem:uc-small-orders (b)")

B("M23b", C71, 4715, 4715, """
    D_* := T_12 + 14 = <<DSTAR>> < <<DSTARx>>,               {#eq:uc-small}
""", "lem:uc-small-orders (e), the display")

B("M23c", C71, 4830, 4842, """
*(e)* The orders of (a)–(c) are at most 2R_base + 16 = <<RBASE216>>, which is less than T_12. Those of (d) are at most ρ + 14 < T_12 + 14, or ρ + R_base + 16. Of the conditions of (d), one read at a reference point (0, p⃗_b) with b ≠ b₀ occurs only at a level, where ρ ≤ C_lev − 11 + I_lev: Step 4′ is a step of [[thm:iii-i14-3-1]], at b₀, and at a rotating b [[prop:iii-i15-2-5]] has no Step 4′ ([[sec:s23-base-points]]), its rotation coordinates being the A_b read at the levels. So ρ + R_base + 16 ≤ C_lev + I_lev + R_base + 5 < T_12 + 14, as X_12 = <<X12>> exceeds R_base + 22, so that also T_11 < T_12 in (d). The convention "h small" of [[sec:iii-i7-1]], kept in [[sec:iii-i8-1]], in [[sec:iii-i9-1]] and so at the base points of [[ch:s22]], and the convention "q small" of [[sec:iii-i14-1]] each fix one order for all their uses: the largest of the orders that those uses ask. The uses lie in the bases, at the levels and in Steps 4′ and 4, and each asks an order that (a)–(d) bound, by (F1) at the regularity of its seminorm. So every order is at most D_*, and so is their largest, d_*. The order m of the proof of [[lem:iii-k-2-3]] is the largest regularity ρ of the seminorms in which the proof of [[lem:iii-j2-2-3]] asks R_j → 0, and the condition asked in that seminorm has an order at least m + 14 by (c) and (d); so m + 14 ≤ d_*. The integer: T_12 = C_lev + I_lev + X_12 = <<T12>>, and D_* = T_12 + 14. ∎
""", "lem:uc-small-orders, proof of (e)")

B("M24", C71, 4844, 4862, """
**Remark {#rem:uc-small-reading}** (Fixed seminorms that also bound the remainders.) [[sec:iii-i8-1]] takes the regularity of its fixed seminorm so large that the maps from the forcing to the coefficients and to the remainder are bounded in it, and [[lem:iii-i11-3-2]] chooses its seminorms in the same way. If this is required at every level, the regularities grow downwards through the levels, and d_* is still bounded. Let ρ_k be the regularity of the fixed seminorm of the forcing class of the step from β_(k−1) to β_k. The step maps the forcing to the remainder ũ ∈ 𝒵_(β_k), which is measured in the seminorm of the hypothesis of the next step, and that seminorm must bound (L − L_b)u and R_qu in the seminorm of the next forcing class, two orders lower. The remainder map is part of the step, so ρ_k ≤ ρ_(k+1) + 2 + C_lev − 11 + I_lev when β_k > 3, by [[lem:cs-iterations]] (a), and ρ_k ≤ ρ_(k+1) + 2 + 497 + 23,524,832 + 20,541,783,006 = ρ_(k+1) + 20,565,308,337 when β_k < 3, by the count in the proof of [[lem:uc-small-orders]] (d); and ρ_K ≤ T_12 + 2 + C_lev − 11 + I_lev, Step 4′ reading the solution at α at an order below T_12 + 2. At most L_< of the levels lie below 3 and at most L_> above ([[prop:uc-explicit]]), so ρ_k ≤ T_12 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> for every k. The norms of the base must bound its maps into the seminorm of the hypothesis of the first step, so they are needed at regularities at most ρ_1 + 2 + R_base, and at most ρ_1 + 2R_base + 4 with the terms at a reference point (0, p⃗_b). By (F1)–(F3) and the proofs of (c)–(e), every order is then at most

    D′_* := T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base
         = <<DP>> < <<DPx>>,

and d_* ≤ D′_*. Here 20,565,308,337L_< = <<PLT>> and (C_lev + I_lev − 9)L_> = <<PGT>>, to which T_12 + 18 = <<T1218>> and 2R_base = <<RBASE2>> are added.
""", "rem:uc-small-reading")

B("M25a", C71, 4876, 4884, """
(b) for the fixed seminorms of [[lem:uc-small-orders]] (d), d_NM ≤ D_♭ + D_* + d̄_Φ = <<DB>>, so d_NM < <<DBx>>, and N_NM = 21d_NM + 6 ≤ <<NNMB>> < <<NNMBx>>;

(c) for those of [[rem:uc-small-reading]], d_NM ≤ D_♭ + D′_* + d̄_Φ = <<DNM>> < <<DNMx>>, and N_NM ≤ <<NNM>> < <<NNMx>>;

(d) in either case d_NM ≤ D_NM and N_NM ≤ 21D_NM + 6, with D_NM = D_♭ + D′_* + d̄_Φ of [[thm:uc-integer]]; and every lower bound for d_acc and N_NM in this chapter holds for d_NM and N_NM.
""", "prop:uc-d-small (b)-(d)")

B("M25b", C71, 4906, 4920, """
(b) By [[lem:cs-sharp]], d_F ≤ d_R ≤ D_♭; by [[lem:uc-small-orders]] (e), d_* ≤ D_*; and d_Φ ≤ d̄_Φ = <<DPHI>> ([[lem:uc-lambda]] (d)). So both terms of [[eq:uc-d-small]] are at most D_♭ + D_* + d̄_Φ, the integer printed: D_♭ + D_* = <<DACCDSTAR>>, and adding d̄_Φ gives it. Its leading digits are <<DBlead>>, and 21 times it plus 6 is the integer printed, with leading digits <<NNMBlead>>.

(c) is (b) with D′_*: D_♭ + D′_* = <<DACCDP>>, and adding d̄_Φ gives the integer printed, with leading digits <<DNMlead>>; 21 times it plus 6 is the integer printed, with leading digits <<NNMlead>>.

(d) D′_* ≥ D_*, as T_12 + 18 > T_12 + 14, so the integer of (c) is at least that of (b), and d_NM ≤ D_NM in either case; then N_NM = 21d_NM + 6 ≤ 21D_NM + 6. The lower bounds of [[thm:loss-d]] (ii), [[cor:uc-two-offsets]], [[cor:is-lower]] and [[thm:uc-integer]] are bounds for d_acc, carried to d_NM and N_NM by d_NM ≥ d_acc and N_NM = 21d_NM + 6; by (a) they hold for the d_NM of [[eq:uc-d-small]]. ∎
""", "prop:uc-d-small, proof of (b)-(d)")

B("M25c", C71, 4922, 4924, """
The bound (b) rests on [[lem:uc-small-orders]] (d), in which the fixed seminorms are those of the reads; (c) holds under the larger reading of [[rem:uc-small-reading]]. The bound D_NM of [[thm:uc-integer]] for d_NM and N_NM holds under both.
""", "after prop:uc-d-small")

B("M26a", C71, 5122, 5130, """
(d) At the computational point, with the index sets as constructed and the choices of [[def:uc-choice]] and [[def:cs-choices]], J ≤ 8; so L_P ≤ 39 in the class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. With D_NM of [[thm:uc-integer]],

    K ≤ 22D_NM + 345
      = <<K>> < <<Kx>>,

d_1 ≤ 22D_NM + 331 and N ≤ 22D_NM + 348. For the fixed seminorms of [[lem:uc-small-orders]] (d), K < <<KBx>>; and K > 22d > 2.695·10²⁸. In the class ℰ_0^½, k1 ≤ 22D_NM + 340 and 9.684·10⁵⁶ < K*(a, M, k1) < <<KSTARx>> for every a ∈ (ℓ0 − 1, 3).
""", "prop:uc-data-order (d)")

B("M26b", C71, 5209, 5230, """
(d) At the choice of [[def:uc-choice]], ℓ_I < 3.5 and γ_Υ = e_Υ = 1/100 ([[def:ec-point]]), so ℓ^♭_I = 3/2 + ¼ · (99/100) · (1/100) = 60,099/40,000 and 4(ℓ_I − ℓ^♭_I) + 1 < 4(7/2 − 60,099/40,000) + 1 = 89,901/10,000 < 9; so J ≤ 8, the weights being the same for the two classes ([[thm:own-half-settling]]). With L_0 ≤ 23, resp. 28, L_P ≤ 39, resp. 44, and K = 22d + 306 + L_P ≤ 22d + 345. Here d is the d_NM of [[prop:uc-d-small]], and d_NM ≤ D_NM ([[thm:uc-integer]]); 22D_NM = <<22DNM>>, which with 345 added is the integer printed, with leading digits <<Klead>>. d_1 = K − 14 and N = K + 3 give the next two bounds. By [[prop:uc-d-small]] (b), for the fixed seminorms of [[lem:uc-small-orders]] (d), d_NM is at most D_b := <<DB>>, and 22D_b + 345 = <<KB>> < <<KBx>>. By [[eq:uc-lower]], d ≥ d_acc > 1.2250·10²⁷, so K > 22d > 2.695·10²⁸. In the class ℰ_0^½, d_1 ≤ 22d + 336 and k1 = d_1 + 4 ≤ 22D_NM + 340 =: k̄, and by (c) K*(a, M, k1) < k̄ + 4 + (4k̄ + 35)(k̄ + 3) = 4k̄² + 48k̄ + 109. As k̄ > <<KBE>>, 48k̄ + 109 < <<KBF>>k̄², and as k̄ < <<KBAR>>, k̄² < <<KBAR2>>; so K*(a, M, k1) < (4 + <<KBF>>) · <<KBAR2>> < <<KSTARx>>. And K*(a, M, k1) > (4/3)k1², with k1 > 22d > 2.695·10²⁸, so K*(a, M, k1) > (4/3) · 7.263025·10⁵⁶ > 9.684·10⁵⁶. ∎
""", "prop:uc-data-order, proof of (d)")

B("O1", "chapters/00-front.md", 37, 37, """
1.2250 × 10²⁷ < d < <<DNMxx>>; at equality, μ0 = √72 l5², timelike
""", "front matter")

B("O2", "chapters/01-introduction.md", 155, 156, """
lie in it, d > 1.2250 × 10²⁷ at every admissible choice of the weights, for the index sets as the proofs construct them ([[cor:is-lower]]), and d < <<DNMxx>> at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]). A
""", "introduction")

B("O3", "chapters/03-theorems.md", 318, 319, """
weights, orders and inner products, d is at most an integer below <<DNMxx>> ([[thm:uc-integer]]), and K at most one below <<Kxx>>.
""", "theorems chapter")

B("O4", "chapters/90-scope.md", 77, 79, """
d is at most an integer below <<DNMxx>> and N_NM at most one below <<NNMxx>> ([[thm:uc-integer]]). The order of the approximant of [[thm:settling]] is K = d_1 + 14 = 22d + 306 + L_P, with L_P ≤ 43 an explicit number of derivatives, so that at that point K is at most an integer below <<Kxx>> ([[prop:uc-data-order]]). The
""", "scope chapter")

def R(key, f, a, b, subs, note=""):
    MAIN.append(dict(key=key, file=f, a=a, b=b, new=None, subs=subs, note=note))

R("M23d", C71, 4769, 4772, [("k̄_0", "k̂_0")], "lem:uc-small-orders, proof of (b): the local k̄_0 renamed k̂_0")
R("M23e", C71, 4795, 4795, [("k̄_0", "k̂_0")], "lem:uc-small-orders, proof of (c): the same")

B("L2", C71, 1491, 1492, """
tame estimates hold; for the index sets as the proofs construct them, (G) asks ε_K < μ_Z ([[thm:is-gap]]), and the lower bound rises to 3R > 1.2250 × 10²⁷ ([[cor:is-lower]]). At every point of the set on which [[thm:settling]] is proved
""", "thm:loss-d, closing paragraph of the statement (lower bound)")

B("L3", C71, 1814, 1816, """
the larger bound d_NM > 0.3168γ_C² when h < 4.75·10⁻¹¹. The bounds 1.2497·10²⁴ of [[cor:uc-two-offsets]] and 1.2250·10²⁷ of [[cor:is-lower]] rest on the gap condition (G) for the index sets as constructed, evaluated at z = 4·10⁻⁶ ([[lem:uc-two-offsets]]), and the second also at h = 10⁻⁶ ([[thm:is-gap]]); they are stated at the computational point only.
""", "rem:ec-lb-unbounded, last sentence (lower bound)")

B("L4", C71, 2566, 2568, """
So this paper gives the lower bound of [[thm:loss-d]] (ii), raised to 3R > 1.2250·10²⁷ for the index sets as constructed ([[cor:is-lower]]), and, at levels more than ½(α − 4) apart, the upper bound of [[thm:uc-integer]], in which every number of steps of the long iterations and every count of an index set is explicit.
""", "thm:uc-reduction, closing paragraph (lower bound)")

B("L5", "chapters/90-scope.md", 73, 74, """
([[thm:loss-d]] (ii), [[prop:ec-delta-cap]]), and d > 1.2250 × 10²⁷ and N_NM > 2.5725 × 10²⁸ at every admissible choice of the weights, for the index sets as the proofs construct them ([[cor:is-lower]]). These are lower bounds for the
""", "scope chapter (lower bound)")

B("L4b", C71, 2573, 2574, """
of the results cited. The last assertion is [[cor:is-lower]] and [[thm:uc-integer]]. ∎
""", "thm:uc-reduction, end of the proof (lower bound)")
