"""Corrected Appendix C texts (every line at most 120). Usage: build_appc.py PRES2_DIR OUTDIR"""
import sys
sys.path.insert(0, sys.path[0])
from wrap import wrap
D, O = sys.argv[1], sys.argv[2]
nt = open(D + "/new_target.txt", encoding="utf-8").read().rstrip("\n").split("\n")
no = open(D + "/new_outcomes.txt", encoding="utf-8").read().rstrip("\n").split("\n")
ot = open(D + "/old_target.txt", encoding="utf-8").read().rstrip("\n").split("\n")

def fill(text):
    k = 1
    while True:
        try:
            return wrap(text, k, 120)
        except SystemExit:
            k += 1

# Pair 1: lines 1-2 as in the old text, the display as in the writer's text
assert nt[4].startswith("    f_ij := f e^(φ_ij/2),   ϱ_ij")
T1 = [ot[0], ot[1], "the targets of element (i, j) are", "", nt[4], ""]
P2 = ("where f and ϱ_t are the targets of the case ([[sec:appc-outcomes]]), φ_ij is the minimum of φ over the points of "
      "U_ij in the tilted domain of [[def:tl5-wg-domains]], on which φ is defined and the weighted norm is taken, and "
      "𝒢^ϱ_ij is the largest of the numbers 𝒢^Φ_J(V), |J| ≤ 3, of [[lem:tl5-hfphi-residual]], formed with 1 in place of "
      "μ on the interior V of U_ij with the element's chart t, σ of [[eq:appc-element]]; an element with no point of "
      "U_ij in the tilted domain needs no targets. The interior of U_ij, with this chart and the number B^Ξ_ij of "
      "[[sec:appc-outcomes]], is a set V_ℓ as in (c) of [[lem:tl5-hfxi-residual]], with numbers q_(jj′,ℓ) as there, "
      "whose number φ_ℓ is φ_ij as U_ij is a closed box; the U_ij cover the region, and so those with a point in the "
      "tilted domain cover the (u, v) of its points. So B^Ξ_ij ≤ f_ij for each of these elements gives "
      "𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢] by (b) of [[lem:tl5-hfphi-residual]], with 𝒢 formed there on these sets with the μ of "
      "the case; and B^ϱ_ij ≤ ϱ_ij for each of them gives ϱ ≤ ϱ_t at every point of the tilted domain, by (c) there, "
      "B^ϱ_ij being the number B^Ξ_ℓ of the same set formed with 1 in place of μ and k₀ = 3.")
T = T1 + fill(P2)

# Pair 2: the first paragraph and the last rewrapped, the table as in the writer's text
i_blank = no.index("")
p1 = " ".join(no[:i_blank])
tab = no[i_blank:i_blank + 6]
assert tab[0] == "" and tab[5] == "" and tab[1].lstrip().startswith("case"), tab
p3 = " ".join(no[i_blank + 6:])
assert p3.count("The values of f in the table were formed") == 1
p3 = p3.replace("The values of f in the table were formed", "The values of f above were formed")
U = fill(p1) + tab + fill(p3)
for name, X in (("appc_target.new.txt", T), ("appc_outcomes.new.txt", U)):
    open(O + "/" + name, "w", encoding="utf-8").write("\n".join(X) + "\n")
    print(name, len(X), "lines, max", max(len(x) for x in X))
