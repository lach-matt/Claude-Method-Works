1. **H is built (§2).** `h.py` (stdlib only) forms, for each candidate row:
   - the chain C3, T5, C4: ε_cl, ε_*, ε̄, f, η₀ with its three terms, ϱ with its three terms, and ϱ_t = ϱ/10;
   - A1 at the bounds and at the targets: η_ℵ, A_ℵ, B_ℵ, 4A_ℵB_ℵ and the display 87:11989, Y_ℵ, 𝔰_*^ℵ[Y_ℵ], seven
     holds in all;
   - the two conditions on 𝔰₁, the rule row and the same-floor row;
   - the exact pins ⌊100 log₁₀(bound/10)⌋/100, and the element targets f_ij and ϱ_ij.

   Every quantity is an interval of exact rationals rounded outward at 320 bits, or an exact rational budget. Every input
   carries a label, and every output the weakest of its inputs' labels. The input is one JSON per case (schema WPH/1,
   §2.3), and the output carries the picked row's choices exactly. Two tools for the proved run come with it (§2.7):
   `s1_choice`, an exact 𝔰₁ that satisfies the text by construction, and `run_blocked`, which streams a whole grid.
2. **Transcribed (§1)** from chapter 87 (md5 134adfed) and P-APPC2 (443c510e), with line numbers. The text has no names
   for the chain's coefficients; §1.2 identifies each one as a coefficient of a constant the text defines.
3. **Selftests (§3): ⟨NCHK⟩ checks, all passing.** Among them are the brief's three negative controls:
   - a planted inversion of a rounding direction (caught twice);
   - three dropped terms (0.30 to 0.42 decades off the evaluator, each caught);
   - a wrong row (caught by an independent check).

   Further controls cover an inadmissible row, the evaluator's own float 𝔰₁, an 𝔰₁ one unit too large, broken
   closings, bad input, provisional pins one step too high and a planted tie fault in the blocked run. Three faults of
   H found on 2026-12-11 were fixed before this run (§3).
4. **Validation (§4), on COMB27's float inputs.** In all four cases and at both c_r, H reproduces exactly:
   - the record's rule row, its same-floor row and all four pins;
   - P-APPC2's printed pins: the rule row's in three cases, and the same-floor row's in (2, D*).

   Every continuous field agrees within 4 units in the last place of the record's doubles (1.4·10⁻¹⁴ decades at most).
   ⟨T5SUM⟩
5. **Findings (§4.8).**
   - F1: the evaluator's 𝔰₁ misses the text's 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ on rows it keeps, the (2, D*) optimum
     among them. It moves no pin, and H's admissible rule then picks the printed (2, D*) row.
   - F2: R-PREFLIGHT's fl2 can round a target up by 10⁻¹¹ decades. It acts on no pin here.
   - F3: P-APPC2 does not state the budget split on which its targets depend.
   - F4: SCOPE-R's M5 wording.
   - F5: a remark on strictness.
   - F6: W's normalisation. WPF's interim report left the evaluator's factor qm_ out of W; H reproduces the records only
     with it in, and without it f's pin would move by 1.25 to 1.64 decades. WPF's revision of 2026-12-11 corrects the
     reading, so W now carries C_(E,0)(𝔶) as the evaluator's does. S_F and S_M must be formed with the same 𝔶.
   - **What WPF's W does to the margins (§4.7, FLOAT).** At the (1, D_A) rule row, WPF's W with PORT-B's proved
     letter-free parts (+0.6314 decades over the record) lowers both targets by 0.618 decades, to (−21.09, −21.24),
     because in D_A the closing binds by only 0.011 decades. The text's W on stub letters (+0.0499) already misses the
     printed pins by 0.036 decades. A1 holds at the lowered targets. At these inputs the printed (1, D_A) pins are not
     met; holding them would need the proved letters to lower W by more than 0.6 decades.
6. **Costs (§5).** H takes about 0.0024 CPU-seconds a row, so a proved re-pin on the candidate rows takes seconds per
   case. A whole grid (195,300 rows a case) is about 8 CPU-minutes a case, streamed in a few rows of memory.
7. **Left (§6).**
   - The proved inputs (§2.6, the table of what H needs), with W, S_F and S_M in one normalisation (F6).
   - The conditions H does not form: hypothesis (b), δ_w ≤ δ^Ξ, the data's η₀, and the certificates.
