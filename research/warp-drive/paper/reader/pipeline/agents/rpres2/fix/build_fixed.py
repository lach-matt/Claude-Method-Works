"""Build the reader's fixed copy of P-RES2 from the writer's file. Usage: build_fixed.py SRC OUT"""
import sys
sys.path.insert(0, sys.path[0])
from wrap import wrap, ok_start
src, out = sys.argv[1], sys.argv[2]
L = open(src, encoding="utf-8").read().split("\n")
assert len(L) == 361 and L[147] == "### Placement", (len(L), L[147])

def para(a, b, subs=(), n="same", W=120, indent=""):
    """Lines a..b (1-based, inclusive) form one paragraph (continuation lines carry `indent`); apply the
    substitutions to the joined text and rewrap into n lines ("same" keeps the count, None the fewest)."""
    old = L[a - 1:b]
    first_ind = bool(indent) and old[0].startswith(indent)
    text = " ".join([l[len(indent):] if indent and l.startswith(indent) else l for l in old])
    for o, nw in subs:
        assert text.count(o) == 1, (a, o, text.count(o))
        text = text.replace(o, nw)
    if n == "same":
        n = len(old)
    if n is None:
        k = 1
        while True:
            try:
                new = wrap(text, k, W - len(indent)) if not indent else wrap_ind(text, k, W, indent)
                break
            except SystemExit:
                k += 1
    else:
        new = wrap(text, n, W) if not indent else wrap_ind(text, n, W, indent)
    return old, new

def wrap_ind(text, n, W, indent):
    # first line full width, the others carry the indent: wrap with a placeholder prefix on the first line
    pad = "⁣" * len(indent)
    lines = wrap(pad + " " + text, n, W - len(indent)) if False else None
    # simple route: wrap at W - len(indent) and accept the first line being up to len(indent) shorter
    lines = wrap(text, n, W - len(indent))
    return [indent + l for l in lines]   # used here only for blocks of continuation lines

edits = []   # (a, b, newlines) applied bottom-up

# ---- chapter text (line counts kept; each window rewrapped into its own number of lines) ----
edits.append((29, 30) + (para(29, 30)[1],))
edits.append((34, 34) + (para(34, 34, [("By [[eq:tl5-residual]],", "By [[def:tl5-residual]],")])[1],))
edits.append((59, 60) + (para(59, 60, [("are replaced by ρ⁻¹.", "are replaced by ρ⁻¹, here and in (b).")])[1],))
edits.append((96, 100) + (para(96, 100)[1],))
edits.append((123, 126) + (para(123, 126, [("V × S³ in 𝒪, the left side", "V in 𝒪 times S³, the left side")])[1],))
edits.append((139, 146) + (para(139, 146, [
    ("its factors 2|T|⁻², |T|²/2, (√2/|T|)√w and (|T|/√2)√w come from l = (|T|/√2) E_+ and n̂ = (√2/|T|) E_−, the vectors "
     "of the residual's frame against the unit vectors of the norm k, so they belong to the norm and not to the bound.",
     "its factors 2|T|⁻², |T|²/2, √2/|T| and |T|/√2 come from l = (|T|/√2) E_+ and n̂ = (√2/|T|) E_−, the vectors of "
     "the residual's frame against the unit vectors of k, and √w from f_lx = √w f̃_lx and "
     "f_nx = √w f̃_nx, so they belong to the norm and not to the bound."),
])[1],))

# ---- Placement item 2: the pointer line ----
PTR = "[[sec:tl5-hfphi]] bounds the Lie derivatives of the residual component by component ([[lem:tl5-hfphi-residual]])."
assert L[166].startswith("[[sec:tl5-hfphi]] bounds")
res = len(PTR.replace("[[sec:tl5-hfphi]]", "Section 57.39").replace("[[lem:tl5-hfphi-residual]]", "Lemma 57.308"))
edits.append((164, 164, ["New (one line added, of %d characters, %d after the labels resolve; the old line is unchanged):"
                         % (len(PTR), res)]))
edits.append((167, 167, [PTR]))

# ---- Comparison ----
edits.append((213, 224) + (para(213, 224, [
    ("Φ occurs in chapter 87 as a symbol, never as an index: the map Φ",
     "Φ occurs in chapter 87 as a symbol, and as an index only of the numbers a_Φ, r_Φ, 𝔫_Φ, E_Φ, R_Φ of a low quantity Φ "
     "(87:6039–6226), never as a superscript: the map Φ"),
    ("and the factors Φ, Φ₁, Φ₂ of products in the later sections; no \"^Φ\" occurs.",
     "the factors Φ, Φ₁, Φ₂ of products in the later sections and those low quantities; no \"^Φ\" occurs."),
], n=None)[1],))
edits.append((252, 254) + (para(252, 254, [
    ("the maximising words of 𝒢_J(1) at every node are (K13)^k, which carry no u-derivative.",
     "the maximising words of 𝒢_J(1) at |J| = 3, at the two nodes examined in each row (global chart, v0 and v4), are "
     "K13·K13·K13, which carry no u-derivative."),
], n=None, indent="   ")[1],))
edits.append((269, 273) + (para(269, 273, [
    ("reproduces RIG-S1's numbers to 2 × 10⁻¹⁶ (relative).", "reproduces RIG-S1's numbers to 4.4 × 10⁻¹⁶ (relative)."),
    ("The variants, each an upper bound at the sampled points of the next, and each at a node an upper bound of "
     "μ^(k/2)|ℒ^J R̂ic|/B^Ξ there:",
     "The variants v0 to v4w, each an upper bound at the sampled points of the next, and v5, at most v4 there; each at a "
     "node an upper bound of μ^(k/2)|ℒ^J R̂ic|/B^Ξ there (v4w of the root of the sum of its squares over the words of "
     "one length):"),
], n=None)[1],))
edits.append((283, 288) + (para(283, 288, [
    ("𝒢^Φ_J of the lemma is at most v5 ≤ v4 at each node, so the gains measured with v4 and v4w are lower bounds of the "
     "lemma's.",
     "At a node, with the same sampled points, the expression whose supremum is 𝒢^Φ_J is v5, and the one whose "
     "supremum is 𝒢^Φ_(j′) is v5 with the words added at the point; these are at most v4 and v4w. So the falls from v0 "
     "measured with v4 and v4w are lower bounds of the lemma's falls from v0 at the sampled points. They are not lower "
     "bounds of its gains over eq:tl5-hfxi-residual as stated (v1), which lies below v0: see v1 and v5 below."),
], n=None)[1],))
edits.append((290, 294) + (para(290, 294, [
    ("(log₁₀; the gain on f is the fall).", "(log₁₀; the gain on f is the fall; differences are those of the printed entries)."),
], n=None)[1],))
edits.append((344, 351) + (para(344, 351, [
    ("So at these nodes the lemma's numbers lie at most about 0.03 decades below the v4 and v4w measured above, whose "
     "gains are therefore lower bounds of its own.",
     "So at these nodes the lemma's numbers lie at most about 0.03 decades below the v4 and v4w measured above at the "
     "case's μ, and 0.02–0.06 below v4 in max_(|J|≤3) 𝒢_J(1); its falls from v0 are therefore at least those measured. "
     "Its gains over the lemma as stated (v1) are smaller than its falls from v0 by v0 − v1 less v4 − v5: at these "
     "nodes by 0.036–0.051 in 𝒢_(j′) at the case's μ (k = 2, 3), by roughly 0.02–0.04 with the words added at the "
     "point, and by 0.03–0.12 in max_(|J|≤3) 𝒢_J(1), most at u = −1.12. So the gains in the tables, counted from v0, "
     "exceed those over the lemma as stated by about these amounts; the factor of ϱ_t, set near u*, is the most "
     "affected."),
], n=None)[1],))

for a, b, new in sorted(edits, key=lambda e: -e[0]):
    L[a - 1:b] = new
open(out, "w", encoding="utf-8").write("\n".join(L))
sec = L[:L.index("### Placement")]
print("section lines", len(sec) - 1, "max len", max(len(l) for l in sec), "pointer", len(PTR), res)
for i, l in enumerate(L, 1):
    if len(l) > 120 and not l.startswith("    "):
        print("long", i, len(l))
