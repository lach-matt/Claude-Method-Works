`validate.py` runs every case at c_r = 1 and at c_r = 0.1 with `rule_over: "all"`, the evaluator's rule, and
compares. `validate_t5.py` does the same on the instrumented records with T5 formed (§4.6). Both runs are logged in
`validate.log` and `validate_t5.log`, and their results are in `validate_out.json` and `validate_t5_out.json`; the
tables below are formatted from those files by `mkreport.py`.

### 4.2 Result

In all four cases, at both c_r, H's rule row and same-floor row are the record's, and their pins equal the record's
pins to the last digit. At c_r = 1 the printed pins of P-APPC2 (1239–1242, and 1249–1250 for (2, D_A)) are the rule
row's in (1, D_A), (1, D*) and (2, D_A) and the same-floor row's in (2, D*), as P-APPC2 1359–1364 says. Every
continuous field H forms agrees with the record within 4 units in the last place of the record's doubles (an ulp of a
number between 16 and 32 is 3.6·10⁻¹⁵): at most 1.4·10⁻¹⁴ decades in a logarithm, 1.1·10⁻¹⁶ in 𝔵. The binding term
of ϱ is the same on every row. The differences are signed both ways, row by row, and are the evaluator's double
rounding in its logarithms and exponentials; H's numbers are enclosures at 320 bits, so none of the differences is
H's. Every pin clears its grid point by at least 5.3·10⁻⁴ decades (c_r = 1) and 8.1·10⁻⁴ (c_r = 0.1), so neither
the float rounding nor fl2's tolerance (F2) moves a pin here.

⟨TABLES⟩

### 4.3 Case by case

**(1, D_A)**, record 957e33e6, μ = 10⁻⁵. Rule row θ = 0.6875 with ϱ_t = 10^(−20.47), f = 10^(−20.62), as printed; the
data of that row are P-APPC2 1356–1358's (ϑ₁ = 0.005613, ϑ₂ = 0.03, s_b = 3·10⁻⁴, split 0.99, 𝔵^z = 0.2, r = 10⁻³),
and log₁₀ϱ − log₁₀f is 0.1497 at the bounds against the printed 0.150 (1365). The same-floor row is θ = 0.625,
(−20.27, −20.62). A1 holds at the rule row at the bounds and at the targets. Two of the seven rows, θ = 0.875 and 1,
fail the 𝔵 condition exactly (F1); neither is the rule row, so the admissible rule is the same row.

**(2, D*)**, record 69c73bb4, μ = 3·10⁻⁶. Rule row θ = 0.875, (−24.70, −24.70); same-floor row θ = 0.8125,
(−24.66, −24.70), which is the printed pair. H measures the θ = 0.8125 row 0.0343 decades looser in ϱ_t and 0.00163
decades stricter in f than the rule row, against P-APPC2 1362–1363's 0.034 and 0.0016; the gap ϱ − f of the printed
row is 0.0388 against 0.039; the printed data (θ = 0.8125, ϑ₁ = 0.001289, ϑ₂ = 0.03, s_b = 10⁻⁴, split 0.95,
𝔵^z = 0.8) are the row's. The rule row, the optimum, fails the 𝔵 condition at the record's 𝔰₁ by 9.5·10⁻¹⁸ (F1), so
H's default admissible rule takes θ = 0.8125, the printed row. With 𝔰₁ lowered just below the boundary the optimum
holds and its pins do not move (§4.5). Five of the seven rows fail the condition in the record's digits.

**(1, D*)**, record cd280b4c, μ = 10⁻⁶. Rule row and same-floor row θ = 0.75, (−27.53, −27.70), as printed, with the
printed data (ϑ₁ = 0.004297, ϑ₂ = 0.1, s_b = 10⁻³, split 0.95, 𝔵^z = 0.65); gap 0.1686 against 0.169. A1 holds. One
row, θ = 0.6875, fails the 𝔵 condition (F1).

**(2, D_A)**, record 78a135c4, μ = 3·10⁻⁵. Rule row and same-floor row θ = 0.75, (−19.41, −19.53), the pair P-APPC2
1249–1250 gives in the text, with data ϑ₁ = 0.001871, ϑ₂ = 0.01, s_b = 10⁻⁴, split 0.99, 𝔵^z = 0.25; gap 0.1207
against 0.121. A1 holds. Three rows, θ = 0.625, 0.875 and 1, fail the 𝔵 condition (F1).

**c_r = 0.1.** The records also carry the evaluator's rows with c_r = 0.1, a hypothetical in which the coefficient
𝒞_ϱε is a tenth of the text's. H reproduces them with `allow_cr`, and with the same exactness. A1, which uses the
text's 𝒞_ϱε, fails its 1/10 margin at the rule row's bounds in (1, D_A) and (2, D_A) (4AB ≤ 0.10037 at the bounds, against 1/10) and holds at the targets
in all four. The pins of the c_r = 0.1 rows are not targets of the text, and none is printed.

### 4.4 The rule over the admissible rows

H's default rule ranges over the admissible rows (§2.3); the evaluator's over all. On the records they differ in one
case only: (2, D*) at c_r = 1, where the admissible rule is the printed row θ = 0.8125 and the evaluator's is θ = 0.875
(F1). In the other three cases the rule row is admissible, and so is the same-floor row in all four.

### 4.5 Lowering 𝔰₁ to the 𝔵 condition (F1)

For each row that fails (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z in exact arithmetic, `validate.py` replaces 𝔰₁ by
`h.s1_choice(𝔵^z, K₃, s_b, c_*κ_m/2, 𝔰_θ^Ξ, 12)`, the largest 12-digit number under the three caps and under
8𝔵^z/(8𝔵^z + 5K₃), checked exactly, and reruns the row. The terms of the chain proportional to 𝔰₁ (ε_*, 𝔰₁/L_ϱ, and
η₀'s 𝔰₁/2 and 𝔰₁/L_η where T5 is formed) are re-formed. The constants formed with 𝔰₁ are kept at the larger 𝔰₁'s
values: 𝒞_ϱε is proportional to 𝔰₁, and 𝔨_♯ and (1 − 𝔰₁)⁻¹ rise with it, so these stay upper bounds (deduced from
their forms; not checked for every constant). The relative change of 𝔰₁ is at most 4.0·10⁻¹². In every case and at both c_r the repaired rows become admissible and no pin moves; the rule row and
the same-floor row are unchanged. In (2, D*) at c_r = 1 the evaluator's optimum θ = 0.875 then satisfies the 𝔵
condition with its pins (−24.70, −24.70) unchanged, and the same-floor row is still θ = 0.8125, the printed one. So F1
moves no figure of the records; it matters because a proved re-pin must take an 𝔰₁ that satisfies the text exactly,
which `s1_choice` gives.

### 4.6 T5 formed: the instrumented evaluator

The records carry η₀ but not R₀, r_M0 or L_η, so on them T5 is a round trip (§4.1). To test H's T5, `ev/levelM_wph.py`
is a copy of levelM_dz.py with one added statement after line 2593, which writes into each recorded row's field 29 the
inputs the chain at 2566–2586 used: lSF, lSM, lsupW, conv_s, cvr, Rrho, rMr, R0, rM0, eMc, lrs and les, and s1, eta0,
r, sp, c_r, ϑ₁ and ϑ₂. It changes no computed value. It was run with COMB27's environment for the XSC records
(`ev/chainH2.sh` on 2026-12-06 for (1, D_A) and (2, D*); `ev/chainH3.sh`, the same with VmHWM polled and a
2.5 GB cap, on 2026-12-11 for (1, D*) and (2, D_A)), from `S/wph`, writing only there. `validate_t5.py` first checks that every row of the instrumented
record equals the XSC record's, field for field (fields 0–28, and field 29 less the read-out), then builds cases with T5
"form" (R₀ = R0, r_M0 = rM0, s_η0 = exp(les)/4, R_ϱ = Rrho and r_Mϱ = rMr separately, the rest as named), every input
FLOAT, and compares η₀, the binding term of η₀, c_εMη₀ (f19), the three terms of ϱ, f, ϱ, the rule and same-floor rows
and the pins. Here f4 and f19 are independent tests, since η₀ is formed from its coefficients.

⟨T5⟩

### 4.8 Differences and findings

Every difference between H and the records is in §4.2's tables: signed, at most 4 units in the last place, and the
evaluator's float rounding. None moves a row or a pin. The findings are:

⟨FINDINGS⟩
