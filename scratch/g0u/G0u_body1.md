**Checks** (computed).
- **With both routes off and G0t's weights** (`chk`: `G0U_A=0 G0U_B=0 G0U_W1=G0U_W0=1`, the full μ grid) the code reproduces
  G0t exactly in all eight cases, in every key of the rule record (largest difference 0.0):
  - level 6: −28.319 / −26.309 / −37.056 / −32.824;
  - level 4: −21.486 / −20.447 / −28.378 / −25.543.
- **The general code path** (`chkg`, the new formulas with the routes off, at G0t's optimum μ) gives the same eight figures.
- **With the routes off and the weights re-formed by the rule** (`off`) the code gives G0t's own variant `u1r` to the last
  digit (level 6 −28.298 / −26.285 / −37.056 / −32.817; level 4 −21.467 / −20.429 / −28.377 / −25.536), and with G0t's
  bracket for 𝔲₁ (`offn`) G0t itself: so the new 𝔲₀ rule costs and gains nothing with the old brackets.
- **The containment weights** (half of G0t's) give no worse a target than G0t in every case (§G0u.0), and every
  supremum of a replaced constant falls (`c1U.py`, the `rf` records); one pointwise exception of +0.001 decade is a face-form
  effect (§G0u.6).

---
## G0u.0 The headline (computed)

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, P-GRD19 (thm:tl5-hfa), weights rebalanced** | **10^−28.20** | **10^−26.19** | **10^−36.97** | **10^−32.74** |
| G0t (P-GRD18) | −28.32 | −26.31 | −37.06 | −32.82 |
| **gain** | **+0.116** | **+0.123** | **+0.085** | **+0.088** |
| containment weights (half of G0t's): target; gain | −28.196; +0.123 | −26.178; +0.130 | −36.980; +0.077 | −32.735; +0.089 |
| of the gain: the weights re-formed alone (routes off, = G0t's `u1r`) | +0.021 | +0.024 | +0.001 | +0.007 |
| of the gain: the two routes on top of it (deduced, the difference) | +0.095 | +0.099 | +0.084 | +0.082 |
| writer's upper figure through the theorems (record, R-P-GRD19 n6 applied) | about 0.178 | 0.211 | 0.183 | 0.191 |
| writer's estimate if the operative point falls as the supremum (record, deduced there) | about 0.105 | 0.099 | 0.084 | 0.082 |
| the fall of 𝔰_\*'s θ-weighted supremum at the optimum | −0.116 | −0.123 | −0.085 | −0.088 |
| what binds afterwards | **f, through 𝔰_\*'s term with A**; closing 3.28 away | 2.65 | 4.91 | 4.43 |
| f / ϱ | −28.20 / −24.58 | −26.19 / −23.30 | −36.97 / −30.01 | −32.74 / −27.50 |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; 𝔰_♭ (G0t's, unchanged) | 10⁻⁵; 0.17; 3.98 × 10⁻⁵; 0.0057; 0.03; 10⁻⁴ | 3 × 10⁻⁵; 0.17; 1.73 × 10⁻⁵; 0.0019; 0.01; 10⁻⁴ | 10⁻⁶; 0.10; 1.36 × 10⁻⁵; 0.0013; 0.03; 10⁻⁴ | 3 × 10⁻⁶; 0.14; 4.53 × 10⁻⁶; 4.4 × 10⁻⁴; 0.01; 10⁻⁴ |
| 𝔲₁ at x_D: median; median of new/G0t's | 1064; 0.538 | 621; 0.536 | 3289; 0.549 | 1890; 0.547 |
| log₁₀ S_F (G0t) | 18.40 (18.52) | 17.04 (17.16) | 25.01 (25.10) | 21.31 (21.39) |
| **level 4, P-GRD19 (thm:tl5-hfa4), weights rebalanced** | **10^−21.37** | **10^−20.34** | **10^−28.29** | **10^−25.46** |
| G0t (P-GRD18) | −21.49 | −20.45 | −28.38 | −25.54 |
| **gain** | **+0.115** | **+0.108** | **+0.085** | **+0.086** |
| containment weights: target; gain | −21.369; +0.118 | −20.337; +0.111 | −28.300; +0.079 | −25.457; +0.085 |
| of the gain: the weights re-formed alone; the routes on top (deduced) | +0.020; +0.095 | +0.018; +0.090 | +0.001; +0.084 | +0.006; +0.079 |
| writer's figure (record) | upper figure about 0.1–0.16 (deduced there) | not checked | not checked | not checked |
| what binds afterwards | 𝔰_\* (closing 0.02 away) | the closing (𝔰_\* 0.31) | 𝔰_\* (closing 0.35) | the closing (𝔰_\* 0.00: they balance) |
| (G0t) | (𝔰_\*, closing 0.04) | (the closing, 𝔰_\* 0.30) | (𝔰_\*, closing 0.36) | (𝔰_\*, closing 0.00) |
| optimum: μ; x; 𝔰₁^v; ϑ₁; ϑ₂; θ (G0t's, unchanged) | 3 × 10⁻⁶; 0.05; 5.0 × 10⁻⁵; 0.0057; 0.03; 13/16 | 3 × 10⁻⁵; 0.05; 1.97 × 10⁻⁵; 0.0019; 0.01; ⅞ | 10⁻⁶; 0.03; 1.36 × 10⁻⁵; 0.0013; 0.03; ⅞ | 3 × 10⁻⁶; 0.14; 1.36 × 10⁻⁵; 0.0013; 0.03; ⅞ |
| log₁₀ S_F (G0t) | 15.56 (15.68) | 14.60 (14.73) | 21.69 (21.77) | 19.26 (19.34) |

- **The gain is +0.085 to +0.123, one for one with the fall of the leading entry at level 6**, at G0t's optimum (μ, pair,
  x, 𝔰₁^v and route all unchanged, in all eight cases). It is about the writer's estimate "if the operative point falls as
  the supremum does" in D\* (0.085 / 0.088 against 0.084 / 0.082) and 0.011–0.024 above it in D_A; the upper figures
  0.18–0.21 are not reached.
- **The two routes alone give +0.079 to +0.099**; the rest, +0.001 to +0.024, is the re-forming of 𝔲₁ with the brackets of
  index r, which G0t measured as a variant (`u1r`, §G0t.1) and which the new weights take as part of their rule. Against
  the routes' own +0.079–0.099, the writer's estimate (0.082–0.105) holds to within 0.010.
- **The containment run is no worse than G0t in any case** (+0.077 to +0.130), as thm:tl5-hfa4 and thm:tl5-hfa say.
  - In D_A it is better than the rebalanced weights, by +0.007 / +0.008 at level 6 and +0.003 / +0.002 at level 4; in s1 D\*
    worse by 0.008 / 0.007; in s2 D\* equal to 0.001.
  - So the rule for 𝔲₁ moves the target by up to 0.008 (the writer: up to 0.05 in a single constant). The better of the two
    per case is +0.123 / +0.130 / +0.085 / +0.089 at level 6 and +0.118 / +0.111 / +0.085 / +0.086 at level 4.
- **At level 4** the optimum is G0t's in all four cases. 𝔰_\* binds at seed 1 (D_A with the closing 0.02 away, D\* 0.35),
  the closing at seed 2 (D_A, 𝔰_\* 0.31 away; D\*, balanced). S_F falls by 0.08–0.13 at both levels.

## G0u.1 Each change's own gain, the other switched off (computed)

All on three-value μ grids around each main optimum (G0t's grids); every optimum lies inside its grid and is G0t's
(μ, pair, x). Each with its weights rebalanced by the same rule for its own brackets.

| target (gain on G0t) | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **level 6, both routes** | **−28.203 (+0.116)** | **−26.186 (+0.123)** | **−36.972 (+0.085)** | **−32.735 (+0.088)** |
| route A alone: the transport through the product | −28.223 (+0.096) | −26.210 (+0.099) | −36.981 (+0.076) | −32.742 (+0.081) |
| route B alone: the two parts of the densities | −28.278 (+0.041) | −26.261 (+0.048) | −37.047 (+0.010) | −32.810 (+0.013) |
| neither (the weights re-formed only; = G0t's `u1r`) | −28.298 (+0.021) | −26.285 (+0.024) | −37.056 (+0.001) | −32.817 (+0.007) |
| over "neither": A; B; both (deduced) | +0.075; +0.020; +0.095 | +0.075; +0.024; +0.099 | +0.075; +0.009; +0.084 | +0.074; +0.006; +0.082 |
| both less the sum of the two (deduced) | 0.000 | 0.000 | 0.000 | +0.001 |
| route A, first-order part only; its zeroth-order part (deduced: A less it) | −28.223 (+0.096); 0.000 | −26.210 (+0.099); 0.000 | −36.981 (+0.076); 0.000 | −32.742 (+0.081); 0.000 |
| route B, first-order part only; its zeroth-order part (deduced) | −28.278 (+0.041); 0.000 | −26.261 (+0.048); 0.000 | −37.047 (+0.010); 0.000 | −32.810 (+0.013); 0.000 |
| **level 4, both routes** | **−21.372 (+0.115)** | **−20.339 (+0.108)** | **−28.293 (+0.085)** | **−25.457 (+0.086)** |
| route A alone | −21.392 (+0.095) | −20.364 (+0.083) | −28.302 (+0.076) | −25.463 (+0.079) |
| route B alone | −21.447 (+0.040) | −20.404 (+0.044) | −28.368 (+0.010) | −25.530 (+0.013) |
| neither (= G0t's `u1r`) | −21.467 (+0.020) | −20.429 (+0.018) | −28.377 (+0.001) | −25.536 (+0.006) |
| over "neither": A; B; both (deduced) | +0.075; +0.020; +0.095 | +0.065; +0.026; +0.090 | +0.075; +0.009; +0.084 | +0.073; +0.007; +0.079 |
| both less the sum of the two (deduced) | 0.000 | −0.001 | 0.000 | 0.000 |
| route A, first-order part only; its zeroth-order part (deduced) | −21.392 (+0.095); 0.000 | −20.364 (+0.083); +0.001 | −28.302 (+0.076); 0.000 | −25.463 (+0.079); 0.000 |
| route B, first-order part only; its zeroth-order part (deduced) | −21.447 (+0.040); 0.000 | −20.404 (+0.043); +0.001 | −28.368 (+0.010); 0.000 | −25.530 (+0.013); 0.000 |

- **Route A carries 72–92 % of the routes' gain, and gives the factor 2^(−¼) of rem:tl5-hfa-what**: +0.073 to +0.075 in seven
  cases of eight (log₁₀ 2^(¼) = 0.0753). With the weight rebalanced, every first-order integrand at its best weight falls
  from about 2(2XY)^½ to 2(XY)^½ + 6dX, and 6|D̂∂_γ| is small against 𝔲₁ (median 𝔲₁ 621–3289 at x_D, |D̂∂_γ| median
  0.13–0.29, the writer's records); the first way of C_S falls by the same factor (deduced). At seed 2 D_A at level 4 it
  gives +0.065: the closing binds there, and the closing moves less than 𝔰_\*.
- **Route B adds +0.006 to +0.026**: 0.020–0.026 in D_A, 0.006–0.009 in D\*. In D_A the share of 𝔨₀ = 1/(2Ω̂²z̲) in 𝔨₂ is
  about one half at the median (0.50; 0.15 in D\*, the writer's records), so 𝔨₂^a = max(𝔨₀, 𝔨₂′) is near 𝔨₂/2 there and near
  𝔨₂ in D\*.
- **The two routes are additive** to 0.001 at both levels.
- **The first-order parts carry everything; the zeroth-order parts are worth 0.000–0.001 on the targets** (`A1`, `B1`, the
  same three-value grids). The zeroth order reaches the targets only through C_P⁰, which leads 𝔰_\*'s supremum nowhere,
  and through the C_S parts of 𝔐_p and of the 𝔷₂, 𝔯_♯ terms, which are 0.0 % of the entry (§G0u.2). Its fall (C_P⁰ by
  0.04–0.07, §G0u.2) is banked for when the first-order ceilings come down: at seed 1 C_P⁰ is the next ceiling.
