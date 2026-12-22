1. **H is built.** `h.py` (stdlib only) forms, for each candidate row, the chain C3, T5, C4 (ε_cl, ε_*, ε̄, f, η₀ with
   its three terms, ϱ with its three terms, ϱ_t = ϱ/10), A1 at the bounds and at the targets (η_ℵ, A_ℵ, B_ℵ, 4A_ℵB_ℵ
   and the display 87:11989, Y_ℵ, 𝔰_*^ℵ[Y_ℵ], seven holds), the two conditions on 𝔰₁, the rule row, the same-floor
   row, the exact pins ⌊100 log₁₀(bound/10)⌋/100, and the element targets f_ij, ϱ_ij. Every quantity is an interval of
   exact rationals rounded outward at 320 bits, or an exact rational budget; every input carries a label and every
   output the weakest of its inputs'. Input is one JSON per case (schema WPH/1, §2.3).
2. **Transcribed** from chapter 87 (md5 134adfed) and P-APPC2 (443c510e) with line numbers (§1). The chain's
   coefficients have no names in the text; §1.2 identifies each as a coefficient of a constant the text defines.
3. **Selftests**: 46 checks, all pass, among them the three negative controls the brief asks for: a planted inversion
   of a rounding direction (caught twice), three dropped terms (0.30 to 0.42 decades off the evaluator, caught), and a
   wrong row (caught by an independent check), besides an inadmissible row, broken closings and bad input.
4. **Validation**: on COMB27's float inputs H reproduces, in all four cases and at both c_r, the record's rule row,
   its same-floor row and all four pins exactly, and P-APPC2's printed pins (the rule row's in three cases, the
   same-floor row's in (2, D*)). Every continuous field agrees within 4 units in the last place of the record's
   doubles (1.4·10⁻¹⁴ decades at most). ⟨SUMT5⟩
5. **Findings**: F1, the evaluator's 𝔰₁ misses the text's 𝔵 condition by 10⁻¹⁸ to 10⁻¹⁶ on rows it keeps, among them
   the (2, D*) optimum; it moves no pin, and with it H's admissible rule picks the printed (2, D*) row. F2, R-PREFLIGHT's
   fl2 can round a target up by 10⁻¹¹ decades; it acts on no pin here. F3, P-APPC2 does not state the budget split its
   targets depend on. F4, SCOPE-R's M5 wording, and its line numbers lag the chapter. F5, a remark on strictness.
6. **Costs**: H takes about 0.004 CPU-seconds a row; a proved re-pin on the candidate rows is seconds per case. A
   whole grid (195,300 rows a case) is about 13 CPU-minutes a case but needs a block merge that is not written.
7. **Left**: the proved inputs (§2.6), an exact 𝔰₁ for each 𝔵^z, the block merge if a whole grid is wanted, and the
   conditions H does not form (hypothesis (b), δ_w ≤ δ^Ξ, the data's η₀, the certificates).
