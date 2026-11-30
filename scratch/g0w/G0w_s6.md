
## G0w.2 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4); **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at
  level 4), as in S-RULE §1 and §G0v.5. Figures are log₁₀ at the max-min optimum of each case (the headline run `H`: both
  changes, the zeroth-order forms with L₀ per face). One tenth is the same figure minus 1.

**Level 4, P-GRD22's constants (thm:tl5-hfpsi4: route (𝔰); one family per face for each order of step, L and L₀ per face,
the face density, 𝔫 by the rule w = ½, 𝔲₁ by G0u's rule on the new 𝔩, υ per point by G0t's rule `min`):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two bounds: 𝔯; 𝔰_\*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.75** | **−20.67** | f, by 0.08 | **−21.75; −21.67** | 10⁻⁵ | 0.07 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; ¾ | 0.99; 10^−17.4 | 𝔰_\* (closing 0.10 away) | ε (−18.49; −14.88) |
| **(2, D\*)** | **−24.63** | **−24.34** | f, by 0.29 | **−25.63; −25.34** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 0.01; ⅞ | 0.95; 10^−18.7 | 𝔰_\* (closing 0.49 away) | ε (−21.20; −17.54) |
| **(1, D\*)** | **−27.81** | **−27.39** | f, by 0.42 | **−28.81; −28.39** | 10⁻⁶ | 0.17 | 4.46 × 10⁻⁵ | 0.0044; 0.1 | 10⁻⁴; ¾ | 0.99; 10^−19.2 | 𝔰_\* (closing 0.60 away) | ε (−24.33; −18.18) |
| (2, D_A) | −19.57 | −19.46 | f, by 0.11 | −20.57; −20.46 | 3 × 10⁻⁵ | 0.17 | 1.85 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 11/16 | 0.999; 10^−17.3 | the closing (𝔰_\* 0.12 away) | ε (−17.93; −14.07) |
| (G0v, P-GRD20: f; ϱ) | (−20.96; −20.82 / −24.95; −25.01 / −28.16; −28.10 / −19.74; −19.70, in this order) | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1 and the 𝔯 budget 10⁻³.

**Level 6, P-GRD22 (thm:tl5-hfpsi), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | split; η₀ | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−27.54** | **−24.50** | f, by 3.05 | **−28.54; −25.50** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.999; 10^−21.6 | 𝔰_\* (closing 3.90 away) | 𝔰_\*'s ϱ term (−20.89; −22.14) |
| **(2, D\*)** | **−31.90** | **−27.37** | f, by 4.53 | **−32.90; −28.37** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 0.999; 10^−24.2 | 𝔰_\* (5.38) | 𝔰_\* (−22.38; −23.73) |
| **(1, D\*)** | **−36.47** | **−29.96** | f, by 6.51 | **−37.47; −30.96** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.999; 10^−25.0 | 𝔰_\* (5.98) | 𝔰_\* (−27.32; −25.36) |
| (2, D_A) | −25.31 | −23.18 | f, by 2.14 | −26.31; −24.18 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.999; 10^−20.6 | 𝔰_\* (3.11) | 𝔰_\* (−18.47; −21.49) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1; μ, x, 𝔰₁^v, ϑ₁, ϑ₂ and 𝔰_♭ are G0v's.

- **At level 4 f is the stricter in all four cases**, by 0.08 / 0.29 / 0.42 / 0.11 (the order of the table), and **ϱ binds
  nowhere** (in G0v it set the target at seed 2 D\*, at the split 0.7). ϱ is ε's in every case; 𝔯's bound is 1.5–3.1
  decades away and 𝔰_\*'s 5.4–9.2.
- **The split is near its balance everywhere**: refining its grid, at the optimum's other parameters (f moves by
  log₁₀(sp′/sp) and ϱ by log₁₀((1 − sp′)/(1 − sp)), deduced), balances f and ϱ at sp = 0.9917 / 0.974 / 0.9962 / 0.9992 and
  adds +0.001 / **+0.011** / +0.003 / +0.000; so "the split refined where ϱ binds" has no case to act on at level 4, and gives
  at most +0.011 (seed 2 D\*, deduced; not run).
- **ϱ against G0v** moves by +0.15 / +0.67 / +0.71 / +0.24 (the table's order), f by +0.21 / +0.32 / +0.35 / +0.18: ϱ is ε's, which
  rose with the margin as f did, and the optimum moved the split up (to 0.99 / 0.95 / 0.99 / 0.999 from 0.95 / 0.7 / 0.95 /
  0.95), which lowers ϱ against f by log₁₀((1 − sp)/(1 − sp_G0v)) and raises f by log₁₀(sp/sp_G0v) (deduced).
- **At level 6 ϱ hardly moves** (−24.50 / −27.37 / −29.96 / −23.18 against G0v's −24.58 / −27.44 / −30.01 / −23.26): it is
  𝔰_\*'s ϱ term, which the changes enter only through C_(1,ϱ)^j's family (the part with ϱ keeps 𝔵^z, lem:tl5-hfpsi-nl); f is
  2.1–6.5 decades below it, and the split does not move it.
- **The split trade at level 4** (deduced, from the rule's formulas at the optimum's other parameters, as in §G0v.5):

| split sp (f; ϱ) | 0.999 | 0.99 | 0.95 | 0.9 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|---|---|
| (1, D_A) | −20.74; −21.67 | **−20.75; −20.67** | −20.77; −19.97 | −20.79; −19.67 | −20.84; −19.37 | −20.90; −19.19 | −21.05; −18.97 |
| (2, D\*) | −24.61; −26.04 | −24.61; −25.04 | **−24.63; −24.34** | −24.66; −24.04 | −24.71; −23.74 | −24.76; −23.56 | −24.91; −23.34 |
| (1, D\*) | −27.81; −28.39 | **−27.81; −27.39** | −27.83; −26.69 | −27.85; −26.39 | −27.90; −26.09 | −27.96; −25.91 | −28.11; −25.69 |
| (2, D_A) | **−19.57; −19.46** | −19.57; −18.46 | −19.59; −17.93 | −19.61; −17.93 | −19.66; −17.93 | −19.72; −17.93 | −19.87; −17.93 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy about 1.7 decades of ϱ for 0.30 of
  f (sp 0.99 → 0.5) at seed 1 D_A and seed 1 D\*, and 1.0 decade for 0.28 at seed 2 D\* (0.95 → 0.5); at seed 2 D_A ϱ stops
  at 𝔯's bound, −17.93, from sp 0.95 on, so there the split buys ϱ only up to 1.5 decades (0.999 → 0.95, for 0.02 of f).
- At level 6 ϱ is 𝔰_\*'s ϱ term and does not depend on the split; f falls by log₁₀(sp/0.999).
