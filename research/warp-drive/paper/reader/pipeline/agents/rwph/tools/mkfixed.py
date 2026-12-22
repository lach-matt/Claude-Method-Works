#!/usr/bin/env python3
"""R-WPH: the fixed copy of WPH.md. Every change is an exact replacement, asserted unique, and marked ⟦R-WPH: …⟧
or carries such a note. Usage: mkfixed.py IN OUT"""
import sys
s = open(sys.argv[1]).read()
E = []
def rep(old, new):
    n = s.count(old)
    assert n == 1, (n, old[:80])
    E.append((old, new))
# 0. a header line naming the fixed copy
rep("Inputs read:\n",
    "⟦R-WPH: this is the reader's fixed copy (review `S/reader/reviews/R-WPH.md`). Each change is marked ⟦R-WPH: …⟧; no\n"
    "figure of H's computation is changed, only statements about the comparison, the cause of F1, the WPF files, the\n"
    "selftests' coverage and the costs.⟧\n\nInputs read:\n")
# 1. WPF commit and md5s
rep("`notes/reports/WPF.md` was added (md5 3aeb1e5c, WPF's interim report, at 573e1a34) and then revised (958e18bf, at\n9b0a8735, with (1, D_A) complete),",
    "`notes/reports/WPF.md` was added (md5 3aeb1e5c, WPF's interim report, at 3b3afd60 ⟦R-WPH: not 573e1a34, a STATUS\ncommit at which the file is unchanged⟧) and then revised (958e18bf, at 9b0a8735, with (1, D_A) complete) ⟦R-WPH: the\ncoordinator's record names the scratch copies of the same two texts, `S/reader/reports/WPF.interim1.md` (bf5932cc) and\n`WPF.interim2.md` = `WPF.md` (3e81208d); each pair is the same text with different line breaks. Every WPF line number\nbelow is of the repository file, 3aeb1e5c for the interim report and 958e18bf, the file now committed, for the\nrevision; against bf5932cc or 3e81208d the numbers point elsewhere⟧,")
# 2. summary item 4
rep("   Every continuous field agrees within 4 units in the last place of the record's doubles (1.4·10⁻¹⁴ decades at most).",
    "   Every continuous field agrees with the record to 1.4·10⁻¹⁴ decades as `validate.py` compares, and to 1.07·10⁻¹⁴\n"
    "   (3 units in the last place of a double between 16 and 32) when the comparison's own logarithm is taken to 60\n"
    "   digits ⟦R-WPH: corrected; see §4.2⟧.")
# 3. summary item 6
rep("A whole grid (195,300 rows a case) is about 8 CPU-minutes a case, streamed in a few rows of memory.",
    "A whole grid (195,300 rows a case) is about 8 CPU-minutes a case, streamed with one row kept per distinct pin of f\n"
    "   (tens of MB) ⟦R-WPH: not \"a few rows\"; see §5⟧.")
# 4. §1.4 the source of F1
rep("𝔵 = the least grid point at least xa − 10⁻¹⁵. That tolerance is the source of finding F1 (§4.8).",
    "𝔵 = the least grid point at least xa − 10⁻¹⁵. ⟦R-WPH: corrected.⟧ The source of finding F1 (§4.8) is the float 𝔰₁\n"
    "(levelM_dz.py 2498): on every row that fails, the double x/(0.625K₃ + x) lies above the exact value. On 15 of the 18\n"
    "such rows the float xa (2507) then exceeds the grid point by up to 2.2·10⁻¹⁶ and the tolerance at 2513 admits it; on\n"
    "the other 3 ((2, D*) c_r = 1 θ = 1; (1, D*) θ = 0.6875 at both c_r) the float xa equals the grid point and no\n"
    "tolerance is used.")
# 5. §4.1 independence of f1
rep("- f1 (log₁₀ f) and f15 (rt1, the term with ε̄, 𝒞_ϱε and c_εMη₀);",
    "- f1 (log₁₀ f) and f15 (rt1, the term with ε̄, 𝒞_ϱε and c_εMη₀) ⟦R-WPH: where the closing binds (both D_A cases),\n"
    "  f = sp·ε_cl/𝒞_f and 𝒞_f is rebuilt from f20, so f1 = f20 + log₁₀(2sp) and tests only sp and which term binds; f1\n"
    "  is an independent test of ε_* in D*⟧;")
# 6. §4.2 the differences
rep("Every\ncontinuous field H forms agrees with the record within 4 units in the last place of the record's doubles (an ulp of a\nnumber between 16 and 32 is 3.6·10⁻¹⁵): at most 1.4·10⁻¹⁴ decades in a logarithm, 1.1·10⁻¹⁶ in 𝔵. The binding term\nof ϱ is the same on every row. The differences are signed both ways, row by row, and are the evaluator's double\nrounding in its logarithms and exponentials; H's numbers are enclosures at 320 bits, so none of the differences is\nH's. Every pin clears its grid point by at least 5.3·10⁻⁴ decades (c_r = 1) and 8.1·10⁻⁴ (c_r = 0.1), so neither\nthe float rounding nor fl2's tolerance (F2) moves a pin here.",
    "Every\ncontinuous field H forms agrees with the record to at most 1.4·10⁻¹⁴ decades in a logarithm and 1.1·10⁻¹⁶ in 𝔵, as\n"
    "`validate.py` compares. The binding term of ϱ is the same on every row. ⟦R-WPH: corrected.⟧ `validate.py` takes\n"
    "log₁₀ of H's lower ends as log₁₀(numerator) − log₁₀(denominator) in doubles (h.py 668–670), which errs by up to\n"
    "1.39·10⁻¹⁴ on these rows, the size of the differences themselves. With that logarithm taken to 60 digits and rounded\n"
    "once (`S/rwph/code_fix/wph/validate.py`), the largest difference is 1.07·10⁻¹⁴ (f0, f1, f2, f15: 3 units in the last\n"
    "place of a double between 16 and 32), f12 4.2·10⁻¹⁵, f16, f17 and f20 3.6·10⁻¹⁵, and every row, pin and verdict is\n"
    "unchanged. Those residuals are the evaluator's double rounding; H's numbers are enclosures at 320 bits. f12, the\n"
    "difference of two logarithms near 20, sits near zero in some rows (−0.049 at (1, D_A) θ = 0.625), so a residual there\n"
    "is many units in the last place of its own value. The rule-row and same-floor pins clear their grid points by at\n"
    "least 5.29·10⁻⁴ decades (c_r = 1) and 8.08·10⁻⁴ (c_r = 0.1), and every row's pins by at least 1.5·10⁻⁴, so neither\n"
    "the float rounding nor fl2's tolerance (F2) moves a pin here.")
# 7. §3 coverage
rep("Not tested by a selftest: the exponential at arguments outside the element targets' range (H uses it nowhere else),\nand overrides of the other policy keys (the shares of 𝔰₁ for ϱ and η₀, the halves of r, η₀ ≤ 𝔰₁/2, δ^Ξ as a number).",
    "Not tested by a selftest: the exponential at arguments outside the element targets' range (H uses it nowhere else),\nand overrides of the other policy keys (the shares of 𝔰₁ for ϱ and η₀, the halves of r, η₀ ≤ 𝔰₁/2, δ^Ξ as a number).\n"
    "⟦R-WPH: also not tested, though the code does each correctly on reading: (i) e^7.4 is compared to 10⁻¹⁵ relative, so\n"
    "the series' remainder bound 2·term·t and the directed squarings are not tested at their own precision (the reader's\n"
    "`S/rwph/tools/expcheck.py` checks exp_bounds and pow10_bounds against a 250-digit reference at 19 points: every\n"
    "enclosure contains it); (ii) the checks of 1/3 and of a product and sum, and two of the four values given to\n"
    "`_rnd` (2/7·10¹³ and −5/11·10⁻⁷), take its exact branch (denominator within 64 bits, numerator within 320), so they\n"
    "exercise no rounding; (iii) nothing plants a budget taken at the upper end in place of the lower, which the\n"
    "float-tolerance comparisons would not see.⟧")
# 8. §4.7 qm_ lines
rep("YQ's factor for the row's 𝔶-scale (levelM_dz.py 808–813, 830–835,\n2557)",
    "YQ's factor for the row's 𝔶-scale (levelM_dz.py 806–813\n⟦R-WPH: CSH is at 806⟧, 830–835, 2557)")
rep("WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552)",
    "WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552 of\nthat file; ⟦R-WPH: the coordinator's bf5932cc is the scratch copy of the same text, where these lines are others⟧)")
# 9. §4.7 consequence for the production (FLOAT)
rep("(with the +0.0499 applied to every row as if uniform, the rule moves to θ = 0.625 and the pins become\n−20.27 / −20.63).",
    "(with the +0.0499 applied to every row as if uniform, the rule moves to θ = 0.625 and the pins become\n−20.27 / −20.63).\n\n"
    "⟦R-WPH, FLOAT: what the lowered ϱ pin does to the production's margin (PREFLIGHT §8). The element targets are\n"
    "ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) with 𝒢^ϱ_ij formed with 1 in place of μ on the element's chart (P-APPC2 1216–1222), so they\n"
    "move one for one with the pin: 0.62 decades here, the pin's fall. From the present pin, element (2,1)'s margin over\n"
    "the expected B₃ ≈ 1.2·10⁻²⁴ goes from 1.26 to 0.64 (PREFLIGHT's line for −21.09), 0.37 after R-PHI-C's allowance of\n"
    "up to 0.27. PREFLIGHT's 0.78 is at RC7cr's rule row (θ 0.75, 𝔵 0.17, ϱ_t −20.94121, the text's faces and C7's\n"
    "changes), a leaf where W was not measured; if the same 0.618 passed there, the pin would be −21.56 and the margin\n"
    "0.17 (0.15 if the whole 0.6314 passed), and with the allowance −0.10 to −0.12: the expected own part would then\n"
    "exceed ϱ_21. The p = 52 floor keeps about one decade (1.86 → 1.25, 0.98 with the allowance).⟧")
# 10. §4.8 opening
rep("Every difference between H and the records is in §4.2's tables: signed, at most 4 units in the last place, and the\nevaluator's float rounding.",
    "Every difference between H and the records is in §4.2's tables: signed, at most 1.4·10⁻¹⁴ decades as compared\n"
    "and 1.07·10⁻¹⁴ when the comparison is exact, and then the evaluator's float rounding ⟦R-WPH: corrected;\n§4.2⟧.")
# 11. F1 row
rep("It forms 𝔰₁ = 𝔵/(0.625K₃ + 𝔵) in floats and then accepts the least grid 𝔵 at least xa − 10⁻¹⁵ (levelM_dz.py 2513).",
    "It forms 𝔰₁ = 𝔵/(0.625K₃ + 𝔵) in floats (levelM_dz.py 2498), above the exact value on every such row, and then\n"
    "accepts the least grid 𝔵 at least xa − 10⁻¹⁵ (2513); ⟦R-WPH: the tolerance admits the grid point on 15 of the 18 rows\n"
    "at both c_r; on 3 the float xa (2507) equals it⟧.")
# 12. F2 row
rep("It does not act here: every pin clears its grid point by at least 5.3·10⁻⁴ decades.",
    "It does not act here: every rule-row and same-floor pin clears its grid point by at least 5.29·10⁻⁴ decades, and\n"
    "every row's by 1.5·10⁻⁴ ⟦R-WPH: \"5.3·10⁻⁴\" was the measured 5.290·10⁻⁴ rounded up⟧.")
# 13. F6 row lines
rep("q_r = (C2(RK(r), 𝔶₀, 𝔶₁)/C2(RK(r), 1, 1))^(1/2) (808–813)",
    "q_r = (C2(RK(r), 𝔶₀, 𝔶₁)/C2(RK(r), 1, 1))^(1/2) (806–813)")
rep("WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552; bf5932cc in S/reader/reports)",
    "WPF's interim report (repository md5 3aeb1e5c, lines 61, 134–135, 552 of that file; its scratch copy, bf5932cc in\nS/reader/reports, has the same text on other lines ⟦R-WPH⟧)")
rep("as 𝔰₁/L_ϱ and 𝔰₁/L_η (2575–2577)", "as 𝔰₁/L_ϱ and 𝔰₁/L_η (2576 and 2574 ⟦R-WPH: not 2575–2577⟧)")
rep("WPF's revision (958e18bf, lines 29–30, 64–65, 138–140, 557–559, §4.1a 599–610)",
    "WPF's revision (958e18bf, the file now committed, lines 29–30, 64–65, 138–140, 557–559, §4.1a 599–610; ⟦R-WPH: the\ncoordinator's 3e81208d is its scratch copy, same text on other lines⟧)")
# 14. §5 cost table and memory
rep("At 128 bits the rule row and both pins are the same as at 320 bits in both cases.",
    "⟦R-WPH: `cost.log` of that run has 0.0026 s/row for (2, D*) and 0.0020 at 128 bits in both cases; the reader's rerun\n"
    "gave 0.0025 and 0.0025, and 0.0019 and 0.0017 at 128 bits (load noise; the estimates below stand).⟧\n\n"
    "At 128 bits the rule row and both pins are the same as at 320 bits in both cases.")
rep("`run_case` would hold about 36 kB a row, some 7 GB (estimated from the 25 MB peak for 2 × 210 rows, less the\n  interpreter); `run_blocked` (§2.7) holds a few rows, so the memory is the interpreter's.",
    "`run_case` would hold about 16 kB a row, some 3.0 GB, above the 2.5 GB limit ⟦R-WPH: measured with tracemalloc on\n"
    "  210 rows (16.2 kB a row retained); the 36 kB and 7 GB came from a peak that holds three result lists⟧; `run_blocked`\n"
    "  (§2.7) keeps the rule row and one row per distinct pin of f under each setting of `rule_over` ⟦R-WPH: 53 and 98 of\n"
    "  210 rows in the two cases measured; on a grid at most about 200 rows a decade of f's spread, tens of MB⟧.")
for old, new in E:
    i = s.index(old); ls = s.rfind('\n', 0, i) + 1
    if s[ls] == '|':                       # a table row: no line break may enter it
        new = new.replace('\n', ' ')
    s = s.replace(old, new)
open(sys.argv[2], 'w').write(s)
print('applied', len(E), 'replacements')
