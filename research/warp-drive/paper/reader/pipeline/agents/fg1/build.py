import sys, hashlib, subprocess
sys.path.insert(0, "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1")
from wrap import wrap, reflow, check_lines

R = "/home/user/Claude-Method-Works/research/warp-drive/paper/reader/"
S = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/"
CH = {k: open(R + "chapters/" + v, encoding="utf-8").read().split("\n") for k, v in
      {"33": "33-s14-constraint-damping.md", "95": "95-standard-results.md", "23": "23-s04-compactified.md",
       "98": "98-references.md"}.items()}
W = 120
problems = []


def old(ch, a, b):
    ls = CH[ch][a - 1:b]
    txt = "\n".join(ls)
    full = "\n".join(CH[ch])
    if full.count(txt) != 1:
        problems.append("old text %s:%d-%d occurs %d times" % (ch, a, b, full.count(txt)))
    return ls


def fence(ls):
    return ["```text"] + ls + ["```"]


def paras(*ps):
    out = []
    for i, p in enumerate(ps):
        if i:
            out.append("")
        if isinstance(p, list):
            out.extend(p)
        else:
            out.extend(wrap(p, W))
    return out


P = []  # placement lines


def item(title, oldls, newls, note_before=None, note_after=None, ch="33", a=None, b=None):
    P.extend(wrap(title, 121))
    P.append("")
    if note_before:
        P.extend(wrap(note_before, 121))
        P.append("")
    P.append("Old (%d %s):" % (len(oldls), "line" if len(oldls) == 1 else "lines"))
    P.append("")
    P.extend(fence(oldls))
    P.append("")
    if newls == []:
        P.append("New: none.")
        P.append("")
    elif newls is not None:
        P.append("New (%d %s):" % (len(newls), "line" if len(newls) == 1 else "lines"))
        P.append("")
        P.extend(fence(newls))
        P.append("")
    if note_after:
        P.extend(wrap(note_after, 121))
        P.append("")
    for n, ln in enumerate(newls or []):
        pass


NEW = {}  # name -> (ch, a, b, newlines) for the scratch merge

# ---------------------------------------------------------------- chapter 33
o = old("33", 1275, 1277)
n = paras("The semiclassical 3b-pseudodifferential calculus Ψ_(3b,ħ)(M^♭), with its principal symbols, operator wave "
          "front sets WF′_(3b,ħ), elliptic sets Ell_(3b,ħ) and Sobolev spaces H^s_(3b,h), is that of [[sec:iv5-calc]]. "
          "It is built from the cells of [[def:iv5-calc-cells]], with four spatial coordinates, and the facts used "
          "about it are those of [[prop:np-10-65-a]], [[lem:iv5-calc-garding]] and [[lem:iv5-calc-q0]]. Write")
item("**C33-1. The calculus sentence of def:iv5-0-1** (lines 1275–1277).", o, n)
NEW["C33-1"] = ("33", 1275, 1277, n)

o = old("33", 1281, 1284)
n = reflow(o, "([Hin26a, (5.19)]), normed with the density |dg| and the fibre inner product B of [[lem:iv5-0-4]]. On Ω "
           "there are three kinds of space, defined in [[lem:iv5-calc-dual]]: H^(s,(·))_(3b,h)(Ω)^(•,−), restrictions to "
           "{r > r_♯} of elements with support in {t ≥ 0}, so supported at X_0 and extendible at Σ^♯; (·)^(−,•), "
           "extendible at X_0 and supported at Σ^♯; and H̄, extendible at both. In all of these constructions the "
           "dimension enters only as the number of coordinates.", W)
item("**C33-2. The spaces on Ω, end of def:iv5-0-1** (lines 1281–1284).", o, n)
NEW["C33-2"] = ("33", 1281, 1284, n)

o = old("33", 1286, 1293)
item("**C33-3. Delete the old prop:np-10-65-a** (lines 1286–1293).", o, [],
     note_after="The lines are deleted together with the blank line that follows them (line 1294), so that one blank "
                "line remains between the paragraph that ends at line 1284 and **Lemma {#lem:iv5-0-2}**. The label "
                "moves to the new section (C33-4).")
NEW["C33-3"] = ("33", 1286, 1294, [])

o = old("33", 1396, 1396)
P.append("**C33-4. Insert the new section** (before line 1396).")
P.append("")
P.extend(wrap("Insert lines 1–" + "{PART1END}" + " of this file, from the heading of [[sec:iv5-calc]] through the remark "
              "that follows [[lem:iv5-calc-q0]] (the paragraph ending \"not a factorisation of the operator.\"), "
              "followed by one blank line, immediately before the line", 121))
P.append("")
P.extend(fence(o))
P.append("")
P.extend(wrap("that is, after the paragraph *Notation* ([Hin26a, (5.19)]) and before [[sec:iv5-1]].", 121))
P.append("")

o = old("33", 1419, 1421)
n = reflow(o, "χ_(τ,2)χ_(r,2)ω = χ_(τ,2)χ_(r,2)ω′. By [[lem:iv5-1-1]], ρ_sf⁻²P_h is elliptic on WF′(B_1), and "
           "B_1χ_(τ,1)χ_(r,1) is elliptic on WF′(B_0χ_(τ,2)χ_(r,2)), as χ_(•,1) = 1 near supp χ_(•,2) "
           "([[lem:iv5-calc-disjoint]] (b), (c)). So [[prop:np-10-65-a]] (e), applied to ω′ with "
           "A := P_h ∈ ρ_sf²Ψ²_(3b,ħ), G := B_1χ_(τ,1)χ_(r,1) and B := B_0χ_(τ,2)χ_(r,2), gives the estimate, in the "
           "weighted spaces and in the strong sense. For P_h* the proof is the same, its principal symbol being G + iℓ. ∎",
           W)
item("**C33-5. Proof of prop:iv5-1-2** (lines 1419–1421).", o, n)
NEW["C33-5"] = ("33", 1419, 1421, n)

o = old("33", 1438, 1439)
n = paras("*Proof.* We prove [Hin26a, (5.21)] for ω ∈ H^(s,(α_sf,α_K))_(3b,h). The strong sense follows by running the "
          "same argument with the commutant aj_ε, j_ε := ⟨εζ⟩^(−K) as in [[lem:iv5-calc-reg]] with K so large that every "
          "pairing below is finite when the right side of [[eq:iv5-fib]] is. By [[lem:iv5-calc-reg]] (c), "
          "H_G(aj_ε) = j_εH_Ga + ϑ_εj_εae_G, so the terms in which j_ε is differentiated are bounded multiples of "
          "a²j_ε², uniformly in ε, like the terms in which the weights are differentiated; they join the term hAB̃_2A "
          "below and are absorbed in the same way. The estimate then holds, by the argument below with "
          "[[prop:np-10-65-a]] (e) and the same iteration, with B_0χ_(τ,2)χ_(r,2)ω replaced by J_εB_0χ_(τ,2)χ_(r,2)ω, "
          "J_ε := Op(j_ε), and with a constant independent of ε. As ε → 0, J_εB_0χ_(τ,2)χ_(r,2)ω tends to "
          "B_0χ_(τ,2)χ_(r,2)ω in H^(−N,(α_sf,α_K))_(3b,h) ([[lem:iv5-calc-reg]] (b)) and is bounded in "
          "H^(s,(α_sf,α_K))_(3b,h); a weakly convergent subsequence identifies the limit, which therefore lies in "
          "H^(s,(α_sf,α_K))_(3b,h) and satisfies the estimate. By [[prop:iv5-1-2]] it suffices to work in an "
          "h-independent neighbourhood of ∂Σ_±;")
item("**C33-6. Proof of prop:iv5-1-3, first sentence** (lines 1438–1439). The rest of the paragraph, from line 1440, "
     "is unchanged.", o, n)
NEW["C33-6"] = ("33", 1438, 1439, n)

o = old("33", 1445, 1445)
n = paras("and a quantisation A = A* of a ([[prop:np-10-65-a]] (c)), microsupported in a closed neighbourhood of supp a as "
          "small as needed below. Then [Hin26a, (5.25)] holds:")
item("**C33-7. The commutant of prop:iv5-1-3** (line 1445).", o, n)
NEW["C33-7"] = ("33", 1445, 1445, n)

o = old("33", 1452, 1452)
n = reflow(o, "subprincipal, □_h having real scalar principal symbol. With the square roots of [[prop:np-10-65-a]] (f) and "
           "the rules of [[prop:np-10-65-a]] (b), this gives [Hin26a, (5.26)], with E microsupported near supp a "
           "([[lem:iv5-calc-disjoint]] (b)):", W)
item("**C33-8. (5.26)** (line 1452).", o, n)
NEW["C33-8"] = ("33", 1452, 1452, n)

o = old("33", 1464, 1464)
n = reflow(o, "of the main term, and absorb h⟨B̃_2Aω, Aω⟩ ≤ Ch‖B̃_0Aω‖² + h^N‖ω‖², which holds by [[prop:np-10-65-a]] (e), "
           "B̃_0 being elliptic on a neighbourhood of supp a in which A is microsupported. Iterate in h^(1/2) on the "
           "error term", W)
item("**C33-9. The absorption in prop:iv5-1-3** (line 1464).", o, n)
NEW["C33-9"] = ("33", 1464, 1464, n)

o = old("33", 1506, 1506)
n = paras("a = ρ_K^(−α_K)ψ(r)χ_K(𝔛ρ_K)χ_0(𝔛|ζ|), and A = A* a quantisation of a as in [[prop:np-10-65-a]] (c), with "
          "Schwartz kernel supported in K × K. The pairing is [Hin26a, (5.37)–(5.38)]:")
item("**C33-10. The commutant of prop:iv5-2-1 (1)** (line 1506).", o, n)
NEW["C33-10"] = ("33", 1506, 1506, n)

L11 = [k for k, l in enumerate(CH["33"], 1) if l.startswith("For Q: Q_0 has the positive definite principal symbol")]
assert len(L11) == 1
A11 = L11[0]
o = old("33", A11, A11 + 4)
assert o[-1].endswith("with δ := 𝔛⁻¹.")
q1 = ("*The term with Q_1* ([Hin26a, (5.45)]). T := h²Q_1 ∈ ρ_sf²Ψ²_(3b,ħ) is self-adjoint, and its principal symbol "
      "q₁₀ is the principal symbol of Q_1 evaluated at ζ, homogeneous of degree 2 ([[prop:np-10-65-a]] (a)). So "
      "|q₁₀(z, ζ)| ≤ C₂|ζ|² over a fixed neighbourhood V of K, where C₂ is the supremum of |q₁₀| over the unit sphere "
      "bundle above V, independent of 𝔛. Let ã := χ̃(𝔛|ζ|)φ(z), with χ̃ ∈ C_c^∞((−3, 3)), 0 ≤ χ̃ ≤ 1, χ̃ = 1 on "
      "[−5/2, 5/2], and φ ∈ C^∞(M₀), 0 ≤ φ ≤ 1, equal to 1 near K and supported in V; put Ã := Op(ã). As χ_0 is "
      "supported in (−2, 2), A may be taken microsupported in a closed set near which ã = 1; then "
      "(I − Ã)A = Op(1 − ã)A lies in h^∞Ψ^(−∞)_(3b,ħ) ([[def:iv5-calc-micro]]). The self-adjoint operator Ã*TÃ has "
      "principal symbol ã²q₁₀, and |ã²q₁₀| ≤ 9C₂𝔛⁻² everywhere. [[lem:iv5-calc-garding]] (a), applied with η := 𝔛⁻² "
      "to Ã*TÃ and to −Ã*TÃ, gives |⟨Ã*TÃAω, Aω⟩| ≤ ((9C₂ + 1)𝔛⁻² + C_𝔛h)‖Aω‖². The difference "
      "⟨TAω, Aω⟩ − ⟨Ã*TÃAω, Aω⟩ is a sum of three terms, each containing (I − Ã)Aω = (I − Ã)Aχω, whose norm in every "
      "H^k_(3b,h) is O(h^N‖χω‖_(ρ_K^(α_K)H^(−N)_(3b,h))) ([[prop:np-10-65-a]] (d)); so it is at most "
      "𝔛⁻²‖Aω‖² + C_(𝔛,N)h^(2N)‖χω‖²_(ρ_K^(α_K)H^(−N)_(3b,h)). Hence")
coll = ["Collecting, the Q-terms add at most (9C₂ + 2)𝔛⁻² + C′_𝔛h to the coefficient −c_0 of ‖Aω‖², where C₂ does not depend",
        "on 𝔛 and C′_𝔛 does not depend on h: fix 𝔛 large",
        "and then h small to absorb ‖Aω‖². Then [Hin26a, (5.47)], with WF′(F) ⊂ Ell(𝓛_h) and [[prop:np-10-65-a]] (e), gives",
        "[Hin26a, (5.48)], and finitely many iterations in h^(1/2) give [Hin26a, (5.33)], with δ := 𝔛⁻¹."]
n = paras("For Q, write −h⁻¹⟨AQAω, ω⟩ = −h⟨Q_0Aω, Aω⟩ − ⟨h²Q_1Aω, Aω⟩, A being self-adjoint.",
          "*The term with Q_0* ([Hin26a, (5.44)]). Q_0 ∈ ρ_sf²Diff²_3b is independent of h and symmetric, and its "
          "principal symbol G + Cρ_sf⁻²ℓ² satisfies B(ρ_sf⁻²(G + Cρ_sf⁻²ℓ²)v, v) ≥ c|ζ|²B(v, v) over a neighbourhood of "
          "Ω, by [[lem:iv5-0-4]] and continuity from Ω; near K, ρ_sf lies between two positive constants. As the "
          "Schwartz kernel of A lies in K × K, [[lem:iv5-calc-q0]], with w = 1, gives −h⟨Q_0Aω, Aω⟩ ≤ Ch‖Aω‖².",
          q1,
          ["    |Re h⁻¹⟨Ah³Q_1Aω, ω⟩| ≤ ((9C₂ + 2)𝔛⁻² + C_𝔛h)‖Aω‖² + C_(𝔛,N)h^(2N)‖χω‖²_(ρ_K^(α_K)H^(−N)_(3b,h)),"],
          "which is [Hin26a, (5.45)] with 9C₂ + 2 for 2C and an additional term of the form of the last term in (1).",
          "*The double commutator* (1/(2h))[A, [A, Q]] lies in hΨ_(3b,ħ), the principal symbol of A being scalar "
          "([[prop:np-10-65-a]] (b)), and gives [Hin26a, (5.46)].",
          coll)
item("**C33-11. The Q-terms of prop:iv5-2-1 (1)** (lines %d–%d)." % (A11, A11 + 4), o, n,
     note_after="The last two lines of this new text are the old text of variant A of T41 in P-G24b, unchanged.")
NEW["C33-11"] = ("33", A11, A11 + 4, n)

L12 = [k for k, l in enumerate(CH["33"], 1) if l.startswith("[[lem:iv5-0-5]] (6) on supp ψ′. Q enters with a lower bound by")]
assert len(L12) == 1
A12 = L12[0]
o = old("33", A12, A12)
n = reflow(o, "[[lem:iv5-0-5]] (6) on supp ψ′. Q enters with a lower bound, the adjoint pairing containing "
           "+h⁻¹⟨AQAω, ω⟩: h⟨Q_0Aω, Aω⟩ ≥ −Ch‖Aω‖² by [[lem:iv5-calc-q0]], and ⟨h²Q_1Aω, Aω⟩ ≥ "
           "−((9C₂ + 2)𝔛⁻² + C_𝔛h)‖Aω‖² − C_(𝔛,N)h^(2N)‖χω‖² as in (1), by [[lem:iv5-calc-garding]] applied to "
           "−Ã*h²Q_1Ã. The iteration is the same. ∎", W)
item("**C33-12. prop:iv5-2-1 (2)** (line %d)." % A12, o, n,
     note_after="The new text keeps \"[[lem:iv5-0-5]] (6) on supp ψ′.\" at the start of its first line, so the old text "
                "of T7 in P-G24b, which ends with these words, is still found once after this change.")
NEW["C33-12"] = ("33", A12, A12, n)

o = old("33", 1572, 1573)
n = reflow(o, "c_0⁻¹h⁻²‖ρ_sf⁻¹A𝓛_hω‖² + ¼c_0‖ρ_sfAω‖² produces the weights of [Hin26a, (5.51)]. The Q-terms are estimated "
           "as in the proof of [[prop:iv5-2-1]], with the weight ρ_sf: [[lem:iv5-calc-q0]] applies to Q_0 with w = ρ_sf, "
           "as ρ_sf⁻²(G + Cρ_sf⁻²ℓ²) = ρ_sf⁻²G + C(ρ_sf⁻²ℓ)² is positive definite over Ω ([[lem:iv5-0-4]]), and "
           "[[lem:iv5-calc-garding]] (b) applies to Ã*h²Q_1Ã ∈ ρ_sf²Ψ⁰_(3b,ħ), with C₂ the supremum of |ρ_sf⁻²q₁₀| over "
           "the unit sphere bundle above a neighbourhood of K; so ‖Aω‖ is replaced by ‖ρ_sfAω‖ in these bounds. The "
           "rest is the proof of [[prop:iv5-2-1]], with δ := 𝔛⁻¹.", W)
item("**C33-13. prop:iv5-3-1** (lines 1572–1573).", o, n)
NEW["C33-13"] = ("33", 1572, 1573, n)

o = old("33", 1610, 1611)
n = reflow(o, "e₁ and e₂ are supported away from {|(r/t)/v − 1| ≤ δ_sf, ρ_sf ≤ 𝔛⁻¹} and give ‖Eω‖. The rest is the proof of "
           "[[prop:iv5-2-1]], with the weighted Q-terms of [[prop:iv5-3-1]].", W)
item("**C33-14. prop:iv5-4-1 (1)** (lines 1610–1611).", o, n)
NEW["C33-14"] = ("33", 1610, 1611, n)

o = old("33", 1708, 1708)
n = paras("is the proof of [[prop:iv5-2-1]]: 𝓛_h, the Q-terms ([[lem:iv5-calc-q0]] and [[lem:iv5-calc-garding]], with "
          "the weight ρ_sf as in [[prop:iv5-3-1]] in (b)–(c)), the double commutator, and the iteration.")
item("**C33-15. prop:iv5-5-2** (line 1708).", o, n)
NEW["C33-15"] = ("33", 1708, 1708, n)

o = old("33", 2038, 2038)
n = paras("[[sec:iv5-1]]–[[sec:iv5-5]] hold for every s in the strong sense: near the zero section the operators have "
          "compact operator wave front sets and the order is irrelevant, and at fibre infinity the regularisation in the "
          "proof of [[prop:iv5-1-3]] applies. They")
item("**C33-16. Strong sense in prop:iv5-7-1** (line 2038).", o, n)
NEW["C33-16"] = ("33", 2038, 2038, n)

o = old("33", 2107, 2107)
n = paras("H^(s,(α_sf,α_K))(Ω)^(•,−) and H^(−s,(−α_sf,−α_K))(Ω)^(−,•), with constants independent of h "
          "([[lem:iv5-calc-dual]]). So the Hahn–Banach theorem gives")
item("**C33-17. Duality in thm:iv5-7-3 (a)** (line 2107).", o, n)
NEW["C33-17"] = ("33", 2107, 2107, n)

o = old("33", 2158, 2160)
n = reflow(o, "hence independently of b. The calculus facts used ([[prop:np-10-65-a]], [[lem:iv5-calc-garding]] and "
           "[[lem:iv5-calc-q0]]) hold with constants uniform in b by [[prop:np-10-65-a]] (j): the coefficients of P_h "
           "and of Q_0, Q_1, the symbols of the commutants, of their square roots and of the auxiliary operators, the "
           "ellipticity bounds and the positivity margins are bounded uniformly for b ∈ U. In particular the constant "
           "9C₂ + 2 in the proof of [[prop:iv5-2-1]] is uniform, C₂ being the supremum of a symbol continuous in b over "
           "a compact set, and for each fixed 𝔛 the constant C_𝔛 is uniform, the square root in "
           "[[lem:iv5-calc-garding]] having the margin η = 𝔛⁻² for every b. Each absorption step needs h below a "
           "threshold determined by these quantities. So each h_0 and C is", W)
item("**C33-18. lem:iv5-8-1** (lines 2158–2160).", o, n)
NEW["C33-18"] = ("33", 2158, 2160, n)

o = old("33", 2431, 2432)
n = reflow(o, "(2^j(k − 2), 2^j(k + 2))_t × (2^(j−2), 2^(j+2))_r × U̸_β, with U̸_β charts of 𝕊³, give the parameterised "
           "scaled bounded geometry of [[def:iv5-calc-cells]], and [[prop:np-10-65-a]] (i) gives the semiclassical "
           "eb-calculus. On it P_h := h²□^C = □_h − iL_h ∈ r⁻²Diff²_(eb,ħ)(M; 𝒯*) has principal symbol G − iℓ", W)
item("**C33-19. The eb-structure, sec:iv6-2** (lines 2431–2432).", o, n)
NEW["C33-19"] = ("33", 2431, 2432, n)

# C33-20: insertion
anchor = "This gives [Hin26a, (B.39)], whose a priori term lies in τ ≤ (2.75/10)T, covered by [Hin26a, (B.34)]; and"
ai = CH["33"].index(anchor) + 1
o = old("33", ai, ai)
n20 = paras("The Q-terms are those of the proof of [[prop:iv5-2-1]] with r⁻¹ for ρ_sf: [[lem:iv5-calc-q0]] in the "
            "eb-calculus with w = r⁻¹, the constant C being such that r²G + C(r²ℓ)² is positive definite on the model, "
            "as in [[lem:iv5-0-4]]; and [[lem:iv5-calc-garding]] (b), (c) for the term with Q_1.")
P.append("**C33-20. The cone face in the proof of thm:iv6-2-1** (before line %d)." % ai)
P.append("")
P.append("Insert the paragraph")
P.append("")
P.extend(fence(n20))
P.append("")
P.extend(wrap("followed by one blank line, immediately before the line", 121))
P.append("")
P.extend(fence(o))
P.append("")
P.extend(wrap("which begins a paragraph. If T34 of P-G24b has already replaced that paragraph, insert before the first "
              "line of T34's new text instead (\"This gives, by the proof of [[prop:iv5-3-1]] (1), …\").", 121))
P.append("")
P.extend(wrap("No other site of chapter 33 changes. The display numbers [Hin26a, (5.44)–(5.48)] and [Hin26a] itself "
              "remain as attributions.", 121))
P.append("")
NEW["C33-20"] = ("33", ai, ai - 1, n20 + [""])  # insertion before line ai

C33P = P
P = []

# ---------------------------------------------------------------- chapter 23
o = old("23", 367, 369)
n = paras("(S7) [Hin26d, Definitions 3.58 and 3.59 and the text after them, with footnote 13, p. 59.] For a parameterised "
          "scaled b.g. structure (ℬ^(p,×))_(p∈P), with all bounds uniform in p, operators are families with uniformly "
          "bounded symbols and residual parts; they are bounded uniformly on the p-dependent spaces, and the properties "
          "of adjoints, compositions, commutators and principal symbols in [Hin26d, Theorem 3.51] carry over verbatim. "
          "The boundedness is [Hin26d, Theorem 3.44] for the scaled b.g. structure on P′ × M, P′ ⊂ P countable.")
item("**C23-1 (optional). The paraphrase (S7) in sec:ii-a-3** (lines 367–369).", o, n,
     note_after="(S7) is cited at 23:778 (the proof of [[lem:ii-a-7-1]]: compositions, principal symbols and "
                "boundedness, covered by the new text), at 27:444 (the proof of [[lem:ii-f-2-2]]: its (a) is covered, "
                "while its (c), an elliptic estimate asserted uniformly in h and proved at 27:460, used the old words "
                "\"the above holds uniformly in p\") and at 37:824 (uniform equivalence of norms on a compact set of "
                "parameters, not a statement of p. 59). C23-1 is to be applied only together with a check of 27:460 and "
                "37:824. The uniformity there can be obtained by the reduction in the proof of [[prop:np-10-65-a]] "
                "(statements on P′ × M for countable P′).")
C23P = P
P = []

# ---------------------------------------------------------------- chapter 95
o = old("95", 851, 853)
n = paras("**Theorem {#thm:std-sbg-calculus}** ([Hin26d, Definitions 1.1–4.20, Lemmas 3.18, 3.20, 3.24 and 3.42, "
          "Propositions 2.3–4.22, Remarks 3.13–3.56, Theorems 3.21–3.52, footnote 13, (1.6), (2.3), (2.5), (3.2), "
          "(3.19), (3.26), (3.28), (3.30), (4.24a–b), (4.27), (4.28), pp. 2–75].) On a smooth manifold M of any "
          "dimension n, without boundary, the following hold.")
item("**C95-1. The header of thm:std-sbg-calculus** (lines 851–853).", o, n, ch="95")
NEW["C95-1"] = ("95", 851, 853, n)

s7 = ("(S7) Parameterised structures [Hin26d, Definition 1.9, p. 9; p. 58 and Remark 3.56, p. 58; Definitions 3.58 and "
      "3.59 and the text after them, with footnote 13, p. 59]. Definition 1.9 defines a parameterized scaled bounded "
      "geometry structure on (M, P) as a collection {𝓑_(p,×)} of scaled b.g. structures "
      "𝓑_(p,×) = {(U_(α_p), φ_(α_p), ρ_(α_p))}, p ∈ P, \"so that the quantities A and the C^∞ bounds on transition "
      "functions in Definition 1.1 as well as the constants C_γ in (1.6) are uniform also in p ∈ P\", and two "
      "sentences later states: \"Furthermore, it includes semiclassical bounded geometry settings when P = (0, 1]_h if "
      "all 𝓑_(h,×) feature the same b.g. structure {(U_α, φ_α)}, and the scalings are ρ_(α_h,i) = h for h ∈ (0, 1].\" "
      "On p. 58 the space P × M = ⊔_(p∈P) {p} × M is considered \"with P given the discrete topology\". Remark 3.56 "
      "(Subsets of P): \"In applications, one often only works with operators defined for (typically countable) "
      "subsets of parameters p ∈ P (e.g. in the semiclassical setting: sequences of semiclassical parameters h_j ↘ 0). "
      "Since one can implement this simply by replacing P by such a subset (and then defining the microlocalization "
      "locus as in (3.40) for the new set P), we do not explicitly allow for symbols to be defined only on subsets of P "
      "here.\" Definition 3.58: \"Let w = (w_p)_(p∈P) be a weight on (P × M, 𝓑^×). Let m ∈ ℝ. Then we say that a family "
      "a = (a_p)_(p∈P) lies in wS^m(𝒱T*M) if a_p ∈ w_pS^m(𝒱_pT*M) for all p ∈ P, with uniformly bounded symbol "
      "seminorms. …\" After it: for w to be a weight, \"a sufficient additional condition is that the ratios "
      "w_(p,α)/w_(p,β) for α, β ∈ 𝒜_p with U_(p,α) ∩ U_(p,β) ≠ ∅ are uniformly bounded.\" Definition 3.59: \"In the "
      "notation of Definition 3.58, a 𝒱-pseudodifferential operator A ∈ wΨ^m_𝒱(M) is a family A = (A_p)_(p∈P) of "
      "operators A_p = Op_(𝒱_p)(a_p) + R_p where the quantization map Op_(𝒱_p) is defined as in Definition 3.31, "
      "(a_p)_(p∈P) ∈ wS^m(𝒱T*M), and (R_p)_(p∈P) is a family of residual operators R_p on (M, 𝓑_(p,×)) for which the "
      "conditions in Definition 3.34 hold with uniform constants and operator norm bounds for all weights w′ in (3.30). "
      "The principal symbol of A is the equivalence class of a in wS^m(𝒱T*M)/wρS^(m−1)(𝒱T*M). …\" The text after it: "
      "\"An operator A = (A_p)_(p∈P) ∈ wΨ^m_𝒱(M) defines a uniformly bounded family of operators "
      "A_p : w′_pH^s_(𝒱_p)(M) → w_pw′_pH^(s−m)_(𝒱_p)(M), and more generally "
      "A_p : w′_pH^(s;k)_(𝒱_p;𝒲_p)(M) → w_pw′_pH^(s−m;k)_(𝒱_p;𝒲_p)(M). (This is in fact a special case of Theorem "
      "3.44, applied to the scaled b.g. structure (P × M, 𝓑^×) and the input u = (u_p)_(p∈P) where u_p = 0 for all "
      "p ≠ p_0 ∈ P and u_(p_0) ∈ w′_(p_0)H^s_(𝒱_(p_0))(M) with norm ≤ 1, since then Au = (A_pu_p)_(p∈P) has norm ≤ C "
      "for some constant C only depending on A; but the norm of Au is bounded from below by the "
      "w_pw′_pH^(s−m)_(𝒱_p)(M)-norm of A_(p_0)u_(p_0).) The properties of adjoints, compositions, commutators, and "
      "principal symbols in Theorem 3.51 carry over verbatim.\" (In the parenthesis, the subscripts p of the norm "
      "that bounds the norm of Au from below stand for p_0.) Footnote 13: \"Strictly speaking, one needs to apply "
      "this argument for all countable subsets P′ ⊂ P of parameters (so that P′ × M is second countable and the total "
      "index set ⊔_(p′∈P′) 𝒜_(p′) is countable, as required in Definition 1.1); but the uniform bound on the operators "
      "A_(p′) is independent of P′.\" And: \"The membership A = (A_p)_(p∈P) ∈ wDiff^m_𝒱(M) is characterized by "
      "requiring that each A_p is a differential operator, and (φ_(p,α))_*A_p = Σ_(|β|≤m) w_(p,α)a_(p,α,β)(x)"
      "(ρ_(p,α)∂_x)^β where the C^∞((−2, 2)^n)-seminorms of the coefficients a_(p,α,β) are uniformly (in p ∈ P, "
      "α ∈ 𝒜_p, β ∈ ℕ^n_0) bounded.\"")
o = old("95", 893, 893)
n = paras(s7)
item("**C95-2. (S7)** (line 893).", o, n, ch="95")
NEW["C95-2"] = ("95", 893, 893, n)

s16 = ("(S16) Residual operators, essential supports and wave front sets [Hin26d, Lemma 3.18 and the norm after it, "
       "p. 37; Lemma 3.20, p. 38; Proposition 3.22, p. 39; Lemma 3.24 (1), p. 40; Definition 3.25, p. 41; the text after "
       "Definition 3.31, p. 44; Definition 3.34, p. 46; Definition 3.43, p. 51; Theorem 3.51, p. 55; Definition 3.54 and Proposition 3.55, p. 57]. Lemma "
       "3.18 (Towards a norm): \"There exists a finite subset W ⊂ 𝒲 which spans 𝒲 over C^∞_(uni,𝓑)(M).\" After it: "
       "\"We can now define a norm on wH^(s;k)_(𝒱;𝒲)(M) by setting ‖u‖²_(wH^(s;k)_(𝒱;𝒲)) := "
       "Σ_(j=0)^k Σ_(W_1,…,W_j∈W) ‖W_1 ⋯ W_ju‖²_(wH^s_𝒱).\" Lemma 3.20 (Density): \"The space C_c^∞(M) is dense in "
       "wH^s_𝒱(M) for all weights w ∈ C^∞(M) on (M, 𝓑) and s ∈ ℝ, and also in wH^(s;k)_(𝒱;𝒲)(M) for all k ∈ ℕ₀.\" "
       "Proposition 3.22 (Duality): \"Fix a uniformly positive 𝒱-density μ on M, by which we mean that "
       "(φ_α)_*μ = μ_α(x)|dx¹_α/ρ_(α,1) ⋯ dxⁿ_α/ρ_(α,n)| where μ_α ∈ C^∞((−2, 2)ⁿ) is uniformly bounded and "
       "inf_α inf_((−2,2)ⁿ) μ_α > 0. Let w ∈ C^∞(M) be a weight on (M, 𝓑), and let s ∈ ℝ. Then the L²(M; μ)-pairing "
       "(u, v) ↦ ⟨u, v⟩ := ∫_M u v̄ dμ extends from C_c^∞(M) × C_c^∞(M) → ℂ to a nondegenerate pairing "
       "wH^s_𝒱(M) × w⁻¹H^(−s)_𝒱(M) → ℂ, and thus (wH^s_𝒱(M))* = w⁻¹H^(−s)_𝒱(M). (3.19)\" Lemma 3.24 (1): "
       "\"S⁰(𝒱T*M) = C^∞_(uni,𝓑*)(𝒱T*M)\", 𝓑* being the phase space b.g. structure of (S8). Definition 3.25 uses the "
       "uniform compactification u𝒱T*M of (𝒱T*M, 𝓑*) and \"the continuous extension map "
       "j : C⁰_(uni,𝓑*)(𝒱T*M) → C⁰(u𝒱T*M)\": \"The microlocalization locus of (M, 𝓑^×) is then the set "
       "𝔐 := u𝒱T*M ∩ {j(λρ) = 0}\", ρ and λ being the scaling weight (S2) and an elliptic weight (S8), and \"The "
       "essential support ess supp^w_𝔐 a ⊂ 𝔐 of a ∈ ⋃_(l,m) wρ^(−l)S^m(𝒱T*M) is defined by "
       "𝔐 ∋ ϖ ∉ ess supp^w_𝔐 a ⟺ ∃ χ ∈ S⁰(𝒱T*M), χ(ϖ) ≠ 0 s.t. χa ∈ wρ^∞S^(−∞)(𝒱T*M), where we write "
       "wρ^∞S^(−∞) = ⋂_(m,l) wρ^lS^m\"; here χ(ϖ) is the value of j(χ). After Definition 3.31 (the quantization Op_𝒱 of "
       "(S4)): \"By property (1) from Definition 1.1, and using the standard mapping properties of quantizations of symbols "
       "on ℝⁿ, such quantizations Op_𝒱(a) define bounded maps on C_c^∞(M), C^∞(M), and indeed "
       "w′C^∞_(uni,𝓑)(M) → ww′C^∞_(uni,𝓑)(M) for any weight w′. (Thus, they can be composed.)\" "
       "Definition 3.34 (Residual operators): \"Let "
       "w ∈ C^∞(M) be a weight on (M, 𝓑); recall the scaling weight ρ ∈ C^∞(M) from Definition 3.6. Then the space "
       "wρ^∞Ψ^(−∞)_𝒱(M) of residual operators consists of all linear operators R : C_c^∞(M) → C_c^∞(M) with the "
       "following properties. (1) For all weights w′ ∈ C^∞(M) on (M, 𝓑) and for all N ∈ ℝ, k ∈ ℕ₀, the operator "
       "R : w′ρ^(−N)H^(−N;k)_(𝒱;𝒲)(M) → ww′ρ^NH^(N;k)_(𝒱;𝒲)(M). (3.30) is bounded. (2) Let "
       "μ ∈ C^∞_(uni,𝓑)(M; ^𝒱ΩM) be a uniformly positive 𝒱-density. Then also the formal L²(M; μ)-adjoint R* of R is "
       "bounded as a map (3.30) for all w′, N, k.\" Definition 3.43: \"Let m ∈ ℝ, and let w ∈ C^∞(M) be a weight on "
       "(M, 𝓑). Then the space of weighted 𝒱-pseudodifferential operators (of order m with weight w) is defined by "
       "wΨ^m_𝒱(M) := {Op_𝒱(a) + R : a ∈ wS^m(𝒱T*M), R ∈ wρ^∞Ψ^(−∞)_𝒱(M)}. In the notation of Definition 3.25, the "
       "principal symbol of A = Op_𝒱(a) + R is σ^(m,w)_𝒱(A) := [a] ∈ wS^m(𝒱T*M)/wρS^(m−1)(𝒱T*M), and its operator "
       "wave front set is WF′^w_𝒱(A) := ess supp^w_𝔐 a.\" and \"Directly from the definition, we have a short exact "
       "sequence 0 → wρΨ^(m−1)_𝒱(M) ↪ wΨ^m_𝒱(M) →^(σ^m_𝒱) wS^m(𝒱T*M)/wρS^(m−1)(𝒱T*M) → 0.\" Theorem 3.51, whose first "
       "part is stated in (S5), is stated for \"a uniformly positive 𝒱-density\" and continues: \"The principal symbol "
       "of i[A_1, A_2] ∈ wρ^(−(l_1+l_2−1))Ψ^(m_1+m_2−1)_𝒱(M) is the Poisson bracket of the principal symbols of A_1, "
       "A_2.\" Definition 3.54 (𝒱-Sobolev wave front set): \"Let w ∈ C^∞(M) be a weight on (M, 𝓑), recall the scaling "
       "weight ρ ∈ C^∞(M) from Definition 3.6, and recall the microlocalization locus 𝔐 from Definition 3.25. Let "
       "u ∈ wρ^(−∞)H^(−∞)_𝒱(M) = ⋃_(m,l) wρ^lH^m_𝒱(M). Then WF^(m,w,l)_𝒱(u) ⊂ 𝔐 is the complement of the set of all "
       "ϖ ∈ 𝔐 for which there exists an operator A ∈ Ψ⁰_𝒱(M) which is elliptic at ϖ and for which "
       "Au ∈ wρ^lH^m_𝒱(M).\" Proposition 3.55 (Properties of the 𝒱-Sobolev wave front set): \"Let "
       "u ∈ wρ^(−∞)H^(−∞)_𝒱(M) and A ∈ w′Ψ^(m′)_𝒱(M), B ∈ Ψ⁰_𝒱(M). (1) u ∈ wρ^lH^m_𝒱(M) if and only if "
       "WF^(m,w,l)_𝒱(u) = ∅. (2) (Microlocality.) WF^(m−m′,ww′,l)_𝒱(Au) ⊂ WF^(m,w,l)_𝒱(u) ∩ WF′^(w′)_𝒱(A). …\"")
note = ("The numbers and pages in (S1)–(S16) are those of arXiv version 1 of [Hin26d]. In the published version, "
        "Definitions 1.1, 1.3 and 1.9 and (1.6) are Definitions 1.2, 1.4 and 1.10 and (1.11); Proposition 2.3 is "
        "Proposition 2.4, with (2.3) and (2.6) for (2.3) and (2.5); in Section 3 the displays and the items up to "
        "Definition 3.34 keep their numbers, and from Lemma 3.36 to Definition 3.61 each number is increased by one, "
        "so that Proposition 3.39, Lemma 3.42, Definition 3.43, Theorems 3.44, 3.51 and 3.52, Remarks 3.46–3.48, "
        "Definition 3.54, Proposition 3.55, Remark 3.56 and Definitions 3.58 and 3.59 are Proposition 3.40, Lemma "
        "3.43, Definition 3.44, Theorems 3.45, 3.52 and 3.53, Remarks 3.47–3.49, Definition 3.55, Proposition 3.56, "
        "Remark 3.57 and Definitions 3.59 and 3.60 there; footnote 13 is footnote 22; and in Section 4, Proposition "
        "4.2 and Definition 4.6 keep their numbers, Definitions 4.11, 4.14 and 4.20 and Propositions 4.15, 4.17, 4.18 "
        "and 4.22 are Definitions 4.12, 4.15 and 4.21 and Propositions 4.16, 4.18, 4.19 and 4.23, and each display "
        "(4.n) is (4.n + 1).")
i15 = None
for k, ln in enumerate(CH["95"]):
    if ln.endswith("analogous strengthening of Lemma 3.42).\""):
        i15 = k + 1
o = old("95", i15, i15)
n16 = paras(s16, note)
P.extend(wrap("**C95-3. New item (S16)**, inserted after line %d, the last line of the paragraph of (S15), and before "
         "[[rem:std-sbg-sobolev]]." % i15, 121))
P.append("")
P.append("The last line of (S15):")
P.append("")
P.extend(fence(o))
P.append("")
P.append("Insert after it, with one blank line before and after (%d lines):" % len(n16))
P.append("")
P.extend(fence(n16))
P.append("")
NEW["C95-3"] = ("95", i15 + 1, i15, [""] + n16)

C95P = P
P = []

# ---------------------------------------------------------------- chapter 98
o = old("98", 76, 77)
n = ["- [Hin23d] P. Hintz, *Microlocal analysis of operators with asymptotic translation- and dilation-invariances*, Ars",
     "  Inven. Anal. 2026, Paper No. 5, 159 pp. doi:10.15781/yw47vq75 arXiv:2302.13803v2"]
item("**C98-1. [Hin23d]** (lines 76–77).", o, n, ch="98")
NEW["C98-1"] = ("98", 76, 77, n)
C98P = P

import json
json.dump({k: v for k, v in NEW.items()}, open(S + "new.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({"33": C33P, "23": C23P, "95": C95P, "98": C98P}, open(S + "placement.json", "w", encoding="utf-8"),
          ensure_ascii=False)
for k, (ch, a, b, nl) in NEW.items():
    for p in check_lines(nl):
        problems.append("%s new %s" % (k, p))
print("\n".join(problems) or "no problems")
