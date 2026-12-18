All scratch work is in the session scratchpad, directory pub1 (scripts and outputs); nothing of it is cited by the texts.

- **The polynomials.** The table 64·10¹⁸P_l = Σ π_k(κ)ι^k of sec:tab-a-sextic equals 64·10¹⁸ det(hN_l(ι)) of eq:s14-nl at
  (v, e, h) = (1/2, 1/102400, 10⁻⁶) identically in κ, and P_0 + (ι − 2)C = 0 with 102400·10¹²C the cubic eq:is-c-int
  (symbolic expansion).
- **The roots.** All roots of C and of P_l, l ≤ 1100, at 80 digits: 3301 of real part above 19/10; 2629 in (2, 3),
  1269 real and 1360 non-real, all at l ≤ 999, as V-I11 and R-V-I11 found; the least real part above 3 is 3.000672 at
  l = 816 (besides the vector roots, the least 3 + 4.99998·10⁻⁶ at l = 2).
- **The enclosures, exactly.** Every row of both tables was certified in integer and Gaussian-rational arithmetic: the
  1269 sign changes of 10¹²⁶𝒫_l (10⁶³𝒫_0) at r, r + 10⁻²¹; for the 680 discs the inequality of lem:is-disc with
  M = 7·10²¹ (the largest majorant Σ k(k − 1)|π_k|6^(k−2) over l ≤ 815 is 6.826·10²¹), the ratio of its two sides
  being at most 0.097; and |a| + |b| + 10⁻²¹ < 6. ι_* was enclosed to 10⁻²⁴ by the same sign test.
- **The least excesses, exactly.** For each row the reduction of lem:is-reduction was run on the interval for y with
  the bounds of lem:is-offsets (b) (and ε₀ checked against them): n⁺, n⁻ and every p_n are determined in every row,
  n⁺ − n⁻ ≤ 2, the minimiser is unique with a margin in every row (its upper bound below the others' lower bounds). The
  least is 1.6747722570·10⁻¹⁷ (lower bound, row l = 390), the next 1.1076143078·10⁻¹⁵ (l = 23), then 1.3074·10⁻¹⁵
  (l = 417); 56 elements lie in (3, 3 + 1.6416·10⁻¹⁴] and 1144 in (3, 3 + 4.2·10⁻¹³], R-V-I11's figures.
- **An independent re-check from the printed tables.** A second routine parsed the two tables as they stand in the
  merged chapter 96 and redid every per-row check from the printed numbers only (sign changes, disc inequality, the
  reduction with the printed (p, q) and m), the row pattern of lem:is-z3 (c), any two entries r more than 5.09·10⁻⁷
  apart, the column b increasing by more than 2·10⁻²¹, the sums S₁ < 1207.93630800, S₂ < 793.55925810 and
  Σ_(non-real) y² > 150.70791670, the least r, the largest r + 10⁻²¹ and a + 10⁻²¹, the least a, the one-offset
  excesses of cor:is-flat and the sums 3,623,813,354 and 1,227,124,256 of n⁺ + 1. All pass.
- **Every other number in the texts** (the majorant bounds for π₂, π₃, π₄ and 𝒫_l″, the vector root, a(x) − 3 at
  l = 816, the bounds for ι_B and ι_P beyond, μ_Z from the printed bounds, N_Λ < 909,507,124,095,312.22, N_Λ >
  1.85753·10¹⁴, the numbers of cor:is-lower, Δβ_0 = 1.6713522747·10⁻¹⁷ exactly, ε′_0 = 4·10⁻²², μ♭_Z) was rechecked in
  exact rational arithmetic.
- **Placement.** Every old text occurs exactly once in its file as whole lines; the fourteen blocks are disjoint. All
  were applied to a scratch copy of chapters/: lint.py --chapters 0 hits (4675 labels, ten new); assemble.py in that
  scratch tree 0 problems; lint.py --paper on the scratch PAPER.md 0 hits, no line over 121 characters after the
  labels resolve. No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|"; labels are lowercase. assemble.py
  was not run in the real directory.
- **Step 4 numbers** (section 2.2) are a 60-digit numerical scan at nine values of h, used by no text.
