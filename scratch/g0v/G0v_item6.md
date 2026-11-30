## G0v.5 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4); **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at
  level 4), as in S-RULE §1 and §G0u.5. Figures are log₁₀ at the max-min optimum of each case (the headline run `FKC_w5`).
  One tenth is the same figure minus 1.

**Level 4, P-GRD20's constants (thm:tl5-hfj4: one family per face for each order of step, L per face, the face density, 𝔫 by
the rule w = ½, 𝔲₁ by G0u's rule on the bracket with 𝔨₂^j, υ per point by G0t's rule `min`):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.96** | **−20.82** | f, by 0.14 | **−21.96; −21.82** | 10⁻⁵ | 0.06 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−17.1 | 𝔰_\* (closing 0.09 away) | ε (𝔯: −18.56; 𝔰_\*: −15.35) |
| **(2, D\*)** | **−24.95** | **−25.01** | **ϱ, by 0.06** | **−25.95; −26.01** | 10⁻⁵ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.7; 10^−17.6 | 𝔰_\* (closing 0.40 away) | ε (−22.18; −17.75) |
| the same, split grid refined (`FKC_w5sp`, computed) | −24.970 | −24.967 | balanced | −25.97; −25.97 | 10⁻⁵ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.67; 10^−17.6 | 𝔰_\* | ε |
| **(1, D\*)** | **−28.16** | **−28.10** | f, by 0.06 | **−29.16; −29.10** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 0.01; ⅞ | 0.95; 10^−19.2 | 𝔰_\* (closing 0.90 away) | ε (−24.96; −19.52) |
| (2, D_A) | −19.74 | −19.70 | f, by 0.05 | −20.74; −20.70 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−16.7 | the closing (𝔰_\* 0.11 away) | ε (−17.62; −14.90) |
| (G0u, P-GRD19: f; ϱ) | (−21.37; −21.26 / −25.46; −25.02 / −28.29; −28.09 / −20.34; −20.29, in this order) | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1 and the 𝔯 budget 10⁻³. The optimum moves from G0u's at seed 1 D_A
(μ 3 × 10⁻⁶ → 10⁻⁵, x 0.05 → 0.06), at seed 1 D\* (𝔰_♭ 10⁻⁴ → 0.01; with 𝔰_♭ = 0.03 and 0.0625 on the grid the optimum and
target are the same, `FKC_sb3`, `FKC_sb6`) and at seed 2 D\* (μ 3 × 10⁻⁶ → 10⁻⁵, x 0.14 → 0.10, θ ⅞ → 1, split 0.95 → 0.7).

**Level 6, P-GRD20 (thm:tl5-hfj), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | split; η₀ | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.01** | **−24.58** | f, by 3.43 | **−29.01; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.999; 10^−21.6 | 𝔰_\* (closing 3.89 away) | 𝔰_\*'s ϱ term (−21.35; −22.22) |
| **(2, D\*)** | **−32.35** | **−27.44** | f, by 4.91 | **−33.35; −28.44** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 0.999; 10^−24.2 | 𝔰_\* (5.38) | 𝔰_\* (−22.84; −23.79) |
| **(1, D\*)** | **−36.85** | **−30.01** | f, by 6.84 | **−37.85; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.999; 10^−25.0 | 𝔰_\* (6.00) | 𝔰_\* (−27.74; −25.41) |
| (2, D_A) | −25.76 | −23.26 | f, by 2.50 | −26.76; −24.26 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.999; 10^−20.7 | 𝔰_\* (3.10) | 𝔰_\* (−18.90; −21.57) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1; μ, x, 𝔰₁^v, ϑ₁, ϑ₂ and 𝔰_♭ are G0u's.

- **At level 4 f is the stricter in three cases, by 0.05–0.14, and ϱ in one**: at seed 2 D\* the optimum moves to the split 0.7,
  where ϱ = −25.009 sets the target and f = −24.951 (as the writer found, −25.012 / −24.954, record). That is the split grid:
  at the optimum's other parameters f moves by log₁₀(sp/0.7) and ϱ by log₁₀((1 − sp)/0.3) (deduced), so they balance at
  sp ≈ 0.67, at −24.969 (deduced); the run with a refined split grid gives sp = 0.67, f −24.970, ϱ −24.967, target −24.970
  (+0.039 on the headline, +0.487 on G0u; computed). G0u's own seed 2 D\* would gain about +0.014 from the same refinement
  (f 0.44 below ϱ there, balance at sp ≈ 0.98; deduced). Both are refinements of the split's grid, not of the constants.
- **At level 4 ϱ moves by +0.44 / +0.01 / −0.01 / +0.59** (the order of the table: (1, D_A), (2, D\*), (1, D\*), (2, D_A)) against
  f's +0.41 / +0.51 / +0.13 / +0.59. ϱ is ε's, which follows the margin of 𝔰_\* and the closing: in D_A it rises with f at the
  same split 0.95; at seed 2 D\* the split moves to 0.7, which holds ϱ where it was while f rises; at seed 1 D\* the optimum
  takes 𝔰_♭ = 0.01, at which the coefficient of ϱ in ε is larger (its c^ρ terms grow with 𝔰_♭; deduced), so f gains 0.13 and ϱ
  none.
- **At level 6 ϱ hardly moves** (−24.58 / −27.44 / −30.01 / −23.26 against G0u's −24.58 / −27.50 / −30.01 / −23.30, in the order of
  the table): it is set by 𝔰_\*'s ϱ term, and although C_(1,ϱ)^j's supremum falls by 0.00–0.14 with the weight along the curves
  (computed, the `onef` records), that term moves by at most 0.06.
- **The split trade at level 4** (deduced, from the rule's formulas at the optimum's other parameters, as in §G0u.5):

| split sp (f; ϱ) | 0.99 | 0.95 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|
| (1, D_A) | −20.95; −21.52 | −20.96; −20.82 (the optimum) | −21.04; −20.22 | −21.10; −20.05 | −21.24; −19.82 |
| (2, D\*) | −24.80; −26.49 | −24.82; −25.79 | −24.89; −25.18 | −24.95; −25.01 (the optimum) | −25.10; −24.79 |
| (1, D\*) | −28.15; −28.80 | −28.16; −28.10 (the optimum) | −28.24; −27.50 | −28.30; −27.32 | −28.44; −27.10 |
| (2, D_A) | −19.73; −20.39 | −19.74; −19.70 (the optimum) | −19.82; −19.09 | −19.88; −18.92 | −20.02; −18.70 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy about 1.0 decade of ϱ for 0.28 of f
  (sp 0.95 → 0.5) at seed 1 D_A, seed 2 D_A and seed 1 D\*, and 0.22 of ϱ for 0.15 of f at seed 2 D\* (0.7 → 0.5), as in G0u. 𝔯's bound on ϱ is
  2.1–3.1 decades away and 𝔰_\*'s 4.8–8.6, so neither binds before sp = 0.5.
- At level 6, ϱ is set by 𝔰_\*'s ϱ term, so the split does not move it; f falls by log₁₀(sp/0.999).
