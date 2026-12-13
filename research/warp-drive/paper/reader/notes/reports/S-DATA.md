# S-DATA: the data checks on N₀ and N₁ and the wave-gauge conditions (X), (T) for Appendix C's approximants

Written 2026-12-13, 00:38 to 01:17 UTC (date -u), by S-DATA, on branch ccr-af9edcf6-9a60sz (HEAD b88429d4 at the start,
f98db6ec at the end; I committed nothing and edited no repository file). Working files: S/sdata/NOTES.md,
S/sdata/LEMMAS.md (the draft lemmas D1–D9, referred to below as D1 …), S/sdata/seedgrowth.py. S is
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad.

Labels. PROVED: in the paper, with its label. PROVED (draft): proved in S/sdata/LEMMAS.md, not reader-checked.
computed: an exact or interval result. FLOAT: a floating-point number, not an enclosure. estimated: my estimate, with its
basis. Line numbers are of chapters/87-ten-l5.md ("87:") and proofs/P-APPC2.md ("C:") on the branch.

One computation was run: S/sdata/seedgrowth.py (mpmath, 30 digits, 17 MB peak, under a second), the seed's areal radius
along N₀ and one integrating factor. No process of another agent was touched; nothing under S/wpdp/ or S/bsolv/ was read
or written.

## 0. Summary

- **η₀ carries no μ weight at level four** (nor at any level). It must bound unweighted |Ψ_C| (|C| ≤ 4) and |D̂Ψ_C|
  (|C| ≤ 3) on N₀ ∩ D^κ. δ_w does carry μ^|I|.
- **New finding.** G^♯ − ĝ vanishes on N₀⁺ to order 2, not 3 (the paper's own cor:tl5-xt-data and
  rem:tl5-xt-background). R-SCOPE-W M3 and the brief say order 3. That holds for g′ − ĝ (the double-null development),
  not for G^♯ − ĝ (the wave-gauge data). So η₀ at level four is formed from the derivatives of h of orders 3 and 4 on
  N₀, and the order-3 term is not zero. 𝔰 = 0 on N₀.
- **Certification route (R).** G^♯ solves the reduced equation to all orders on N. So on N₀ the third and fourth
  transverse derivatives of h solve linear ODEs along the generators. Their coefficients are the seed's, and they are
  driven by the residual's jets ℒ_T²(2R̂ic), ℒ_T³(2R̂ic) on N₀ and by one corner jet E₄ at S. In chart components the
  system is diagonal, with closed-form integrating factors (D3′). No transport hierarchy of the development and no wave
  map is needed on N₀.
- On N₁ the same route gives the transverse jets of h. Each is a linear transport along the G^♯-null generator, from zero
  at S, bounded by a defect Gronwall (D7). The data part h|_N₁ needs ε₀ and the gauge vector ξ′. ξ′ needs the
  development's first transverse derivatives on N₁. That is the computation (X)/(T) need, but done about seventeen
  decades more accurately (estimated).
- **(X), (T).** They hold on N₀⁺ by thm:tl5-xt (a) (PROVED). On N₁ they reduce to 2ε₀ + 20.9 ε₁ < 1/100 with
  K̄₁ ≤ 0.11 (thm:tl5-xt (c), PROVED). The margin is large (estimated). The cost is small once the development side on
  N₁ is built.
- **The risk.** δ_w's part on N₁ is dominated by the unweighted word I = ∅, which needs |h| and its tangential
  derivatives on N₁ below about 10⁻²⁰. That means ε₀ ≲ 10⁻²⁰ and ε₁ ≲ 10⁻²¹ against the p1A set's ε^♯ = 1.88·10⁻¹⁷
  (estimated, FLOAT inputs). Nothing in the record measures ε₁.
- **Cost** (estimated): about 6–30 CPU-h per case. The development side on N₁ is shared by (1, D_A) and (1, D*). Memory
  is ≤ 2 GB and disk ≤ 1 GB. Proof cost is about 4–6 pages in the paper's style.
- **Built now, tested on the pilot:** everything except the comparison with η₀^♯ and ε^♯. η₀^♯ waits for K₃ (through
  𝔰₁) and for WP-I's R₀, r_M0, L_η, which are not built.

## 1. The obligations, stated exactly (task 1)

### 1.1 Where they enter

lem:appc-closing (C:1288) assumes ϱ ≤ ϱ^♯/10, 𝒮[s₄[2R̂ic]] ≤ s_ℵε^♯/10, **δ_w ≤ ε^♯** and **η₀ ≤ η₀^♯**, and concludes
(a) and (c) of thm:tl5-hfaleph4 (87:12000). Hypothesis (a) is η₀ < 𝔰₁. The appendix names η₀ and δ_w only there, with no
producer and no marker (confirmed by grep). The data of thm:tl5-hfaleph4 are G^♯ of thm:tl5-wg-data, which exist under
(X) and (T) (87:2745ff). P-APPC2 never mentions (X), (T), tl5-xt or wg-data (R-SCOPE-W M4, confirmed).

### 1.2 Order of contact on N₀⁺ (new; D1, PROVED (draft), resting on PROVED statements)

g′ and ĝ both agree with the seed to order 3 on N₀⁺ (lem:tl5-xt-seed-jets (a), lem:appc-approximant (b)). By
lem:tl5-xt-order (c) with m = 3, G^♯ − ĝ vanishes there with its derivatives of order ≤ 2. The paper says so twice:
cor:tl5-xt-data, "G^♯ − ĝ_♮ vanishes with its partial derivatives of order at most 2 at the points of N₀⁺", and
rem:tl5-xt-background, "for G^♯ − ĝ to vanish … of order at most k on N₀⁺ … ĝ − g′ is to vanish to order k + 1 there".

D1 gives the third derivative, ∂_v³h = −(dv ⊗ g′(J₄, ·) + sym). Here J₄ = ∂_v⁴Ψ is driven along the generators by
∂_v³Υ(g′), which is linear in E = ∂_v⁴(g′ − ĝ). E is G's error in carrying the development's fourth v-coefficient.
B-SOLV measured it on the pilot at ≤ 5·10⁻²⁸ (m) at order 4 and ≤ 1·10⁻²⁵ at order 5 (FLOAT, 45 digits, not an
enclosure). It is not zero, so h has order exactly 2 on N₀⁺ in general.

Consequences:
- R-SCOPE-W M3's "h vanishes to order 3 on N₀, so what remains are the v-derivatives of orders 4 to N + 1" is right for
  g′ − ĝ and wrong for h.
- M3's "those of g on N₀ are the development's" is wrong: g = G^♯ to all orders on N, and G^♯ differs from g′ from
  order 3 on, by the gauge.

### 1.3 η₀

Definition used (F5 of LEMMAS): lem:tl5-hf4-mixed (87:4931), "η₀ ≥ max(𝔰, |Ψ_C| (|C| ≤ 4), |D̂Ψ_C| (|C| ≤ 3)) on
N₀ ∩ Q(t, b)", with def:tl5-hf4-constants taking Q = Q(u*, v*). Here 𝔰 = max(|H|, |Ψ_B| (|B| ≤ 2), |D̂Ψ_B| (|B| ≤ 1),
|D̂²h|) (def:tl5-hf4-levels, 87:4805).

**Set.** N₀ ∩ D^κ = [−10, u*] × {1/2} × S³, because τ₁ = u on N₀ (PROVED (draft), D4). So u* = −2 for D_A and −11/10
for D*. The set ends at u*, not u⁺.

**Level four, exactly** (D4, PROVED (draft)). 𝔰 = 0 on N₀, and η₀ is the supremum over u ∈ [−10, u*] and the spheres of
max(|Π|, |dv||Π|, |ℒ_TΨ_TTT|, |ℒ_KΠ|, |dv||ℒ_KΠ|, |D̂Ψ_TTT|), where:
- Π = ℒ_T³h|_N₀ is the third transverse derivative and Φ₄ = D̂_ê₄(ℒ_T³h)|_N₀ the fourth;
- K runs over K₁₃, K₁₄, K₂₃, K₂₄ (K₁₂ and K₃₄ annihilate T²-invariant tensors);
- |ℒ_TΨ_TTT| ≤ |Φ₄ + c D̂_ê₃Π| + 2‖D̂T‖|Π|;
- |D̂Ψ_TTT|² = (|Φ₄|² + c²|D̂_ê₃Π|²)/(2cΩ̂²) + |∇̸Π|².

The norms are unweighted k-norms. Inputs:
- ℒ_T²(2R̂ic) and ℒ_T³(2R̂ic) on N₀;
- one and two angular derivatives of the first of these (the angular Laplacian of Π enters Φ₄'s equation). So R̂ic's
  derivatives of order ≤ 4 on N₀ are needed, beyond ϱ's |J| ≤ 3;
- the corner jet E₄ = ∂_v⁴(g_N − ĝ)(S).

**Threshold.** η₀^♯ = min(𝔰₁/2, r_ℵ/(2c_𝔯^η), 𝔰₁/(4c_𝔰^η)) (eq:appc-budgets). The value is 2.12617012606779915559·10⁻¹⁸
(FLOAT; WP-PROV §5.5, the same at the stub set and the p1A set, "R₀, r_M0 are not store inputs"), for (1, D_A). I found
no value for the D* cases in the record I read.

**Level six** (87 def:tl5-hf-levels at N = 6). 𝔰 = max(|H|, |Ψ_B| (|B| ≤ 4), |D̂Ψ_B| (|B| ≤ 3), |D̂²Ψ_B| (|B| ≤ 2)) no
longer vanishes on N₀. η₀ needs the transverse derivatives of h of orders 3 to 6, and R̂ic to order 6 on N₀ (certificates
with K = 6). See D §10.

### 1.4 δ_w

Definition (F6): δ_w² = Σ_(|I|≤N) μ^|I| (∫_N₁ e^(−φ)(e_o[Ψ_I] + 2Ω̂²|du(𝔟[Ψ_I])|) + ∫_N₀ e^(−φ)(e_i[Ψ_I] +
2Ω̂²|dv(𝔟[Ψ_I])|)), def:tl5-hf-constants. Threshold ε^♯ = min(η^♯/(40k^♯c_S), 𝔰₁(1 + √0.9)/(4k^♯c_𝔰^𝔜)). For (1, D_A) it
is 1.3613954854780234·10⁻¹⁶ at the stub set and 1.8818109096275802·10⁻¹⁷ at the p1A set (FLOAT, WP-PROV §5.5).
lem:tl5-hfxi-data (a) lets a budget δ^Ξ stand for δ_w; WPH's default is δ^Ξ = ε̄, "which H does not check" (WPH
l.120–123).

**On N₀** (D5, PROVED (draft)). H = 0, so 𝔟 = 0, and e_i holds only the derivatives along N₀. So only orders ≤ 4 of h
enter, not N + 1: lem:tl5-hfxi-data (b) with its full |D̂Ψ_I| is an over-bound on N₀. The nonzero words are TTT (weight
μ³) and TTTT and the sixteen words with three T and one K (weight μ⁴). This part is ≤ μ³𝒥₃ + μ⁴𝒥₄ with explicit
integrals of Π, Φ₄, ℒ_KΠ and their derivatives along N₀. With μ ≤ 3·10⁻⁵ it is negligible beside η₀'s demand
(estimated).

**On N₁** (D6–D8, PROVED (draft)). H ≠ 0 on N₁. The word I = ∅ has weight 1 and involves h|_N₁ itself and its first
tangential derivatives. These come from:
- g_N − ĝ: the rule's left edges against the cone data; and
- the gauge term. G^♯⁻¹ = g_N⁻¹ − (e^(−2W)/2)(ξ′ ⊗ e₄ + e₄ ⊗ ξ′) on N₁ (thm:tl5-wg-data), so |H| ≤ η_H := 2ε₀ +
  e^(−2W)|e₄|ξ₁ and |h| ≤ η_H/(1 − η_H) (D6). This answers SCOPE-W §6 item 3, "what G^♯ is on N₁".

Words with k letters T need the transverse jets Ξ_k = D̂_ê₃^k h on N₁, k ≤ 4. The 𝔟 term needs Ξ₅, multiplied by
|H| ≤ η_H. R̂ic's derivatives of order ≤ 4 on N₁ enter (D7).

Accuracy (estimated). The spheres on N₁ have R from 10.25 to about 11.7, so ∫_N₁ dμ dv ≈ 3 × 2π²R³ ≈ 10⁵, and its square
root is about 300. So δ_w ≤ ε^♯ needs pointwise
- |h|, |D̂_ê₄h|, |∇̸h| ≲ ε^♯/300 (≈ 6·10⁻²⁰ at the p1A set, before the factors 2Ω̂²z̲, cΩ̂² of e_o), and
- |Ξ_k| ≲ ε^♯ μ^(−k/2)/300.

The first needs ε₀ and |ξ′| ≲ 10⁻²⁰, and ξ′ ≤ ξ₁ ≈ 7 ε₁, so ε₁ ≲ 10⁻²¹.

**Level six.** Words |I| ≤ 6, Ξ_k to k = 6 (7 in 𝔟), R̂ic to order 6 on N₁.

### 1.5 (X) and (T)

On N₀⁺ both hold by thm:tl5-xt (a), because ĝ has the seed's 1-jet there (lem:appc-approximant (b)) (PROVED). On N₁,
thm:tl5-xt (c) (PROVED) needs (D9):
- ε₀ := max_N₁|g_N − ĝ| ≤ 1/4;
- 2ε₀ + 4.996(v* − 1/2)e^(K̄₁(v* − 1/2)) ε₁ < κ_m = 1/100, with ε₁ := max_N₁|D̂(g′ − ĝ)|, which includes ∂_u(g′ − ĝ),
  the development's first transverse derivatives;
- K̄₁ ≥ K₁, the formula of lem:tl5-xt-gauge (a) with ĝ's fields.

At v* = 7/2 and K̄₁ ≤ 0.11 this is 2ε₀ + 20.9ε₁ < 1/100 (4.996·3·e^0.33 = 20.85, computed). lem:tl5-xt-k1 gives
K₁ ≤ 𝔎 = 0.1038 only when ĝ = g_N on N₁ (PROVED). Appendix C's ĝ differs from g_N on N₁ by the rounding and the Radau
interpolation of def:appc-rule-data, so K₁ must be evaluated for ĝ. The expected excess is tiny (estimated). The demand
ε₁ < 4.8·10⁻⁴ is loose, and the same quantity enters δ_w at ≲ 10⁻²¹.

### 1.6 Thresholds against 𝔰₁ and K₃

| threshold | formula (eq:appc-budgets) | where 𝔰₁ enters | current value (1, D_A) |
|---|---|---|---|
| η₀^♯ | min(𝔰₁/2, r_ℵ/(2c_𝔯^η), 𝔰₁/(4c_𝔰^η)) | first and third terms | 2.126·10⁻¹⁸ (FLOAT), set by the 𝔯 term |
| ε^♯ | min(η^♯/(40k^♯c_S), 𝔰₁(1+√0.9)/(4k^♯c_𝔰^𝔜)) | second term | 1.36·10⁻¹⁶ stub / 1.88·10⁻¹⁷ p1A set (FLOAT) |
| κ_m | 1/100 | none | exact |

𝔰₁ = min(𝔰₀/2, c_*κ_m/2, 𝔰_θ) with 𝔰₀ = min(𝔰_♭, 1/(2K₃)) (lem:tl5-hfxi-thresholds (b)). WP-PROV's 𝔰₁ =
8586222425339459/2⁶⁶ ≈ 1.1636·10⁻⁴ (exact rational, model K₃). K₃ is unfinished in p1A. R-SCOPE-W M2 gives 𝔰₁ 0.93–7.76
times smaller if every hot leaf clears, and about 5,040 times smaller at maxlev (K₃ ≤ 13,856,468.9). η₀^♯'s binding term
is the 𝔯 term, unchanged between the two sets. It falls with K₃ only once 𝔰₁/(4c_𝔰^η) drops below it, and I cannot say
whether the maxlev case does that: c_𝔰^η = L_η/4 is not built.

Independently of K₃, R₀, r_M0 and L_η "are not built" (WPH l.135–136, citing SCOPE-R row T5). So η₀^♯ is itself a model
value until WP-I builds them. ε^♯ falls with 𝔰₁ once the fall exceeds the gap R-SCOPE-W M2 measures (at most about
0.87 decade).

### 1.7 Per case

| case | N₀ ∩ D^κ | length | (r_s/R_s(u*))^(3/2) | c(u*) | μ | ϱ_t | η₀^♯, ε^♯ |
|---|---|---|---|---|---|---|---|
| (1, D_A) | u ∈ [−10, −2] | 8 | 10.10 (FLOAT) | 0.375 | 10⁻⁵ | 10^(−20.47) | as in 1.6 (FLOAT) |
| (2, D*) | u ∈ [−10, −1.1] | 8.9 | 26.52 (FLOAT) | 0.0868 | 3·10⁻⁶ | 10^(−24.66) | not in the record read |
| (1, D*) | u ∈ [−10, −1.1] | 8.9 | 26.52 (FLOAT) | 0.0868 | 10⁻⁶ | 10^(−27.53) | not in the record read |

N₁ = {−10} × [1/2, 7/2] × S³ in every case. g_N depends only on the seed, so (1, D_A) and (1, D*) share the
development's side on N₁.

### 1.8 What is already bounded

- **Not enclosed anywhere:** η₀, δ_w, ε₀, ε₁ and K̄₁ for ĝ. I checked by grep in WPH, WP-PROV, B-SOLV, PROD-PREP,
  NRAY, I-RULE, S-RULE, APPC-PEND and N-APP1, and in P-APPC2. PROD-PREP, NRAY, I-RULE and S-RULE do not mention η₀, δ_w,
  (X) or (T).
- **FLOAT evidence:**
  - B-SOLV: the carried v-jets of G against the transport hierarchy on N₀ (orders 4–5 ≤ 10⁻²⁵, 6–7 ≤ 2·10⁻²¹; pilot
    s2A). This bears on η₀ (orders 3–4 of h), more than on δ_w, where the N₀ words carry μ³–μ⁴.
  - WP-PROV: the thresholds.
- **PROVED in the paper:**
  - thm:tl5-xt (a), for N₀⁺;
  - lem:tl5-xt-k1, for ĝ = g_N only;
  - lem:tl5-xt-rho, ∂_uR′ = ρ on N₁ by one quadrature;
  - R > 0, by S5 through lem:appc-analytic (iii) (R-SCOPE-W M4).
- **N_Ray's sweeps:** they settle the rule's N₁ data in G_R (C:1393), but do not bound g_N − ĝ: the sweeps are a
  Picard iteration in fixed point.

## 2. The μ weights at level four (task 2)

**Answer: η₀ is unweighted** (PROVED by reading the definitions):
- lem:tl5-hf-linfty defines η₀(p) as a supremum over N₀ ∩ Q(a, b) of max(𝔰, |Ψ_C| (|C| ≤ N), |D̂Ψ_C| (|C| ≤ N − 1)),
  with no weight.
- lem:tl5-hf4-mixed (87:4931) restates it at N = 4.
- def:tl5-hf4-constants takes it at τ₁ = u*, τ₂ = v*.
- Every later use carries η₀ unweighted: 𝔰_* (87:4629, 5000: "C_(∞,0)(p) η₀"), 𝔯_M and ε_M (87:4993–4994: "(2ϱ + η₀)",
  "μ² ϱ (ϱ + η₀)"), and thm:tl5-hfaleph4 (a), η₀ < 𝔰₁.
- Where a weight appears beside η₀ it is bounded by 1 and dropped (87:5439 "μ³ ≤ 1 in the terms with η₀", 87:6934
  "μ^((|B|+2)/2) η₀(p) ≤ η₀(p)").

So R-SCOPE-W M3's harder case holds. The fourth transverse derivatives of h on N₀ must be below η₀^♯ ≈ 2·10⁻¹⁸ at full
size, while the same words in δ_w carry μ^(3/2) to μ². A weighted η₀ would be a change to chapter 87. The uses at
87:4629–5000 carry no μ, so I see no gain from it and do not propose it.

## 3. Certification (task 3)

### 3.1 Route R: the reduced equation restricted to the cones (recommended)

g = G^♯ to all orders on N (lem:tl5-wg-jets), so L̂h + N(h) = 2R̂ic holds to all orders on N₀ and N₁.

**On N₀** (D2, D3, D3′, PROVED (draft)). T = ê₄ + cê₃ is the seed's static Killing field: U′(u) = 2/f(−u) for the seed's
null coordinate U = 2u − log((u+1)/(u−1)), checked. Because π^T = O((v−½)³), π^K = O((v−½)⁴), h = O((v−½)³) and
N(h) = O((v−½)⁴), the commutator and nonlinear terms vanish on N₀ for the words TT and TTT. The restricted equations are:

    D̂_ê₃Π = aΠ − Ω̂²ℒ_T²(2R̂ic),     D̂_ê₃Φ₄ = aΦ₄ + Ω̂²(𝔗₀[Π] + 2𝓡̂Π − ℒ_T³(2R̂ic)),     a = 3e^(2W_s)/R_s,

with Π = 0 and Φ₄ = 𝔐(E₄) on S. 𝔗₀ is an explicit second-order operator along N₀ with the seed's coefficients (D3 (c),
(3.2)), and 𝔐 an explicit linear map (3.3). In chart components the seed's connection along ∂_u is diagonal and
x-independent, so

    Π_μν(u, x) = −∫_(−10)^u F_μν(s, u) Ω̂_s²(s) (ℒ_T²2R̂ic)_μν(s, x) ds,
    F_μν(s, u) = (R_s(s)/R_s(u))^(3/2) (Ω̂_s²(u)/Ω̂_s²(s))^(n_u) (R_s(u)/R_s(s))^(n_A),

and the same holds for Φ₄ with its initial value. x-derivatives commute with these formulas. **No Gronwall and no
validated ODE solver is needed on N₀**: interval quadrature of closed-form factors against enclosed sources is enough.

**On N₁** (D7). Ξ_k = D̂_ê₃^k h|_N₁ solves D̂_L̃Ξ_k = 𝔞_kΞ_k + 𝔉_k along L̃ = ∂_v + β^A∂_A, the G^♯-null generator of N₁
(G^♯^(uu) = 0 there; |β| = O(|H|)), with Ξ_k = 0 on S because h = 0 on N₀. The system is triangular in k. It is bounded
by Gronwall in the k-norm (with |𝔇_V(A, A)| ≤ 4|ω(V)||A|², proved in D7) or, better, by the defect method: a
high-precision float solution, its defect enclosed, and Gronwall on the difference. The coefficients come from ĝ on the
left edges, which is not the seed, so the system is x-dependent and oscillatory and there is no closed form. The data
part h|_N₁ needs ε₀ (interval evaluation of the cone data, with R from a validated Raychaudhuri solve) and ξ′ (a linear
transport, eq:tl5-wg-transport, with source Υ(g′)). Υ(g′) needs the development's first transverse derivatives (ρ by one
quadrature; ∂_uγ′, ∂_uW′ by linear equations along v; lem:tl5-cip-jets (b)).

**Inputs of the residual.** Its jets of order ≤ 4 on the two edges v = 1/2 (first-row cells) and u = −10 (first-column
cells), in two tiers:
- Tier 1: S5's cell certificates B^(ab)_(ij,α) with |α| ≤ K = 4 (C:1200ff) bound the edges, because a cell supremum
  bounds its edge. No new computation, once p1A has finished.
- Tier 2: a dedicated 1D enclosure on the edges, if tier 1's cell suprema are too coarse.

The conversion from the chart derivatives of f̃_ab to |ℒ^J R̂ic| is lem:tl5-hfxi-residual (d), but at order 4; it is
stated for order ≤ N − 1 = 3 (reader check).

### 3.2 Route D: the development's hierarchy and the wave map (cross-check only)

Enclose g′'s v-jets of orders 4–5 on N₀ (B-SOLV's hierarchy in interval arithmetic: linear systems along u, pointwise in
x at order 4 per N-APP1). Compare them with G's first-row values. Then transport the wave-map jets J₄, J₅ (D1) and
convert to G^♯'s jets at orders 3–4 (D1 gives order 3 only).

On N₁ it would need the development's transverse jets to order 5 (6 for 𝔟) and the wave-map jets to order 6. The
paper would need the explicit hierarchy equations and the matrices M₄, M₅ of lem:tl5-wg-wavemap.

### 3.3 Comparison

| | Route R (N₀ closed form, N₁ defect) | Route D | Reference part (Placement 3a (ii)) |
|---|---|---|---|
| new inputs | residual jets on two edges (order ≤ 4), E₄, cone data, development's first transverse derivatives on N₁ | development's jets to order 5 (N₀) and 5–6 (N₁), wave-map jets to 6 | a definition in sec:appc-rule |
| proof burden | D1–D9, about 4–6 pages (estimated) | hierarchy and wave-map equations explicit, about 8–12 pages (estimated) | does not remove the certification: the carried jets are approximate, so η₀ still needs a bound by R or D |
| accuracy on N₀ | sets of tier 1 or tier 2 (§3.4) | as good as the interval hierarchy | — |
| code | quadrature on N₀; one defect solver on N₁ | two hierarchies and the wave map | more table entries (N-APP1 cost note) |

Recommendation: route R everywhere, with route D's FLOAT jets (B-SOLV's jets_s2A) as the independent selftest on the
pilot. On the pilot the two must agree to FLOAT accuracy.

### 3.4 Accuracy per threshold (estimated, from FLOAT thresholds)

- **η₀ ≤ η₀^♯ = 2.1·10⁻¹⁸ (1, D_A).** Give half to the residual part and half to the corner. The residual part is about
  F·|dv|·(u* + 10)·sup Ω̂²|S| ≲ 10 × 1.6 × 8 × sup Ω̂²|S|, so sup Ω̂²|ℒ_T²2R̂ic|, |ℒ_T³2R̂ic| on N₀ must be
  ≲ 8·10⁻²¹. That is about 2.4 times ϱ_t = 3.4·10⁻²¹. So tier 1 passes only if the first-row cells' certificates sit
  about at or below ϱ_t, which is marginal.
  - If the edge values are at B-SOLV's FLOAT level (the carried jets agree to 10⁻²⁵), tier 2 passes by about four
    decades.
  - On D* the factor F·|dv| is about 26.5 × 2.9 ≈ 76 (against 10.1 × 1.6 ≈ 16 on D_A, both with Ω̂² taken as
    e^(2W_s), an assumption the reader checks), so with the longer interval the demand is about five times sharper
    relative to η₀^♯.
  - The corner needs |𝔐(E₄)| ≲ 10⁻¹⁹. E₄ is the rule's representation error at v = 1/2, an endpoint the Radau nodes
    exclude; its expected size is near the quantum (estimated).
- **δ_w ≤ ε^♯.** The N₁ demands of §1.4 apply (ε₀, |ξ′| ≲ 10⁻²⁰, ε₁ ≲ 10⁻²¹, |Ξ_k| ≲ ε^♯μ^(−k/2)/300). The development
  side on N₁ must be enclosed to about 25 digits for the low orders and to about 10⁻⁷ at k = 4 on (1, D_A).
- **(X), (T).** Anything better than ε₁ ≈ 10⁻⁴ is enough.

### 3.5 What the paper must prove

D1, D2, D3 with D3′, D4, D5, D6, D7, D8 and D9 (S/sdata/LEMMAS.md). Proposed placement:
- D1–D5 as one lemma of Appendix C, "lem:appc-data", parts (a)–(c): the contact order, the transport and closed form on
  N₀, and the bound (4.1) of η₀ and the N₀ part of δ_w.
- D6–D8 as its parts (d)–(e).
- D9 as a remark citing thm:tl5-xt.

The general facts (D2, D7) could instead sit in chapter 87 beside lem:tl5-hfxi-data. That is a chapter change, so I
leave it to the author. Reader checks are listed in D §11.

## 4. Cost per case and what waits (task 4), all estimated

| step | (1, D_A) | (2, D*) | (1, D*) | basis |
|---|---|---|---|---|
| N₀: closed-form quadrature, η₀ and δ_w's N₀ part | ≤ 0.1 CPU-h, ≤ 200 MB | same | same | 1D interval quadrature over [−10, u*] × x-boxes |
| N₀ edge enclosures, tier 1 | 0 | 0 | 0 | read from S5/p1A cell certificates |
| N₀ edge enclosures, tier 2 (if needed) | a few CPU-h | a few CPU-h | a few CPU-h | one row of cells, 1D in t, against S5's 3D cells |
| corner E₄ | < 0.01 CPU-h | same | same | 1D in x |
| N₁ development side (D_R, ρ, ∂_uγ′, ∂_uW′, Υ, ξ′) | 1–5 CPU-h, ≤ 1 GB | 1–5 CPU-h | shared with (1, D_A) | validated linear ODEs in v, about 40 digits, x-boxes |
| N₁ ĝ side and Ξ₁…Ξ₄ by the defect method, left-edge residual jets | 5–25 CPU-h, ≤ 2 GB, ≤ 1 GB disk | same | same | ĝ's derivatives to order 6 on the left edges, as in S5's machinery |
| ε₀, ε₁, K̄₁ and (9.1) | < 0.1 CPU-h | same | same | sup over N₁ |
| total | about 6–30 CPU-h | about 6–30 | about 5–25 | |

That is about 20–90 CPU-h for the three cases. Level six adds the orders 5–6 on N₀ (x-coupled Gronwall in place of the
closed form) and Ξ₅, Ξ₆ on N₁: about twice the N₁ cost (estimated).

**Can be built and tested now:**
- the seed-coefficient module and the quadrature on N₀;
- the corner;
- the N₁ development side (it depends only on the seeds);
- the defect solver, on the pilot stores (B-SOLV's s2A, as a read-only copy), with route D as the cross-check.

**Waits for p1A** (DONE.json complete and refine.log's last hot empty, SCOPE-W §6 item 10): tier-1 edge bounds for
(1, D_A) and that case's left-edge cells. The other two cases wait for their own stores.

**Waits for K₃ and WP-I:** η₀^♯ and ε^♯, through 𝔰₁ and through R₀, r_M0, L_η. Every comparison must be held against one
H run (WP-PROV's hbind: one set, one 𝔰₁).

## 5. Markers for Appendix C at merge (task 5)

The appendix's vocabulary has only computational-appc-* markers (C: grep), and the chapters carry none. Proposed, in the
same style.

1. In lem:appc-closing's proof, after "The other two are conditions on the data of [[thm:tl5-hfaleph4]]", add:

   > ; for each case they are verified by [[lem:appc-data]] with the numbers of the table below ⟨to be entered⟩
   > [[pending:computational-appc-data-1a]], [[pending:computational-appc-data-2d]],
   [[pending:computational-appc-data-1d]].

2. A new paragraph in sec:appc-outcomes, before lem:appc-closing:

   > The data of [[thm:tl5-hfaleph4]] are G^♯ of [[thm:tl5-wg-data]]. Its hypotheses (X) and (T) hold on N₀⁺ by
   > [[thm:tl5-xt]] (a), as ĝ agrees with the seed to order 3 there ([[lem:appc-approximant]] (b)), and on N₁ by
   > [[thm:tl5-xt]] (c), with the numbers ε₀, ε₁ and K̄₁ of each case ⟨to be entered⟩
   > [[pending:computational-appc-gauge-1a]], [[pending:computational-appc-gauge-2d]],
   [[pending:computational-appc-gauge-1d]]. > The difference G^♯ − ĝ vanishes on N₀⁺ to order 2, not 3
   ([[cor:tl5-xt-data]]), so η₀ is formed from its > derivatives of orders 3 and 4 there.

3. Columns added to the outcome table (C:1259ff): "η₀ against η₀^♯ | δ_w against ε^♯ | ε₀, ε₁, K̄₁", each ⟨to be entered⟩
   with the two markers of its case.

4. lem:appc-data (D1–D8, condensed). If it is merged before a reader has checked it, its proof is marked
   [[pending:proof-appc-data]], a new kind of marker the merger must admit or replace.

5. In Placement, a new item beside the computational ones:

   > [[pending:computational-appc-data-1a]], -2d, -1d and [[pending:computational-appc-gauge-1a]], -2d, -1d: the
   > enclosures of η₀ and δ_w ([[lem:appc-data]]) and of ε₀, ε₁ and K̄₁ ([[thm:tl5-xt]] (c)) for each case, with the
   > enclosures of the residual on the edges v = 1/2 and u = −10 that they use, formed against the targets of
   > [[pending:computational-appc-targets]] from one run with one 𝔰₁.

6. Placement 3a, wording. Replace "hypothesis (a) of [[thm:tl5-hf]] on N₀ is either weakened to a certified mismatch or
   met by a reference part" with:

   > hypothesis (a) of [[thm:tl5-hf]], η₀ < 𝔰₁ with η₀ formed from G^♯ − ĝ on N₀, is met by a certified bound of that
   > difference ([[lem:appc-data]]), with or without a reference part

   Hypothesis (a) as stated already is the certified mismatch.

## 6. Further obligations of the same kind (task 6)

1. **Order 2, not 3** (§1.2). η₀'s order-3 term is nonzero, so the certificate starts at the third transverse derivative.
   This affects SCOPE-W (fixed copy) and R-SCOPE-W M3 alike.
2. **R̂ic to order 4 on N₀** enters η₀, through the angular Laplacian of Π in Φ₄'s equation. That is beyond ϱ (|J| ≤ 3)
   and beyond B^ϱ_ij (order ≤ 3), inside B^(ab) with K = 4. lem:tl5-hfxi-residual (d) is stated for order ≤ N − 1.
3. **δ_w's N₁ part needs the gauge vector ξ′**, because G^♯ ≠ g_N on N₁, and needs it at about 10⁻²⁰. R-SCOPE-W M4 treats
   ε₁ only for (X)/(T), where 5·10⁻⁴ is enough. The same computation, about seventeen decades sharper, is the likely
   binding item (estimated).
4. **δ_w's N₁ part needs the transverse jets of G^♯ − ĝ on N₁ to order 4**, and order 5 inside 𝔟 times |H|. Neither
   report prices them; they price the cone data only.
5. **The corner jet E₄** (the rule's value at v = 1/2, which no Radau node holds) enters η₀ through Φ₄(S).
6. **η₀^♯'s own coefficients are not built** (R₀, r_M0, L_η; WPH l.135–136). The threshold is a model value whatever K₃
   turns out to be.
7. **lem:tl5-hfxi-data (b) over-bounds on N₀.** Using def:tl5-hf-constants directly there needs no order-5 jets.
8. **Placement 3a's "weakened" is stale**, and its reference-part branch does not remove the certification (§3.3, §5
   item 6).
9. **K₁ ≤ 0.1038 is proved only for ĝ = g_N on N₁.** Appendix C must evaluate K̄₁ for its own ĝ (§1.5).

## 7. The builder's task, in order

| # | task | what its reader must check |
|---|---|---|
| B1 | Seed-coefficient module on N₀ in interval arithmetic: R_s(u, 1/2) from G(R) = H(u, 1/2), e^(2W_s), Ω̂_s, λ, F_μν of (3.4), the frame change (0.1), the coefficients of 𝔗₀ (∆̸, 3f(R_s)/(4Ω̂²R_s), 𝒞(ê₄, ê₃)), 𝓡̂, ‖D̂T‖. Selftest: a manufactured source with a known solution, and r_s = 10.2475603902, (r_s/R_s(−2))^(3/2) = 10.1015 (FLOAT here). | (F3) against chapter 87's seed form (Ω̂ against W); D3′'s diagonal form |
| B2 | Corner: E₄ and 𝔐(E₄) per case (cone data at v = 1/2 against the left-edge polynomial extrapolated to the endpoint). | (3.3) against D1's computation; that the R- and W-components of E₄ come only from the rule's side (D_R = O((v − 1/2)⁸), G^W = 0) |
| B3 | Edge bounds on N₀: tier 1 from the case's cell certificates (|α| ≤ 4) on the first row, converted to |ℒ^J R̂ic| for J ∈ {TT, TTT, KTT, KKTT, KTTT}; tier 2 only if B5 fails. | lem:tl5-hfxi-residual (d) at order 4; that the cells cover [−10, u*] × {1/2} |
| B4 | N₁ development side per seed: validated D_R (eq:cone-raychaudhuri), ρ = ∂_uR′ (lem:tl5-xt-rho), ∂_uγ′ and ∂_uW′ (lem:tl5-cip-jets (b)), Υ(g′), and ξ′ with its tangential derivatives (eq:tl5-wg-transport). | the equations against the cited lemmas; the x-boxes cover [−1, 1] |
| B5 | η₀ by (4.1) with (3.5), and δ_w's N₀ part by D5, per case. | D4's list of words and their multiplicities; the sup over u ≤ u* |
| B6 | ε₀, ε₁ and K̄₁ per case, and (9.1). | thm:tl5-xt (c)'s hypotheses, including ε₀ ≤ 1/4 |
| B7 | N₁ hierarchy Ξ₁…Ξ₄ (Ξ₅ crude) by the defect method, with left-edge residual jets of order ≤ 4 and ĝ's jets of order ≤ 6 on the left edges. | D7's structure (∂_uH^(uu) the only extra Ξ_k coefficient); the defect enclosure; zero initial values on S |
| B8 | δ_w's N₁ part by (8.1), the total δ_w, and the comparisons δ_w ≤ ε^♯ and η₀ ≤ η₀^♯ against one H run's targets (hbind). | the binding to one set; the weights μ^|I|; z and z̲ as Appendix C fixes them |
| B9 | On the pilot only, before any case: route R's Π and Φ₄ against B-SOLV's FLOAT jets through D1 (route D at order 3), as an independent check. | agreement to FLOAT level |
| B10 | Level six, only if Placement 3a's N ≥ 6 branch is taken. | D §10 |

B1, B2, B4, B7 and B9 can be built now. B3 for (1, D_A) waits for p1A. B5, B6 and B8 compare against thresholds, which
wait for K₃ and WP-I.

## 8. Left open

1. Every size. No enclosure of η₀, δ_w, ε₀, ε₁ or K̄₁ exists. My magnitudes are estimates from FLOAT thresholds and
   FLOAT jets.
2. Whether δ_w's N₁ part fits ε^♯. It needs ε₁ ≲ 10⁻²¹ (estimated). No record compares the solver's ∂_u at u = −10 with
   the development's, and that comparison can be run on the pilot now (FLOAT).
3. Whether tier 1 is fine enough on N₀ for (1, D_A): marginal at the ϱ_t level (§3.4). I did not read p1A's store or
   check that it keeps first-row and first-column cell bounds at |α| ≤ 4 in usable form.
4. The thresholds: K₃ (p1A), and R₀, r_M0, L_η (WP-I). For the D* cases I found no η₀^♯ or ε^♯.
5. The functions z and z̲ that Appendix C uses in e_o and e_i. They scale δ_w's estimate, and I did not check them.
6. The reader checks of D §11, among them the seed's Christoffel symbols in chapter 87's form, the commutator
   bookkeeping, the order-4 form of lem:tl5-hfxi-residual (d), and the quasilinear structure used in D7.
7. Level six is sketched (D §10), not drafted.
8. Where the general lemmas go: Appendix C or chapter 87 (§3.5).

## Files

- Report: S/reader/reports/S-DATA.md (this file).
- Draft lemmas: S/sdata/LEMMAS.md.
- Notes: S/sdata/NOTES.md.
- Computation: S/sdata/seedgrowth.py (FLOAT check of R_s along N₀ and of the growth factor).
