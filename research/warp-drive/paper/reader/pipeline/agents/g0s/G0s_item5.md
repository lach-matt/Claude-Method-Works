
## G0s.4 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4).
- **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at level 4), as in S-RULE §1.
- Figures are log₁₀ at the max-min optimum of each case. One tenth is the same figure minus 1.

**Level 4, round 16's constants (thm:tl5-hfk, the last level-4 theorem):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−21.65** | **−21.51** | f, by 0.14 | **−22.65; −22.51** | 10⁻⁵ | 0.06 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.0 | the closing (𝔰_\* 0.21 away) | ε (𝔯: −18.99; 𝔰_\*: −15.35) |
| **(2, D\*)** | **−25.66** | **−25.22** | f, by 0.44 | **−26.66; −26.22** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.0 | 𝔰_\* (closing 0.01 away) | ε (−21.12; −17.61) |
| **(1, D\*)** | **−28.49** | **−28.28** | f, by 0.21 | **−29.49; −29.28** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.6 | 𝔰_\* (closing 0.37 away) | ε (−24.95; −19.52) |
| (2, D_A) | −20.60 | −20.55 | f, by 0.05 | −21.60; −21.55 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−17.6 | the closing (𝔰_\* 0.29 away) | ε (−18.16; −14.90) |

All four at level 4 take route (𝔰) (route (𝔯) is N ≥ 6), the weights 𝔶 at s = 1, the 𝔯 budget 10⁻³ and 𝔤₁ at
𝔰_♭ = 10⁻⁴.

**Level 6, P-GRD17 (thm:tl5-hfn), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (𝔯; ε) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.46** | **−24.58** | f, by 3.89 | **−29.46; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 1 | 0.999; 10^−21.6 | 𝔰_\* (closing 3.28 away) | 𝔰_\*'s ϱ term (−23.01; −21.81) |
| **(2, D\*)** | **−32.94** | **−27.50** | f, by 5.45 | **−33.94; −28.50** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 4.4 × 10⁻⁴; 0.01 | 10⁻⁴; 1 | 0.999; 10^−24.2 | 𝔰_\* (4.44) | 𝔰_\* (−24.64; −23.44) |
| **(1, D\*)** | **−37.14** | **−30.01** | f, by 7.13 | **−38.14; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.999; 10^−25.0 | 𝔰_\* (4.91) | 𝔰_\* (−26.48; −28.03) |
| (2, D_A) | −26.45 | −23.30 | f, by 3.15 | −27.45; −24.30 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 1 | 0.999; 10^−20.7 | 𝔰_\* (2.65) | 𝔰_\* (−22.30; −19.59) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **f is the stricter in every case at both levels.**
  - At level 4 it is stricter by 0.05–0.44 only, because the split of ε (0.95) balances the two.
  - At level 6 it is stricter by 3.2–7.1 decades.
  - This reverses S-RULE §1's record, where ϱ was binding (G0g's targets, f −30.2 / −28.5 / −36.9 / −33.4 and ϱ −32.4 /
    −30.9 / −39.6 / −36.9 in the order s1 D_A, s2 D_A, s1 D\*, s2 D\*). Those were set on far weaker constants.
- **At level 4 the pair can be traded along the split** (deduced, from the rule's formulas at the optimum's other
  parameters). f moves by log₁₀(sp/0.95) and ϱ by log₁₀((1 − sp)/0.05), until 𝔯's or 𝔰_\*'s bound on ϱ takes over:

| split sp (f; ϱ) | 0.99 | 0.95 (the optimum) | 0.8 | 0.5 |
|---|---|---|---|---|
| (1, D_A) | −21.63; −22.21 | −21.65; −21.51 | −21.73; −20.91 | −21.93; −20.51 |
| (2, D\*) | −25.64; −25.92 | −25.66; −25.22 | −25.74; −24.62 | −25.94; −24.22 |
| (1, D\*) | −28.47; −28.98 | −28.49; −28.28 | −28.56; −27.68 | −28.76; −27.28 |
| (2, D_A) | −20.58; −21.25 | −20.60; −20.55 | −20.67; −19.95 | −20.88; −19.55 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy 1.0 decade of ϱ for 0.28 of f
  (sp = 0.5). Every split is admissible; the max-min pair is only the balanced one.
- At level 6 ϱ is set by 𝔰_\*'s ϱ term, not by ε, so the split does not move it. f falls by log₁₀(sp/0.999).
