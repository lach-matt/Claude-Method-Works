import sys

SRC = sys.argv[1]
DST = sys.argv[2]
W = 120
BAD = ("+ ", "- ", "* ", "> ", "#", "=", "|")
NB = " "


def bad_start(s):
    return any(s.startswith(b) for b in BAD)


def wrap(text, first_used=0, width=W):
    """Greedy wrap; the first line may already hold first_used characters.
    No break directly after the tokens '∫' and '='."""
    words = []
    for w in text.split(" "):
        if words and words[-1].split(NB)[-1] in ("∫", "="):
            words[-1] = words[-1] + NB + w
        else:
            words.append(w)
    lines = []
    cur = []
    used = first_used
    for w in words:
        add = len(w) if not cur else len(w) + 1
        if cur and used + add > width:
            lines.append(cur)
            cur = [w]
            used = len(w)
        else:
            cur.append(w)
            used += add
    lines.append(cur)
    changed = True
    while changed:
        changed = False
        for i in range(1, len(lines)):
            if bad_start(" ".join(lines[i]).replace(NB, " ")) and len(lines[i - 1]) > 1:
                lines[i].insert(0, lines[i - 1].pop())
                changed = True
    return [" ".join(l).replace(NB, " ") for l in lines]


PARA_UPPER = (
    "The numbers α, β, ρ are fixed face by face, with no condition on how they vary with the face, and so are the "
    "forms of [[lem:tl5-hfj-face]] (b); so a function of t formed with them, such as 𝔵_r(t) or a supremum over "
    "Σ₁(t, v*) of a function of the point formed with C_S^E, need not be measurable. From here on the integral of a "
    "function F ≥ 0 over an interval of t or over a face is its upper integral: the least integral, possibly +∞, of a "
    "measurable function G ≥ F. A least one exists, as the infimum of a sequence of such functions whose integrals "
    "tend to the infimum of all of them is one. For a measurable F it is the integral of F, as F is such a G and every "
    "such G has at least its integral. It has three properties. (i) It is monotone in F and in the interval or the "
    "face, positively homogeneous and subadditive, as a measurable G ≥ F is one on a smaller set as well and G₁ + G₂ ≥ "
    "F₁ + F₂ when G₁ ≥ F₁ and G₂ ≥ F₂. (ii) If f is measurable and f ≤ F, then ∫ f ≤ ∫ F, as ∫ f ≤ ∫ G for every "
    "measurable G ≥ F. (iii) If f, g ≥ 0 are measurable and f ≤ F g, then ∫ f ≤ (∫ F²)^(1/2) (∫ g²)^(1/2); and "
    "(∫ (F₁ + F₂)²)^(1/2) ≤ (∫ F₁²)^(1/2) + (∫ F₂²)^(1/2) for F₁, F₂ ≥ 0. For let H, H₁ and H₂ be measurable "
    "functions at least F², F₁² and F₂² with the least integrals; then f ≤ H^(1/2) g and (F₁ + F₂)² ≤ (H₁^(1/2) + "
    "H₂^(1/2))², and the inequalities of Cauchy–Schwarz and of Minkowski for these measurable functions give both. "
    "The proofs above and below use these integrals in no other way: at each t they bound the integral over a face of "
    "a measurable function through suprema over the face and integrals over it of measurable functions, or through "
    "(iii), and they integrate the bound over t by (ii) and expand it by (i); 𝒮 is monotone, subadditive and "
    "positively homogeneous by (i) and (iii); and constants are compared through their integrands at each t, by (i). "
    "In the argument of the proof of [[prop:tl5-hf-linear]] with a function s ≥ 0 that need not be measurable, as in "
    "route (𝔯) of [[def:tl5-hff-constants]], the bulk is the integral of a measurable function whose positive part f "
    "satisfies f ≤ e^(−φ) 2Ω̂² s (√e_o + √c √e_i). Then f is the sum of f √e_o/(√e_o + √c √e_i) and "
    "f √c √e_i/(√e_o + √c √e_i), both put 0 where e_o = e_i = 0, which are measurable and at most e^(−φ) 2Ω̂² s √e_o "
    "and e^(−φ) 2Ω̂² s √c √e_i; and (iii) on the faces Σ₁(t, b′) and Σ₂(a′, t) and (ii) in t bound their integrals by "
    "Y times the two terms of 𝒮, as there. So the statements above and below hold as written with these integrals."
)

CHOICES_STMT = (
    "For N = 4 these proofs hold as well with 𝔲_M any positive function of τ₁ alone that is constant on each of "
    "finitely many intervals: it is used only on the faces Σ₁(t, v*), on which τ₁ = t, and there it is constant."
)

CHOICES_PROOF = (
    "The integrals over t of the functions of t formed with these functions are upper integrals (the paragraph after "
    "[[lem:tl5-hft-face]]), which ask nothing of them. For N = 4, 𝔲_M enters only through [[lem:tl5-hfe-face]] (c), "
    "which the proof of [[thm:tl5-hfe]] applies at each t with 𝔲 = 𝔲_M, and through the factors 𝔱_(3,0)(t; 𝔲_M) and "
    "𝔱_(3,1)(t; 𝔲_M) of 𝔜^l_(1,t) and 𝔜′^l_(1,t), which the later constants and the option ∘ of "
    "[[lem:tl5-hfomega-mixed]] keep unchanged; (c) at t, its proof and these two suprema take 𝔲 only at the points of "
    "Σ₁(t, v*), the term on S_t carrying no weight. If 𝔲_M is a positive function of τ₁ alone that is constant on "
    "each of finitely many intervals, it equals on Σ₁(t, v*) its value 𝔲_M(t) at τ₁ = t; so (c) at t holds with 𝔲_M, "
    "being (c) for the constant function 𝔲_M(t), and the two suprema are those formed with that constant. And 𝔲_M and "
    "𝔲_M⁻¹ are bounded, as they take finitely many values, which is what the bounds of the functions of the point "
    "formed with 𝔲_M need."
)

SUMMARY = (
    "more, and for N = 4 the weight 𝔲_M may also be a function of τ₁ alone, constant on each of finitely many "
    "intervals ([[lem:tl5-hfxi-choices]]). Of these, the first, the fifth, the sixth and part (c) of the fourth name "
    "[[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]]; they hold for [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] in the "
    "forms of"
)

text = open(SRC, encoding="utf-8").read()


def replace_once(old, new):
    global text
    n = text.count(old)
    assert n == 1, (n, old[:80])
    text = text.replace(old, new)


# Gap 2: a paragraph after the proof of lem:tl5-hft-face.
anchor = ("(c), |f| ≤ |X| |Y| ≤ 𝔴₀^(r_X + r_Y) |X|₀ |Y|₀ ≤ max(1, 𝔴₀)⁶ |X|₀ |Y|₀. ∎\n\n"
          "In what follows, C_S, C_(S,0), C₁,")
replace_once(anchor, anchor.replace("∎\n\nIn what follows",
                                    "∎\n\n" + "\n".join(wrap(PARA_UPPER)) + "\n\nIn what follows"))

# Gap 1: the end of the statement of lem:tl5-hfxi-choices.
last = "values at the vertices of the cells in these ranges."
old_stmt = ("continuous on D̄ and, on each of finitely many closed cells covering D̄, multilinear in coordinates of the cell, "
            "with\n" + last + "\n")
new_stmt = old_stmt.replace(last + "\n", last + " " + "\n".join(wrap(CHOICES_STMT, first_used=len(last))) + "\n")
replace_once(old_stmt, new_stmt)

# Gaps 1 and 2: the proof of lem:tl5-hfxi-choices.
head = "step uses their continuity. No step differentiates these functions or bounds their differences."
old_proof = (head + " Finally, a function that\n"
             "is multilinear on a cell takes at each point of the cell a convex combination of its values at the vertices, "
             "so it lies\nin every interval that contains these. ∎\n")
tail = ("Finally, a function that is multilinear on a cell takes at each point of the cell a convex combination of its "
        "values at the vertices, so it lies in every interval that contains these. ∎")
replace_once(old_proof, head + " " + "\n".join(wrap(CHOICES_PROOF + " " + tail, first_used=len(head))) + "\n")

# Gap 1: the summary at the head of the section.
sum_head = ("on N ([[lem:tl5-hfxi-data]]). And of the functions υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫 the theorems use their continuity "
            "and nothing")
old_sum = (sum_head + "\nmore ([[lem:tl5-hfxi-choices]]). Of these, the first, the fifth, the sixth and part (c) of "
           "the fourth name\n[[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]]; they hold for [[thm:tl5-hftheta4]] and "
           "[[thm:tl5-hftheta]] in the forms of\n")
replace_once(old_sum, sum_head + "\n" + "\n".join(wrap(SUMMARY)) + "\n")

open(DST, "w", encoding="utf-8").write(text)
print("written")
