# G0u: the nineteenth sharpening (P-GRD19, the transport along the curves through the product and the two parts of the face densities) on top of P-GRD18, at the max-min points

Report only. I edited no repository file and committed nothing. Every run was launched from `scratchpad/g0u/` and ran
under `nice -n 19`, at most two at a time.
- No background command ran past 100 minutes; each queue was its own background command, and every job wrote its record
  at its end (`levelV_*.json`, one line in `runs.done`).
- I touched no process except my own jobs, and killed none. The certification jobs under `bsolv/` (nice 5) ran beside
  mine throughout and were not touched.

I read nothing under method/, drive/, extracted/ or recovered/. G0t (`g0t/G0t.md`, also notes/reports/G0t.md) is the
baseline throughout; `g0t/`, `p19n/` and `rp19r/` are left as they were.

**What I evaluated.** P-GRD19: sec:tl5-hfa, Section 57.34 of chapter 87, merged at 08e8d425 (branch ccr-af9edcf6-9a60sz):
`g0u/ch87_08e8d425.md` lines 8592 to the end, which are identical to lines 1–312 of the reader's fixed copy
`g0u/P-GRD19_5fb82fee.md` (md5 2026865d; checked by diff, computed). With it, the writer's report
notes/reports/P-GRD19.md and the reader's review notes/reviews/R-P-GRD19.md (its n3–n8 for the Comparison's figures). I
applied it on top of G0t's code: P-GRD18 at both levels (both switches on, υ per point by G0t's rule), and everything
G0t kept.

**Implemented, as two routes** (`patchU.py` over G0t's `levelT_tail.py`; both on by default; each splits into its
first-order and zeroth-order part):
- **Route A, the transport through the product (lem:tl5-hfa-face (a), (b))** (`G0U_A`; parts `G0U_A1`, `G0U_A0`).
  - First order, in every first-order integrand the code forms (the one word, Γ, the ω-scaled family ΓB, 𝔚₂, 𝔚₃, and the
    s₂, s₃, e₂, e₃ diagnostics): (𝔲₁ + 18𝔲₁⁻¹|D̂∂_γ|²) becomes (𝔲₁ + 6|D̂∂_γ|), and 2𝔲₁⁻¹|∂_γ|² becomes 𝔲₁⁻¹|∂_γ|².
  - Zeroth order, in C_S^f and C_S^h (both ways, the word h included): 𝔲₀^♯ = 𝔲₀ + 8𝔲₀⁻¹d² becomes 𝔲₀^a = 𝔲₀ + 4d, and
    2𝔲₀⁻¹ becomes 𝔲₀⁻¹ (d = |D̂∂_γ|).
- **Route B, the two parts of the densities (lem:tl5-hfa-face (c), lem:tl5-hfa-c1, lem:tl5-hfa-zero)** (`G0U_B`; parts
  `G0U_B1`, `G0U_B0`).
  - First order: one integrand per point, C₁^a[𝔩_D, 𝔩_J]² of eq:tl5-hfa-c1, with 𝔨₂′ on the parts through 𝒟_g and
    𝔨₂^a = max(𝔨₀, 𝔨₂′), 𝔨₀ = 1/(2Ω̂²z̲), on those through 𝒥_g. It replaces min(C₁^(U,l), C₁^(D,l) + C₁^(J,l)) for every
    family. C₁^(υ,a)(ΓB) = K_♯^υ C₁^a[𝔩̃_D, 𝔩̃_J] is formed as G0t formed C₁^υ(ΓB): the ω-scaled integrand at ω^υ
    rounded up to the ω grid.
  - Zeroth order (eq:tl5-hfa-cs): the first way max(𝔲₀^a𝔨₀, 𝔲₀⁻¹𝔨₁), the second way of C_S^(f,a)
    max(𝔲₀⁻¹𝔨₁ + 6μ𝔷²𝔨₂′𝔲₀^a, 7μ𝔷²𝔨₂^a𝔲₀^a), that of C_S^(h,a) max(𝔲₀⁻¹𝔨₁ + 6μ𝔷²𝔨₂′𝔲₀^a, 6μ𝔷²𝔨₂^a𝔲₀^a + 𝔶₀^hμ²·(first
    way)), the smaller way at each point, as G0r's code does.
  - With route B off and route A on, the old density sums stay (𝔨₂ on every part, the sums of the coefficients); with
    route A off and route B on, the old transport coefficients stay. Both hypothetical halves are valid by the same
    proofs (lem:tl5-hfa-c1 (a) uses route A only through the coefficients f and W), and serve only to split the gain.
- **Where they enter** (def:tl5-hfa-constants): through C1W and C1W2 every first-order constant of the code: the entry
  C₁, C₁^(υ,a) and 𝔨_rec^a at N = 4 (so C_P^v, 𝔎, 𝔎^D, S_F and 𝔰_\*), 𝔐_a^(m) with its 𝔐_p^(m) at N = 6 (so C_(∞,μ)^(m),
  C_P^♮, 𝔎, 𝔎^D, S_F and the term of 𝔰_\* with A); through C_S^(f,a), C_S^(h,a) the constant C_P^(0,a) = max(𝔤₁C_S^(h,a),
  C_S^(f,a)) wherever C_P⁰ entered (the entries, 𝔎, route (𝔯)'s 𝔯_ϱ^f), and the C_S parts of 𝔐_p and of the 𝔷₂, 𝔯_♯
  terms.
- **Unchanged, as the text keeps them:** C_(1,ϱ)^a = C_(1,ϱ)^l at twice the weight; the code's weight-free shortcut for
  it (2𝔲₁⁻¹ ≤ 2) is kept as the number, and with 𝔲₁⁻¹ in place of 2𝔲₁⁻¹ it needs only 𝔲₁ ≥ 1/2 (R-P-GRD19 §5), which
  every run keeps. C_(0,0)^h, C_(0,0), C_(1,0)^p, the parts with η₀, the level-4 products (lem:tl5-hfe-face (c) kept,
  S_M), the recovery and υ, ε, the routes and the rates.

**The weights** (the theorems hold for any positive continuous 𝔲₀, 𝔲₁; containment is at half the old ones):
- **Rebalanced (`reb`, the headline):** the code's own rule applied to the new brackets.
  - 𝔲₁ := (Y′/X′)^½ of the family that set it in G0t (Γ, `UFAM = 7`), with X′ = (μ^½𝔨₂′^½ + ϖ′^½(𝔨₂^a)^½)² and Y′ =
    |∂_γ|²(𝔩_D𝔨₂′^½ + 𝔩_J′(𝔨₂^a)^½)², the 𝔩 those of the integrand with index r (the writer's rule, Comparison "For the
    evaluator"); 𝔲₁ ≥ 1/2. It minimises Γ's new integrand (𝔲₁ + 6d)X′ + 𝔲₁⁻¹Y′ at each point.
  - 𝔲₀: at each point, the value minimising max(g_f, (𝔤₁ρ)²g_h) of the new brackets (G0r's rule `mm`, the writer's "the
    largest coefficient of C_S^(f,a) and C_S^(h,a) together"), on a log grid (161 values, then 41 refined) spanning
    G0t's 𝔲₀, its half and the new first- and second-way optima, with G0t's 𝔲₀ and its half among the candidates.
  - Each is one function on D̄ for all the faces and families of its steps, as before (𝔲₁ per (μ, x), as G0t's code).
- **Containment (`half`):** 𝔲₀ and 𝔲₁ half of G0t's, exactly (`G0U_W0 = G0U_W1 = 0.5`), with G0t's leaf weight of h per μ
  free as before. By thm:tl5-hfa4 and thm:tl5-hfa it must be no worse than G0t.
- `rt2` (the writer's spot-check setting): 2^(−½) times G0t's weights.

**The face forms h₀ are G0t's in every run.** The code chooses h₀ per face by three searches (for g1f, for the one word's
U integrand at the middle μ, for Γ's U integrand per μ, and three more for C_S); I kept their targets exactly as in G0t
(the old integrands at G0t's weights), and evaluated the new integrands at those forms as extra functions, each constant
taking per face the best of the candidate forms by its own face maximum, as the code does. So the check is exact, and
every gain below is the routes and the weights alone; re-targeting the searches was not tried.

**Switches kept.** Every G0t switch (G0T_FACE, G0T_SPLIT, G0T_UFIX, G0T_UMODE, G0T_U1R, G0T_CP0S, G0T_UWIDE, G0S_C1K,
G0S_KS, G0S_C1E, G0S_DG, …) acts as before. New hypothetical prices: `G0U_SFS` (S_F scaled in the closing condition) and
`G0U_KAP1`, `G0U_KAP0` (every first-order face constant, C_(1,ϱ) included, and C_S^f, C_S^h scaled: the per-leaf
condition factor, §G0u.4).

**Labels:**
- **computed**: floating point, mine; scripts under `scratchpad/g0u/` (§G0u.7);
- **deduced**: an argument or bookkeeping given here;
- **record**: G0t, P-GRD19 or its report or review, cited.

**Checks** (computed).
- **With both routes off and G0t's weights** (`chk`: `G0U_A=0 G0U_B=0 G0U_W1=G0U_W0=1`, the full μ grid) the code
  reproduces G0t exactly in all eight cases, in every key of the rule record (largest difference 0.0):
  - level 6: −28.319 / −26.309 / −37.056 / −32.824;
  - level 4: −21.486 / −20.447 / −28.378 / −25.543.
- **The general code path** (`chkg`, the new formulas with the routes off, at G0t's optimum μ) gives the same eight
  figures.
- **With the routes off and the weights re-formed by the rule** (`off`) the code gives G0t's own variant `u1r` to the
  last digit (level 6 −28.298 / −26.285 / −37.056 / −32.817; level 4 −21.467 / −20.429 / −28.377 / −25.536), and with
  G0t's bracket for 𝔲₁ (`offn`) G0t itself: so the new 𝔲₀ rule costs and gains nothing with the old brackets.
- **The containment weights** (half of G0t's) give no worse a target than G0t in every case (§G0u.0), and every
  supremum of a replaced constant falls (`c1U.py`, the `rf` records); one pointwise exception of +0.001 decade is a
  face-form effect (§G0u.6).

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
  x, 𝔰₁^v and route all unchanged, in all eight cases). It is about the writer's estimate "if the operative point falls
  as the supremum does" in D\* (0.085 / 0.088 against 0.084 / 0.082) and 0.011–0.024 above it in D_A; the upper figures
  0.18–0.21 are not reached.
- **The two routes alone give +0.079 to +0.099**; the rest, +0.001 to +0.024, is the re-forming of 𝔲₁ with the brackets
  of index r, which G0t measured as a variant (`u1r`, §G0t.1) and which the new weights take as part of their rule.
  Against the routes' own +0.079–0.099, the writer's estimate (0.082–0.105) holds to within 0.010.
- **The containment run is no worse than G0t in any case** (+0.077 to +0.130), as thm:tl5-hfa4 and thm:tl5-hfa say.
  - In D_A it is better than the rebalanced weights, by +0.007 / +0.008 at level 6 and +0.003 / +0.002 at level 4; in s1
    D\* worse by 0.008 / 0.007; in s2 D\* equal to 0.001.
  - So the rule for 𝔲₁ moves the target by up to 0.008 (the writer: up to 0.05 in a single constant). The better of the
    two per case is +0.123 / +0.130 / +0.085 / +0.089 at level 6 and +0.118 / +0.111 / +0.085 / +0.086 at level 4.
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

- **Route A carries 72–92 % of the routes' gain, and gives the factor 2^(−¼) of rem:tl5-hfa-what**: +0.073 to +0.075 in
  seven cases of eight (log₁₀ 2^(¼) = 0.0753). With the weight rebalanced, every first-order integrand at its best
  weight falls from about 2(2XY)^½ to 2(XY)^½ + 6dX, and 6|D̂∂_γ| is small against 𝔲₁ (median 𝔲₁ 621–3289 at x_D, |D̂∂_γ|
  median 0.13–0.29, the writer's records); the first way of C_S falls by the same factor (deduced). At seed 2
  D_A at level 4 it gives +0.065: the closing binds there, and the closing moves less than 𝔰_\*.
- **Route B adds +0.006 to +0.026**: 0.020–0.026 in D_A, 0.006–0.009 in D\*. In D_A the share of 𝔨₀ = 1/(2Ω̂²z̲) in 𝔨₂ is
  about one half at the median (0.50; 0.15 in D\*, the writer's records), so 𝔨₂^a = max(𝔨₀, 𝔨₂′) is near 𝔨₂/2 there and
  near 𝔨₂ in D\*.
- **The two routes are additive** to 0.001 at both levels.
- **The first-order parts carry everything; the zeroth-order parts are worth 0.000–0.001 on the targets** (`A1`, `B1`,
  the same three-value grids). The zeroth order reaches the targets only through C_P⁰, which leads 𝔰_\*'s supremum
  nowhere, and through the C_S parts of 𝔐_p and of the 𝔷₂, 𝔯_♯ terms, which are 0.0 % of the entry (§G0u.2). Its fall
  (C_P⁰ by 0.04–0.07, §G0u.2) is banked for when the first-order ceilings come down: at seed 1 C_P⁰ is the next ceiling.

## G0u.2 What binds afterwards (computed)

The optimum (μ, pair, x) is G0t's in all eight cases, and so is the operative point (the point holding 𝔰_\*'s θ-weighted
supremum): the dg runs of the check and of the main run at the optimum find the same point in every case
(`dg_main_vs_chk.txt`).

**Level 6.**
- **f binds alone, through 𝔰_\*'s term with A**; the closing is 3.28 / 2.65 / 4.91 / 4.43 decades away (as in G0t). ϱ
  does not move (−24.58 / −23.30 / −30.01 / −27.50, 𝔰_\*'s ϱ term). 𝔰₁^v and its caps are G0t's.
- **𝔰_\*'s θ-weighted supremum** (at the optimum's pair and x):

| entries of C_(∞,μ)^(2) at 𝔰_\*'s supremum | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔐_a^(2) over the next entry, C₁** | **+0.285** | **+0.275** | **+0.382** | **+0.367** |
| 𝔐_a^(2) over C_P^(0,a) | +0.429 | +0.614 | +0.480 | +0.776 |
| (G0t: over C₁; over C_P⁰) | (+0.271; +0.493) | (+0.262; +0.693) | (+0.371; +0.501) | (+0.342; +0.790) |
| the entries' own falls: 𝔐^(2); C₁; C_P⁰ | −0.116; −0.131; −0.051 | −0.123; −0.135; −0.043 | −0.085; −0.096; −0.063 | −0.088; −0.113; −0.074 |
| in 𝔐_a^(2) at the operative point: C₁^(υ,a)(ΓB) / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms / couplings | 95.9 / 2.8 / 0.0 / 1.3 % | 96.1 / 3.7 / 0.0 / 0.3 % | 97.1 / 1.3 / 0.0 / 1.7 % | 97.1 / 1.6 / 0.0 / 1.2 % |
| υ at the operative point (G0t) | 0.155 (1/7) | 0.168 (1/7) | 0.296 (0.296) | 0.252 (0.182) |
| ω^υ there [grid] (G0t) | 0.651 [0.66] (0.666 [0.68]) | 0.634 [0.635] (0.662 [0.68]) | 0.987 [1] (same) | 0.899 [0.9] (1.000 [1]) |

- **The one-word C₁ falls more than the entry** (0.096–0.135 against 0.085–0.123), so the entry's lead over it grows by
  0.011–0.025. Its integrand has the smallest bracket share (§G0t.3 item 2), so route A's weight-free term 6|D̂∂_γ| and
  the halved factor of Y act on it most (deduced).
- **C_P^(0,a) falls least (0.043–0.074), and closes in**: the entry's lead over it shrinks by 0.014–0.079. At x_D, C_P⁰
  now leads C_P^v at 48 / 36 / 34 / 33 % of the points (G0t 36 / 7 / 26 / 28 %).
- **υ leaves the bound 1/7 at the operative point in D_A** (0.155 and 0.168): with the new constants the minimiser of
  𝔐_a moved up, so thm:tl5-hfa's range [1/7, 7] no longer binds there.
- S_F is its products f₂𝔎^D (log₁₀ S_F 18.40 / 17.04 / 25.01 / 21.31, the linear part 5.9 / 6.1 / 6.5 / 6.5 below).

**Level 4.**
- **What binds:** seed 1 D_A 𝔰_\* (the closing 0.02 spare); seed 2 D_A the closing (𝔰_\* 0.31 spare); seed 1 D\* 𝔰_\*
  (closing 0.35); seed 2 D\* the closing (𝔰_\* 0.00: they balance, as in G0t). f binds in all four; ϱ is 0.11 / 0.05 /
  0.21 / 0.44 above it, bound by ε.
- **𝔰_\*'s θ-weighted supremum** (its entries are C_P^v's):

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **𝔨_rec^a over the next entry** | **+0.152 (C_P⁰)** | **+0.264 (C₁)** | **+0.286 (C_P⁰)** | **+0.361 (C₁)** |
| 𝔨_rec^a over C₁; over C_P⁰ | +0.263; +0.152 | +0.264; +0.391 | +0.345; +0.286 | +0.361; +0.760 |
| (G0t: 𝔨_rec^r over the next) | (+0.198, C_P⁰) | (+0.251, C₁) | (+0.308, C_P⁰) | (+0.337, C₁) |
| the entries' falls: 𝔨_rec; C₁; C_P⁰ | −0.115; −0.129; −0.069 | −0.119; −0.132; −0.043 | −0.085; −0.093; −0.063 | −0.089; −0.113; −0.074 |
| in 𝔨_rec^a at the operative point: C₁^(υ,a) / 𝔷₁ term / 𝔷₂ and 𝔯_♯ terms | 98.3 / 1.7 / 0.0 % | 96.0 / 4.0 / 0.0 % | 98.6 / 1.4 / 0.0 % | 98.3 / 1.7 / 0.0 % |
| υ at the operative point (G0t) | 0.121 (0.081) | 0.132 (0.121) | 0.296 (0.296) | 0.252 (0.182) |

- **At seed 1 the next entry is C_P^(0,a), now only 0.152 (D_A) and 0.286 (D\*) below the leader**: the leader fell
  0.115 / 0.085, C_P⁰ only 0.069 / 0.063. At x_D C_P⁰ leads C_P^v at 55 / 43 / 35 / 34 % of the points (G0t 42 / 12 / 28
  / 30 %).
- S_F's products lead its linear part by 4.1 / 4.4 / 4.9 / 4.9.

**Where C_P⁰ stands.** C_P^(0,a) = max(𝔤₁C_S^(h,a), C_S^(f,a)) is 𝔤₁C_S^(h,a) at every point in every case (as in G0t),
and its supremum falls by 0.057 / 0.043 / 0.069 / 0.056 at level 6 and 0.070 / 0.043 / 0.069 / 0.056 at level 4
(C_S^(f,a): 0.065 / 0.051 / 0.069 / 0.063, and the same at level 4 save 0.070 at seed 1 D_A). It is the third entry at
level 6 everywhere (0.43–0.78 below the leader) and the second at level 4 seed 1 (0.15 / 0.29 below).

## G0u.3 The writer's Comparison figures against the full run (computed)

At G0t's optimum (μ, x) and pair, from the dg runs (`dgU.py`, the arrays of each run against the check's at the same
point). The writer's figures are those of the fixed copy, with R-P-GRD19 n3–n6 applied (record). Seed 1 D_A / seed 2 D_A
/ seed 1 D\* / seed 2 D\*.

| figure | writer (record) | full run (computed) |
|---|---|---|
| **transport alone, weight 2^(−½)𝔲₁**: fall of every first-order constant | 0.075 at every point (pointwise 0.0746–0.0753; level 4 Γ up to 0.078) | sups: one word 0.0751 / 0.0747 / 0.0751 / 0.0746, Γ 0.0752 / 0.0749 / 0.0752 / 0.0748, 𝔚₂ 0.0752 / 0.0751 / 0.0752 / 0.0751, C₁^(υ,a)(ΓB) 0.0752 / 0.0748 / 0.0751 / 0.0748; pointwise C₁^(υ,a)(ΓB) 0.0748–0.0754; level 4 0.0740–0.0770, up to 0.0867 at seed 1 D\* |
| the target with it (route A alone at 2^(−½)) | – | +0.075 / +0.075 / +0.075 / +0.075 (level 4: +0.075 / +0.066 / +0.075 / +0.073) |
| **both, weight 2^(−½)𝔲₁**: fall of the supremum | 0.105 / 0.099 / 0.084 / 0.082 (one word, Γ, ΓB alike to 0.001; 𝔚₂ 0.105 / 0.094 / 0.084 / 0.082) | one word 0.105 / 0.099 / 0.084 / 0.081, Γ 0.105 / 0.099 / 0.084 / 0.082, 𝔚₂ 0.105 / 0.094 / 0.084 / 0.082, C₁^(υ,a)(ΓB) 0.105 / 0.099 / 0.081 / 0.082 |
| pointwise fall of C₁^(υ,a)(ΓB) | 0.093–0.178 / 0.093–0.211 / 0.078–0.183 / 0.079–0.191 | 0.093–0.161 / 0.093–0.212 / 0.078–0.157 / 0.079–0.174 |
| its fall at the operative point; the target's gain at 2^(−½) | "about 0.105 / 0.099 / 0.084 / 0.082 if the operative point falls as the supremum does (deduced)" | 0.095 / 0.099 / 0.084 / 0.082; +0.095 / +0.099 / +0.084 / +0.082 |
| **𝔲₁ rebalanced for Γ's new bracket**: fall of the supremum | ΓB 0.126 / 0.120 / 0.085 / 0.087, one word 0.142 / 0.135 / 0.098 / 0.113, 𝔚₂ 0.072 / 0.061 / 0.073 / 0.052 | ΓB 0.121 / 0.114 / 0.086 / 0.087, one word 0.142 / 0.135 / 0.098 / 0.113, Γ 0.111 / 0.105 / 0.085 / 0.087, 𝔚₂ 0.072 / 0.061 / 0.073 / 0.052 |
| the same at the operative point | – | ΓB 0.116 / 0.122 / 0.085 / 0.088, one word 0.131 / 0.135 / 0.096 / 0.113, Γ 0.101 / 0.105 / 0.085 / 0.087, 𝔚₂ 0.063 / 0.061 / 0.072 / 0.052; pointwise ΓB 0.106–0.193 / 0.106–0.246 / 0.083–0.184 / 0.086–0.206 |
| **level 4, seed 1 D_A, both at 2^(−½)** (ω^υ 0.8): sup one word / Γ / ΓB; pointwise ΓB | 0.098 / 0.105 / 0.100; 0.093–0.163 | 0.098 / 0.105 / 0.101; 0.093–0.145 |
| **the zeroth order**: C_P⁰ | "about 0.05–0.11 (deduced: 0.05–0.07 where C_S^f gives it, about 0.11 where the first way gives C_S^h)" | sup of C_P^(0,a): 0.057 / 0.043 / 0.069 / 0.056 (level 6), 0.070 / 0.043 / 0.069 / 0.056 (level 4); at the operative point 0.051 / 0.043 / 0.063 / 0.074 and 0.069 / 0.043 / 0.063 / 0.074; at 2^(−½) 0.057 / 0.039 / 0.069 / 0.056 |
| **through the theorems, level 6** | upper figure about 0.178 / 0.211 / 0.183 / 0.191; about 0.105 / 0.099 / 0.084 / 0.082 if the operative point falls as the supremum | +0.116 / +0.123 / +0.085 / +0.088 (rebalanced; the routes alone +0.095 / +0.099 / +0.084 / +0.082) |
| the caps | the one-word C₁ falls by about as much at its supremum; C_P⁰ by 0.05–0.11 | C₁ falls 0.011–0.025 more than the entry (the gap grows); C_P⁰ 0.043–0.074 (the gap shrinks by 0.014–0.079) |
| **level 4** | 𝔰_\* falls by up to the fall of C₁^(υ,a) at the operative point; "upper figure about 0.1–0.16 (deduced)", seed 1 D_A only | +0.115 / +0.108 / +0.085 / +0.086; at seed 1 D_A the entry falls 0.115 at the operative point, C₁^(υ,a) there 0.114 |

- **The writer's spot checks are reproduced to 0.001 wherever the setting is the same** (the transport alone; both
  changes at 2^(−½) for the one word, Γ and 𝔚₂; the rebalanced one word and 𝔚₂).
- **Where they differ, the difference is ω^υ and υ.** The writer formed ΓB at one grid ω for all points (0.68 in D_A, 1
  in D\*, 0.8 at level 4); the code forms it at each point's own ω^υ, with K_♯^υ, and re-chooses υ for the new
  constants. So the upper ends of the pointwise ranges come out lower (0.157–0.212 against 0.178–0.211 at 2^(−½)), and
  the rebalanced supremum of ΓB 0.005–0.006 lower in D_A.
- **The estimate is the figure; the upper figures are not reached.** At the writer's weights the gain equals its estimate
  in three cases and falls 0.010 short at seed 1 D_A, where the operative point falls less (0.095) than the supremum
  (0.105). The rebalanced weights add 0.001–0.024 (the 𝔲₁ re-forming, §G0u.1).
- **C_P⁰ falls at the bottom of the writer's range**, 0.04–0.07: C_P^(0,a) is 𝔤₁C_S^(h,a) at every point, and C_S^(h,a)
  is held by its second way at the leaf weight chosen per μ, whose fall is that of C_S^f's (0.05–0.07), not the first
  way's 0.11 (deduced from the records: h leads at 100 % of the points, and C_S^(h,a)'s fall is within 0.008 of
  C_S^(f,a)'s).

## G0u.4 The prices of the next levers, on the new optimum (computed, hypothetical scalings, not proved)

Each lever scales one term by the factor named, with P-GRD19 in force (both routes, the rebalanced weights), on
three-value μ grids around each optimum (`prU.py`). "After it" is the lead of 𝔰_\*'s θ-weighted supremum at the new
optimum: which entry leads, by how much over the next, and what the next is.

**Level 6** (against the P-GRD19 targets of §G0u.0):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^(υ,a)(ΓB) ÷ 2** (in 𝔨_rec^a(B)) | **+0.284** | **+0.275** | **+0.289** | **+0.289** |
| after it | the entry leads C₁ by 0.002 | C₁ leads, the entry 0.009 below | the entry leads C₁ by 0.094 | the entry leads C₁ by 0.078 |
| **C₁ (one word) ÷ 2** (the entry C₁ and C₁^a({B}) in the 𝔷₁ term) | **+0.006** | **+0.008** | **+0.003** | **+0.004** |
| **C₁^(υ,a)(ΓB) ÷ 2 and C₁ ÷ 2 together** | **+0.295** | **+0.300** | **+0.294** | **+0.296** |
| after it, the entry over the next | +0.133 (C_P⁰) | +0.276 (C₁) | +0.186 (C_P⁰) | +0.372 (C₁) |
| **C_P⁰ ÷ 2** (wherever it enters: the entries, 𝔎, route (𝔯)'s 𝔯_ϱ^f) | **0.000** | **0.000** | **0.000** | **0.000** |
| **C₁^(υ,a)(ΓB), C₁ and C_P⁰ ÷ 2 together** | **+0.295** | **+0.300** | **+0.294** | **+0.296** |
| after it, the entry over the next | +0.291 (C₁) | +0.276 (C₁) | +0.389 (C₁) | +0.372 (C₁) |
| **the per-leaf condition factor (the writer's open route (a)), median ratio**: every C₁ × (κ_leaf/κ_face)³ = 0.708 / 0.712 / 0.623 / 0.627, C_S^f, C_S^h × (κ_leaf/κ_face)² | **+0.150** | **+0.147** | **+0.206** | **+0.203** |
| the same, largest ratio: C₁ × 0.350 / 0.303 / 0.397 / 0.270 | +0.456 | +0.519 | +0.402 | +0.569 |
| (G0t, on P-GRD18: C₁^υ(ΓB) ÷ 2; C₁ ÷ 2; both) | (+0.271; +0.006; +0.296) | (+0.262; +0.009; +0.300) | (+0.289; +0.003; +0.294) | (+0.288; +0.004; +0.296) |

- **The leading entry's C₁ part still pays nearly its whole factor of 0.30**: +0.275 to +0.289 alone. It is 96–97 % of
  𝔐_a^(2) at the operative point.
- **In D_A it now pays a little more than in G0t** (+0.284 / +0.275 against +0.271 / +0.262), because the one-word C₁
  fell further than the entry (§G0u.2) and so sits 0.285 / 0.275 below it rather than 0.271 / 0.262. The halving takes
  the entry down to C₁ exactly (0.002 above at seed 1, 0.009 below at seed 2): **C₁ is the ceiling there.**
- **Halving C₁ alone pays +0.003 to +0.008**, through the 𝔷₁ term; with C₁^(υ,a)(ΓB) the two pay +0.294 to +0.300, the
  whole factor (log₁₀ 2 = 0.301, less the 𝔷₁ and coupling parts).
- **After both, C_P⁰ is the next ceiling at seed 1** (0.133 below in D_A, 0.186 in D\*); at seed 2 it is C₁ again (0.28 /
  0.37 below). C_P⁰ ÷ 2 alone pays nothing: it leads nowhere.
- **The per-leaf condition factor is worth +0.15 to +0.21 at the medians**, the fall of C₁ one for one (log₁₀ of 0.708 /
  0.712 / 0.623 / 0.627 = −0.150 / −0.147 / −0.206 / −0.203): it scales the entry and C₁ alike, so the ceilings do not
  move. With the largest ratios it would be +0.40 to +0.57, an upper figure only: those ratios compare the worst face
  with the worst point, which need not be the same place.

**Level 4** (against the P-GRD19 targets of §G0u.0; thm:tl5-hfa4):

| lever | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| **the leading entry's C₁ part, C₁^(υ,a) ÷ 2** (in 𝔨_rec^a) | **+0.157** (μ 10⁻⁵, x 0.07, θ ¾) | **+0.220** | **+0.286** | **+0.283** |
| after it: what binds; 𝔰_\*'s supremum | the closing (𝔰_\* 0.29); C_P⁰ leads, C₁ 0.027 and the entry 0.043 below | the closing (𝔰_\* 0.36); C₁ leads, the entry 0.020 below | 𝔰_\* (closing 0.34); C_P⁰ leads, the entry 0.008 below | the closing (𝔰_\* 0.01); the entry leads C₁ by 0.067 |
| **C₁ (one word) ÷ 2** (the entry C₁ and the 𝔷₁ term) | **+0.004** | **+0.008** | **+0.003** | **+0.004** |
| **C₁^(υ,a) ÷ 2 and C₁ ÷ 2 together** | **+0.159** (μ 10⁻⁵, x 0.07) | **+0.237** | **+0.286** | **+0.290** |
| after it: what binds; 𝔰_\*'s supremum | the closing (𝔰_\* 0.29); C_P⁰ leads, the entry 0.056 below | the closing (𝔰_\* 0.38); the entry leads C_P⁰ by 0.090 | 𝔰_\* (closing 0.34); C_P⁰ leads, the entry 0.015 below | the closing (𝔰_\* 0.01); the entry leads C₁ by 0.361 |
| **C_P⁰ ÷ 2** (wherever it enters) | **0.000** | **0.000** | **0.000** | **0.000** |
| **C₁^(υ,a), C₁ and C_P⁰ ÷ 2 together** | **+0.283** (μ 10⁻⁵, x 0.03, ϑ 0.0019 / 0.01, 𝔰₁^v 1.97 × 10⁻⁵, θ ¾) | **+0.248** | **+0.301** | **+0.290** |
| after it: what binds; 𝔰_\*'s supremum | 𝔰_\* (closing 0.10); the entry leads C_P⁰ by 0.136 | the closing (𝔰_\* 0.37); the entry leads C₁ by 0.264 | 𝔰_\* (closing 0.33); the entry leads C_P⁰ by 0.286 | the closing (𝔰_\* 0.01); the entry leads C₁ by 0.361 |
| **S_F ÷ 2** (in the closing condition) | **+0.201** (μ 10⁻⁵, x 0.06) | **+0.248** | **0.000** | **+0.003** |
| after it: what binds | the closing (𝔰_\* 0.01) | the closing (𝔰_\* 0.07) | 𝔰_\* (closing 0.26) | 𝔰_\* (closing 0.29) |
| **C₁^(υ,a) ÷ 2 and S_F ÷ 2** | **+0.361** (μ 10⁻⁵, x 0.07) | **+0.436** | **+0.286** | **+0.297** |
| after it: what binds; 𝔰_\*'s supremum | the closing (𝔰_\* 0.08); C_P⁰ leads, C₁ 0.027 below | the closing (𝔰_\* 0.14); C₁ leads, the entry 0.020 below | 𝔰_\* (closing 0.25); C_P⁰ leads, the entry 0.008 below | 𝔰_\* (closing 0.27); the entry leads C₁ by 0.067 |
| **the per-leaf condition factor, median ratio** (as at level 6) | **+0.133** (μ 10⁻⁵, x 0.03, θ ¾) | **+0.125** | **+0.206** | **+0.196** |
| the same, largest ratio | +0.422 | +0.452 | +0.402 | +0.541 |
| (G0t, on P-GRD18: C₁^υ ÷ 2; C₁ ÷ 2; both) | (+0.209; +0.004; +0.212) | (+0.224; +0.009; +0.254) | (+0.295; +0.003; +0.301) | (+0.285; +0.004; +0.292) |

- **Seed 1 D_A moves to μ = 10⁻⁵ under every lever that pays** (from 3 × 10⁻⁶). The three-value grid had that μ at its
  end, so all seven were rerun on 10⁻⁴ … 3 × 10⁻⁶ (`jobsH.txt`; the three-value records are kept in `grid3/`): the same
  optimum and the same figures. Every other optimum lies inside its grid.
- **The leading entry's C₁ part pays +0.22 to +0.29 in three cases, but only +0.157 at seed 1 D_A**, less than in G0t
  (+0.209). There C_P⁰ is now only 0.152 below 𝔨_rec (0.198 in G0t), so the halving runs into it at once, and the closing
  comes to bind with it. After the halving C_P⁰ holds 𝔰_\*'s supremum at seed 1 (D_A and D\*), C₁ at seed 2 D_A.
- **After it the closing binds in three of the four cases** (𝔰_\* at seed 1 D\*, 0.34 from it). So at level 4 the next
  levers are S_F and C_P⁰ as much as the entry:
  - **S_F ÷ 2** pays +0.201 / +0.248 in D_A, where the closing binds or nearly binds, and nothing in D\* (+0.000 /
    +0.003: 𝔰_\* binds as soon as S_F falls).
  - **With C₁^(υ,a) ÷ 2** it pays +0.361 / +0.436 in D_A, more than either alone, and the closing still binds; in D\* the
    pair pays only the entry's +0.286 / +0.297.
  - **C₁^(υ,a), C₁ and C_P⁰ ÷ 2 together** pay +0.283 at seed 1 D_A (with a new pair and 𝔰₁^v): there C_P⁰ ÷ 2 adds
    +0.124 to the other two, as C_P⁰ is the ceiling they run into. At seed 2 D_A they pay +0.248 (C_P⁰ adds +0.011; the
    closing binds), and in D\* +0.301 / +0.290 (C_P⁰ adds +0.015 at seed 1, where it held the supremum after the other
    two, and nothing at seed 2).
- **The one-word C₁ and C_P⁰ lead nowhere at the optimum**, so halving either alone pays +0.003 to +0.008 (C₁, through
  the 𝔷₁ term) or nothing (C_P⁰).
- **The per-leaf condition factor pays +0.13 / +0.13 / +0.21 / +0.20 at the medians**: the fall of C₁ one for one in D\*;
  in D_A 0.02 less, as C_P⁰ (scaled by the square only) and the closing take over.

## G0u.5 For the rule: f and ϱ apart at the optima (computed, except where marked deduced)

- **f** bounds the residual weighted, to orders ≤ N (≤ 4 at level 4).
- **ϱ** bounds it unweighted, to orders ≤ N − 1 (≤ 3 at level 4), as in S-RULE §1 and §G0t.5.
- Figures are log₁₀ at the max-min optimum of each case (the rebalanced weights). One tenth is the same figure minus 1.

**Level 4, P-GRD19's constants (thm:tl5-hfa4, the weights rebalanced, υ per point by G0t's rule `min`, the last level-4
theorem):**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point; median) | f bound by | ϱ bound by (the other two bounds) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−21.37** | **−21.26** | f, by 0.11 | **−22.37; −22.26** | 3 × 10⁻⁶ | 0.05 | 5.0 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 13/16 | 0.95; 10^−18.6 | 0.121; 0.069 | 𝔰_\* (closing 0.02 away) | ε (𝔯: −19.53; 𝔰_\*: −16.01) |
| **(2, D\*)** | **−25.46** | **−25.02** | f, by 0.44 | **−26.46; −26.02** | 3 × 10⁻⁶ | 0.14 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.1 | 0.252; 0.155 | the closing (𝔰_\* 0.00 away) | ε (−21.13; −17.61) |
| **(1, D\*)** | **−28.29** | **−28.09** | f, by 0.21 | **−29.29; −29.09** | 10⁻⁶ | 0.03 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; ⅞ | 0.95; 10^−19.6 | 0.296; 0.121 | 𝔰_\* (closing 0.35 away) | ε (−24.95; −19.52) |
| (2, D_A) | −20.34 | −20.29 | f, by 0.05 | −21.34; −21.29 | 3 × 10⁻⁵ | 0.05 | 1.97 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ⅞ | 0.95; 10^−17.6 | 0.132; 0.075 | the closing (𝔰_\* 0.31 away) | ε (−18.15; −14.90) |
| (G0t, P-GRD18: f; ϱ) | (−21.49; −21.38 / −25.54; −25.10 / −28.38; −28.17 / −20.45; −20.40, in this order) | | | | | | | | | | | | |

All four at level 4 take route (𝔰), the weights 𝔶 at s = 1, the 𝔯 budget 10⁻³ and 𝔤₁ at 𝔰_♭ = 10⁻⁴; every parameter is
G0t's.

**Level 6, P-GRD19 (thm:tl5-hfa), for comparison:**

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | x | 𝔰₁^v | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | υ (operative point) | f bound by | ϱ bound by (ε; 𝔯) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−28.20** | **−24.58** | f, by 3.63 | **−29.20; −25.58** | 10⁻⁵ | 0.17 | 3.98 × 10⁻⁵ | 0.0057; 0.03 | 10⁻⁴; 1 | 0.999; 10^−21.6 | 0.155 | 𝔰_\* (closing 3.28 away) | 𝔰_\*'s ϱ term (−21.55; −23.01) |
| **(2, D\*)** | **−32.74** | **−27.50** | f, by 5.24 | **−33.74; −28.50** | 3 × 10⁻⁶ | 0.14 | 4.53 × 10⁻⁶ | 4.4 × 10⁻⁴; 0.01 | 10⁻⁴; 1 | 0.999; 10^−24.2 | 0.252 | 𝔰_\* (4.43) | 𝔰_\* (−23.23; −24.64) |
| **(1, D\*)** | **−36.97** | **−30.01** | f, by 6.96 | **−37.97; −31.01** | 10⁻⁶ | 0.10 | 1.36 × 10⁻⁵ | 0.0013; 0.03 | 10⁻⁴; 1 | 0.999; 10^−25.0 | 0.296 | 𝔰_\* (4.91) | 𝔰_\* (−27.86; −26.48) |
| (2, D_A) | −26.19 | −23.30 | f, by 2.88 | −27.19; −24.30 | 3 × 10⁻⁵ | 0.17 | 1.73 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; 1 | 0.999; 10^−20.7 | 0.168 | 𝔰_\* (2.65) | 𝔰_\* (−19.33; −22.30) |

All four at level 6 take route (𝔯), option (b) (θ = 1), the 𝔯 budget 10⁻³ and 𝔶 at s = 1.

- **f is the stricter in every case at both levels**, as in G0t.
  - At level 4 by 0.05–0.44, because the split of ε (0.95) balances the two.
  - At level 6 by 2.9–7.0 decades. ϱ does not move at level 6 (the parts with ϱ and η₀ are kept, and C_(1,ϱ)^a is the
    code's old number).
- **f rises by the headline gains, and at level 4 ϱ rises with it**, by +0.115 / +0.086 / +0.085 / +0.109 (seed 1 D_A,
  seed 2 D\*, seed 1 D\*, seed 2 D_A): the split is the same, and ϱ is ε's, which follows the margin of 𝔰_\* and the
  closing.
- **At level 4 the pair can be traded along the split** (deduced, from the rule's formulas at the optimum's other
  parameters, as in §G0t.5): f moves by log₁₀(sp/0.95) and ϱ by log₁₀((1 − sp)/0.05), until 𝔯's or 𝔰_\*'s bound on ϱ
  takes over.

| split sp (f; ϱ) | 0.99 | 0.95 (the optimum) | 0.8 | 0.5 |
|---|---|---|---|---|
| (1, D_A) | −21.35; −21.96 | −21.37; −21.26 | −21.45; −20.66 | −21.65; −20.26 |
| (2, D\*) | −25.44; −25.72 | −25.46; −25.02 | −25.53; −24.42 | −25.74; −24.02 |
| (1, D\*) | −28.28; −28.79 | −28.29; −28.09 | −28.37; −27.49 | −28.57; −27.09 |
| (2, D_A) | −20.32; −20.99 | −20.34; −20.29 | −20.41; −19.69 | −20.62; −19.29 |

- So if the order-≤ 3 unweighted bound is the costlier one to certify, the rule can buy 1.0 decade of ϱ for 0.28 of f
  (sp = 0.5), as in G0t. 𝔯's bound on ϱ is 1.7–3.9 decades away and does not bind before sp = 0.5.
- At level 6, ϱ is set by 𝔰_\*'s ϱ term, so the split does not move it; f falls by log₁₀(sp/0.999).

## G0u.6 Caveats

- **The weights.** The headline takes the code's own rule on the new brackets: 𝔲₁ balances Γ's new integrand (the family
  that set it in G0t), 𝔲₀ minimises max(g_f, (𝔤₁ρ)²g_h) per point. Both are free positive continuous functions of the
  theorems, so any rule is admissible; this one is not the best for the leading entry.
  - In D_A the containment weights (half of G0t's) do better than it by +0.003 to +0.008, in s1 D\* worse by 0.007–0.008
    (§G0u.0). The leading family ΓB is formed at ω^υ ≈ 0.63–0.70 at the operative point in D_A, where its bracket, and
    so its own balancing weight, is smaller than Γ's at ω = 1 (deduced; §G0u.2). A rule that balances the entry's family
    would take that difference; it was not run.
  - 𝔲₁ ≥ 1/2 everywhere (the shortcut for C_(1,ϱ)^a); no point reaches the floor (𝔲₁ is 10²–10⁴).
- **The face forms h₀ are G0t's** (the searches keep their old targets), and each new constant picks per face the best of
  the code's candidate forms by its own face maximum. So with the containment weights every face maximum of a new
  constant is at most G0t's, but a single point inside a face can rise: C_P^(0,a) rises pointwise by up to +0.001 decade
  at seed 1 D\* (both levels) while its supremum falls by 0.057 (computed, `rf` records). The targets are no worse than
  G0t's in every case. Re-targeting the searches to the new integrands was not tried.
- **Route A alone and route B alone** (and their first- and zeroth-order parts) are hypothetical halves of the theorem,
  valid by the same proofs, used only to split the gain; thm:tl5-hfa4 and thm:tl5-hfa take both.
- **The u₀ grid**: 161 log values over the span of four candidates, refined by 41; with the routes off it reproduces
  G0t's 𝔲₀ exactly in effect ('off' equals G0t's `u1r` to the last digit), so the grid costs nothing.
- **ω^υ** is rounded up to the ω grid as in G0t (conservative). υ is chosen per point by G0t's rule on the new constants.
- **The three-value μ grids** of the switch-off runs, the parts and the prices are G0t's, around each main optimum (which
  is G0t's in all eight cases). Every optimum lies inside its grid unless marked.
- **The prices** are scalings of one term each, not proved bounds. "C_P⁰ ÷ 2" scales max(𝔤₁C_S^(h,a), C_S^(f,a)) wherever
  it enters, as in G0t. "S_F ÷ 2" scales S_F in the closing condition only (not S_M). The per-leaf condition prices scale
  every first-order face constant (the C₁ families and C_(1,ϱ)) by (κ_leaf/κ_face)³ and C_S^f, C_S^h by (κ_leaf/κ_face)²,
  κ from G0t's kappa records of each case (median and largest, at the seed forms), and leave the terms on S_a (C_(0,0),
  C_(1,0)) and the cost 2rℓ in the coefficient of |B|² out.
- **The level-4 products** keep lem:tl5-hfe-face (c), and C_(1,ϱ)^a is the code's unchanged number, as the text keeps
  them.
- η₀ is at its largest admissible value (the code's convention since G0m), as in G0t.

## G0u.7 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0u/`)

- **The texts.**
  - `ch87_08e8d425.md`: chapter 87 at the merge (md5 d3990676); lines 8592 to the end are sec:tl5-hfa, identical to lines
    1–312 of `P-GRD19_5fb82fee.md` (md5 2026865d, the reader's fixed copy with its Placement and Comparison).
  - The writer's report and the review are read in place (notes/reports/P-GRD19.md, notes/reviews/R-P-GRD19.md).
- **The program.** `patchU.py` builds `levelU_tail.py` from `g0t/levelT_tail.py`. `levelU.py` = `g0l/levelZ_head.py` +
  `g0t/levelT_mid.py` + `levelU_tail.py` (ast-checked). `ceq.py` is G0m's.
- **Switches.**
  - `G0U_A`, `G0U_B` (the routes; both on by default), with their parts `G0U_A1`, `G0U_A0`, `G0U_B1`, `G0U_B0`.
  - `G0U_W1`, `G0U_W0`: `reb` (default) or a factor times G0t's weights; `G0U_U1RF` (the 𝔲₁ bracket with index r, default
    on); `G0U_GEN` (the general path).
  - Hypothetical: `G0U_SFS` (S_F scaled), `G0U_KAP1`, `G0U_KAP0` (the per-leaf condition factor). Every G0t switch acts
    as before (`G0S_C1K`, `G0S_C1E`, `G0T_CP0S`, `G0S_DG`, …).
- **The runner.** `runU.sh SEED N U* VARIANT [MU [DG]]` runs one case at nice 19; an optional MU list replaces the μ
  grid. Variants: `main`, `chk`, `chkg`, `half`, `rt2`, `off`, `offn`, `A`, `B`, `A1`, `A0`, `B1`, `B0`, `c1k`, `c1e`,
  `c1kc1e`, `cp0`, `allh`, `sf`, `c1ksf`, `kapm`, `kapx`, and the diagnostic runs `chkdg`, `dgo`, `halfdg`, `rt2dg`,
  `Art2dg`.
- **The queues.** `schedU.sh QUEUE` runs a queue two at a time: `jobs0.txt` (smoke, records in `smoke/`), `jobsA.txt`
  (main, chk), `jobsB.txt` (half, chkg), `jobsC1.txt` (off, A, B, offn), `jobsE.txt` (the dg runs), `jobsD1.txt` and
  `jobsD2.txt` (the prices), `jobsC2.txt` (A1, B1). `mk3.py` makes the three-value μ grids, `mkU.py` the dg jobs.
- **The printers.**
  - `ruleU.py TAG [N]`: targets against G0t, what binds, the lead of 𝔰_\*'s supremum, the zeroth-order falls, 𝔲₁.
  - `sumU.py`: every variant against G0t and the main run.
  - `c1U.py TAG REF`: the falls of the suprema of the first-order constants.
  - `dgU.py NEWTAG REFTAG`: the operative-point comparison and the pointwise containment check, from the arrays
    `dgU_*.npz`; outputs kept as `dg_main_vs_chk.txt`, `dg_rt2_vs_chk.txt`, `dg_half_vs_chk.txt`, `dg_Art2_vs_chk.txt`.
  - `prU.py TAG N`: §G0u.4. `item5U.py _u`: §G0u.5. G0t's `dgT.py N _udgo` prints the entry's parts at the operative
    point.
- **The records.** `levelV_s<seed>_<N>_<u*>_u<variant>.json` (main: `_u`), logs `r_*.log`, `runs.done`, `HANDOFF-G0u.md`.
- The report's parts are `G0u_head.md`, `G0u_impl.md`, `G0u_body1.md`, `G0u_body2.md`, `G0u_prices.md`, `G0u_item6.md`,
  `G0u_tail.md` and `G0u_files.md`.
