# G0b: the D\* decision with a careful level-3 count, and seed 2

This follows G0.md (same directory) and uses its notation and section numbers. Report only: nothing in the repository was
edited or committed. Every number carries one of three labels:
- **computed**: floating point, mine; scripts under `scratchpad/g0/`;
- **deduced**: an argument given here;
- **record**: G0, S-H123 or chapter 87, cited.

The grid is 48 × 37 × 15 (G0 used 64 × 49 × 21). Level 0 agrees with G0 to 0.2 decades at every u\* (computed).

## G0b.1 Decision, restated

| | seed 1 | seed 2 |
|---|---|---|
| **D\* = [−10, −1.1] × [½, 7/2]**: log₁₀F₃²G | **28.05: in between** (G0: 32.66) | **22.33: GO** |
| floor without cross-level terms | 20.17 | 15.28 |
| log₁₀M₁ (single), log₁₀M_w (weighted) | 28.65, 17.99 | 22.93, 15.27 |
| **D_A = [−10, −2] × [½, 7/2]**: log₁₀F₃²G | **17.62: GO** (G0: 20.55) | **16.10: GO** |
| log₁₀M₁, log₁₀M_w | 18.22, 12.63 | 16.70, 11.76 |
| u\* where F₃²G crosses 10^{25} | **≈ −1.17** (G0: −1.38) | not crossed for u\* ≤ −1.1 |

**What was found.**
- The careful count lowers seed 1's D\* figure by 4.6 decades.
  - Exact commutator maps and the computed ∇π^E, ∇²π^E bring the same-level term from 20.04 to 16.50.
  - With the cross-level terms they bring the full figure from 32.66 to 28.05.
- The remaining cross-level surcharge (7.9 decades) is now mostly the polynomial factor μ^{−3/2} of the level weights
  (6.0 decades at μ = 10⁻⁴). Only 1.9 decades of it is exponential.
- Changing the angular commutation fields can target only the orbit–leaf block of π^E. Removing that block entirely
  would lower the same-level term by at most 0.02–0.7 decades (a computed diagnostic). The obvious co-moving
  alternative is 3× worse (§G0b.2).

**Residual needed** (computed from M; conversion ε ≈ 2.5 × 10² f under the μ-weights, §G0b.6; Ξ < 1 needs
f < 10^{−(log₁₀M + 2.9)}; precision tiers as in S-H123 §4: double-double 10⁻¹⁶–10⁻²⁰, quad-double 10⁻³⁰–10⁻³⁵).

| target | single domain (Ξ₁ < 1) | weighted (Ξ_w < 1) |
|---|---|---|
| seed 1, D\* | f < 10^{−31.5}: **quad-double, upper end** (10⁻³⁵ gives Ξ₁ ≈ 10^{−3.5}) | f < 10^{−20.9}: **quad-double** (10⁻²⁰ gives Ξ_w ≈ 8; 10⁻³⁰ gives 10^{−9.1}) |
| seed 1, D_A | f < 10^{−21.1}: quad-double | f < 10^{−15.5}: **double-double** (10⁻²⁰ gives 10^{−4.5}) |
| seed 2, D\* | f < 10^{−25.8}: quad-double | f < 10^{−18.2}: **double-double at its upper end** (10⁻²⁰ gives 10^{−1.8}) |
| seed 2, D_A | f < 10^{−19.6}: double-double at its upper end | f < 10^{−14.6}: double-double |

**Recommendation.**
- **Seed 2: GO for D\*.** With the weighted norm (G0 §8) a double-double approximant at f ≈ 10⁻²⁰ closes, with margin
  10^{−1.8}. Quad-double gives margin 10^{−11.8}.
- **Seed 1:** D\* stays in the intermediate band by the gate's rule, 3 decades above the GO line. With the weighted
  norm it needs a quad-double approximant (f ≲ 10⁻²²). The GO line is crossed at u\* ≈ −1.17.
  - A seed-1 target of u\* = −1.2 (F₃²G = 10^{23.4}, log₁₀M_w = 15.8, f < 10^{−18.7}) is reachable in double-double
    with the weighted norm.
- **D_A: GO at both seeds,** in double-double with the weighted norm.

**What would still move seed 1's D\*** (not done; §G0b.7): an interpolation (Gagliardo–Nirenberg) bound for |∇²h|_∞
using levels 2 and 3, which halves the μ^{−3/2} cost (≈ −3 decades, deduced), and a re-optimised weight family at
level 3.
