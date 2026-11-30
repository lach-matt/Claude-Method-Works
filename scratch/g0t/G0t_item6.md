## G0t.5 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4).
- **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at level 4), as in S-RULE §1 and §G0s.4.
- Figures are log₁₀ at the max-min optimum of each case. One tenth is the same figure minus 1.

**Level 4, P-GRD18's constants (thm:tl5-hfr4, υ per point by `min`, the last level-4 theorem):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point; median) | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−21.49** | **−21.38** | f, by 0.11 | **−22.49; −22.38** | 3 × 10⁻⁶ | 0.05 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.6 | 0.081; 0.069 | 𝔰_\* (closing 0.04 away) | ε (𝔯: −19.53; 𝔰_\*: −16.01) |
| **(2, D\*)** | **−25.54** | **−25.10** | f, by 0.44 | **−26.54; −26.10** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.1 | 0.182; 0.132 | 𝔰_\* (closing 0.00 away) | ε (−21.13; −17.61) |
| **(1, D\*)** | **−28.38** | **−28.17** | f, by 0.21 | **−29.38; −29.17** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.6 | 0.296; 0.103 | 𝔰_\* (closing 0.36 away) | ε (−24.95; −19.52) |
| (2, D_A) | −20.45 | −20.40 | f, by 0.05 | −21.45; −21.40 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−17.6 | 0.121; 0.064 | the closing (𝔰_\* 0.30 away) | ε (−18.16; −14.90) |
| (G0s, round 16: f; ϱ) | (−21.65; −21.51 / −25.66; −25.22 / −28.49; −28.28 / −20.60; −20.55, in this order) | | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1, the 𝔯 budget 10⁻³ and 𝔤₁ at 𝔰_♭ = 10⁻⁴.

**Level 6, P-GRD18 (thm:tl5-hfr), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point; median) | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.32** | **−24.58** | f, by 3.74 | **−29.32; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 1 | 0.999; 10^−21.6 | 1/7; 1/7 | 𝔰_\* (closing 3.28 away) | 𝔰_\*'s ϱ term (−21.67; −23.01) |
| **(2, D\*)** | **−32.82** | **−27.50** | f, by 5.33 | **−33.82; −28.50** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 4.4 × 10⁻⁴; 0.01 | 10⁻⁴; 1 | 0.999; 10^−24.2 | 0.182; 0.155 | 𝔰_\* (4.43) | 𝔰_\* (−23.32; −24.64) |
| **(1, D\*)** | **−37.06** | **−30.01** | f, by 7.05 | **−38.06; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.999; 10^−25.0 | 0.296; 0.155 | 𝔰_\* (4.91) | 𝔰_\* (−27.94; −26.48) |
| (2, D_A) | −26.31 | −23.30 | f, by 3.00 | −27.31; −24.30 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 1 | 0.999; 10^−20.7 | 1/7; 1/7 | 𝔰_\* (2.65) | 𝔰_\* (−19.45; −22.30) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **f is the stricter in every case at both levels**, as in G0s.
  - At level 4 by 0.05–0.44 only, because the split of ε (0.95) balances the two.
  - At level 6 by 3.0–7.1 decades. ϱ does not move at level 6: the parts with ϱ and η₀ are kept.
- **f rises by the headline gains; ϱ rises by +0.13 / +0.12 / +0.11 / +0.15 at level 4.** The split is the same and ϱ is
  ε's, so ϱ follows leps, the margin of 𝔰_\* and the closing.
- **At level 4 the pair can be traded along the split** (deduced, from the rule's formulas at the optimum's other
  parameters). f moves by log₁₀(sp/0.95) and ϱ by log₁₀((1 − sp)/0.05), until 𝔯's or 𝔰_\*'s bound on ϱ takes over:

| split sp (f; ϱ) | 0.99 | 0.95 (the optimum) | 0.8 | 0.5 |
|---|---|---|---|---|
| (1, D_A) | −21.47; −22.08 | −21.49; −21.38 | −21.56; −20.78 | −21.77; −20.38 |
| (2, D\*) | −25.52; −25.80 | −25.54; −25.10 | −25.62; −24.50 | −25.82; −24.10 |
| (1, D\*) | −28.36; −28.87 | −28.38; −28.17 | −28.45; −27.57 | −28.66; −27.17 |
| (2, D_A) | −20.43; −21.10 | −20.45; −20.40 | −20.52; −19.80 | −20.73; −19.40 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy 1.0 decade of ϱ for 0.28 of f
  (sp = 0.5), as in G0s. 𝔯's bound on ϱ is 1.8–4.0 decades away and does not bind before sp = 0.5.
- At level 6, ϱ is set by 𝔰_\*'s ϱ term, so the split does not move it; f falls by log₁₀(sp/0.999).
