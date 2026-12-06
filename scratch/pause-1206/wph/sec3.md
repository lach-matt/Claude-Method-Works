`h_selftest.py` runs 46 checks in ten groups and exits 1 if any fails; `h.py selftest` calls it. The float reference
it compares against, `ref_row`, is a literal transcription of levelM_dz.py 2566–2586 in floats, written separately
from `h.py`. The last run passed all 46 (⟨ST_CPU⟩ CPU-seconds, `selftest.log`). The first run of this version failed one
check, the planted inadmissible row, because the planted row was not the evaluator's rule row: it halved 𝒞_f only, and
in the test row ϱ is the smaller of f and ϱ, so min(f, ϱ) tied and the first row won. The planted row now halves every
coefficient of f and of ϱ. The test was wrong, not H; the run-1 log is kept in `run1/`.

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
- element targets on two synthetic elements: lower bounds within 10⁻¹⁰ of the float formulas.

Not tested by a selftest: the exponential at arguments outside the element targets' range (H uses it nowhere else),
and the policy overrides other than the defaults.
