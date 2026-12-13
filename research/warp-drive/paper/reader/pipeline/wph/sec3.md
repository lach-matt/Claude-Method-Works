`h_selftest.py` runs ⟨NCHK⟩ checks in fourteen groups and exits 1 if any fails; `h.py selftest` calls it. The float
reference it compares against, `ref_row`, is a literal transcription of levelM_dz.py 2566–2586 in floats, written
separately from `h.py`. The last run passed all ⟨NCHK⟩ (⟨ST_CPU⟩ CPU-seconds, `selftest.log`).

One earlier run failed, and three faults of H were found later; all are recorded. On 2026-12-06 one check failed, the planted inadmissible
row: the planted row halved 𝒞_f only, and in the test row ϱ is the smaller of f and ϱ, so min(f, ϱ) tied and the first
row won. The planted row now halves every coefficient of f and of ϱ. The test was wrong, not H; that log is kept in
`run1/`. On 2026-12-11 three faults of H itself were found while reading the code to add checks, and fixed before
the run reported here:
- ϱ's label was the weakest of ϱ's and f's inputs, so a FLOAT 𝒞_f, which enters f alone, made ϱ FLOAT as well. That
  is conservative, but it is not "the weakest of its inputs". ϱ now carries its own inputs' label (group 8, two new
  checks).
- ε_* was formed with the factor 4 written in, so an override of the policy's share of 𝔰₁ for W·Y would have been
  ignored silently. It is now formed from `share_Y`, with the same value at the default (group 14).
- The repair of F1 lowered 𝔰₁ by a factor 1 − 2⁻²⁰⁰ below the boundary. It now uses the exact generator
  `s1_choice` (§2.7, group 11).

The negative controls, each of which must be caught:

| planted fault | how it is planted | caught by | size |
|---|---|---|---|
| a rounding direction inverted | `FLIP['round_down_dir']` makes the downward rounding of `_rnd` round up | the containment of the primitives: the rounding of 3.3·10⁻²¹ and of 1/3, and e^7.4, each fall outside their enclosures | 3 violations |
| the same, in the chain | the same switch, with the chain run at 24 bits | the containment of ε_cl and ε_* against a 60-digit decimal reference | the interval comes out empty (lower end above upper end) |
| a dropped term: S_M | `drop='S_M'` removes S_M from S_F + S_M | the chain against `ref_row` | 0.419 decades |
| a dropped term: c_εM η₀ | `drop='c_epsM'` removes it from the denominator of ϱ's first term (with 𝒞_ϱε and c_εM set so that the term carries half) | the same | 0.301 decades |
| a dropped term: r_M0 | `drop='r_M0'` removes it from η₀'s second term | the same | 0.339 decades |
| a wrong row | `run_case(..., wrong_row=k)` reports row k, the row after the rule row, as the rule row | `check_rule`, an independent check that no row has a larger min(f, ϱ) and no earlier row an equal one | caught |
| an inadmissible row with the largest min(f, ϱ) | a row with 𝔵^z = 0.1, below (5/8)𝔰₁K₃/(1 − 𝔰₁) ≈ 0.19998, and every coefficient of f and ϱ halved | the admissible rule takes row 0, the evaluator's rule (`rule_over: "all"`) row 1 | excluded |
| no admissible row | the same row alone | `run_case` refuses the case | refused |
| the closing broken | S_F × 20 and × 400 at the rule row's targets | A1: `closing_margin` false, and `closing` false | both caught |
| 𝔰₁ above its cap; 𝔵^z below 𝔵 | 𝔰₁ = 3.1·10⁻⁴ > s_b; 𝔵^z = 0.1 | `chk_s1_cap`, `chk_s1_x` | both caught |
| bad input | a missing quantity (W); c_r = 0.1 without `allow_cr`; an interval given for 𝔰₁ | the schema | each refused, with the reason |
| the evaluator's float 𝔰₁ | (2, D*)'s optimum row as recorded (𝔰₁ = 5.012312746917208·10⁻⁵, 𝔵 = 0.45, K₃ = 14363.906…) | the exact check of (5/8)𝔰₁K₃/(1 − 𝔰₁) ≤ 𝔵^z | fails by 9.5·10⁻¹⁸ (F1) |
| an 𝔰₁ one unit too large | `s1_choice`'s result plus one unit in its last digit, at 6 and 12 digits | the same exact check, or a cap | caught at both |
| a provisional pin one step too high | H's own pin of f, or of ϱ_t, plus 0.01 | `targets.provisional` | not met, each |
| the blocked run keeping the last of equal rows | `FLIP['blocked_last_of_ties']`, on two equal rows | comparison with `run_case` | row 1 against row 0, caught |

The positive checks:
- the rounding primitives contain their arguments (Fractions near 10⁻²¹, 10¹², −10⁻⁷ and 1/3 + 2⁻⁴⁰⁰; 1/3; a product
  and sum; e^7.4);
- the chain at 24 bits contains the 60-digit decimal reference for ε_cl and ε_*, strictly (smallest gap 2.3·10⁻²³);
- √2 to 2⁻³⁰⁰; 10^(n/100) for n = −2062, −2470, 0, 1, 1999, exact when 100 divides n and otherwise a bracket whose ends
  floor to n − 1 and n; ⌊100 log₁₀⌋ exact at 10⁻²⁰ and one part in 10³⁰ below it;
- R-PREFLIGHT's fl2 against the exact floor at a value 5·10⁻¹² decades below the grid point −20.62: fl2 gives −20.62,
  the exact floor −20.63 (F2);
- the chain against `ref_row`, with each of η₀'s three terms binding in turn (𝔰₁/2, the 𝔯 budget, 𝔰₁/L_η) and with
  each of ϱ's three terms binding in turn: f, ϱ, η₀ and log₁₀(ε_cl/ε_*) agree to 8.9·10⁻¹⁵ decades, and the binding
  term is the same;
- the rule row on four rows is the float evaluator's first row of largest min(f, ϱ); the same-floor row is the row of
  largest ϱ at the rule row's pin of f; on a sweep over r × sp (2 × 8, two base rows, 32 rows) H's rule picks the
  float evaluator's row;
- A1 at the rule row: at the bounds 4AB ≤ 1/10, 𝔰_*^ℵ < 𝔰₁ and η₀ < 𝔰₁; at the targets all seven holds; 4AB and the
  display 87:11989 enclose the same number (their enclosures overlap);
- labels: all PROVED gives PROVED; one MIXED, FLOAT or STUB coefficient of ϱ makes ϱ that label and leaves f PROVED; a
  FLOAT K₃, which enters no number, leaves the numbers PROVED and makes the targets FLOAT;
- one-sided bounds ({"hi": U}, {"lo": 0, "hi": U}, {"lo": L}) give the same budgets as point values;
- element targets on two synthetic elements: lower bounds within 10⁻¹⁰ of the float formulas;
- `s1_choice` at 6 and 12 digits satisfies both conditions on 𝔰₁ exactly and is the largest such number, the chain's
  interval checks pass at it, and at 12 digits it lies within 10⁻¹¹ (relative) below the evaluator's 𝔰₁;
- the output carries the picked row's choices as exact rationals;
- provisional pins equal to H's own are met;
- `run_blocked` equals `run_case` (rule row, same-floor row, both rules, pins) on the 32-row sweep and on the case with
  an inadmissible row, under both settings of `rule_over`, with blocks of 1, 5 and 1,000 rows;
- policy overrides take effect: `share_Y` = 1/4 halves ε_*, `closing` = 1/20 halves ε_cl, and `divisor` = 100 gives
  the bounds divided by 100 exactly.

Not tested by a selftest: the exponential at arguments outside the element targets' range (H uses it nowhere else),
and overrides of the other policy keys (the shares of 𝔰₁ for ϱ and η₀, the halves of r, η₀ ≤ 𝔰₁/2, δ^Ξ as a number).
