"""Replacement items for P-I11: old line ranges at HEAD and new texts (paragraphs wrapped at 121 characters)."""
import os, re, sys, json

REAL = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader"
BAD_START = ("+ ", "- ", "* ", "> ", "#", "=", "|")


def bad(w):
    return w in ("+", "-", "*", ">", "−") or w.startswith(("#", "=", "|"))


def wrap(par, width=121):
    words = par.split(" ")
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > width:
            if bad(w) and len(cur) > 1:
                carry = cur.pop()
                lines.append(" ".join(cur))
                cur = [carry, w]
            else:
                lines.append(" ".join(cur))
                cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))
    lines = [ln.replace("~", " ") for ln in lines]
    for ln in lines:
        assert len(ln) <= width, ln
    return lines


def block(*parts):
    """parts: ('p', paragraph text) wrapped, ('l', literal line), ('b',) blank line."""
    out = []
    for p in parts:
        if p[0] == "p":
            out += wrap(p[1])
        elif p[0] == "l":
            out.append(p[1])
        elif p[0] == "b":
            out.append("")
    return out


ITEMS = []


def item(n, ch, first, last, new, place):
    ITEMS.append(dict(n=n, ch=ch, first=first, last=last, new=new, place=place))


CH41 = "chapters/41-s22-kerr-face.md"
CH42 = "chapters/42-s23-augmentation.md"
CH43 = "chapters/43-s24-tame.md"

# 1. def:iii-i10-1-1
item(1, CH41, 140, 145, block(
    ("p", "**Definition {#def:iii-i10-1-1}** (The parameter exponents.) Let 𝒵 be the set of the indicial roots μ of "
          "L̂_b(0) at ∂X ([[prop:iii-f1-2-3]]) with 0 < Re μ < 3, and let Λ ⊂ ℂ be the smallest set, closed under "
          "conjugation, that contains"),
    ("b",),
    ("l", "    π_1(ℰ_++ ∪ 𝒢 ∪ ℰ^C_I) ∪ {λ_♯, 3} ∪ (2 + π_1ℰ_col) ∪ (1 + 𝒵)"),
    ("b",),
    ("l", "and satisfies Λ + w ⊂ Λ for every w ∈ π_1(ℰ_ind ∪ ℰ^ι_ind) ∪ {1}. Here ℰ_++ is the least choice in "
          "[[eq:iii-i8-1-1]],"),
), "[[def:iii-i10-1-1]], its first sentence and the display of its generators")

# 2. the remark after eq:iii-i10-1-2
item(2, CH41, 165, 168, block(
    ("p", "The number 3 ∈ Λ is the u-exponent of the boost row that the zero energy mass state produces "
          "([[sec:iii-i11-3]]); the increment 1 accounts for the Taylor levels of the spectral construction, and "
          "2 + π_1ℰ_col for the column terms at its first Taylor level. Since 2 + π_1ℰ_col = ({2, 3} ∪ "
          "(2 + π_1ℰ_ind) ∪ (3 + π_1ℰ_ind)) + ℕ₀ lies in π_1𝒢 + ℕ₀ ⊂ Λ, this generator adds no exponent to Λ; the "
          "logarithmic orders of the column terms are bounded through k̄_0. The set 1 + 𝒵 holds the u-exponents "
          "μ + 1 of the indicial roots μ that the zero energy solve of level 0 of [[sec:iii-i11-3]] meets "
          "([[lem:iii-i11-2-1]]), and with the increment 1 those of the roots met at level 1. 𝒵 consists of the "
          "root 2, the mass, which gives 3 again, and the roots ι^C_(·,+) − 1 of real part below 3 that come from "
          "□^C, whose real parts exceed 1; for γ_C~≥~10⁶ at least four of them lie in (1, 2) "
          "([[lem:s22-c-roots]]). 𝒵 is finite, by [[lem:iii-f1-2-4]] with the strip |Re~ι|~≤~3, and closed under "
          "conjugation, the indicial family of L̂_b(0) being real. It is fixed by the parameters of "
          "[[sec:iii-f1-1]]: it depends neither on b ((P2) of [[lem:iii-i15-1-1]]) nor on ε_K, ε_+, the class 𝒳 "
          "or ℰ^C_I."),
), "the paragraph after [[eq:iii-i10-1-2]]")

# 3. lem:iii-i10-1-2 (c), statement
item(3, CH41, 179, 188, block(
    ("p", "(c) (The logarithmic count.) Applied to sources in 𝒴⁰(α), the constructions of [[sec:iii-i10-3]] and "
          "[[sec:iii-i11-3]] change index sets only by: adding (w, l) ∈ ℰ_ind ∪ ℰ^ι_ind ∪ {(1, 0)} to an exponent; "
          "unions with the column exponents (2 + j, 0) + ℰ_col at the Taylor level j + 1 ([[lem:iii-i11-2-2]]), of "
          "logarithmic orders at most k̄_0; extended unions with ℰ^C_I ([[eq:iii-i1-3-2]]) or with the indicial "
          "roots ([[lem:iii-a-1-4]]; a root μ met by the zero energy solve of the Taylor level j lies in 𝒵 and "
          "enters at the u-exponent μ + j + 1, [[lem:iii-i11-2-1]]), each raising the logarithmic order at one "
          "exponent by at most l_* + 1; and raising the logarithmic order at a treated exponent by a pole order of "
          "N_ι⁺(L̄, ·)⁻¹ ([[cor:iii-g2-4-3]]) or by 1 ([[prop:iii-g4-4-4]] at α_0 = 2, [[rem:iii-g4-4-5]]). At an "
          "exponent of real part at most 3 + ε_+ at most J_* such raises occur: each belongs to one window of the "
          "iteration of [[sec:iii-i10-3]], of width at least η_0 below 2, or to one Taylor level of "
          "[[sec:iii-i11-3]], of which there are four. Hence every exponent (λ, k) produced with "
          "2 ≤ Re λ ≤ 3 + ε_+ has λ ∈ Λ and k ≤ k̄(λ). These are all the exponents recorded: the ι⁺-data of 𝒴⁰(α) "
          "stop at the weight w_+ − ε, that is, at the u-exponent 3 + ε_+ − ε."),
), "[[lem:iii-i10-1-2]] (c), the statement")

# 4. proof of (a)
item(4, CH41, 190, 196, block(
    ("p", "*Proof.* (a) The generators are index sets of real parts at least λ_♯ (ℰ_++ ⊂ ℰ_+ by (H1); "
          "min~Re~ℰ^C_I~>~3/2~+~2γ_Υ~>~λ_♯, by Step 1 of the proof of [[prop:iii-i5-2-1]]) and the finite set "
          "1 + 𝒵, whose real parts exceed 2, as no indicial root has real part in (0, 1] ([[prop:iii-f1-2-3]] (a)). "
          "All are finitely many below every bound, and the increments have real part at least η_0, so below R only "
          "sums with at most R/η_0 increments occur. Below 2 the generators lie in π_1ℰ_++: λ_♯ does, and so does "
          "every element of π_1ℰ^C_I below 2, since [[eq:iii-i1-3-2]] puts it"),
    ("l", "into ℰ^♯_+ and ℰ_++ ⊃ ℰ^♯_+ ∩ {Re < 2} by (H1); 𝒢, 3, 2 + π_1ℰ_col and 1 + 𝒵 have real part at least 2. And"),
    ("l", "π_1ℰ_++ ∩ {Re < 2} is closed under the increments below 2 ([[eq:iii-i8-1-1]]; adding 1 leaves {Re < 2}, as"),
    ("l", "λ_♯ + 1 > 2). So Λ ∩ {Re < 2} = π_1ℳ."),
), "the proof of [[lem:iii-i10-1-2]] (a)")

# 5. proof of (b), independence of E_+
item(5, CH41, 204, 213, block(
    ("p", "*Independence of ℰ_+.* The increments have positive real parts, so Λ ∩ {Re < R} is determined by the "
          "generators of real part below R, and ℰ_par by Λ ∩ {Re ≤ 3} and k̄_0. Below 2λ_♯ = 3 + 2δ_♯ > 3 + ε_+ "
          "([[eq:iii-i9-1-1]]) nothing used involves ℰ_+: 𝒢, ℰ^C_I, ℰ_col and 𝒵 do not; the parts of ℰ⁰_src (and "
          "of ℰ_rows) that involve ℰ_+, namely ℰ_+ + 𝒢, 2ℰ_+ and (λ, k) + ℱ + ℰ_+, have real part at least 2λ_♯ by "
          "(H1); and the least ℰ_++ of [[eq:iii-i8-1-1]] agrees below 2λ_♯ with the least index set that contains "
          "ℰ^♯_+ ∩ {Re < 2} and is closed under the addition of ℰ^ι_ind ∪ ℰ_ind, since adding an element of ℰ_+ "
          "lands at real part at least 2λ_♯. So Λ ∩ {Re ≤ 3}, k̄_0 and ℰ_par do not depend on ℰ_+. The conditions "
          "on ℰ_+ ((H1); (H3), which with [[eq:iii-i8-1-1]] gives ℰ_+ ⊃ ℰ_par + ℱ; ℰ_+~⊃~ℰ^♯_+~∩~{Re~<~2}; and "
          "ℰ_+~+~(ℰ^ι_ind~∪~ℰ_ind~∪~ℰ_+)~⊂~ℰ_+ there) are therefore conditions on ℰ_+ alone, and the least index "
          "set that contains ℰ_par + ℱ and ℰ^♯_+ ∩ {Re < 2} and is closed under these additions meets them, its "
          "exponents being sums of exponents of real part at least λ_♯."),
), "the proof of [[lem:iii-i10-1-2]] (b), the paragraph on the independence of ℰ_+")

# 6. proof of (c)
item(6, CH41, 215, 219, block(
    ("p", "(c) The exponents produced lie in Λ, which contains the generators and is closed under the additions "
          "listed (the exponent 4 of [[eq:iii-g4-4-3]], at the Taylor level j of [[sec:iii-i11-3]], is the "
          "u-exponent 3 + j; a root μ met by the zero energy solve of the level j lies in 𝒵 and gives the "
          "u-exponent μ + j + 1 ∈ (1 + 𝒵) + j, [[lem:iii-i11-2-1]]). Logarithmic orders, by induction on n(λ): "
          "the logarithmic order at λ is the largest over its contributions, each either a generator's or a column "
          "exponent's (at most k̄_0, as Re λ ≤ 3 + ε_+ < 2λ_♯) or (λ′, k′) + (w, l) with Re λ′ < Re λ, "
          "k′ ≤ k̄(λ′) and l~≤~l_*, plus at most J_*(l_*~+~1) from the raises at λ. The generators 1 + 𝒵 enter "
          "only through the roots met: the extended union with a root met at λ is one of these raises, also where "
          "nothing else contributes at λ, the order there being then at most the multiplicity of the root less 1, "
          "so below l_* ([[def:iii-i10-1-1]]). As n(λ) ≥ n(λ′) + 1,"),
), "the proof of [[lem:iii-i10-1-2]] (c), up to the closing display")

# 6a. sec:iii-i11-1, Constants: the choice of epsilon off the real parts of the roots (R-P-I11 m1)
item("6a", CH41, 522, 523, [
    "taken small, with 2ε < ε_+ − η_2, and off a finite set as well; that set contains the ε for which 2 + ε_+ − ε or",
    "1 + ε_+ − ε is the real part of an indicial root of L̂_b(0), finitely many by [[lem:iii-f1-2-4]], as [[lem:iii-i11-2-1]]",
    "asks at the levels 0 and 1 below (at the levels 2 and 3, q′ − 2 lies in (0, 1), where there is no root). The orders",
    "q_j ∈ (2, 3) of the zero energy solves are chosen off the real parts of the exponents at hand."],
     "[[sec:iii-i11-1]], the end of the paragraph on the constants")

# 7. lem:iii-i11-2-1, and the new lemma after it
item(7, CH41, 571, 588, block(
    ("l", "**Lemma {#lem:iii-i11-2-1}** (Zero energy with expansions.) Let q ∈ (2, 3) and q′ ∈ (q, 5], with q′ − 2 not the real"),
    ("l", "part of an indicial root of L̂_b(0), and let F ∈ H^(∞,(E,q′))_b(X̄) be partially polyhomogeneous at ∂X with an index"),
    ("l", "set E, min Re E > q. Then (û, ḃ, S) := L̃_b(0)⁻¹(F, 0, 0)"),
    ("p", "([[prop:iii-h-3-2]] at b, with its weight α_H := q − 4, so that "
          "α_H + 2 = q − 2 ∈ (0, 1) is the L²-b-weight of a forcing of conormal order q) has "
          "û ∈ H^(∞,(E′,q′−2))_b(X̄), where E′ is the index set that [[lem:iii-a-1-4]] builds from "
          "(E~−~2)~∪~(1~+~ℰ_col) and the indicial roots of L̂_b(0) ([[prop:iii-f1-2-3]]) with real part in "
          "(q − 2, q′ − 2). These roots lie in the set 𝒵 of [[def:iii-i10-1-1]]: each is 2 (of type s0: the mass) "
          "or one of the roots ι^C_(·,+) − 1 that come from □^C, whose real parts exceed 1; for γ_C~≥~10⁶ at least "
          "four of the latter lie in (1, 2) ([[lem:s22-c-roots]]). So E′ lies in the extended union of "
          "(E − 2) ∪ (1 + ℰ_col) and the (μ, l_*), μ ∈ 𝒵 with q − 2 < Re μ < q′ − 2, plus ℕ₀. In u-exponents at "
          "the Taylor level j (the dictionary of [[sec:iii-i11-1]]), E − 2 has those of F, 1 + ℰ_col gives "
          "(2 + π_1ℰ_col) + j and a root μ gives μ + j + 1 ∈ (1 + 𝒵) + j; as these lie in Λ and Λ + 1 ⊂ Λ, the "
          "u-exponents of E′ are Λ-valued ([[lem:iii-i10-1-2]]) when those of F are."),
    ("b",),
    ("p", "*Proof.* [[prop:iii-h-3-2]] at b ([[lem:iii-i15-1-1]] (P4)) gives û ∈ H^(∞,q−2)_b (conormal order "
          "q − 2, as in Step 3.1 of the proof of [[prop:iii-i6-2-1]]). Near ∂X, L̂_b(0) = ρ²A with A an elliptic "
          "b-operator ([[sec:iii-f1-2]], as the proof of [[prop:iii-f4-5-1]] uses it), and "
          "L̂_b(0)û = F − f̂_ḃ(0) − f̂_S(0) there, with f̂_ḃ(0), f̂_S(0) ∈ 𝒜^(3+ℰ_col) ([[lem:iii-i11-1-1]]). "
          "[[lem:iii-a-1-4]] with the weight q − 2 and with F replaced by ρ⁻² times the right side (index set "
          "(E − 2) ∪ (1 + ℰ_col), remainder q′ − 2), applied finitely many times, each time from the remainder order "
          "the previous application gave (each gains less than 1), gives the expansion up to q′ − 2. "
          "[[lem:iii-a-1-4]] asks that the order up to which it expands not be the real part of a root: the "
          "intermediate orders are chosen so, the roots being finitely many in every strip ([[lem:iii-f1-2-4]]), "
          "and q′ − 2 is so by hypothesis. The roots, "
          "which do not depend on b ((P2)), enter with real part in (q − 2, q′ − 2) ⊂ (0, 3), as q′ ≤ 5; so they "
          "lie in 𝒵. By [[prop:iii-f1-2-3]] (a) none has real part in (0,~1], and its list of the roots after the "
          "semicolons gives, below the real part 3, the root 2 for s0 and the roots ι^C_(·,+) − 1 at s0, s1, sl "
          "and vl (l ≥ 2), of real part above 1 by (C1) (the bounds in its proof), and nothing else: the other "
          "entries are 4 and 1 + ι^Υ_(s0,2) ∈ (3,~3~+~z_Υ/3] for s0; 3, 5, 1 + ι^Υ_(s1,2) ∈ (3,~13/4) and "
          "1~+~ι^Υ_(s1,3) ∈ (4,~17/4) for s1; 3 and 4 for v1; and, at degree l ≥ 2, l + 2, l + 3, l + 4 and "
          "1 + ι^Υ_(sl,l+j) ∈ (l~+~j~+~1,~l~+~j~+~5/4), all at least 4. By the dictionary of [[sec:iii-i11-1]] an "
          "exponent w of û at ∂X, at the Taylor level j, is the u-exponent w + j + 1: for w = ζ − 2, ζ an exponent "
          "of E, this is the u-exponent ζ + j − 1 of the tf-exponent ζ of the forcing; for w = 1 + c, "
          "c ∈ π_1ℰ_col, it is 2 + c + j; and for a root μ it is μ + j + 1. As 2~+~π_1ℰ_col ⊂ Λ, 1 + 𝒵 ⊂ Λ and "
          "Λ + 1 ⊂ Λ ([[def:iii-i10-1-1]]), this gives the last statement. ∎"),
    ("b",),
    ("p", "**Lemma {#lem:s22-c-roots}** (Roots from □^C below 2.) Let z_Υ ∈ (0, ½], let (v_C, e_C) = "
          "(1/2, 1/102400) be the constants of [[eq:iv4-0-1]], and let γ_C~≥~10⁶. Then (C1) holds, and the numbers "
          "ι^C_(s0,+) − 1, of type s0, ι^C_(s1,+,1)~−~1 and ι^C_(s1,+,2)~−~1, of type s1, one in (1, 3/2) and one in "
          "(3/2, 2), and ι₂ − 1, of type s2, where ι₂ is the root of P_2 of [[lem:ec-lb-ind]] at h = γ_C⁻¹, with "
          "0 < ι₂ − 2 < 40/(13γ_C), are real indicial roots of L̂_b(0) in (1, 2). They lie in 𝒵 "
          "([[def:iii-i10-1-1]]) and in the window (1 − ε, 2 + ε_+ − ε) of the zero energy solve of level 0 "
          "(Step 1 of the proof of [[prop:iii-i11-3-1]])."),
    ("b",),
    ("p", "*Proof.* Put h := γ_C⁻¹ ∈ (0, 10⁻⁶] and e := e_C. The indicial roots of □^C_b at scalar type 0 and at "
          "scalar type l ≥ 1 are the roots of P_0 = −(ι − 2)C and of P_l of [[prop:np-10-12]] (iii) at this h (the proof of "
          "[[lem:iv4-1-3]]), and (C1), with C_0 = 100, is [[lem:iv4-1-3]] (a). At v = 1/2, [[eq:s14-c0]] gives"),
    ("b",),
    ("l", "    C(2) = 3(h + 2h² + 5e + 2eh) > 0,     C(3) = −2 + 20e − 6h + 12eh < 0,"),
    ("b",),
    ("p", "the latter as 20e + 12eh < 1. So C has a real root in (2, 3); as C has exactly one root of real part above 2 "
          "(the proof of [[prop:np-10-54]]), this is that root, ι^C_(s0,+) by (C1). At scalar "
          "type 1, where κ = 3, P_1(2) = 0 and P_1~=~(ι~−~2)P̃_1, with P̃_1(2) = ∂_ιP_1(2) = f₁ < 0 by "
          "[[lem:s14-line-two]] (a). [[eq:s14-f-two]] at κ = 3 and w = 1, resp. w~=~1/2, gives"),
    ("b",),
    ("l", "    P_1(3) = −9e + (4 − 10e)h + 15h²,"),
    ("l", "    P_1(5/2) = 1/4 − 71e/8 + (21/16 − 83e/4)h − (55/16 + 189e/32)h² − 945h³/64."),
    ("b",),
    ("p", "As 9e > 8.7·10⁻⁵ > 4h + 15h², P_1(3) < 0; as 1/4 − 71e/8 > 0.24, (21/16 − 83e/4)h > 0 and "
          "(55/16 + 189e/32)h² + 945h³/64~<~10⁻¹¹, P_1(5/2) > 0. So P̃_1, with P̃_1(3) = P_1(3) and P̃_1(5/2) = 2P_1(5/2), is negative at 2 and at 3 and positive at "
          "5/2, and it has a real root in each of (2, 5/2) and (5/2, 3). By [[prop:s14-scalar-every-h]], P_1 has, "
          "counted with multiplicity, exactly three roots of real part at least 2: the simple root 2 and two of "
          "real part above 2. So these two real roots are the roots of P̃_1 of real part above 2, by (C1) "
          "ι^C_(s1,+,1) and ι^C_(s1,+,2). At scalar type 2, [[lem:ec-lb-ind]] gives a real root ι₂ of P_2 with "
          "0~<~(40/13)h(1~−~5·10⁴h) < ι₂ − 2 < (40/13)h, which by (C1) is one of the ι^C_(s2,+,j). The list of "
          "[[prop:iii-f1-2-3]] contains ι^C_(s0,+) − 1, the ι^C_(s1,+,j) − 1 and the ι^C_(s2,+,j) − 1 at the types "
          "s0, s1 and s2; so the four numbers of the statement are indicial roots of L̂_b(0) of these types. Their "
          "real parts lie in (1, 2) ⊂ (0, 3), so they lie in 𝒵, and in (1 − ε, 2 + ε_+ − ε), as 0 < ε < ε_+. ∎"),
), "[[lem:iii-i11-2-1]], with its proof, and the new [[lem:s22-c-roots]] after it")

# 8. Step 1 of the proof of prop:iii-i11-3-1
item(8, CH41, 721, 726, block(
    ("p", "*Step 1 (level 0; [Hin26, Step 2.A.3]).* [[lem:iii-i11-2-1]] with q_0 := 3 − ε, q′ := w_+ − 1 − ε and "
          "F = g_0(0) gives (û_0, ḃ_0, S_0), the same for both signs; below q′ − 2 = 2 + ε_+ − ε, û_0 has the "
          "exponents (ℰ^♭ − 1) ∪ (1 + ℰ_col) and (μ, ·) for the roots μ ∈ 𝒵 with Re μ < 2 + ε_+ − ε (and their "
          "ℕ₀-shifts): the root 2, the mass, and the roots ι^C_(·,+)~−~1 of real part in (1, 2 + ε_+ − ε) that "
          "come from □^C (for γ_C~≥~10⁶ at least four of them, [[lem:s22-c-roots]]). Their u-exponents μ + 1 lie "
          "in 1 + 𝒵 ⊂ Λ. S_0 = 0 by the argument of Step 3.1 of the proof of [[prop:iii-i6-2-1]] (f^♭ lies in the "
          "space of Step 3 of the proof of [[prop:iii-i5-2-1]], and v has K⁺-weight above −1). Pieces: χ_zf û_0 and "
          "ĝ^aug(ḃ_0). [[lem:iii-i11-2-2]] gives g_1, with tf-exponents of real part at least 2, u-exponents in Λ "
          "(level 1), tf-weight 3~+~ε_+~−~ε, and zf-data ((0, 0), α − 2 − ε)."),
), "Step 1 of the proof of [[prop:iii-i11-3-1]]")

# 9. Step 6 of the proof of prop:iii-i11-3-1
item(9, CH41, 823, 837, block(
    ("p", "*Step 6 (the stationary terms and the rows).* v has K⁺-weight w_v > 0, and every other term above decays "
          "(Re z + 1 > 0); so the stationary tensor ġ(ḃ_0) + h(iS_1) (S_1 being independent of the sign by Step 5) "
          "vanishes, and ḃ_0 = 0, S_1 = 0 ([[eq:iii-h-3-1]]), as in Step 6 of the proof of [[lem:iii-i8-3-2]]. The "
          "towers: at level 1 (j = 1, 2 ≤ Re α_0 < 2 + η_1, u-exponent α_0) the s1 tower has the rate α_0 − 1 and "
          "is the row (s1, α_0, ·); the s0 and s2 towers have the rate α_0, below α − 2 only for Re α_0 = 2 by (G) "
          "(the rows (s0, 2, ·), (s2, 2, ·)); the c0, c1 towers have the rate α_0 + d_τ > 2~+~ε_K by (G); the rows "
          "outside 𝒯 have rate at least α_0 + 1; and the v1 tower, whose coefficient a = 𝒯_+c_v1 has the exponents "
          "(α_0 + j − 1, ·) = (α_0, ·), has the rate α_0 through its bottom a h_(b,v1)(V^(−1)_1), and the rate "
          "α_0 + 1 when h_(b,v1) = 0. By (G) the v1 towers with Re α_0 > 2 have rate above 2 + ε_K ≥ α − 2; those "
          "with Re α_0 = 2 form v^rot. At level 2 (u-exponent α_0 + 1, of real part in [2 + η_1, 3 + η_2)) only "
          "the s1 tower can have a rate α_0 < 2~+~ε_K, and by (G) then Re(α_0 + 1) ≤ 3; the s0, s2 and v1 towers "
          "have rate at least α_0 + 1 ≥ 2 + η_1 > 2 + ε_K. The roots μ ∈ 𝒵 met at level 0 enter here: such a root "
          "gives g_1 the tf-exponent μ + 1 (Step 1), which level 1 treats if Re~μ~<~1~+~η_1 and which otherwise "
          "gives g_2 the tf-exponent μ (Step 2); where it is treated, the s1 tower has the u-exponent 1 + μ ∈ Λ and the "
          "rate Re μ, which by (G) is below α − 2 exactly when Re μ ≤ 2. So the towers of rate below α − 2, other "
          "than those of v^rot, are those of the rows of 𝒩_σ, with (λ, k) ∈ ℰ_par by [[lem:iii-i10-1-2]] (c). By "
          "[[lem:iii-i10-2-1]], each such tower is m_ν(S_ν) in {r ≤ R} for large t_*, up to the terms with "
          "a^((i)), i ≥ 4 (s1), i ≥ 3 (s0, s2), of rate at least Re e_ν + 3 > α − 2; and the towers of rate at "
          "least α − 2 are O(t_*^(−α+2+3ε)). Hence v~−~Σ_(ν∈𝒩_σ)~m_ν(S_ν)~−~v^rot~=~O(t_*^(−α+2+3ε)) in "
          "{r ≤ R}, with all t_*∂_(t_*)- and spatial derivatives."),
), "Step 6 of the proof of [[prop:iii-i11-3-1]]")

# 10. lem:iii-i12-2-3 (a), proof
item(10, CH41, 1223, 1226, block(
    ("p", "(a) The reduction of p ends in p_1 ∈ 𝒜¹ ∩ ker L_0 once S′ = 0, which is (b) with ḃ = 0 and S = 0. As "
          "𝒜¹ ⊂ H̄_b^(s,α) near ∂X for α < 1, p_1 lies in the nullspace of [[eq:iii-f3-4-1]] at a weight "
          "α ∈ (0, 1), which is spanned by ġ(ḃ) and h(S) ([[prop:iii-f3-4-1]] (1)). Uniqueness: Y ↦ h̄_τ(Y) is "
          "injective ([[lem:iii-g2-1-2]]), and that nullspace is eleven-dimensional. The last statement: a state of "
          "root μ grows like r^(−μ). ∎"),
), "the proof of [[lem:iii-i12-2-3]] (a)")

# 11. ch42, lem:iii-j1-1-1, the name of the order of the zero energy solve
item(11, CH42, 898, 898, [
    "with q′ = 2 + ε_+ − ε), and through the resulting tf-weight τ_3 = 1 + η_2 − 2ε of g_3, a lower bound; with the"],
     "the proof of [[lem:iii-j1-1-1]], its first sentence")

# 12. ch43, prop:iii-j3-4-3, levels 0-1
item(12, CH43, 794, 796, block(
    ("p", "*Levels 0–1.* [[lem:iii-i11-2-1]] at q′ = w_+ − 1 and 3 + ε_+ rests on [[lem:iii-a-1-4]] at "
          "β = q′ − 2 = 2 + ε_+, resp. 1 + ε_+: not the real part of a root, since a root μ of real part 2 + ε_+, "
          "resp. 1 + ε_+, would lie in the set 𝒵 of [[def:iii-i10-1-1]], and then 1 + μ, resp. 2 + μ, would be an "
          "element of Λ of real part 3 + ε_+, against (Ex1). [[lem:iii-i11-2-2]] lowers the tf-weight by 1 and the"),
), "the proof of [[prop:iii-j3-4-3]], the first sentence of the paragraph on the levels 0–1")

# 13. ch43, prop:iii-j3-4-3, level 2, the names of the orders
item(13, CH43, 805, 807, [
    "level-2 right side lies in H^(∞,(E,2+ε_+))_b(X̄) with min Re E > 2 + ε_+. [[lem:iii-i11-2-1]] with q = μ_2 and",
    "q′ = 2 + ε_+: μ_2 ∈ (2, 3), q′ ∈ (μ_2, 5], min Re E > μ_2; [[prop:iii-h-3-2]] at the interior weight",
    "μ_2 − 2 = η^0_2 ∈ (0, 1); [[lem:iii-a-1-4]] up to q′ − 2 = ε_+, not a root, as no root has real part in (0, 1]",
], "the proof of [[prop:iii-j3-4-3]], the second sentence of the paragraph on level 2")


def read(path):
    return open(path, encoding="utf-8").read().split("\n")


def check_and_collect(base):
    problems = []
    out = []
    files = {}
    for it in ITEMS:
        p = os.path.join(base, it["ch"])
        lines = files.setdefault(p, read(p))
        old = lines[it["first"] - 1:it["last"]]
        text = "\n".join(lines)
        oldtxt = "\n".join(old)
        cnt = text.count(oldtxt)
        if cnt != 1:
            problems.append("item %s: old text occurs %d times" % (it["n"], cnt))
        # also: each old line, as a whole line, the block occurs once as consecutive whole lines
        for ln in it["new"]:
            if len(ln) > 121:
                problems.append("item %s: new line of %d chars: %s" % (it["n"], len(ln), ln[:60]))
        for a, b in zip(it["new"], it["new"][1:]):
            if a.strip() and b.startswith(BAD_START):
                problems.append("item %s: wrapped line starts with marker: %s" % (it["n"], b[:40]))
        out.append(dict(it, old=old))
    return problems, out


def apply(base, out):
    by = {}
    for it in out:
        by.setdefault(it["ch"], []).append(it)
    for ch, its in by.items():
        p = os.path.join(base, ch)
        lines = read(p)
        for it in sorted(its, key=lambda x: -x["first"]):
            assert lines[it["first"] - 1:it["last"]] == it["old"]
            lines[it["first"] - 1:it["last"]] = it["new"]
        open(p, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    probs, out = check_and_collect(REAL)
    for pr in probs:
        print("PROBLEM", pr)
    print("items:", len(out), "problems:", len(probs))
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "items.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    if len(sys.argv) > 1 and not probs:
        apply(sys.argv[1], out)
        print("applied to", sys.argv[1])
