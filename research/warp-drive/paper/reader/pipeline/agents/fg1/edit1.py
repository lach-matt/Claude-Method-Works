import sys
sys.path.insert(0, "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1")
from wrap import wrap, reflow

SRC = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/P-G1.orig.md"
OUT = "/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fg1/part1.md"

text = open(SRC, encoding="utf-8").read()
part1 = text.split("\n## Placement\n")[0]
lines = part1.split("\n")

# blocks separated by blank lines
blocks, cur = [], []
for ln in lines:
    if ln == "":
        if cur:
            blocks.append(cur)
            cur = []
        blocks.append(None)
    else:
        cur.append(ln)
if cur:
    blocks.append(cur)

DISJ_OLD_START = "*Proof.* Fix a countable P′ ⊂ (0, 1], write N := N_(P′), and denote restrictions to P′ by the same letters. Choose a real"

DISJ_NEW = [
    "*Proof.* Fix a countable P′ ⊂ (0, 1], write N := N_(P′), and denote restrictions to P′ by the same letters; the "
    "scaling weight of N is ρ̄ = h ≤ 1. By (S14) the entries of Op(c_1)TOp(c_2) are sums of operators of the same form "
    "with scalar symbols supported in K_1 and K_2 and scalar T, so we may assume c_1, c_2 and T scalar. Choose a real "
    "y ∈ C^∞(𝒫) with y = 1 near K_1 and y = 0 near K_2. By [[lem:iv5-calc-structure]] (d), y lies in "
    "S⁰(^𝒱T*N) = C^∞_(uni,ℬ*)(^𝒱T*N) ([Hin26d, Lemma 3.24 (1)], (S16)), so its continuous extension j(y) to the "
    "uniform compactification of ^𝒱T*N is defined ([Hin26d, Definition 3.25], (S16)); as ^𝒱T*N is dense there, j is "
    "linear and j(1) = 1. Let ϖ be a point of the microlocalisation locus of N. If j(y)(ϖ) ≠ 1, then χ := 1 − y has "
    "j(χ)(ϖ) ≠ 0 and χc_1 = 0, so ϖ is not in the essential support of c_1. If j(y)(ϖ) = 1, then χ := y has "
    "j(χ)(ϖ) ≠ 0 and χc_2 = 0, so ϖ is not in the essential support of c_2. Hence the essential supports E_1 of c_1 and "
    "E_2 of c_2 are disjoint; they are the operator wave front sets of Op(c_1) and Op(c_2) ([Hin26d, Definition 3.43], "
    "(S16)).",

    "Put w := w_1w_2w_3, m := m_1 + m_2 + m_3 and X := Op(c_1)TOp(c_2). Then X ∈ wΨ^m_𝒱(N) ([Hin26d, Theorem 3.51], "
    "(S5)), and X maps C_c^∞(N) to itself, as quantisations and residual operators do ([Hin26d, p. 44 and "
    "Definition 3.34], (S16)). Let w′ be a weight on N, "
    "L ≥ |m| and u ∈ w′ρ̄^(−L)H^(−L)_𝒱(N). For all σ, l ∈ ℝ, the microlocality of [Hin26d, Proposition 3.55 (2)] "
    "((S16)), applied to Op(c_2), to T and to Op(c_1) in turn, gives WF^(σ−m_2,w_2w′,l)_𝒱(Op(c_2)u) ⊂ E_2, then "
    "WF^(σ−m_2−m_3,w_3w_2w′,l)_𝒱(TOp(c_2)u) ⊂ E_2, and WF^(σ−m,ww′,l)_𝒱(Xu) ⊂ E_2 ∩ E_1 = ∅; so "
    "Xu ∈ ww′ρ̄^lH^(σ−m)_𝒱(N) by [Hin26d, Proposition 3.55 (1)]. Thus X maps w′ρ̄^(−L)H^(−L)_𝒱(N) into "
    "Y := ww′ρ̄^LH^L_𝒱(N). As a map into Z := ww′ρ̄^(−L)H^(−L−m)_𝒱(N) it is bounded ([Hin26d, Theorem 3.44], (S5)), "
    "and Y ⊂ Z with a continuous inclusion, by [Hin26d, (3.14)] ([[rem:std-sbg-sobolev]]) and ρ̄ ≤ 1; so X, as a map "
    "into Y, has closed graph and is bounded. Next let w″ be a weight on N, put w′ := (ww″)⁻¹, and let X* ∈ wΨ^m_𝒱(N) "
    "be the formal adjoint of X for a uniformly positive 𝒱-density ([Hin26d, Theorem 3.51]). For u, v ∈ C_c^∞(N), "
    "⟨X*v, u⟩ = ⟨v, Xu⟩ and |⟨v, Xu⟩| ≤ C‖v‖_(w″ρ̄^(−L)H^(−L))‖Xu‖_(ww′ρ̄^LH^L), as w″ = (ww′)⁻¹. The duality of "
    "[Hin26d, Proposition 3.22] ((S16)) identifies ww″ρ̄^LH^L_𝒱(N) = w′⁻¹ρ̄^LH^L_𝒱(N) with the dual of "
    "w′ρ̄^(−L)H^(−L)_𝒱(N), with equivalent norms by the open mapping theorem; with the density of C_c^∞(N) "
    "([Hin26d, Lemma 3.20], (S16)) and the bound for X, this gives ‖X*v‖_(ww″ρ̄^LH^L) ≤ C‖v‖_(w″ρ̄^(−L)H^(−L)) for "
    "v ∈ C_c^∞(N), and so for all v ∈ w″ρ̄^(−L)H^(−L)_𝒱(N), by density and the continuity of X* into the larger space "
    "ww″ρ̄^(−L)H^(−L−m)_𝒱(N) ([Hin26d, Theorem 3.44]). The spaces decrease as L grows ([Hin26d, (3.14)], ρ̄ ≤ 1), so "
    "these bounds for L ≥ |m| give them for every L ∈ ℝ.",

    "Finally, every chart of N in {h} × M₀° has all scalings equal to h = ρ̄, so ρ̄W ∈ 𝒱 for W ∈ 𝒲 ((S1)), and ρ̄ is "
    "constant on each {h} × M₀°. With the norm of wH^(s;k)_(𝒱;𝒲)(N) of [Hin26d, p. 37] ((S16)), "
    "[Hin26d, Proposition 3.19] ((S3)), applied to the operators (ρ̄W_1)⋯(ρ̄W_j) ∈ Diff^j_𝒱 for j ≤ k, and "
    "[Hin26d, (3.14)] give ‖f‖_(w′H^s) ≤ ‖f‖_(w′H^(s;k)) ≤ C‖f‖_(w′ρ̄^kH^(s+k)) for every weight w′. So the bounds "
    "above, with N + k for L, give those of [Hin26d, Definition 3.34] ((S16)) for all N and k, and "
    "X ∈ wρ̄^∞Ψ^(−∞)_𝒱(N). For the weight wρ̄^L the conditions of that definition are those for w, N ranging over ℝ; "
    "so X = Op_𝒱(0) + X lies in wρ̄^LΨ^(−L)_𝒱(N) for every L ([Hin26d, Definition 3.43], (S16)), that is, "
    "h^(−L)Op(c_1)TOp(c_2) restricted to P′ lies in wΨ^(−L)_𝒱(N). As P′ is arbitrary, "
    "Op(c_1)TOp(c_2) ∈ wh^LΨ^(−L)_(3b,ħ) for every L.",
]

REPL = [
    # n1
    ("([[prop:np-10-65-a]]). No Gårding inequality is used. Its place is taken",
     "([[prop:np-10-65-a]]). The sharp Gårding inequality is not used. Its place is taken"),
    # m12
    ("so the extension does not affect any statement.",
     "so the extension does not affect any statement. Below, (S1)–(S15) are the items of [[sec:ii-a-3]], which "
     "[[thm:std-sbg-calculus]] repeats with quotations under the same numbers, and (S16) is the item of "
     "[[thm:std-sbg-calculus]]."),
    # m10
    ("((S7), with footnote 13).", "((S7), with [Hin26d, footnote 13])."),
    ("With constant scalings h, condition (1.6) is", "With constant scalings h, condition [Hin26d, (1.6)] is"),
    ("((S7), the sufficient condition after Definition 3.58).",
     "((S7), the sufficient condition after [Hin26d, Definition 3.58])."),
    ("On U_((1)) this is clear. By (3.14) ([[rem:std-sbg-sobolev]]) at s = 0,",
     "On U_((1)) this is clear. By [Hin26d, (3.14)] ([[rem:std-sbg-sobolev]]) at s = 0,"),
    ("with an equivalent norm, by (3.14): the maps S_α",
     "with an equivalent norm, by [Hin26d, (3.14)] ([[rem:std-sbg-sobolev]]): the maps S_α"),
    ("in every chart. By (3.14), the norm of an element of H^s",
     "in every chart. By [Hin26d, (3.14)], the norm of an element of H^s"),
    ("C_ε‖u‖², by (3.14) ([[rem:std-sbg-sobolev]]) with scalings 1,",
     "C_ε‖u‖², by [Hin26d, (3.14)] ([[rem:std-sbg-sobolev]]) with scalings 1,"),
    # m6 and n7 (def:iv5-calc-micro)
    ("where ³ᵇS*M₀ is fibre infinity, and let o := {0} × (zero section). A family of symbols",
     "where ³ᵇS*M₀ is fibre infinity. In statements about WF′ and Ell, a subset S of ³ᵇT̄*M₀, such as the zero section "
     "o or the set ∂Σ of the notation above, or a set described by a condition |ζ| < 1, stands for "
     "({0} × S) ∪ ([0, 1] × (S ∩ ³ᵇS*M₀)) ⊂ ∂_ħ. A family of symbols"),
    ("having a neighbourhood U in 𝒫 such that a is invertible on U ∩ 𝒫°,",
     "having a neighbourhood 𝒰 in 𝒫 such that a is invertible on 𝒰 ∩ 𝒫°,"),
    # m2
    ("Now ψ_Rv_ε ∈ C_c^∞(Ω), and it tends to v as R → ∞ and then ε → 0. The case of M° is the same, with the charts of "
     "ℬ_eb, in which {t > 0} is {T > −k}. ∎",
     "Now ψ_Rv_ε ∈ C_c^∞(Ω), and it tends to v as R → ∞ and then ε → 0. The case of M° is the same, with the charts of "
     "ℬ_eb, in which {t > 0} is {T > −k}, and with ψ_R(t, x) := ψ(t/R)ψ(|x|/R)(1 − ψ(R|x|)), which has compact support "
     "in M° and is bounded in C^∞_(uni,ℬ_eb) uniformly in R, as |x| ≤ CR on supp ψ(|x|/R) and R|x| ≤ C on "
     "supp ψ′(R|x|). ∎"),
    # m11
    ("and multiplication by w is an isometry of H^s_(𝒱_h) onto wH^s_(𝒱_h) that preserves supports.",
     "and multiplication by w is an isomorphism of H^s_(𝒱_h) onto wH^s_(𝒱_h), with bounds independent of h ((S3), "
     "(S7)), that preserves supports."),
    # n16
    ("(with the weight ρ_sf²), to the cut-offs χ_(τ,j), χ_(r,j) and to the weights.",
     "(with the weight ρ_sf²), to the products χ_(τ,j)χ_(r,j′) of the cut-offs, to χ_(r,j) and to the weights."),
    # n8
    ("So φq^(±1/2) ∈ w^(±1)S^(±k) for φ ∈ C^∞(𝒫) supported in W,",
     "So φq^(±1/2) ∈ w^(±1)S^(±k) for real φ ∈ C^∞(𝒫) supported in W,"),
    # m1
    ("*Iteration.* Let J be an integer with J ≥ s + N, and choose",
     "*Iteration.* Let J be an integer with J ≥ N + max(s, 0), and choose"),
    ("≤ Ch^N‖u‖_(wH^(−N)), as s − J ≤ −N. This gives",
     "≤ Ch^N‖u‖_(wH^(−N)), as J ≥ N and s − J ≤ −N. This gives"),
    # n7 Lemma C
    ("c := (M + η − t_R)^(1/2) ∈ S⁰, and C₀ := Op(c) is such that C₀*C₀ has principal symbol M + η − t_R.",
     "θ_η := (M + η − t_R)^(1/2) ∈ S⁰, and Θ_η := Op(θ_η) is such that Θ_η*Θ_η has principal symbol M + η − t_R."),
    ("So R := (M + η)I − ½(T + T*) − C₀*C₀ ∈ Ψ⁰_(3b,ħ)", "So R := (M + η)I − ½(T + T*) − Θ_η*Θ_η ∈ Ψ⁰_(3b,ħ)"),
    # n2
    ("[[lem:iv5-calc-garding]] is the semiclassical form of [[lem:ii-a1-2-6]]: the remainder of order −1 there becomes a "
     "remainder of size O(h) here.",
     "[[lem:iv5-calc-garding]] is a semiclassical analogue of [[lem:ii-a1-2-6]], stated for Re⟨Tv, v⟩ rather than for "
     "‖Op(z)v‖²: the remainder of order −1 + 2δ there becomes a remainder of size O(h) here."),
    # n7 Lemma D
    ("Let U ⊂ M₀ be open and K ⊂ U closed,", "Let 𝒪 ⊂ M₀ be open and K ⊂ 𝒪 closed,"),
    ("for z ∈ U ∩ M₀°, all ζ and all v,", "for z ∈ 𝒪 ∩ M₀°, all ζ and all v,"),
    ("near K and supp φ ⊂ U, and put q_*", "near K and supp φ ⊂ 𝒪, and put q_*"),
]

used = [0] * len(REPL)
out = []
for b in blocks:
    if b is None:
        out.append("")
        continue
    if b[0].startswith("    "):  # display
        out.extend(b)
        continue
    joined = " ".join(b)
    if joined.startswith(DISJ_OLD_START):
        # keep everything from "(a) If y = 1" onward in later blocks; this block is the proof's first paragraph
        assert "Op(c_1)TOp(c_2) ∈ wh^LΨ^(−L)_(3b,ħ) for every L." in joined
        for i, p in enumerate(DISJ_NEW):
            if i:
                out.append("")
            out.extend(wrap(p))
        continue
    new = joined
    for k, (o, n) in enumerate(REPL):
        c = new.count(o)
        if c:
            assert c == 1, o
            new = new.replace(o, n)
            used[k] += 1
    if new != joined:
        # keep a leading bold label line structure: wrap whole paragraph
        out.extend(reflow(b, new))
    else:
        out.extend(b)

for k, u in enumerate(used):
    if u != 1:
        print("UNUSED/MULTI", u, REPL[k][0][:80])
open(OUT, "w", encoding="utf-8").write("\n".join(out))
print("ok", len(out))
