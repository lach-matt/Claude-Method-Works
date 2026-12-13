"""R-WPE-K: write the fixed copy of WPE-K.md.  Every replacement must match the stated number of times, or nothing is written.
usage: python3 -I mkfixed.py SRC DST"""
import sys

E = []  # (old, new, count)


def r(old, new, n=1):
    E.append((old, new, n))


# m3: floors
r("What is proved is (a) that the tests used here imply what they are said to imply and (b) the floors of §4.4. The floors\n"
  "are themselves values of float LPs.",
  "What is proved is (a) that the tests used here imply what they are said to imply and (b) the implications behind the\n"
  "floors of §4.4 (Props. 5 and 6). The floor values themselves are optima of float LPs (FLOAT), not proved bounds.")
# m2: strip, summary
r("  - Through WPE's evaluator they move f and ϱ by **+0.057** decades against B0. R1c depth 2 moved them by −0.195 and\n"
  "    −0.320.",
  "  - Through WPE's evaluator they move f and ϱ by **+0.057** decades against B0. R1c depth 2 moved them by −0.195 and\n"
  "    −0.320. At D_A the deltas against B0 include the strip [u_N, u*], which V0's φ covers and B0's does not: about\n"
  "    0.035 decades at (1, D_A) and 0.025 at (2, D_A) (estimated; R-WPE m3, §7).")
# m5: split, summary
r("  - The inner polygons cost 3.0 % of Φ at every resolution: uniform depth 1, depth 2 and pointwise.\n"
  "  - The uniform cover costs the rest: +9.3 % at depth 1 and +3.4 % at depth 2.\n",
  "  - On a fixed cover the inner polygons cost 3.0 % of Φ against the exact cell optimum, at every resolution: uniform\n"
  "    depth 1, depth 2 and pointwise.\n"
  "  - The exact optimum on the uniform cover is +9.3 % over R1 at depth 1 and +3.4 % at depth 2. R1 is itself an\n"
  "    inner-polygon solution at the nodes, so these are the cover's cost net of R1's own polygon loss; if that loss is the\n"
  "    3.0 % measured at every other resolution (it was not measured at the nodes), R1c's whole excess over R1, 12.6 % and\n"
  "    6.5 %, is the uniform cover's (estimated).\n")
# M1: V0c (2, D*), summary
r("    (2, D_A), (1, D*) and (2, D*), and +0.133, +0.529 and +0.331 against R1c depth 2.\n",
  "    (2, D_A), (1, D*) and (2, D*), and +0.133, +0.529 and +0.331 against R1c depth 2.\n"
  "  - At (2, D*) the scale used, 1.0272, is short: V0's cubic-in-v sup there is 1.0272047, and V0 × 1.0272 has cubic-in-v\n"
  "    sup 1.0000046 at one lattice point (R-WPE-K). The scale that passes all four is 1.02721 (cubic-in-v 0.99999, bicubic\n"
  "    0.99719). It lowers f and ϱ by about 5 × 10⁻⁵ decades (estimated): +0.1721 against B0, +0.3307 against R1c depth 2.\n")
# n12, m7: budget, summary
r("  The tightest cell allows δ = 1.000 % or ε = 0.990 % in all four cases, and half the cells allow over 2 %. A uniform\n"
  "  relative widening of every input's upper end by 0.199 % is enough.",
  "  The tightest cell allows δ = 1.000 % or ε = 0.990 % in all four cases (both are the 1 % margin itself), and half the\n"
  "  cells allow over 2 %. With Ē unchanged, a uniform relative widening of every input's upper end by 0.199 % is enough\n"
  "  (§8: this uses that 𝔅's negative diagonal entries never share an entry of 𝔐̄ with a coupling term).")
# m4: summary
r("    stub, keep a pass under refinement, and give the floors.",
  "    stub, keep a pass under refinement (for nested enclosures, such as the stub's), and give the floors (as\n"
  "    implications; the floor values are float LP optima).")
# n13: table caption
r("**Per case (FLOAT; the four models are R-WPE's, on a 4 × 4 lattice per grid rectangle; \"R1c d2\" is WPE's R1c at depth\n2).**",
  "**Per case (FLOAT; the four models are R-WPE's, on a 4 × 4 lattice per grid rectangle, which at D_A stops at the last u\nnode, not at u*; \"R1c d2\" is WPE's R1c at depth 2).**")
# M1: table
r("| V0 = V~kc on its own cover (V0c = × 1.0272) |",
  "| V0 = V~kc on its own cover (V0c = × 1.0272; × 1.02721 needed, §5) |")
r("−5.46 %; +0.1722 / +0.3307 |",
  "−5.46 %; +0.1722 / +0.3307 at × 1.0272 (× 1.02721: ≈ +0.1721 / +0.3307, estimated) |")
# m5, n5: §2
r("This is the scale gap between chords and tangents at slopes 10^0.4 apart: on the model set xy ≥ 1 a pair may need up to\n"
  "2.7 % to move from one to the other (computed, §3). The rest of R1c's cost is the uniform cover: 9.3 % at depth 1 and\n"
  "3.4 % at depth 2, which K1 and K2 pay and V0 does not.",
  "This is of the size of the gap between chords and tangents at slopes 10^0.4 apart: on the model set xy ≥ 1 a pair may\n"
  "need up to 2.7 % to reach K from either (computed, §3); the measured 3.0 % is larger, so the model does not account for\n"
  "all of it. K1 and K2 are +9.3 % and +3.4 % over R1, which V0 does not pay. R1 is itself an inner-polygon solution at the\n"
  "nodes, so those figures are the uniform cover's cost net of R1's own polygon loss; if that loss is ≈ 3 %, as at every\n"
  "resolution measured, R1c's whole excess over R1 (12.6 % and 6.5 %) is the cover's (estimated).")
# n2
r("  their four corner values, and that is the stub's cell enclosure.",
  "  their four corner values, and that is the stub's cell enclosure (computed in float and widened by two outward ulp\n"
  "  steps, which absorb the rounding of the interpolation).")
# n1
r("(`chk_inputs.py`, computed; the minima are 0, 1.15 × 10⁻⁹, 1.6 × 10⁻¹¹, 0.177, 3.2 × 10⁻¹², 0, 0)",
  "(`chk_inputs.py`, computed; the minima over the four grids are 0, 2.7 × 10⁻¹¹,\n  1.6 × 10⁻¹¹, 0.177, 3.2 × 10⁻¹², 0, 0)")
# n3
r("The same argument with D scaled by s gives λ(s · rates) = λ/s exactly, which the V0x rows of §4.2 and §8 show.",
  "The same argument with D scaled by s gives λ(s · rates) = λ/s, exactly up to the rounding of αs and βs (within 10⁻¹³,\n"
  "measured by R-WPE-K); the V0x rows of §4.2 and §8 show it. \"The scaling remark\" below means this sentence.")
# n4
r("satisfies the cut with equality. So the cut supports K_ℓ at the ray point.",
  "satisfies the cut with equality. So the cut supports K_ℓ at the ray point when that point lies in the orthant. For\n"
  "t > 1/κ or t < κ′ (five of the 21 slopes at each end) the ray point untilts to A < 0 or B < 0; the cut is still valid,\n"
  "but it does not touch K_ℓ there.")
# n5
r("- so a pair may need scaling by up to 2.7 % to move from one to the other (computed).",
  "- so a pair may need scaling by up to 2.7 % to reach K from either, and 5.4 % to move from one to the other (computed).")
# n6
r("passes R2 on every cell of 𝒞 has Φ_o(u_N) + Φ_i(v*) ≥ the value of LP_cut(𝒞).",
  "passes R2 on every cell of 𝒞 has Φ_o(u_N) + Φ_i(v*) ≥ the value of LP_cut(𝒞). Here Φ_o(u_N) is the integral of a_o from\n"
  "−10 to the last u node u_N (at D_A it leaves out the strip [u_N, u*]), Φ_i(v*) that of a_i from 1/2 to v*, and Φ in this\n"
  "report is their sum.")
# n7
r("all 26,713 cells, with 0 disagreements against the Collatz–Wielandt certificate. 184.5 CPU-s with Cholesky.",
  "all 26,713 cells, with 0 disagreements against the Collatz–Wielandt certificate. 89.6 CPU-s with Cholesky (184.5 for\n"
  "  the whole job, with the uniform covers and the lattice below).")
r("The margin scales exactly, as it must,\n  since λ is 1/s for rates × s.",
  "The margin scales as it must (to 10⁻¹³),\n  since λ is 1/s for rates × s (the scaling remark after Lemma 3).")
# n8
r("- So every knots-c rate that passes R2 on any cover has Φ ≥ 18.059 (FLOAT LP). V0 is 3.02 % above that.",
  "- So every knots-c rate for the B0 pair (ϑ₁, ϑ₂) that passes R2 on any cover has Φ ≥ 18.059 (FLOAT LP, at the 7,109 V\n"
  "  points). V0 is 3.02 % above that.")
# n9
r("the 3.0 % between V0 and the floor is reachable only with covers far larger than any WP-D can supply. No evaluator run\n"
  "was spent on VK.",
  "the 3.0 % between V0 and the floor was not reached with 150,000 cells; a middle way is untried (§11.3). No evaluator run\n"
  "was spent on VK.")
# n10
r("2–3 % above the multilinear one between v-nodes, at the last u-column.",
  "2–3 % above the multilinear one between v-nodes: the worst point at the last u-column, the next ones at v = 2.1956,\n"
  "u from −3.06 to −2.85.")
# M1: §5 table row
r("| V0c (sup 1 under all four models) | V0 × 1.0121: Φ 37.0548 (+1.21 % over R1, −6.17 % vs R1c d2) | V0 × 1.0272: Φ 27.2607 (+2.04 % over R1, −5.46 % vs R1c d2) |",
  "| V0c (sup ≤ 1 under all four models) | V0 × 1.0121: Φ 37.0548 (+1.21 % over R1, −6.17 % vs R1c d2) | V0 × 1.0272: Φ 27.2607 (+2.04 % over R1, −5.46 % vs R1c d2); its cubic-in-v sup is 1.0000046 at one point, so × 1.02721 is needed (Φ 27.2610) |")
# m6
r("At (1, D*) V0 needs cells down to depth 9 near u* = −1.1. That is where the evaluator's last u-column ends and where R1's\n"
  "binding constraints read. So WP-D's enclosures must be fine there.",
  "At (1, D*) V0 needs cells down to depth 9, all in u ∈ [−1.15526, −1.15456], v ∈ [2.2944, 2.3029]: inside the grid\n"
  "rectangle [−1.16229, −1.14844] × [2.26047, 2.38823], nine u-nodes before u* = −1.1, where τ₁ crosses the a_o knot\n"
  "−1.13690579 and where the cubic excursion sits. So WP-D's enclosures must be fine there.")
# M1: §5 text
r("  −0.1468 against V0 (208.0 CPU-s).",
  "  −0.1468 against V0 (208.0 CPU-s). This scale leaves the cubic-in-v sup at 1.0000046 (one lattice point); at × 1.02721,\n"
  "  which passes, f and ϱ are about 5 × 10⁻⁵ decades lower (estimated): +0.1721 against B0 and +0.3307 against R1c depth\n"
  "  2.")
# n3
r("case where it is needed. V0c's cells pass with max λ = V0's max / s, by Lemma 3.",
  "case where it is needed. V0c's cells pass with max λ = V0's max / s, by the scaling remark after Lemma 3.")
# n14, n15
r("estimate\", with an environment switch `G0H_KAP`.",
  "estimate\", with an environment switch `G0H_KAP`. The comment overstates the text, which pins no value (R-WPE m4), and\n"
  "`G0H_KAP` sets κ and κ′ together.")
# n19 (kappa slack)
r("1. **Rates are κ-specific.** Rates built at κ = 1/100 lose their node slack when κ moves either way: R1c depth 2 reaches\n"
  "   node λ 1.004 at 1/400 and 1.185 at 1/25. A rate must be rebuilt at the κ it is used with. `cand.py`'s `^kap` switch\n"
  "   and `ratetest.set_kappa` do that.",
  "1. **Rates are κ-specific.** Rates built at κ = κ′ = 1/100 lose their node slack when κ = κ′ moves either way: R1c\n"
  "   depth 2 reaches node λ 1.004 at 1/400 and 1.185 at 1/25. Raising κ′ alone to 1/4 instead gives the three fixed rates\n"
  "   more node slack (0.948, 0.952, 0.950), though R1c depth 2 still fails 12 depth-1 cells. A rate must be rebuilt at the\n"
  "   κ it is used with. `cand.py`'s `^kap` switch and `ratetest.set_kappa` do that.")
r("  - Rates built at κ = 1/100 lose their slack when κ moves either way (R1c depth 2: node λ 1.004 at 1/400, 1.185 at\n"
  "    1/25).",
  "  - Rates built at κ = κ′ = 1/100 lose their slack when κ = κ′ moves either way (R1c depth 2: node λ 1.004 at 1/400,\n"
  "    1.185 at 1/25); raising κ′ alone gives them more.")
# m1
r("pair stayed the B0 record's:\n"
  "- (1, D_A): ϑ 0.6875, vt2 0.03;\n"
  "- (2, D_A): ϑ 0.75, vt2 0.01;\n"
  "- (1, D*): ϑ 0.75, vt2 0.1;\n"
  "- (2, D*): ϑ 0.875, vt2 0.03.",
  "pair stayed the B0 record's:\n"
  "- (1, D_A): ϑ₁ 0.005613, ϑ₂ 0.03;\n"
  "- (2, D_A): ϑ₁ 0.001871, ϑ₂ 0.01;\n"
  "- (1, D*): ϑ₁ 0.004297, ϑ₂ 0.1;\n"
  "- (2, D*): ϑ₁ 0.001289, ϑ₂ 0.03.\n\n"
  "The case line of `chainR.sh` fixes θ (0.6875, 0.75, 0.75, 0.875), ϑ₂, SB and the split list, so what the evaluator chose\n"
  "was ϑ₁, between the φ file's two pairs (ϑ₁, ϑ₂) and (ϑ₂, ϑ₂), and x.")
# m2: §7
r("x stayed at B0's value (0.2, 0.25, 0.65, 0.45). At D_A, R1c depth 2 had raised it to 0.25 and 0.3.",
  "x stayed at B0's value (0.2, 0.25, 0.65, 0.45). At D_A, R1c depth 2 had raised it to 0.25 and 0.3.\n\n"
  "At D_A every run with a φ file reads Φ_o at τ₁ clamped to u*, so it includes the strip [u_N, u*]: 0.0228 × a_o(u_N) =\n"
  "0.171 for V0 at (1, D_A) and 0.122 at (2, D_A). B0's f and ϱ omit it (R-WPE m3). The deltas against B0 at D_A are\n"
  "therefore net of about 0.035 and 0.025 decades of strip cost (estimated from the margin costs below); against R1c depth\n"
  "2, whose φ carries the same strip, they are like for like.")
# n3: §8 table
r("— (V0's pass implies it, Lemma 3 with s)", "— (V0's pass implies it, by the scaling remark after Lemma 3)", 2)
# n11
r("cells) and depth 2 (3,603, 3,126, 4,787 and 4,615 cells), as Prop. 5 requires of any rate of its Φ.",
  "cells) and depth 2 (3,603, 3,126, 4,787 and 4,615 cells). Prop. 5 requires this at (1, D_A) depth 1; elsewhere it is\n"
  "  measured, since no knots-c floor was computed at depth 2 or in the other cases.")
# m7
r("   - So a uniform relative widening δ_in of the 43 input upper ends is enough when (1 + δ_in)⁵ ≤ 1.01, that is\n"
  "     δ_in ≤ 0.199 %. The rates feel the m = 0 couplings and 𝔅 most (WPE §5.3), so this uniform figure is pessimistic.",
  "   - So a uniform relative widening δ_in of the 43 input upper ends, with Ē unchanged, is enough when\n"
  "     (1 + δ_in)⁵ ≤ 1.01, that is δ_in ≤ 0.199 %. This needs every entry of 𝔐̄ to be a sum of terms of one sign, and it\n"
  "     is: the couplings enter only the rows 4j and 4j + 1, where 𝔅's diagonal is positive (minimum 6.2 × 10⁻⁴ on all four\n"
  "     grids), and 𝔅's negative diagonal entries are the third and fourth. Measured at (1, D*) by R-WPE-K: widening every\n"
  "     input's upper end by 0.199 % gives max λ 0.99624 on V0x's cover. The rates feel the m = 0 couplings and 𝔅 most\n"
  "     (WPE §5.3), so this uniform figure is pessimistic.")
# m4
r("   Coarser cells cannot be used. Finer ones can (Lemma 3).",
  "   Coarser cells cannot be used. Finer ones can (Lemma 3) when WP-D's enclosure of a child lies inside its parent's:\n"
  "   Lemma 3 is proved for nested enclosures such as the stub's, and an enclosure computed afresh on a child has to be\n"
  "   intersected with the parent's to inherit the pass.")
r("   interpolants, V0c is the rate to use, on the same cover.",
  "   interpolants, V0c is the rate to use, on the same cover. V0c has no slack left under the cubic models, so the width of\n"
  "   WP-D's enclosures there would need a further margin (0.03 to 0.08 decades per 1 %, by §7's margin costs).")
r("3. If a cell fails, split it (Lemma 3: a pass is kept under refinement, so the earlier passes stand).",
  "3. If a cell fails, split it. The other cells' passes stand, and a passing cell keeps its pass under refinement when the\n"
  "   children's enclosures are intersected with the parent's (Lemma 3).")
r("- **V0x**'s max λ is 1/1.01 to the print, as Lemma 3 with s requires.",
  "- **V0x**'s max λ is 1/1.01 to the print, as the scaling remark after Lemma 3 requires.")
# n18
r("(5.3 CPU-s); logs `out/t_wpek_final_{full,kelley,wpd}.log`.",
  "(5.3 CPU-s); logs `out/t_wpek_final_{full,kelley,wpd}.log`.\n\n"
  "Not covered by the selftests: Lemmas 2 and 3 directly (R-WPE-K checked Lemma 3 in float on 15,563 children of V0's\n"
  "(1, D_A) cover), the sliver split of `r2cover.kids`, the strip cells, the vertex set's τ₁-knot and knot–knot crossings,\n"
  "`mkphi.py` and `kap.py`. The `wpd` group re-implements the budget rather than calling `wpd.py`; its checks hold by\n"
  "Weyl's inequality and, for the controls, by Perron–Frobenius on pieces with 𝔐̄ ≥ 0.")
# n17
r("- one `r1ca.py` run at (1, D_A), which I stopped before it finished, so its CPU time was never written;",
  "- one `r1ca.py` run at (1, D_A), which I stopped before it finished, so its CPU time was never written (a stopped\n"
  "  `cand.py` run, `cand_1A_a`, rc −15 after 224.2 CPU-s, is logged and counted in the pointwise group);")
# n15
r("5. **κ.** Rates rebuilt at another κ and the evaluator run with `G0H_KAP` at that κ would price κ end to end.",
  "5. **κ.** Rates rebuilt at another κ and the evaluator run with `G0H_KAP` at that κ would price κ end to end, for\n"
  "   κ = κ′ (`G0H_KAP` sets both; a mixed pair needs a change to `levelM_wpe.py`).")
# m6
r("9. **The depth at (1, D*).** V0's cover reaches depth 9 near u* = −1.1, where the evaluator's last u-column ends. WP-D's\n"
  "   enclosures have to be computed on cells that small there, or V0 replaced near u* by a rate with more slack.",
  "9. **The depth at (1, D*).** V0's cover reaches depth 9 at u ≈ −1.155, v ≈ 2.29–2.30, nine u-nodes before u* = −1.1,\n"
  "   where the cubic excursion also sits. WP-D's enclosures have to be computed on cells that small there, or V0 replaced\n"
  "   there by a rate with more slack.")
# header note
r("# WPE-K: rates for package E that hold between the nodes at less φ than R1c\n",
  "# WPE-K: rates for package E that hold between the nodes at less φ than R1c\n\n"
  "*Fixed copy by R-WPE-K, 2026-12-11: the fixes of `S/reader/reviews/R-WPE-K.md` applied to `notes/reports/WPE-K.md`\n"
  "(md5 6c584e14); nothing else is changed.*\n")


def main(src, dst):
    t = open(src, encoding='utf-8').read()
    bad = []
    for old, new, n in E:
        c = t.count(old)
        if c != n:
            bad.append((c, n, old[:70]))
    if bad:
        for b in bad:
            print('MISMATCH count %d expected %d: %r' % b)
        sys.exit(1)
    for old, new, n in E:
        t = t.replace(old, new)
    open(dst, 'w', encoding='utf-8').write(t)
    print('%d replacements written to %s' % (len(E), dst))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
