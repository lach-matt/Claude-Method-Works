# WPP: the products of level four (P1–P4) and the point functions of M4, in Ball arithmetic on provider inputs

DRAFT (2026-12-11, written while the (1, D*) and (2, D*) evaluator runs are going; sections 4 and 5 are completed at the
end of the run).

## 1. Transcription (chapters/87-ten-l5.md, md5 134adfed, 12,077 lines, level four, index ℵ)

Every line number is of the current chapter (md5 134adfed). SCOPE-R cites the previous version (6a21e38a); its lines
after 6015 are 43 to 57 lower than these.

### 1.1 How the forms reach index ℵ

The products are defined once and then changed only by replacement lists. The chain that reaches the forms
thm:tl5-hfaleph4 uses (11984; its proof, "The products", 12004–12016) is:

1. def:tl5-hfs-bounds (5622–5641): the counts 𝔠^♮_n and 𝔠^♮_n(ν), with 𝔤₁ := 1 + 2𝔰_♭ (5623) and 𝔤₀ := √5 + 1/4
   (4422).
2. lem:tl5-hfs-products (5768–5771): 𝔨_A := 2k₁^μ + 2, 𝔨_B := max(𝔷, 2), 𝔓 := max(𝔨_A 𝔰_P⁰, 𝔨_B 𝔰_P). The constants
   are in def:tl5-hfs-constants (5822–5836): 𝔤_(𝒥,s) (5829), 𝔎, 𝔎_ϱ and 𝔎₀ (5831), and 𝔞_(o,s), 𝔞_(i,s), 𝔟_(o,s) and
   𝔟_(i,s) (5832–5834).
3. lem:tl5-hfq-m (6211–6214): 𝔠^Mq₁ and 𝔠^Mq₂.
4. lem:tl5-hfv-rec (6409–6416): C_P^v, C_(P,ϱ)^v and C_(P,0)^v, each with the factor 2 in front of its maximum.
   def:tl5-hfv-constants (6429–6436) replaces:
   - 𝔣₂ by 𝔣₂^o in 𝔞_(o,s) and 𝔟_(o,s), and by 𝔣₂^i in 𝔞_(i,s) and 𝔟_(i,s);
   - 𝔨_B by max(𝔷, 𝔤₁) in 𝔎, 𝔎_ϱ and 𝔎₀;
   - C_P^♮, C_(P,ϱ)^♮ and C_(P,0)^♮ by the three of lem:tl5-hfv-rec (6433–6434).
5. lem:tl5-hfy-abs (6571–6582) replaces:
   - 2(k₁ + 1) by (k₁ + 2𝔵)/(1 − 𝔵), and so in 𝔨_A (6578–6579);
   - the factor 2 in front of the maxima of C_P^v, C_(P,ϱ)^v and C_(P,0)^v by 1/(1 − 𝔵) (6581–6582).
6. lem:tl5-hfd-words (7356–7371): 𝔠^D_n(ν′) and 𝔠^(D,7)_n(ν′) with χ (7360–7363). def:tl5-hfd-constants (7404–7419)
   puts 𝔎^D, 𝔎^D_ϱ and 𝔎^D₀ (7413–7418) in place of 𝔤_(𝒥,s)𝔎, 𝔤_(𝒥,s)𝔎_ϱ and 𝔤_(𝒥,s)𝔎₀ (7409–7411), with C_P^v,
   C_(P,ϱ)^v and C_(P,0)^v at N = 4 (7418). It keeps 𝔤_(𝒥,s) in the minimum of ε_(w,q) (7418–7419).
7. Index l (7628–7640): 𝔠^ϱ_n (eq:tl5-hfe-rho 7557–7558), 𝔤^l_(ϱ,t) (7634), 𝔤^l_(ϱ,q) (7635), and
   𝔤_ϱ^l = min(𝔤^l_(ϱ,q), 𝔤^l_(ϱ,t)) at N = 4 (7637–7638). 𝔤_(ϱ,q) is at 6307.
8. Index c (def:tl5-hfc-constants 7782–7786): 𝔤₁C_S^l and 𝔤₁C_(0,0) in place of 2C_S^l and 2C_(0,0), in 𝔎 and 𝔎₀ and
   at the sites of lem:tl5-hfc-h.
9. Index f (def:tl5-hff-constants 7967–7972): C_P⁰ := max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0))
   (7968–7969), put in place of 𝔤₁C_S^l and 𝔤₁C_(0,0) in 𝔎, 𝔎₀ and at the sites of lem:tl5-hfc-h (7970).
10. Index ψ (def:tl5-hfpsi-constants 9555; 9566–9568): (1 − 𝔵^ψ_q)⁻¹ in front of the maxima defining C_P^v, C_(P,ϱ)^v
    and C_(P,0)^v.
11. Index Θ (def:tl5-hftheta-constants 9817; 9827–9829): 1 − 𝔵^ψ and 2𝔵^ψ in place of 1 − 𝔵^z and 2𝔵^z "in 𝔨_A". The
    same clause stands at index Ξ (10458).
12. Indices j (10974–10975), Π (10691) and Ω (11356–11359): new forms of C_S^h, C_S^f, C₁ and 𝔨_rec. The text lists
    C_P⁰ = max(𝔤₁ C_S^(h,·), C_S^(f,·)), C_P^v, 𝔎 and 𝔎^D among "the constants formed from these". The products keep
    their forms; only their inputs change.
13. Index ℵ (def:tl5-hfaleph-constants 11959–11974):
    - first, α_𝔄^(j,ν′,ℵ) in the k₁'s, and so in 𝔨_A, the first-order constants, 𝔨_rec, C_P^v, 𝔎 and 𝔎^D (11961–11965);
    - second, 𝔎^ℵ (eq:tl5-hfaleph-kd 11969–11972) in place of 𝔎^D wherever it enters, with C_P′ and 𝔎′ (11966–11967);
    - 𝔎^D_ϱ and 𝔎^D₀ are kept in their forms with index ℵ (11974).
14. The counts by kind: lem:tl5-hfaleph-kinds (11794–11824), eq:tl5-hfaleph-counts (11803–11810). Their forms at ν′
    are at 11812, and the add-up identity is (b), 11823–11824.

### 1.2 The quantities, as built

"Input" means a provider name (§2.4): a letter, a coupling, a k₁, a zeroth-order, first-order or recovery constant, a
rate factor, or an absorption. None of these is built here.

| # | quantity | form at index ℵ, as built | text (87:line) | `wpp.py` | evaluator (levelM_dz 38c26247) |
|---|---|---|---|---|---|
| P1 | 𝔠^♮_n, 𝔠^♮_n(ν) | 𝔠^(2♮)_n + 𝔰_♭𝔠^(3♮)_n with λ^♮, b^♮_g, β₁^♮, β₂^♮, λ̂^♮; at ν by ν^(a/2)Λ_a, ν^(a/2)Λ^R_a | 5622–5641 | `aleph.Kinds` → `k3b.Nat`, `c2`, `c3` (`cnat`); at ν = μ^θ `P1.csn` | `cg2.Nat`, `c2`, `c3` (2109–2110) |
| P1 | 𝔠^D_n(μ), 𝔠^(D,7)_n(μ) | 16Σ⁴_n λ̂(μ)λ̂(μ); 16Σ⁴_n λ̂(7μ)λ̂(7μ) 7^(min(k₃,k₄)/2) χ(k), with χ(0,0,2,2) = 0 at N = 4 | 7360–7363 | `aleph.Kinds` (`cD`, `cD7`) | `cD`, `cD7` (2134–2135) |
| P1 | 𝔮_(jj′) | 𝔮_(jj′) ≤ 𝔮^Ξ_(jj′): 𝔮^Ξ_(jj) = 1, 𝔮^Ξ_(jj′) = Σ_(m=0)^(j−1) C(j, m+1) ℋ_m 𝔮^Ξ_(j−1−m,j′); ℋ_m an input (`H0`–`H3`) | 10082, (a) 10087 | `qxi` | `qq` (147–162), ℋ_m = `Q11` |
| P1 | 𝔤's | 𝔤_(𝒥,s) (5829); 𝔤_(ϱ,q) (6307); 𝔤^l_(ϱ,t), 𝔤^l_(ϱ,q) with 𝔠^ϱ (7634–7635, 7557–7558); 𝔤_ϱ^l = min (7637–7638) | as shown | `P1.gJs`, `grq`, `grt`, `grql`, `grhol` | `gx`, `gRq`, `gxr`, `THPl` |
| P1 | 𝔠^Mq₁, 𝔠^Mq₂ | 480 + 96𝔤₁(𝔤₀ + √5)𝔰_♭ = (480 + 24𝔤₁𝔰_♭) + 192𝔤₁𝔰_♭√5, exact in ℚ(√5); 4 + 4𝔤₁𝔰_♭(2 + 𝔤₁𝔰_♭), exact rational | 6214 | `cMq` | 2131 |
| P2 | 𝔠^(β), 𝔠^(o), 𝔠^(v), 𝔠^(δ), 𝔠^(𝔷) at ν′ = μ | eq:tl5-hfaleph-counts with β₁^≤, β₁^> (11800–11810) | 11794–11824 | `aleph.Kinds` (PORT-B, imported) | P27 block (`cB27`, `cR27`, `cV27`, `cO27`, `cZ27`, 2142–2160) |
| P3 | 𝔨_A | (k₁^μ + 2𝔵^ψ)/(1 − 𝔵^ψ); k₁^μ = k₁^(3,μ) at index ℵ is an input | 5770 → 6578–6579 → 9827–9829 | `products` `kA` | 2084 (P23REC) |
| P3 | 𝔨_B | max(𝔷, 𝔤₁) | 5770 → 6433 | `kB` | 2108 |
| P3 | 𝔰_P⁰, 𝔰_P′, 𝔓′, 𝔓 (bounds) | coefficient triples of (e^(φ/2)Y_s, ϱ, η₀): (C_P⁰, 0, C_(P,0)⁰), (C_P′, C_(P,ϱ)^v, C_(P,0)^v), (𝔎′, 𝔎_ϱ, 𝔎₀), (𝔎, 𝔎_ϱ, 𝔎₀); and 𝔨_B𝔰_P⁰, 𝔨_B𝔰_P′ | 12010–12015 (definitions 11798–11799, 5771) | `sP0`, `sPp`, `Pp`, `P`, `kBsP0`, `kBsPp` | — (the evaluator forms the K's only) |
| P4 | C_P⁰, C_(P,0)⁰ | max(𝔤₁C_S^h, C_S^f), max(𝔤₁C_(0,0)^h, C_(0,0)); or given directly | 6415 → 7783 → 7968–7969; inputs at index Ω 11356–11357 | `CP0`, `CP00` | `CP0v`, `CP00v` (1732) |
| P4 | C_P^v, C_(P,ϱ)^v, C_(P,0)^v | (1 − 𝔵^ψ_q)⁻¹ max(C_P⁰, C₁, 𝔨_rec); (1 − 𝔵^ψ_q)⁻¹ max(C_(1,ϱ), 𝔨_rec^ϱ + k₂); (1 − 𝔵^ψ_q)⁻¹ max(C_(P,0)⁰, C_(1,0), 𝔨_rec^0) | 6415–6416 → 6582 → 9566–9567 | `CPv`, `CPr`, `CPz` | `CP`, `CPr`, `CP0` (1737ff) |
| P4 | C_P′, 𝔎′ | max(C_P⁰, C₁); max(C_P⁰𝔨_A, C_P′𝔨_B) | 11966–11967 | `CPp`, `Kp` | `CPp_`, `KKp_` (2201) |
| P4 | 𝔎, 𝔎_ϱ, 𝔎₀ | max(C_P⁰𝔨_A, C_P^v𝔨_B); C_(P,ϱ)^v𝔨_B; max(C_(P,0)⁰𝔨_A, C_(P,0)^v𝔨_B) | 5831 → 6433 → 7783 → 7968–7970; 12012 | `K`, `Kr`, `K0` | `KK`, `KKr`, `KK0` (2197) |
| P4 | 𝔎^D, 𝔎^D_ϱ, 𝔎^D₀ | (Σ_j (Σ_(j′≤j) μ^((j−j′)/2) 𝔮_(jj′) (𝔠^(D,7)_(j′)(μ) C + 7^(j′/2)(𝔠^♮_(j′)(μ) − 𝔠^D_(j′)(μ) + 1) K))²)^(1/2), with (C, K) = (C_P^v, 𝔎), (C_(P,ϱ)^v, 𝔎_ϱ), (C_(P,0)^v, 𝔎₀) | 7413–7418 | `KD`, `KDr`, `KD0` via `P1.aD`, `bD` | `KDf`, `KDr`·`CPr` (2193–2199) |
| P4 | 𝔎^ℵ | eq:tl5-hfaleph-kd | 11969–11972 | `P1.Kaleph` | `KDn_` (2202–2204) |
| P4 | 𝔑^M's coefficients | 𝔠^Mq₁, 𝔠^Mq₂ (as P1) | 6213–6214 | `cMq`, provider scalars `cMq1`, `cMq2` (PROVED) | 2131 |
| M4 | 𝔞_o, 𝔞_i | 𝔣₀C_P^v + 𝔣₂^o𝔎^ℵ; 𝔣₁C_P^v + 𝔣₂^i𝔎^ℵ | 5832 → 7409–7411 → 6432–6434 → 11966 | `ao`, `ai` | `e['ao']`, `e['ai']` (2210) |
| M4 | coefficients of ϱ and η₀ in 𝔟_o, 𝔟_i | 𝔣₀C_(P,ϱ)^v + 𝔣₂^o𝔎^D_ϱ, 𝔣₀C_(P,0)^v + 𝔣₂^o𝔎^D₀; the same with 𝔣₁, 𝔣₂^i | 5833–5834 → 7409–7411 → 6432–6434; kept at ℵ 11974 | `bro`, `b0o`, `bri`, `b0i` | `Rrho`, `R0` integrands (2212–2213) |

Three points of reading:

- **𝔨_B in 𝔎′ and 𝔎^ℵ.** The replacement list of def:tl5-hfv-constants (6433) names 𝔎, 𝔎_ϱ and 𝔎₀. 𝔎′ and 𝔎^ℵ are
  first defined at index ℵ, "every number in its form with index ℵ" (11974). I read 𝔨_B there as max(𝔷, 𝔤₁), the
  form 𝔨_B has at every index after v. lem:tl5-hfaleph-kinds needs only 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B (11861), which this form
  meets, and the evaluator uses it too (`kB` at 2108 in `KKp_` and `KDn_`). This is a reading, not a quotation.
  max(𝔷, 2) would be larger.
- **The q's.** The text's 𝔮_(jj′) is an operator norm (4263). What is formed is 𝔮^Ξ_(jj′) of eq:tl5-hfxi-recursion,
  an upper bound of it by (a) (10087), from the couplings ℋ_m. WP-D supplies those. The evaluator does the same, with
  its `Q11` as ℋ_m.
- **The triples of P3.** 𝔰_P⁰, 𝔰_P′, 𝔓′ and 𝔓 are quantities of the solution, not constants. What is built are the
  coefficients of their bounds in the proof of thm:tl5-hfaleph4 (12010–12015). The middle coefficient of 𝔰_P⁰ is 0.

### 1.3 What is not built here, and why

- **The rate factors 𝔣₀, 𝔣₁, 𝔣₂^o and 𝔣₂^i are inputs.**
  - 𝔣₀ and 𝔣₁ (5825–5826) are letter-free: ϰ₀ (4616, which PORT-B item 4 encloses per order-1 cell), |T|, ‖𝒞_(·0)‖,
    z̲ and c.
  - 𝔣₂^o and 𝔣₂^i (lem:tl5-hfv-conv 6394–6399) switch branch on c/z̲² + 1/z̲ ≤ 2.
  - The evaluator replaces 𝔣₂^o and 𝔣₂^i in three later branches (levelM_dz 661–698: by families, by the dominant
    density, by slices). That is a transcription of its own and is outside P1–P4.
- **The letters, the couplings, the k₁'s and the constants of orders zero and one are inputs.** The constants are
  C_S^h, C_S^f, C_(0,0)^h and C_(0,0) (or C_P⁰ and C_(P,0)⁰ directly), C₁, C_(1,ϱ), C_(1,0), 𝔨_rec, 𝔨_rec^ϱ, 𝔨_rec^0
  and k₂. WPF builds these, and PORT-B's item 4 builds C_P⁰.
- **𝔵^ψ and 𝔵^ψ_q are per-case inputs** from the closing's choice (WP-H).
- **The factors of M1 and M2** (𝔛^Λ_(1,t), 𝔛^Ω_(2,t) and the 𝔜's) are formed by SLAB-G's `integrals.py` from point
  functions it takes from its provider. None of them is taken whole, so none is missing. What SLAB-G took whole from its
  stub were 𝔞_o and 𝔞_i (and the coefficients of 𝔟_o and 𝔟_i), and those are built here (row M4).

## 2. Machinery and interfaces

### 2.1 Arithmetic

- **Ball arithmetic.** RIG-FAST's midpoint–radius Balls with outward rounding (`lib/ball.py`, 379625b6, the same file
  as PORT-B's and SLAB-G's).
- **Exact numbers.** The rational numbers 𝔰_♭, μ, 𝔤₁, the coefficients of 𝔠^Mq₁ and 𝔠^Mq₂, and the binomials enter
  through `fball`: the nearest double, with a radius at least its exact distance from the rational. √5 and √7 are
  k3b's and aleph's enclosures. θ must be a binary64 number (asserted), so ν = μ^θ is `Ball.pow` of an exact Ball.
- **Max, min and roots.** `bmax`, `bmin` are the interval max and min. `sqrt0` is the root of a Ball of nonnegative
  numbers that may touch 0; `Ball.sqrt` asserts a positive lower end, and K^D and K^ℵ are 0 where every input is 0.
- **Exactness.** The counts 𝔠^♮, 𝔠^D, 𝔠^(D,7) and the kinds are polynomials in the letters with rational coefficients
  and powers of √5 and √7. They are exact in ℚ(√5, √7) whenever the letters are exact, and the selftest checks them
  there (T1, T2). 𝔠^Mq₁ ∈ ℚ(√5) and 𝔠^Mq₂ ∈ ℚ are exact for every 𝔰_♭.
- **Monotonicity: why the provider's cell enclosure is an enclosure.** Every output is a nondecreasing function of
  every input on the domain the text gives them:
  - the letters, the couplings and the constants are ≥ 0, and 𝔵^ψ, 𝔵^ψ_q ∈ [0, 1);
  - the counts are polynomials with nonnegative coefficients in Λ_k and Λ^R_k. Each "− 1" and "− 𝔤₀" of
    eq:tl5-hfs-cn and eq:tl5-hfe-rho cancels against the constant term of its own sum, where λ^♮₀ = β^♮(0) = 1 and
    b^♮_g(0) = 𝔤₀;
  - 𝔠^♮ − 𝔠^D + 1 is the sum of the five kinds plus 1, each kind with nonnegative coefficients ((b), 11823–11824);
  - 𝔮^Ξ is a polynomial in ℋ_m with nonnegative coefficients;
  - (k + 2x)/(1 − x) and (1 − x)⁻¹ increase in k ≥ 0 and x ∈ [0, 1);
  - the rest is sums, products, maxima, the one minimum (𝔤_ϱ^l) and Euclidean norms of nonnegative terms.

  So on a cell, the Ball formed at the lower ends of the inputs has a lower end below every value on the cell, and the
  Ball formed at the upper ends has an upper end above every value. Lower ends below 0 are clipped to 0, as the
  quantities are nonnegative. An upper end of 𝔵^ψ or 𝔵^ψ_q at or above 1, or a lower end below 0, is refused (an
  assertion, tested in T5).

### 2.2 Modules

- **`wpp.py`**
  - `P1(Lk, LR, H, sb, mu, theta, N=4, lean=False)` forms, at a set of points (arrays):
    - the counts and kinds, through `aleph.Kinds` (PORT-B, imported and not rebuilt; it calls `k3b.Nat`, `c2`, `c3`);
    - 𝔮^Ξ (`qxi`), 𝔠^ϱ (`crho`), and the inner sums a^D_j, b^D_j of 𝔎^D;
    - the 𝔤's, unless `lean`;
    - 𝔠^Mq₁ and 𝔠^Mq₂ (`cMq`);
    - `KDf` (𝔎^D and its two companions) and `Kaleph` (𝔎^ℵ).
  - `products(I, p1)` forms P3, P4 and M4 from the inputs `I`: 𝔨_A, 𝔨_B, C_P⁰, C_(P,0)⁰, the factor (1 − 𝔵^ψ_q)⁻¹,
    the three C_P's, C_P′, 𝔎, 𝔎′, 𝔎_ϱ, 𝔎₀, 𝔎^D, 𝔎^D_ϱ, 𝔎^D₀, 𝔎^ℵ, 𝔞_o, 𝔞_i, the four 𝔟 coefficients, and the
    triples of P3. `kA_form='s'` gives the first form 2k₁^μ + 2 (5770), used only in a selftest.
  - `WPPProvider` (§2.3).
- **`wpp_tests.py`**: the selftests (§3).
- **`wpp_validate.py`**: the validation against the evaluator's dump (§4), and the costs (§5).
- **`wpp_e2e.py`**: SLAB-G's S_F and 𝔯_w run with `WPPProvider` in the loop (§5.3).
- **`ev/`**
  - `levelM_wpp.py` (7d232d24): a copy of COMB27's evaluator `levelM_dz.py` (38c26247), made by `mkpatch.py`
    (af2b3312). The copy differs by three insertions:
    1. a global that keeps the per-level coupling norms `Q11` (ℋ_m) built in `couplings()`;
    2. `(CP00v, C10m, krec0)` kept per x;
    3. under `WPP_DUMP=1`, a dump at the (μ, 𝔰_♭, x) of `WPP_SEL` of every input and output of the P1–P4 assembly
       (193 arrays).

    No computed value changes; §4.1 checks this against COMB27's records.
  - `chain1.sh` runs one case with COMB27's settings, under `cpurun.py`, which records child CPU, wall and peak RSS.
  - `memguard.sh` records each run's VmHWM and kills only its own job above 2,500 MB.

### 2.3 The provider (`WPPProvider`, SLAB-G's interface of its §2.4)

`WPPProvider(base, sb, mu, theta, zeroth='text'|'direct')` wraps any provider with SLAB-G's interface: `names()`,
`cell(name, C, ids)`, `corners(name, C, ids)`, `scalar(name)` and `rates()`.

- **Names.** `names()` adds 28 names to the base's: the outputs of `products` and the 𝔤's. Every other name passes
  through to the base unchanged.
- **`cell`.** Forms P1 and the products at the lower ends and at the upper ends of the base's cell enclosures, and
  returns the interval (lower end of the first, upper end of the second). By §2.1 this encloses the output on the cell.
- **`corners`.** The outputs at the base's corner values, as midpoints. They are used for refinement only, never as a
  bound, as in SLAB-G.
- **`scalar`.**
  - `cMq1` and `cMq2` are labelled PROVED (eq:tl5-hfq-m, exact).
  - `cA` and `cB`, SLAB-G's coefficients of S_M, are formed as 𝔠^Mq₁·q3u and 𝔠^Mq₂·q4u when the base provides the
    remaining factors q3u and q4u. Otherwise the base's own `cA` and `cB` are returned and never relabelled.
- **Labels.** Each output carries the base's label: a FLOAT stub in gives FLOAT out. A stub reading is never called a
  bound.
- **The per-cell-id store** (`idcache=True`, the default):
  - SLAB-G's `Cells` is append-only, and a cell's box never changes once added.
  - On a request for a cell not yet evaluated, every cell added since the last fill is evaluated in one build, in chunks
    of 2,000. The lower ends, the upper ends and the corners are flattened and concatenated, and the forms are
    elementwise, so concatenation changes no value (T7).
  - Only the names in `keep` are stored: the six SLAB-G takes, `ao`, `ai`, `bro`, `bri`, `b0o` and `b0i`.
  - When no 𝔤 is kept the builds are **lean**: they skip the 𝔤's, whose θ part forms a second full count at ν = μ^θ.
  - A name not kept goes through the full per-request path (T7 checks this).

### 2.4 What the provider must be given (the names)

Per cell, upper bounds (the lower ends are used only for the lower enclosure):

| names | text | from |
|---|---|---|
| `Lk1`–`Lk4`, `LR0`–`LR4` | Λ_k, Λ^R_k (def:tl5-hfg-graded) | WP-D |
| `H0`–`H3` | ℋ_m of eq:tl5-hfxi-recursion (10082) | WP-D (the couplings) |
| `k1mu` | k₁^μ = k₁^(3,μ) with α_𝔄^(3,μ,ℵ) (5645–5646, 11961–11963) | WPF (F5) |
| `C1`, `krec`, `C1r`, `krecr`, `k2`, `C10`, `krec0` | C₁, 𝔨_rec, C_(1,ϱ), 𝔨_rec^ϱ, k₂, C_(1,0), 𝔨_rec^0 in their forms with index ℵ (6410–6414) | WPF (F7, F8) |
| `CSh`, `CSf`, `C00h`, `C00` (text mode) or `CP0`, `CP00` (direct mode) | C_S^h, C_S^f, C_(0,0)^h, C_(0,0) (lem:tl5-hff-zero; index Ω 11356) or C_P⁰, C_(P,0)⁰ | PORT-B item 4 (C_P⁰ per cell) |
| `zfr` | 𝔷 (5226) | PORT-B (G1) |
| `f0`, `f1`, `f2o`, `f2i` | 𝔣₀, 𝔣₁ (5825–5826), 𝔣₂^o, 𝔣₂^i (6397–6399) | not built (§1.3) |
| `xpsi`, `xpsiq` | 𝔵^ψ, 𝔵^ψ_q (per case) | WP-H, with WP-D's k₃ |

Per case: 𝔰_♭, μ and θ as exact decimals.

My names agree with WPF's readings (its §2.2): 𝔵^ψ := x·R22 and 𝔵^ψ_q := 1 − 1/fx (= x·R22T3). WPF fixes no provider
names for these, so the names above are mine and are defined here. WPF's report lists 𝔎^ℵ, 𝔣₂^o and 𝔣₂^i as arguments
of 𝔞_o and 𝔞_i from WP-G, which is this module's `ao` and `ai`.

## 3. Selftests

(filled at assembly)

## 4. Validation against the evaluator, case by case

### 4.1 The inputs

- **The runs.** The dump copy `ev/levelM_wpp.py` was run once per case with COMB27's settings. These are the
  environment of `chain1.sh`, the same as COMB27's XSC runs: `G0H_TAG=_vq_dDK_WPP`, `DZ_PATCH=dz1pt,ztpt,dz2,zfr`,
  P23REC, P22T3, P27_S2 and P27_S4. Each run dumps at COMB27's choice (COMB27 §"The choice behind each figure"):

  | case | μ | 𝔰_♭ | x | θ | points dumped |
  |---|---|---|---|---|---|
  | (1, D_A) | 10⁻⁵ | 3 × 10⁻⁴ | 0.2 | 0.6875 | 13,320 |
  | (2, D_A) | 3 × 10⁻⁵ | 10⁻⁴ | 0.25 | 0.75 | 13,320 |
  | (1, D*) | 10⁻⁶ | 10⁻³ | 0.65 | 0.75 | 26,640 |
  | (2, D*) | 3 × 10⁻⁶ | 10⁻⁴ | 0.45 | 0.875 | (§4.3) |

  A point is a node (u, v, x-leaf) of the evaluator's grid.
- **The dump copy changes nothing.** Each run's record (`ev/levelV_s*_4_*_vq_dDK_WPP.json`) was compared leaf by leaf
  with COMB27's (`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). The counts of numeric leaves and of differing leaves are in
  §4.3.
- **The inputs given to WPP are the evaluator's own arrays at the nodes (FLOAT):**
  - the letters Lk1–Lk4, LR0–LR4 and the couplings Q11_0–Q11_3 (as ℋ_m);
  - k1mu, zfr (𝔷), the entries `ent_C1`, `ent_krec`, C_(1,ϱ) and 𝔨_rec^ϱ (`ab_C1rx`, `ab_krecr`), k₂, C_(1,0) and
    𝔨_rec^0 (`w0_C10m`, `w0_krec0`);
  - f0, f1, f2o and f2i;
  - 𝔵^ψ = x·R22 and 𝔵^ψ_q = x·R22Q, with the run's own R22 and R22Q at μ.

  WPP's Balls take these as exact numbers. This checks the assembly, not a bound of the text's quantities.

### 4.2 What is compared, and how

- **Per quantity, per point.** The evaluator's float f against WPP's Ball b:
  - containment, f ∈ b;
  - the signed relative difference (f − mid b)/|mid b|, so positive means the evaluator is above WPP;
  - the relative width of b.

  A quantity "agrees" when every point is contained or within 10⁻¹² relative.
- **The product suprema.** The evaluator's maximum over the points against the largest upper end of the Balls, in
  decades: log₁₀(sup_eval/sup_WPP), positive when the evaluator is above.
- **Three modes:**
  - **(E) The evaluator's zeroth-order entries.** C_P⁰ := the evaluator's `CP0v` and C_(P,0)⁰ := `CP00v` are given
    directly. Every quantity of P1–P4 and M4 must then reproduce the evaluator to rounding. There are 119 quantities:
    - 40 counts: 𝔠^♮, 𝔠^D, 𝔠^(D,7) and the five kinds, n = 0…4;
    - 5 𝔠^ϱ and 10 q's;
    - 10 inner sums a^D_j, b^D_j, and 25 weighted kind sums (the evaluator's `bK27`);
    - 5 𝔤's and 2 𝔠^Mq's;
    - 22 products: 𝔨_A, 𝔨_B, the factor, the three C_P's, C_P′, 𝔎, 𝔎_ϱ, 𝔎₀, 𝔎′, 𝔎^D, 𝔎^D_ϱ, 𝔎^D₀, 𝔎^ℵ, 𝔞_o, 𝔞_i, the
      four 𝔟 coefficients, and C_P⁰ itself.
  - **(T) The text's zeroth-order entries.** C_P⁰ = max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ = max(𝔤₁C_(0,0)^h, C_(0,0)) are
    formed here from the evaluator's C_S^h, C_S^f, C_(0,0)^h and C_(0,0) (`CShm`, `CSfm`, `C00hm`, `C00xm`), with the
    text's 𝔤₁ = 1 + 2𝔰_♭ at the chosen 𝔰_♭. Every difference from (E) is the evaluator's choice of 𝔤₁ (§4.4 (a)).
  - **(R) The absorption at the chosen (𝔰_♭, θ).** As (E), but 𝔵^ψ = x times the record's ratio at the chosen
    (𝔰_♭, θ) (`p22.rec` of COMB27's record), in place of x·R22, which is the maximum of that ratio over the run's
    (𝔰_♭, θ) (§4.4 (b)).
