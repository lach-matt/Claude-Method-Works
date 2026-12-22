#!/usr/bin/env python3
"""Reader's fixes for P-GRD24 (R-P-GRD24). Usage: fix24.py PROOF OUT

Exact replacements, each asserted to occur once. The chapter text (before "### Placement") keeps its line count, so the
crosswalk rows and the Placement's counts stand; the Comparison is free."""
import sys
src, out = sys.argv[1], sys.argv[2]
T = open(src, encoding="utf-8").read()
end0 = T.split("\n").index("### Placement")

R = []
# n1: the transport lemma's last sentence (lem:tl5-hfj-forms (b) is for symmetric 2-tensors only)
R.append(("at most that of [[lem:tl5-hfj-forms]] (a); for r = 2 the statement is [[lem:tl5-hfj-forms]] (b).",
          "at most that of [[lem:tl5-hfj-forms]] (a); for a symmetric 2-tensor A the statement is [[lem:tl5-hfj-forms]] (b)."))
# n2: lem:tl5-hfpi-c1 (a), 𝒟 enters an integral through x
R.append(("K ≥ 0 a number, y ≥ 0 a continuous function on Σ₁(a, b) and 𝒟 ≥ 0 a function on Σ₁(a, b) with 𝒟² ≤ 𝔨_dir",
          "K ≥ 0 a number, y ≥ 0 a continuous function and 𝒟 ≥ 0 a measurable function on Σ₁(a, b) with 𝒟² ≤ 𝔨_dir"))
# n3: rem:tl5-hfpi-what, the term with H comes from the trace, not from 𝔣
R.append(("the whole gradient, the couplings, the residual, the nonlinear terms and H^MN D̂²Ψ(M, N), come from 𝔣 in the entry (1,\n"
          "1) and carry ∂_γ^1",
          "the whole gradient, the couplings, the residual, the nonlinear terms and H^MN D̂²Ψ(M, N), come from the entry (1, 1)\n"
          "and carry ∂_γ^1"))
# n4: rem:tl5-hfpi-what, the function s for lem:tl5-hfxi-theta (c) must be allowed for every family
R.append(("replaced by a function s that [[lem:tl5-hfpi-c1]] (a) allows for each 𝔰₁ considered, such as |∂_γ|, or ∂_γ^1 on a set on\n"
          "which 𝔟_Π ≤ 𝔟_o for every family and each such 𝔰₁ and |∂_γ| elsewhere. As for",
          "replaced by a function s that [[lem:tl5-hfpi-c1]] (a) allows for every family and each 𝔰₁ considered, such as |∂_γ|, or\n"
          "∂_γ^1 on a set on which 𝔟_Π ≤ 𝔟_o for all of these and |∂_γ| elsewhere. As for"))
# Comparison §1, the selection bullet
R.append(("function for all the families, as C_(1,ϱ) is one constant. The evaluator's uniform scale of C_(1,ϱ) by sup\n"
          "     ∂_γ^1/|∂_γ| = 2^(−1/2) bounds C_(1,ϱ)^Π from above when Σ^Π is the whole face, which the runs check (§3).",
          "function for all the families, as C_(1,ϱ) is one constant. The evaluator's uniform scale of C_(1,ϱ) by sup\n"
          "     ∂_γ^1/dgam = 2^(−1/2), dgam being its bound of |∂_γ| (√2 ∂_γ^1 ≤ dgam ≤ √2 |∂_γ|), bounds C_(1,ϱ)^Π from above\n"
          "     where Σ^Π is the whole face; the runs do not establish that it is, and the targets do not depend on it (§3, the\n"
          "     selection)."))
# Comparison §2, the last bullet
R.append(("that lem:tl5-hfpi-c1 (a) allows for each 𝔰₁ considered, |∂_γ| or ∂_γ^1 on a set where 𝔟_Π ≤ 𝔟_o throughout. In the\n"
          "     runs below Σ^Π is the whole face at every point evaluated, so the distinction costs nothing there.",
          "that lem:tl5-hfpi-c1 (a) allows for every family and each 𝔰₁ considered, |∂_γ| or ∂_γ^1 on a set where 𝔟_Π ≤ 𝔟_o\n"
          "     throughout. In the runs below the program's new bracket is the smaller at every point evaluated; what that shows\n"
          "     of Σ^Π, and why the targets do not depend on it, is in §3 (the selection)."))
# Comparison §3, DK
R.append(("program's bound HMAX of 𝔰₁ is at least every 𝔰₁ the runs take (R-P-GRD23 §7), so under the assumption above each\n"
          "     target is a figure of the theorems;",
          "program's bound HMAX of 𝔰₁ is at least every 𝔰₁ the runs take (R-P-GRD23 §7), so under the assumption above each\n"
          "     target is a figure of the theorems, the scale of C_(1,ϱ) through the margin of the ϱ route (the selection below);"))
# Comparison §3, rounding
R.append(("+0.838 / +0.792 / +0.729 / +0.918 on G0w's.", "+0.838 / +0.792 / +0.730 / +0.918 on G0w's."))
# Comparison §3, the selection
R.append(("""   - The selection (computed): in every run the new bracket is the smaller at every point of every first-order constant;
     the largest ratio of the new root to the old over all the calls of a run (4,677 at level six; 4,305 at level four,
     5,740 in seed 2 D* with its four values of μ) is 0.43 / 0.47 / 0.42 / 0.45 at level six and 0.237 / 0.329 / 0.239 /
     0.434 at level four. So Σ^Π is the whole face at every point evaluated, s_Π = ∂_γ^1 there, and the program's
     uniform scale 2^(−1/2) of C_(1,ϱ) bounds C_(1,ϱ)^Π from above, as the program's |∂_γ| is at least √2 ∂_γ^1 (SCOPE-D
     §4).""",
          """   - The selection (computed, and what it shows): in every run the program's new bracket is the smaller at every point
     of every first-order constant; the largest ratio of the new bracket to the old, the square of the ratio of the
     roots, over all the calls of a run (4,677 at level six; 4,305 at level four, 5,740 in seed 2 D* with its four values
     of μ) is 0.430 / 0.467 / 0.415 / 0.447 at level six and 0.237 / 0.329 / 0.239 / 0.434 at level four (the records'
     max_new_over_old, the largest YN_/YI_ of levelI.py), so the ratio of the roots is at most 0.656 / 0.683 / 0.644 /
     0.669 and 0.487 / 0.573 / 0.489 / 0.659. The program's new bracket bounds 𝔟_Π from above (§1); its old one is 𝔟_o
     with dgam for |∂_γ|, at most √2 |∂_γ|, and its own 𝔩_D, 𝔩_J, ϖ′, 𝔨₂′ and 𝔨₂^j, whose sum 𝔩_D 𝔨₂′^(1/2) + 𝔩_J′
     (𝔨₂^j)^(1/2) is at most F times the text's. So the ratios give 𝔟_Π ≤ 2 · 0.467 F² 𝔟_o = 0.934 F² 𝔟_o at the points
     evaluated, not 𝔟_Π ≤ 𝔟_o: Σ^Π is the whole face there if F ≤ 1.03, as it is when the program's factors are the
     text's up to (1 − HMAX)⁻¹ ≤ 1.002, which the records do not show. Where Σ^Π is the whole face, s_Π = ∂_γ^1 and the
     program's uniform scale 2^(−1/2) of C_(1,ϱ) bounds C_(1,ϱ)^Π from above, as its dgam is at least √2 ∂_γ^1 (SCOPE-D
     §4); at a point outside Σ^Π, C_(1,ϱ)^Π may exceed the program's by up to √2. The targets do not depend on it:
     C_(1,ϱ) enters the program only through the parts with ϱ (CPr, CSN, CSNt, CsrW, Csru and their variants, each
     linear in it), so only rt2 and rt3 of the ϱ route, and a factor √2 moves them by at most 0.151 decade; they are at
     least 1.048 decades above the target at level six (rt3 1.905 / 1.048 / 5.662 / 3.386 above, binding the route) and
     1.727 at level four (rt2 2.172 / 1.727 / 2.498 / 2.510 above; rt1, which does not carry C_(1,ϱ), binds the route),
     records."""))

# Comparison §4, the joint form of 𝔨_dir
R.append(("""     one parameter t; the joint largest eigenvalue of the quadratic form in (D̂Φ_T, (D̂Φ_(K_ab))) would be smaller by at
     most κ′/c relative (SCOPE-D §4, deduced there: at most 0.01 decade in C₁). Not drafted.""",
          """     one parameter t; the joint largest eigenvalue of the quadratic form in (D̂Φ_T, (D̂Φ_(K_ab))) is smaller. SCOPE-D §4
     deduced at most κ′/c relative for the sum form of its Cauchy–Schwarz bounds (at most 0.01 decade in C₁); that does
     not bound the joint form, which on random frames with κ′/c < 0.1 and M a multiple of the identity is down to 0.75
     𝔨_dir, and lower with M anisotropic (R-P-GRD24 §3). Not priced, not drafted."""))

for a, b in R:
    assert T.count(a) == 1, (T.count(a), a[:60])
    T = T.replace(a, b)
L = T.split("\n")
end1 = L.index("### Placement")
assert end1 == end0, (end0, end1)
open(out, "w", encoding="utf-8").write(T)
print("replacements", len(R), "; chapter text lines", end1, "; file lines", T.count("\n"))
