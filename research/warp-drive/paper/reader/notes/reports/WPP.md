# WPP: the products of level four (P1–P4) and the point functions of M4, in Ball arithmetic on provider inputs

> [R-WPP] Fixed copy by reader R-WPP (2026-12-11) of `notes/reports/WPP.md` (md5 c8f71f41). Every changed passage is
> marked [R-WPP]; the review is `S/reader/reviews/R-WPP.md` and the code fix `S/rwpp/code_fix/wpp.py`.

Builder WPP, 2026-12-06 to 2026-12-11 (interrupted by the weekly pause), for the reader's edition of "Five-Dimensional
Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". Scope: SCOPE-R §1.1 rows P1–P4, and the factors of
M1–M4 that SLAB-G takes from its provider rather than forming. S is the session scratchpad; everything lives in `S/wpp/`
(§7). No repository file was edited, added or committed, and `assemble.py` was not run.

Inputs read: `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines); COMB27's evaluator `S/comb27/levelM_dz.py` (md5
38c26247, read only) and its records `levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (957e33e6, 78a135c4, cd280b4c,
69c73bb4 for (1, D_A), (2, D_A), (1, D*), (2, D*)); PORT-B's `aleph.py` (533039ab) and RIG4L2's `k3b.py` (e1793a79),
imported; SLAB-G's `slabg.py`, `provider.py`, `validate.py` and R-SLAB-G's fixed `integrals.py` (`S/rslabg/code_fix/`),
copied; SLAB-G's dumps of the four cases, copied; WPF's report and notes, for the names only.

Labels: every number of this report that comes from the evaluator's arrays is FLOAT (the evaluator is a float program
and the dumps are its values). WPP's Balls are rigorous enclosures of the forms evaluated at the inputs they are given;
on the evaluator's FLOAT inputs they are FLOAT as bounds of the text's quantities. No stub reading is called a bound.
Times are measurements (computed) on a shared machine.

## Summary

1. **Built (§1, §2).** Every quantity of P1–P4 and the point functions of M4 (𝔞_o, 𝔞_i and the four coefficients of
   𝔟_o, 𝔟_i), transcribed from the current chapter with line numbers through the replacement lists to the forms
   thm:tl5-hfaleph4 uses (11984–12016), in RIG-FAST's Ball arithmetic.
   - The counts are exact in ℚ(√5, √7) for exact letters, and 𝔠^Mq₁ ∈ ℚ(√5), 𝔠^Mq₂ ∈ ℚ are exact for every 𝔰_♭.
   - P2 is PORT-B's `aleph.py`, imported unchanged.
   - A provider with SLAB-G's interface encloses every output on a cell by monotonicity in every input, and carries its
     base's label (FLOAT in, FLOAT out). [R-WPP] In WPP's `wpp.py` the per-request path (names not kept) can answer a
     cell set with the values of a dropped one that had its address; `S/rwpp/code_fix/wpp.py` fixes it (§2.3). No figure
     here is affected.
   - Of M1–M4 nothing else is missing: SLAB-G forms the 𝔛's and 𝔜's itself; what its stub took whole were 𝔞_o, 𝔞_i
     and the 𝔟 coefficients, which are built here. The C_∞'s SCOPE-R lists under M4 enter at N = 4 as the C_P's inside
     𝔞 and 𝔟, built here, and as C_∞^(N−4) in 𝔰_* (rows F9 and A1) [R-WPP].
   - Three points are readings, not quotations (§1.2): 𝔨_B in 𝔎′ and 𝔎^ℵ is max(𝔷, 𝔤₁); 𝔮_(jj′) is formed as its
     bound 𝔮^Ξ_(jj′); the P3 "products" are the coefficient triples of the bounds in the proof of thm:tl5-hfaleph4.
2. **Selftests (§3).** Seven tests and PORT-B's own pass, each with negative controls that are caught: a second exact
   transcription of the counts over ℚ(√5, √7), the evaluator's float recursions and assembly, sampling inside cells,
   and SLAB-G's own `Cells` for the store. 21.9 CPU s, 55 MB.
3. **Validation (§4), all four cases at COMB27's choice.**
   - With the evaluator's own zeroth-order entries (mode E), all 119 quantities contain the evaluator's value at every
     node (13,320 or 26,640 a case), the worst signed relative difference being 3.7 × 10⁻¹⁴.
   - The dump copy of the evaluator writes records byte-identical to COMB27's.
   - Three differences remain, each from one of the evaluator's choices; in (a) and (b) the evaluator is above the
     text, and in (c) it is above the value at the choice by a bounded amount [R-WPP]:
     - (a) G1X = 1.02 in place of 𝔤₁ = 1 + 2𝔰_♭ in C_P⁰ and C_(P,0)⁰: +1.80 to +1.98 % there, and +0.0047 to +0.0066
       decades on the suprema of 𝔎^ℵ, 𝔞_o and 𝔞_i;
     - (b) 𝔵^ψ as the maximum over the run's (𝔰_♭, θ), a value the text admits [R-WPP]:
       𝔨_A +0.06 to +0.21 %, no product supremum moves;
     - (c) 𝔵^ψ_q, whose ratio the record keeps only as its maximum over the run's grid of (𝔰_♭, θ), of which the
       choice is a point: the evaluator is above the value at the choice, by an amount not measurable per choice and
       at most 0.0050 to 0.0097 decades on every product it multiplies [R-WPP].
   - No difference is attributed to the text.
4. **Costs (§5).** The assembly at the evaluator's nodes takes 1.3 to 3.5 CPU s a case (110 to 130 µs a node).
   - In the proved path the products cost about 0.11 CPU s per build of the per-cell store (0.08 s of it fixed, about 4
     cells a build, lean builds without the 𝔤's).
   - SLAB-G's S_F at K = 50 with WPP in the loop took 210 to 400 CPU s a case, against 1 to 2 s with the stub, at most
     484 MB; 𝔯_w at (2, D_A) took 263 s more. The two readings agree within 0.015 decades.
   - Projected (estimated): 0.3 to 0.7 CPU hours a case for S_F at K = 200 and 1.1 to 3.6 at K = 800.
     [R-WPP] Scaled by the cells SLAB-G's S_F makes rather than by its refinements, 0.3 to 1.4 CPU hours at K = 800
     (estimated); the store would then hold 0.2 to 0.8 GB, 0.3 to 1.1 GB with its doubling (estimated, §5.3).
   - The evaluator runs that fed the validation took 186 to 221 CPU s each, at most 1,846 MB.
5. **Left (§6).** The proved inputs (WP-D's letters and couplings, WPF's k₁'s and first-order constants, PORT-B's
   C_P⁰ and 𝔷, WP-H's absorptions), the rate factors 𝔣₀, 𝔣₁, 𝔣₂^o, 𝔣₂^i (not built), a decision to use the text's
   𝔤₁ in C_P⁰, and batching SLAB-G's refinements to cut the fixed cost of a build.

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

𝔤_N (4615) is the form of the bootstrap. At level four it is 𝔤_(𝒥,s) (5829) and, for the term with ϱ, 𝔤_(ϱ,s)
(5830), which index q replaces by 𝔤_(ϱ,q) (6307) and index l by 𝔤_ϱ^l = min(𝔤^l_(ϱ,q), 𝔤^l_(ϱ,t)) (7637–7638). These are
the 𝔤's built (row P1).

Three points of reading:

- **𝔨_B in 𝔎′ and 𝔎^ℵ.** The replacement list of def:tl5-hfv-constants (6433) names 𝔎, 𝔎_ϱ and 𝔎₀. 𝔎′ and 𝔎^ℵ are
  first defined at index ℵ, "every number in its form with index ℵ" (11974). I read 𝔨_B there as max(𝔷, 𝔤₁), the
  form def:tl5-hfv-constants puts in 𝔎, 𝔎_ϱ and 𝔎₀ (6433); 𝔨_B itself stays max(𝔷, 2) (5770) [R-WPP].
  lem:tl5-hfaleph-kinds takes 𝔨_B as the factor f₂ for H (11861), so it needs 𝔨_B ≥ 𝔤₁, the bound |H| ≤ 𝔤₁|h| (6455,
  7853), besides 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B; this form meets all three [R-WPP], and the evaluator uses it too (`kB` at 2108
  in `KKp_` and `KDn_`). This is a reading, not a quotation. max(𝔷, 2) would be larger. [R-WPP] In the four cases the
  dumped 𝔷 is at least 2.83 at every node, so max(𝔷, 𝔤₁) = max(𝔷, 2) = 𝔷 there and the reading decides no value. One
  sentence in def:tl5-hfaleph-constants after 11967 would make it a quotation: "In 𝔎′ and 𝔎^ℵ, 𝔨_B is max(𝔷, 𝔤₁), as
  in def:tl5-hfv-constants."
- **The q's.** The text's 𝔮_(jj′) is an operator norm (4263). What is formed is 𝔮^Ξ_(jj′) of eq:tl5-hfxi-recursion,
  an upper bound of it by (a) (10087), from the couplings ℋ_m. WP-D supplies those. The evaluator does the same, with
  its `Q11` as ℋ_m. [R-WPP] Every constant formed with the 𝔮's (𝔎^D, 𝔎^D_ϱ, 𝔎^D₀, 𝔎^ℵ, the 𝔤's) is nondecreasing in
  them, with nonnegative coefficients, so forming it with 𝔮^Ξ gives an upper bound of the text's. (a) says so only for
  s_N[𝔤] (10088); a clause at its end would make the substitution a quotation: "and so is every constant formed with
  the 𝔮_(jj′), each being nondecreasing in them."
- **The triples of P3.** 𝔰_P⁰, 𝔰_P′, 𝔓′ and 𝔓 are quantities of the solution, not constants. What is built are the
  coefficients of their bounds in the proof of thm:tl5-hfaleph4 (12010–12015). The middle coefficient of 𝔰_P⁰ is 0.
  [R-WPP] The proof bounds 𝔰_P⁰ twice, by (C_P⁰, 0, C_(P,0)⁰) (12010) and by (C_P⁰, 0, 𝔎₀) (12013), the second being
  the one its sum uses; the first is built. Both are valid, and only the coefficient of e^(φ/2)Y_s, C_P⁰ in both,
  enters 𝔎^ℵ.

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
- **The C_∞'s of M4** [R-WPP]. SCOPE-R's row M4 lists C_∞, C_(∞,ϱ) and C_(∞,0) beside 𝔞_o and 𝔞_i. At N = 4 they
  enter as C_P^v, C_(P,ϱ)^v and C_(P,0)^v inside 𝔞 and 𝔟 (C_P := C_∞^(m_P), 5449; 6433), which are built here, and as
  C_∞^(N−4) in 𝔰_* (5852), which is rows F9 and A1.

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
- **`wpp_e2e.py`**: SLAB-G's S_F and 𝔯_w run with `WPPProvider` in the loop (§5.3), with R-SLAB-G's fixed
  `integrals.py` (bd46f5fd) in `lib/` and SLAB-G's dumps of the four cases copied into `sg/`.
- **`ev/`**
  - `levelM_wpp.py` (7d232d24): a copy of COMB27's evaluator `levelM_dz.py` (38c26247), made by `mkpatch.py`
    (af2b3312). The copy differs by three insertions:
    1. a global that keeps the per-level coupling norms `Q11` (ℋ_m) built in `couplings()`;
    2. `(CP00v, C10m, krec0)` kept per x;
    3. under `WPP_DUMP=1`, a dump at the (μ, 𝔰_♭, x) of `WPP_SEL` of every input and output of the P1–P4 assembly
       (193 arrays).

    No computed value changes; §4.3 checks this against COMB27's records: they are byte-identical.
  - `chain1.sh` runs one case with COMB27's settings, under `cpurun.py`, which records child CPU, wall and peak RSS.
  - `memguard.sh` (evaluator runs) and `memguard_e2e.sh` (end-to-end runs) record each run's VmHWM and would kill only
    their own job above 2,500 MB; neither had to.
  - `e2e1.sh` runs one end-to-end case under the same rules.

### 2.3 The provider (`WPPProvider`, SLAB-G's interface of its §2.4)

`WPPProvider(base, sb, mu, theta, zeroth='text'|'direct')` wraps any provider with SLAB-G's interface: `names()`,
`cell(name, C, ids)`, `corners(name, C, ids)`, `scalar(name)` and `rates()`.

- **Names.** `names()` adds 28 names to the base's: the outputs of `products` and the 𝔤's. Every other name passes
  through to the base unchanged.
- **`cell`.** Forms P1 and the products at the lower ends and at the upper ends of the base's cell enclosures, and
  returns the interval (lower end of the first, upper end of the second). By §2.1 this encloses the output on the cell.
  [R-WPP] Not on the per-request path of WPP's `wpp.py` (lines 283–296, 393–404): it caches each build under id(C) and
  a hash of the ids and keeps neither, so a later cell set given the address of a dropped one is answered with the
  dropped one's values (in R-WPP's test 43 of 60 short-lived cell sets, 1,055 cells with an upper end below the true
  one). `S/rwpp/code_fix/wpp.py` keys on the ids themselves and keeps C in the entry; with it the test finds no wrong
  answer and the selftest is unchanged. The store path keeps C and is unaffected, and no figure of this report used the
  per-request path on more than one cell set.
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

## 3. Selftests (`python3 wpp.py selftest`, which runs `wpp_tests.selftest`; run 2026-12-11 06:27 UTC: all pass)

Every test asserts; a failure stops the run. Each has at least one negative control: a deliberately wrong variant that
the test must catch, and does. Output: `out/selftest.json` (md5 in §7).

| test | what is checked | how | negative control (must fail, and does) |
|---|---|---|---|
| T1, T2 exact counts | 𝔠^♮_n, 𝔠^♮_n(ν), 𝔠^D_n, 𝔠^(D,7)_n, the five kinds and 𝔠^ϱ_n, n = 0…4, as Balls | a second, independent transcription of the text's counts (def:tl5-hfs-bounds 5622–5641, eq:tl5-hfs-cn 5634–5637, 7360–7363, eq:tl5-hfaleph-counts 11803–11810, eq:tl5-hfe-rho 7557–7558) in exact arithmetic over ℚ(√5, √7) (Fraction coordinates on 1, √5, √7, √35), on 12 sets of rational letters (one the letter-free floor) and three μ; each Ball must contain the exact value. The add-up identity (b) (11823–11824) and the closed values of 𝔠^(β) (11802–11803) are checked exactly, as are 0 ≤ 𝔠^(D,7)_n ≤ 7^(n/2)𝔠^D_n and 𝔠^D_n ≤ 𝔠^(2♮)_n; 𝔮^Ξ and 𝔤_(𝒥,s) are checked against their exact values at the same points. 852 checks | χ ignored (χ(0,0,2,2) = 1): 𝔠^(D,7)_4 changes, while n = 3 is unchanged (χ acts at n = 4 only); the constant 7 inside β₂^♮ (5629) read as 8 [R-WPP]; 𝔠^(β) counted with k₄ ≤ 1: the add-up fails |
| T3 𝔮^Ξ | 𝔮^Ξ_(jj′) of eq:tl5-hfxi-recursion (10082) | 4,000 random coupling sets: the Ball recursion encloses the evaluator's float recursion (levelM_dz 147–162, transcribed; the test asserts containment or a relative deviation within 10⁻¹⁴, and counted strictly no entry of the 60,000 is outside [R-WPP]); 𝔮_10, 𝔮_21, 𝔮_20, 𝔮_32, 𝔮_31 by hand | C(j, m) for C(j, m+1): 36,000 entries fall outside their Balls |
| T4 𝔠^Mq | 𝔠^Mq₁, 𝔠^Mq₂ (6214) | exact in ℚ(√5) and ℚ at the five 𝔰_♭ of the evaluator's grid; the evaluator's floats (2131) differ by at most 1.7 × 10⁻¹⁴ (𝔠^Mq₁) and 3.0 × 10⁻¹⁶ (𝔠^Mq₂), absolutely, within half an ulp [R-WPP] | 𝔤₀ in place of 𝔤₀ + √5 in 𝔠^Mq₁: the value falls outside the Ball |
| T5 products | 𝔨_A, 𝔨_B, the factor, the C_P's, 𝔎's, 𝔎^D's, 𝔎^ℵ, 𝔞_o, 𝔞_i, 𝔟's | two cases of 3,000 random inputs at the evaluator's magnitudes: the Ball assembly encloses the evaluator's float assembly (1737, 1832–1835, 2084, 2099, 2192–2203, 2210, transcribed), largest deviation 9.3 × 10⁻¹⁵ relative (asserted as containment or within 10⁻¹² relative; counted strictly, every value is inside [R-WPP]); the text's identities hold on Balls: C_P′ ≤ C_P^v, 𝔎′ ≤ 𝔎, 𝔎^ℵ ≤ 𝔎^D, 𝔨_B ≥ 1, the triples of thm:tl5-hfaleph4 nested; the Θ form of 𝔨_A at 𝔵^ψ = 0 lies below the first form 2k₁^μ + 2 (5770) | 𝔵^ψ_q < 0 is refused by the assertion, and with the factor 1/1.9 it would give C_P′ > C_P^v at 2,341 of 3,000 points; 𝔨_A = 𝔨_B = 10⁻³ (< 1) gives 𝔎^ℵ > 𝔎^D at 1,267 of 3,000 (formed by hand through `P1.Kaleph` and `KDf`, as `products` cannot give 𝔨_B < 1 [R-WPP]) |
| T6 provider | `WPPProvider.cell` encloses the products on cells | a base of monotone closed forms (exact enclosures, label PROVED) on 200 cells; 1,200 sampled points inside the cells; every sampled value of 𝔨_A, C_P^v, 𝔎, 𝔎^ℵ, 𝔎^D₀, 𝔞_o, 𝔟_o's η₀ coefficient, 𝔤_(𝒥,s) and 𝔤_ϱ^l lies inside its cell's enclosure; the label passes through (PROVED in, PROVED out); 𝔠^Mq₁ as a PROVED scalar | the reading at the cell's centre in place of the enclosure: 𝔎^ℵ exceeded at 627 of 1,200 samples |
| T7 store | the per-cell-id store against the per-request path | SLAB-G's own `Cells` (`lib/slabg.py`), 30 base cells, then 24 children added by `Cells.children`, 16 requests (7 builds for 54 cells; 281 of 288 calls served from the store); every requested `cell` and `corners` of the six kept names equal to the per-request path, largest deviation 0 (bit-identical); the store's builds are lean; 𝔤_(𝒥,s) and 𝔤_ϱ^l asked of the lean provider come from the full path and equal it exactly; a lean P1 has no 𝔤's | values looked up by position in the request instead of by cell id: all 6 kept names differ |
| PORT-B | `aleph.selftest` (PORT-B's own, imported unchanged) | the add-up identity on Balls, the evaluator's counts, 𝔎^D and 𝔎^ℵ contained at 1,000 inputs in five settings | PORT-B's own: 𝔠^(o) keeping 𝔠^(β), β₁β₁ for (β₁ − 1)(β₁ − 1), 𝔨_A = 𝔨_B = 10⁻³ |

Cost of the run: 21.89 + 0.04 CPU s, peak RSS 55 MB (out/time_selftest.txt): T1–T2 7.3 s, T3–T4 under 0.01 s, T5 1.2 s,
T6 2.0 s, T7 7.7 s, PORT-B 3.6 s.

What the selftests do not check: they test the transcription against a second transcription (T1, T2) and the evaluator
(T3–T5), and the enclosure against sampling (T6). A misreading shared by the text's two transcriptions here and by the
evaluator would pass. The three reading points of §1.2 are of that kind and are stated as readings.

[R-WPP] Further: 𝔤^l_(ϱ,t), 𝔤_(ϱ,q), 𝔤^l_(ϱ,q) and 𝔤_ϱ^l have no second transcription (T1–T2 check 𝔮^Ξ and 𝔤_(𝒥,s)
exactly, T6 samples 𝔤_ϱ^l, and §4 compares all four with the evaluator); the scalar path of `cA` and `cB` is not
exercised; the per-request cache is asked of one cell set only (§2.3); and T5's controls are formed by hand beside
`products`. No fill in T7 spans more than one chunk: R-WPP's `rw_chunk.py` fills 1,200 cells in chunks of 500, regrows
the arrays and adds 158 children, and every value equals the per-request path exactly.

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
  | (2, D*) | 3 × 10⁻⁶ | 10⁻⁴ | 0.45 | 0.875 | 26,640 |

  A point is a node (u, v, x-leaf) of the evaluator's grid.
- **The dump copy changes nothing.** Each run's record (`ev/levelV_s*_4_*_vq_dDK_WPP.json`) was compared leaf by leaf
  with COMB27's (`comb27/levelV_s*_4_*_vq_dDK_XSC.json`). They are byte-identical (§4.3).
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

### 4.3 The results, case by case

**The case inputs** (read from each dump; 𝔵^ψ at the choice is x times the ratio of COMB27's record at the chosen (𝔰_♭,
θ)):

| case | nodes | R22 | R22Q | G1X (evaluator) | 𝔤₁ (text) | 𝔵^ψ = x·R22 | 𝔵^ψ at the choice | 𝔵^ψ_q = x·R22Q |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 13,320 | 0.003302 | 0.05782 | 1.02 | 1.0006 | 6.604e-04 | 3.383e-04 | 0.0116 |
| (2, D_A) | 13,320 | 0.006161 | 0.07678 | 1.02 | 1.0002 | 1.540e-03 | 4.290e-04 | 0.0192 |
| (1, D*) | 26,640 | 0.001119 | 0.03403 | 1.02 | 1.002 | 7.276e-04 | 3.252e-04 | 0.0221 |
| (2, D*) | 26,640 | 0.002344 | 0.04418 | 1.02 | 1.0002 | 1.055e-03 | 4.549e-04 | 0.0199 |

**The dump copy changes nothing.** In all four cases the record the dump copy wrote is byte-identical to COMB27's (md5
957e33e6, 78a135c4, cd280b4c and 69c73bb4 for (1, D_A), (2, D_A), (1, D*) and (2, D*)): 5,655 numeric leaves each, 0
differing (`out/records.json`).

**Mode E: every quantity reproduces the evaluator in every case.**

| case | quantities | contained at every node | worst signed rel. difference (quantity: min, max) | largest rel. width | evaluator's suprema inside | `KD` = `KDn_` | 𝔞_o recheck |
|---|---|---|---|---|---|---|---|
| (1, D_A) | 119 | 119 of 119 | b^D_3: -2.49e-14, +2.64e-14 | 1.35e-12 | all | yes | 0 |
| (2, D_A) | 119 | 119 of 119 | b^D_2: -3.75e-14, +2.63e-14 | 2.07e-12 | all | yes | 0 |
| (1, D*) | 119 | 119 of 119 | b^D_3: -1.68e-14, +1.54e-14 | 7.85e-13 | all | yes | 0 |
| (2, D*) | 119 | 119 of 119 | b^D_3: -3.61e-14, +2.79e-14 | 2.07e-12 | all | yes | 0 |

"Contained" means the evaluator's float lies inside WPP's Ball at every node; all 119 quantities are contained, not
merely within 10⁻¹² (the worst differences are those of b^D_j, which sums the most terms). The relative widths are the
Balls' own rounding.

**Mode T: the text's 𝔤₁ in C_P⁰ and C_(P,0)⁰.** Largest signed relative difference over the nodes (positive: the
evaluator is above) / difference of the suprema in decades; "0" is below 10⁻¹²:

| quantity | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| 𝔨_A | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔨_B | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| (1 − 𝔵^ψ_q)⁻¹ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| C_P^v | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_(P,ϱ)^v | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| C_(P,0)^v | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_P′ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎 | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎_ϱ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔎₀ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎′ | +1.939 % / +0.00834 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^D | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^D_ϱ | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔎^D₀ | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔎^ℵ | +1.939 % / +0.00664 | +1.980 % / +0.00475 | +1.796 % / +0.00571 | +1.980 % / +0.00558 |
| 𝔞_o | +1.939 % / +0.00663 | +1.980 % / +0.00474 | +1.796 % / +0.00570 | +1.980 % / +0.00558 |
| 𝔞_i | +1.939 % / +0.00663 | +1.980 % / +0.00475 | +1.796 % / +0.00570 | +1.980 % / +0.00558 |
| 𝔟_o (ϱ) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔟_i (ϱ) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 𝔟_o (η₀) | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| 𝔟_i (η₀) | +1.939 % / 0 | +1.980 % / 0 | +1.796 % / 0 | +1.980 % / 0 |
| C_P⁰ | +1.939 % / +0.00834 | +1.980 % / +0.00851 | +1.796 % / +0.00773 | +1.980 % / +0.00851 |
| C_(P,0)⁰ | +1.939 % / +0.00834 | +1.980 % / +0.00851 | +1.796 % / +0.00773 | +1.980 % / +0.00851 |

**Mode R: 𝔵^ψ at the chosen (𝔰_♭, θ).** Range of the signed relative difference over the nodes / difference of the
suprema in decades (the quantities not listed do not contain 𝔵^ψ):

| quantity | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| 𝔨_A | [+5.6e-04, +6.0e-04] / +0.00024 | [+1.9e-03, +2.0e-03] / +0.00082 | [+5.8e-04, +7.6e-04] / +0.00025 | [+8.6e-04, +1.1e-03] / +0.00037 |
| 𝔎 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎′ | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎₀ | [0, 0] / 0 | [0, 0] / 0 | [0, +6.4e-04] / 0 | [0, +1.0e-03] / 0 |
| 𝔎^D | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔎^D₀ | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |
| 𝔎^ℵ | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔞_o | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔞_i | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 | [0, 0] / 0 |
| 𝔟_o (η₀) | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |
| 𝔟_i (η₀) | [0, 0] / 0 | [0, 0] / 0 | [0, +6.3e-04] / 0 | [0, +9.9e-04] / 0 |

**P3: the coefficient triples at their suprema (mode E)**, as (coefficient of e^(φ/2)Y_s, of ϱ, of η₀), with the bound
of (c):

| case | 𝔰_P⁰ | 𝔰_P′ | 𝔓′ | 𝔓 | bound of (c), decades |
|---|---|---|---|---|---|
| (1, D_A) | (0.04426, 0, 13.24) | (0.05032, 502.83, 41.07) | (0.2248, 2317.5, 221.6) | (0.3928, 2317.5, 221.6) | 0.00505 |
| (2, D_A) | (0.04851, 0, 11.79) | (0.08617, 139.45, 39.94) | (0.3754, 584.5, 203.1) | (0.6987, 584.5, 203.1) | 0.00842 |
| (1, D*) | (0.05986, 0, 13.12) | (0.1193, 58247, 72.63) | (0.5921, 278695, 238.9) | (1.488, 278695, 238.9) | 0.00971 |
| (2, D*) | (0.05121, 0, 11.85) | (0.2111, 1359.4, 73.08) | (0.7834, 5244.7, 211.9) | (1.963, 5244.7, 211.9) | 0.00872 |

In mode T only 𝔰_P⁰ moves at its supremum, by the factor 𝔤₁/G1X (0.9810, 0.9806, 0.9824 and 0.9806), and 𝔓′'s first
coefficient at (1, D_A) by the same factor; every other entry is unchanged.

**One line per case:**

- **(1, D_A):** E: 119 of 119 contained, worst -2.5e-14 / +2.6e-14 (b^D_3), widths ≤ 1.3e-12; records identical. T:
  +1.939 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00664, 𝔞_o
  +0.00663, 𝔞_i +0.00663, C_P⁰ +0.00834 decades, 𝔎′ +0.00834. R: 𝔨_A [+0.056 %, +0.060 %], supremum +0.00024 decades, no
  product supremum moves. (c): at most 0.00505 decades.
- **(2, D_A):** E: 119 of 119 contained, worst -3.7e-14 / +2.6e-14 (b^D_2), widths ≤ 2.1e-12; records identical. T:
  +1.980 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00475, 𝔞_o
  +0.00474, 𝔞_i +0.00475, C_P⁰ +0.00851 decades. R: 𝔨_A [+0.188 %, +0.205 %], supremum +0.00082 decades, no product
  supremum moves. (c): at most 0.00842 decades.
- **(1, D*):** E: 119 of 119 contained, worst -1.7e-14 / +1.5e-14 (b^D_3), widths ≤ 7.9e-13; records identical. T:
  +1.796 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00571, 𝔞_o
  +0.00570, 𝔞_i +0.00570, C_P⁰ +0.00773 decades. R: 𝔨_A [+0.058 %, +0.076 %], supremum +0.00025 decades, no product
  supremum moves. (c): at most 0.00971 decades.
- **(2, D*):** E: 119 of 119 contained, worst -3.6e-14 / +2.8e-14 (b^D_3), widths ≤ 2.1e-12; records identical. T:
  +1.980 % (G1X/𝔤₁ − 1) on C_P⁰ at every node and at most that on the products carrying it; suprema 𝔎^ℵ +0.00558, 𝔞_o
  +0.00558, 𝔞_i +0.00558, C_P⁰ +0.00851 decades. R: 𝔨_A [+0.086 %, +0.113 %], supremum +0.00037 decades, no product
  supremum moves. (c): at most 0.00872 decades.

### 4.4 The differences, one by one

Mode E leaves no difference above rounding in any case (§4.3). Every difference below appears only when one of the
evaluator's choices is replaced by the text's, and each is signed (positive: the evaluator is above), sized and
attributed.

**(a) 𝔤₁ in C_P⁰ and C_(P,0)⁰. Attributed to the evaluator; the evaluator is above the text.**
- The text: C_P⁰ := max(𝔤₁C_S^h, C_S^f) and C_(P,0)⁰ := max(𝔤₁C_(0,0)^h, C_(0,0)) (7968–7969), with 𝔤₁ := 1 + 2𝔰_♭
  (5623) at the case's 𝔰_♭: 1.0006, 1.0002, 1.002 and 1.0002 in the four cases.
- The evaluator: `G1X = 1 + 2*max(SBLIST)` = 1.02 (levelM_dz 1378), formed once per μ outside the loop over 𝔰_♭ and used
  in `CP0v` and `CP00v` (1732). Its 𝔨_B uses the loop's own 𝔤₁ (2106–2108), so only the zeroth-order entries carry 1.02.
- The size is exactly G1X/𝔤₁ − 1 wherever 𝔤₁C_S^h is the larger branch, and at every node of every case it is:
  +1.939 %, +1.980 %, +1.796 % and +1.980 % on C_P⁰ and C_(P,0)⁰.
- It passes unchanged to every product whose maximum takes the C_P⁰ branch at a node: C_P^v, C_(P,0)^v, C_P′, 𝔎, 𝔎₀,
  𝔎′, 𝔎^D, 𝔎^D₀, 𝔎^ℵ, 𝔞_o, 𝔞_i and the η₀ coefficients 𝔟_o, 𝔟_i. C_(P,ϱ)^v, 𝔎_ϱ, 𝔎^D_ϱ and the ϱ coefficients do not
  contain C_P⁰ and do not move.
- At the suprema, which are what the closing reads, it moves 𝔎^ℵ, 𝔞_o and 𝔞_i by +0.0047 to +0.0066 decades
  (+0.0066, +0.0047, +0.0057 and +0.0056 in the four cases), 𝔎′ by +0.0083 at (1, D_A) only, and C_P⁰ and C_(P,0)⁰
  themselves by +0.0077 to +0.0085. The suprema of C_P^v, 𝔎 and 𝔎^D do not move: at the
  nodes that attain them C_P^v's maximum is taken by C₁ or 𝔨_rec, not by C_P⁰.
- On the triples of P3 only 𝔰_P⁰ moves at its supremum (by the factor 𝔤₁/G1X), and 𝔓′'s first entry at (1, D_A).
- **Consequence.** The evaluator's figures are upper bounds of the text's on this count, so nothing it printed is
  undercut. A proved run with the text's 𝔤₁ gains up to 0.0085 decades on C_P⁰ and up to 0.0066 on 𝔞_o and 𝔞_i.

**(b) 𝔵^ψ in 𝔨_A. Attributed to the evaluator; the evaluator is above the text.**
- The text: 𝔵^ψ of eq:tl5-hfpsi-x (9465), formed with the case's 𝔰_♭ and 𝔰₁^v; it enters 𝔨_A as
  (k₁^μ + 2𝔵^ψ)/(1 − 𝔵^ψ) (6578–6579 with index Θ, 9827–9829).
- The evaluator: x·R22, where R22 is the largest of the record's ratios over the run's grid of (𝔰_♭, θ) at the case's
  μ. The choice is one point of that grid, so x·R22 is at least x times the ratio at the choice.
- [R-WPP] The text admits it: lem:tl5-hfxi-thresholds (a) (9969–9973) lets 𝔵^ψ be any number in [0, 1) at or above the
  right side of eq:tl5-hfxi-x. What mode R puts in its place is the smallest such value at the choice.
- At the choice the ratio gives 𝔵^ψ = 3.38 × 10⁻⁴, 4.29 × 10⁻⁴, 3.25 × 10⁻⁴ and 4.55 × 10⁻⁴, against x·R22 =
  6.60 × 10⁻⁴, 1.54 × 10⁻³, 7.28 × 10⁻⁴ and 1.05 × 10⁻³.
- Mode R: 𝔨_A moves by +0.056 to +0.060 %, +0.19 to +0.21 %, +0.058 to +0.076 % and +0.086 to +0.113 %; its supremum by
  +0.00024, +0.00082, +0.00025 and +0.00037 decades.
- No product supremum moves. 𝔎 and 𝔎′ do not move at any node (there C_P^v𝔨_B, resp. C_P′𝔨_B, is the larger branch),
  and so neither do 𝔎^ℵ, 𝔞_o and 𝔞_i. In D* 𝔎₀, 𝔎^D₀ and the η₀ coefficients move at some nodes, by up to +6.4 × 10⁻⁴
  (1, D*) and +1.0 × 10⁻³ (2, D*) relative, below their suprema.
- **Consequence.** The text's 𝔨_A is the smaller; on the products read at the suprema the choice costs nothing.

**(c) 𝔵^ψ_q in the factor (1 − 𝔵^ψ_q)⁻¹. The evaluator is above the value at the choice; the size is bounded, not
measured. [R-WPP]**
- The evaluator's record keeps the ratio behind 𝔵^ψ_q (R22Q, the P22T3 branch) only as its maximum over the run, not per
  (𝔰_♭, θ). So mode R cannot put the text's value at the choice in its place.
- Bound: the factor lies between 1 and 1/(1 − x·R22Q), so replacing x·R22Q by any value in [0, x·R22Q] moves it, and
  every product it multiplies, by at most log₁₀(1/(1 − x·R22Q)): 0.00505, 0.00842, 0.00971 and 0.00872 decades, with
  the evaluator above.
- [R-WPP] Attributed to the evaluator, and the sign is certain: R22Q is the maximum of the ratio over the run's grid of
  (𝔰_♭, θ) at the case's μ (levelM_dz 958–967), the grid of (b), and the choice is one of its points, so x·R22Q is at
  least x times the ratio at the choice. The bound above is a bound of the size. The text admits x·R22Q as well
  (lem:tl5-hfxi-thresholds (a), 9969–9973).

**(d) What is not a difference.**
- The second replacement of index ℵ (𝔎^ℵ in place of 𝔎^D wherever it enters, 11969–11972) is made by the evaluator
  too: after its P27 block the array `KD` that 𝔞_o and 𝔞_i read is `KDn_`, its 𝔎^ℵ, exactly (`KD = KDn_` in §4.3), and
  𝔞_o recomputed from the dumped C_P^v, 𝔎^ℵ, 𝔣₀ and 𝔣₂^o equals the dumped `e['ao']` exactly (`ao` recheck 0). WPP
  forms 𝔎^D (from `KDf`) and 𝔎^ℵ separately and reproduces both.
- The three reading points of §1.2 (𝔨_B as max(𝔷, 𝔤₁) in 𝔎′ and 𝔎^ℵ; 𝔮^Ξ for 𝔮; the triples as coefficients) are
  read the same way by the evaluator, so mode E cannot test them. They are stated as readings, not as checks.

## 5. Costs

CPU seconds are user + system of the job (`getrusage` of the child, through `ev/cpurun.py`) or `time.process_time`
inside a job for its parts. Peak RSS is the child's `ru_maxrss`. For the evaluator and end-to-end runs it is also the
VmHWM that a guard of mine read every 15 s (`ev/memguard*.sh`, which would have killed only its own job above
2,500 MB; it never had to). Every job ran alone among my jobs, at nice 19 with one thread, beside the production run, the
reference solve and other builders on four cores (load average 9 to 11). A job got 15 to 20 % of a core, so wall time
is five to six times CPU time; it is given only where it was measured, and only as a measurement.

### 5.1 The evaluator runs (validation input; not part of a proved run)

| case | CPU (user + sys) | wall | peak RSS | nodes dumped |
|---|---|---|---|---|
| (1, D_A) | 173.4 + 12.1 s | 1,023 s | 1,056 MB | 13,320 |
| (2, D_A) | 200.7 + 12.9 s | 1,118 s | 1,056 MB | 13,320 |
| (1, D*) | 216.4 + 3.4 s | 1,124 s | 1,846 MB (VmHWM 1,845 MB) | 26,640 |
| (2, D*) | 217.0 + 3.6 s | 1,251 s | 1,846 MB (VmHWM 1,846 MB) | 26,640 |

### 5.2 The assembly and the provider, per case (`python3 wpp.py costs`, i.e. `wpp_validate.costs`)

| case | nodes | P1 + products at the nodes, E / T | per node | per cell, per-request path (cell / corners) | store, lean: a + b·n | store, full: a + b·n | validation job | costs job |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 13,320 | 1.44 / 1.46 s | 110 µs | 242 / 389 µs | 0.083 s + 0.33 ms·n | 0.138 s + 0.50 ms·n | 3.24 + 0.31 s, 134 MB | 46.75 + 0.33 s, 148 MB |
| (2, D_A) | 13,320 | 1.33 / 1.43 s | 108 µs | 244 / 402 µs | 0.080 s + 0.34 ms·n | 0.128 s + 0.51 ms·n | 3.04 + 0.25 s, 134 MB | 44.89 + 0.28 s, 148 MB |
| (1, D*) | 26,640 | 3.08 / 3.11 s | 117 µs | 230 / 363 µs | 0.081 s + 0.30 ms·n | 0.125 s + 0.54 ms·n | 6.99 + 1.00 s, 233 MB | 46.10 + 0.80 s, 217 MB |
| (2, D*) | 26,640 | 3.17 / 3.50 s | 131 µs | 228 / 363 µs | 0.080 s + 0.35 ms·n | 0.128 s + 0.50 ms·n | 6.60 + 0.99 s, 233 MB | 47.48 + 0.98 s, 217 MB |

- All four validation jobs ran with the final `wpp.py`; the two D_A validations, first run on 2026-12-06 before the
  store and the lean builds, were rerun and their results are identical apart from CPU time.
- **The assembly is cheap.** P1 and the products over all the evaluator's nodes take 1.3 to 3.5 CPU s a case, about
  110 to 130 µs a node, almost all of it in P1 (the counts in Ball arithmetic); the products take 0.03 to 0.08 s.
- **The fixed cost per build dominates small requests.** The per-request path costs 0.37 to 0.41 s a call for 1 to 8
  cells and 0.65 to 0.74 s for 512 (three builds per call: the lower ends, the upper ends, the corners).
- **The store fits t = a + b·n** over 46 fills of 1 to 256 new cells (the time per fill: cell and corners of 𝔞_o; the
  other five kept names then come from the store). Lean builds cost a = 0.080 to 0.083 s fixed and b = 0.30 to 0.35 ms
  per cell, full builds (𝔤's kept) a = 0.125 to 0.138 s and b = 0.50 to 0.54 ms. Against the per-request path at one
  cell, the store with lean builds cuts the cost of a refinement from about 0.39 s to about 0.08 s.
- These b's are per cell of the costs base, whose cells carry one value per end and four corners. SLAB-G's cells carry
  every value on its 15 x nodes, so b on its grid is larger; §5.3 measures it.

### 5.3 The proved S_F with WPP in the loop (`wpp_e2e.py`)

`wpp_e2e.py` runs SLAB-G's S_F on SLAB-G's own grid and slabs (equal-mass, mix 0.2, K = 50, dmax = 6, as SLAB-G's
§5.1) twice:
- once with SLAB-G's stub, which interpolates the evaluator's 𝔞_o and 𝔞_i;
- once with `WPPProvider` over a base that interpolates the letters, the couplings and the inputs of mode E in the same
  way (SLAB-G's `GridFloatProvider`, bilinear, per x node), so that 𝔞_o and 𝔞_i are formed per cell in Ball arithmetic.

In three cases only S_F was run, to keep within the time available. At (2, D_A) 𝔯_w was run as well, with
`WPPProvider` (the 𝔟 coefficients), for its cost; SLAB-G's stub has no 𝔟's, so there is no reference for it. The base is
FLOAT and so is every value in the table. What the run measures is the cost of the proved path, and how far the two
readings lie apart.

| case | S_F with WPP − stub, Σ₁ / Σ₂ (decades) | stub refinements | WPP refinements | stub CPU | WPP CPU | builds / cells built | per build, cells per build | job CPU (user + sys), peak RSS |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | -0.0024 / +0.0004 | 1813 + 617 | 3862 + 1124 | 1.71 s | 399.9 s | 3,682 / 15,279 | 0.109 s, 4.1 | 400.86 + 1.10 s, 295 MB |
| (2, D_A) | -0.0045 / -0.0017 | 890 + 583 | 1694 + 1020 | 1.08 s | 209.7 s | 1,828 / 7,889 | 0.115 s, 4.3 | 472.54 + 1.33 s, 290 MB |
|  | 𝔯_w with WPP (no stub reference): R_ϱ = 9.044e+14, R₀ = 4.475e+14 (FLOAT) | | 1917 + 5666, 2853 + 3325 | | 262.7 s | 2,359 / 9,380 | 0.111 s | |
| (1, D*) | -0.0072 / -0.0008 | 1862 + 632 | 3113 + 822 | 1.63 s | 273.2 s | 2,409 / 10,580 | 0.113 s, 4.4 | 273.36 + 2.00 s, 484 MB |
| (2, D*) | -0.0141 / +0.0004 | 649 + 610 | 3161 + 857 | 1.04 s | 375.8 s | 3,279 / 14,150 | 0.115 s, 4.3 | 375.32 + 2.11 s, 482 MB |

**Projection (estimated) of the S_F step at K = 200 and K = 800**: SLAB-G's stub refinement counts there (SLAB-G §5.1) ×
the case's WPP builds per stub refinement at K = 50 × its CPU per build at K = 50; that is, WPP's S_F CPU at K = 50
scaled by the growth of the stub's refinements.

| case | K | stub refinements | WPP builds per stub refinement at K = 50 | CPU per build | S_F CPU (estimated) |
|---|---|---|---|---|---|
| (1, D_A) | 200 | 12,026 | 1.52 | 0.109 s | 1,980 s (0.5 h) |
| (1, D_A) | 800 | 50,639 | 1.52 | 0.109 s | 8,330 s (2.3 h) |
| (2, D_A) | 200 | 6,561 | 1.24 | 0.115 s | 930 s (0.3 h) |
| (2, D_A) | 800 | 26,603 | 1.24 | 0.115 s | 3,790 s (1.1 h) |
| (1, D*) | 200 | 14,929 | 0.97 | 0.113 s | 1,640 s (0.5 h) |
| (1, D*) | 800 | 63,094 | 0.97 | 0.113 s | 6,910 s (1.9 h) |
| (2, D*) | 200 | 8,862 | 2.60 | 0.115 s | 2,650 s (0.7 h) |
| (2, D*) | 800 | 43,703 | 2.60 | 0.115 s | 13,050 s (3.6 h) |

- **The products in the loop cost about 0.11 CPU s per build**, against about 0.0007 s per refinement for the stub.
  There are fewer builds than refinements (1,828 for 2,714 at (2, D_A)), because one fill builds every cell added since
  the last: about 4 cells per build. By the fit of §5.2 about 0.08 s of each build is the fixed cost, and the rest is
  about 8 ms per cell (15 x nodes, both ends and the corners).
- **WPP's S_F and the stub's agree to within 0.015 decades, on either side** (−0.0141 to +0.0004). The difference is
  how the FLOAT base reads between the grid's nodes and how far the branch and bound refines, not the products; two
  effects of opposite sign meet:
  - *The reading between nodes (WPP lower).* At the nodes the two agree to rounding (mode E). Inside a grid rectangle
    the stub's values interpolate 𝔞_o, while WPP's form 𝔞_o from interpolated inputs. 𝔞_o is a sum of products of
    nondecreasing inputs, and along a segment where two of them increase together their product lies below its chord,
    so WPP's reading is the smaller there. [R-WPP] Where they move apart the product lies above its chord, so the
    effect has both signs. Measured at the centre of every grid rectangle and x node (R-WPP's `rw_effects.py`), WPP's
    𝔞_o is below the stub's at 50 % of the points at (2, D_A) and 61 % at (2, D*), and 𝔞_i at 25 % and 32 %; the mean
    is lower (−0.20 % for 𝔞_o, −0.06 % and −0.05 % for 𝔞_i) because the lower excursions (to −16 % and −8 %) are
    larger than the higher ones (+1.7 % to +4.4 %).
  - *The cell bound (WPP higher).* WPP's bound on a cell takes every input at its own maximum over the cell, which lies
    further above the corner values than the maximum of interpolated 𝔞_o does. The branch and bound therefore refines
    more (1.6 to 3.2 times the stub's refinements), and where it stops on its limits (patience, refinements per slab)
    the remaining slack is larger. [R-WPP] Measured on the base cells, WPP's upper end exceeds the stub's corner
    maximum at every rectangle and x node (but 18 of 25,380 for 𝔞_o at (2, D*), where the two are equal), by a median
    of 4.5 % to 5.1 % for 𝔞_o and 8.2 % to 10.3 % for 𝔞_i, and by up to 47 %.

  Which one wins depends on the leaf. [R-WPP] The first is a property of the stub base and goes away with proved
  per-cell inputs. The second is a property of the provider's own enclosure, which takes every input at its own maximum
  over the cell; it stays with proved inputs and shrinks only with the cells. Neither is attributed to the text or the
  evaluator, and neither can put a proved S_F below the text's: with base cells that enclose the true inputs, the
  provider's upper end is above the true 𝔞_o on every cell (§2.1). This is an explanation; it is checked by the signs,
  the refinement counts in the table and R-WPP's measurement above at two cases.
- **The projection** (estimated, not run) puts the S_F step with WPP at 0.3 to 0.7 CPU hours a case at K = 200 and
  1.1 to 3.6 at K = 800, against SLAB-G's 9 to 30 s and 40 to 91 s wall-clock with the stub. It uses SLAB-G's
  refinement counts, measured before R-SLAB-G's fix of the rows of S_F, and assumes that WPP's builds per stub
  refinement at K = 50 hold at larger K. Both are assumptions. [R-WPP] The second is doubtful. A build is paid only when
  new cells are asked for (6,614 of 8,442 calls at (2, D_A) were served from the store), and SLAB-G's S_F with its stub
  makes 2.4 to 3.5 cells a refinement at K = 50 (the reference runs above) but 0.83 to 1.33 at K = 800 (SLAB-G §5.1,
  the K = 800 step running S_F alone).
  Scaled by cells instead (WPP's builds per stub cell at K = 50 times SLAB-G's cells at K = 800), the K = 800 step takes
  about 2,700, 1,130, 2,380 and 4,970 CPU s, 0.3 to 1.4 hours (estimated); SLAB-G's table does not separate the S_F
  cells at K = 200. Memory: the store keeps six names × (15 + 15 + 60) doubles, 4.3 kB a cell, in arrays grown by
  doubling and kept while the provider lives. At K = 50's ratio of WPP's cells to the stub's, the K = 800 store holds
  about 43,000 to 187,000 cells, 0.2 to 0.8 GB, 0.3 to 1.1 GB with the doubling (estimated), beside the 290 to 484 MB
  the K = 50 jobs peaked at: under 2.5 GB, with (2, D*) the case to watch.
  Batching refinements (§6, item 5) could remove much of
  the fixed cost, about 0.08 of the 0.11 s per build (estimated).
- **𝔯_w at (2, D_A)** costs 263 CPU s for 2,359 builds, about the same per build as S_F.

## 6. What is left

1. **The proved inputs.** Every output here is labelled with its base's label, and on the evaluator's arrays that label
   is FLOAT. The products become bounds when their inputs are bounds:
   - the letters Λ_k, Λ^R_k and the couplings ℋ_m, from WP-D;
   - k₁^μ, C₁, C_(1,ϱ), C_(1,0), 𝔨_rec, 𝔨_rec^ϱ, 𝔨_rec^0 and k₂ with index ℵ, from WPF;
   - C_P⁰ and C_(P,0)⁰ per cell, from PORT-B's item 4, or C_S^h, C_S^f, C_(0,0)^h and C_(0,0) in text mode;
   - 𝔷, from PORT-B (G1); 𝔵^ψ and 𝔵^ψ_q per case, from WP-H with WP-D's k₃.

   The provider takes each through SLAB-G's interface and needs no change when they arrive.
2. **The rate factors 𝔣₀, 𝔣₁, 𝔣₂^o and 𝔣₂^i are not built** (§1.3). They are letter-free given ϰ₀, |T|, ‖𝒞_(·0)‖,
   z̲ and c. PORT-B encloses ϰ₀ per order-1 cell. What remains is the branch of 𝔣₂ (c/z̲² + 1/z̲ ≤ 2, 6397–6399) and the
   transcription. The evaluator's three later branches of 𝔣₂ (levelM_dz 661–698) are its own and would need a
   transcription of their own if a proved run is to use them.
3. **A decision for the closing: 𝔤₁ in C_P⁰.** The text's 𝔤₁ gives the smaller C_P⁰ (§4.4 (a)). A proved run should use
   it; the evaluator's 1.02 stays an upper bound and is not an error.
4. **The per-choice ratio behind 𝔵^ψ_q** is not in the evaluator's record (§4.4 (c)). Recording it would turn the bound
   of (c) into a measurement. [R-WPP] The sign is already known (the evaluator is above, §4.4 (c)); the record would
   give the size.
5. **The cost of the proved S_F is the fixed cost of a build, paid about once per refinement** (§5.3). SLAB-G's branch
   and bound asks for the children of one cell at a time, so the store's fills are small (about 4 cells). Batching
   refinements across slabs, or a cheaper count path for small batches, would cut it. Neither is built.
6. **The 𝔤's are offered but unused.** `gJs`, `grt`, `grq`, `grql` and `grhol` are provider names; SLAB-G's S_F and 𝔯_w
   do not take them. They enter the minimum of ε_(w,q) (7418–7419), which SLAB-G built but did not validate. If its ε
   asks for them, the store must keep them, and its builds are then full, not lean (the cost is in §5).
7. **SLAB-G's 𝔯, ε and ε_M** are not validated against the evaluator (SLAB-G §6). The end-to-end run here covers S_F
   and 𝔯_w only.

## 7. Files (all in `S/wpp/`; md5 measured at assembly)

**Code**

| file | md5 | size | what |
|---|---|---|---|
| `wpp.py` | f00184d0 | 23 kB | P1, products, WPPProvider (§2.2–2.3) |
| `wpp_tests.py` | 76feae96 | 32 kB | the selftests (§3); the command line: selftest, validate, costs |
| `wpp_validate.py` | 20fde3a6 | 18 kB | validation against the dumps (§4), costs and the store fit (§5.2) |
| `wpp_e2e.py` | 11b6d9d4 | 4750 B | S_F and 𝔯_w with WPPProvider in the loop (§5.3) |
| `runjob.sh` | 73153651 | 679 B | one short job under the rules |

**`lib/` (copies; md5 equal to their sources)**

| file | md5 | size | what |
|---|---|---|---|
| `lib/aleph.py` | 533039ab | 22 kB | PORT-B `S/portb/aleph.py` |
| `lib/k3b.py` | e1793a79 | 11 kB | RIG4L2 `S/rig4l2/k3b.py` |
| `lib/ball.py` | 379625b6 | 15 kB | RIG-FAST, as in PORT-B, SLAB-G, RIG4L2 |
| `lib/cg.py` | 62a40396 | 3816 B | PORT-B / RIG4L2 |
| `lib/cg2.py` | a5736a32 | 3018 B | PORT-B / RIG4L2 |
| `lib/phi.py` | 82d0cd91 | 7878 B | rig5w / SLAB-G |
| `lib/slabg.py` | 1b490b28 | 17 kB | SLAB-G = R-SLAB-G code_fix |
| `lib/provider.py` | 1e8ab12f | 9218 B | SLAB-G = R-SLAB-G code_fix |
| `lib/integrals.py` | bd46f5fd | 28 kB | R-SLAB-G `S/rslabg/code_fix/integrals.py` |
| `lib/sg_validate.py` | 7698b6af | 19 kB | SLAB-G `validate.py` = R-SLAB-G code_fix |

**`ev/` (evaluator runs)**

| file | md5 | size | what |
|---|---|---|---|
| `ev/levelM_dz_ref.py` | 38c26247 | 234 kB | copy of COMB27 `levelM_dz.py` |
| `ev/levelM_wpp.py` | 7d232d24 | 236 kB | the dump copy, made by mkpatch.py |
| `ev/mkpatch.py` | af2b3312 | 4205 B | makes levelM_wpp.py (three insertions, §2.2) |
| `ev/ceq.py` | 4e52c6af | 2152 B | copy of COMB27 `ceq.py` |
| `ev/chain1.sh` | b70244d2 | 2186 B | one evaluator case with COMB27's settings |
| `ev/cpurun.py` | ffd6df67 | 440 B | child CPU, wall, peak RSS |
| `ev/memguard.sh` | 9dc95804 | 876 B | VmHWM guard, evaluator runs |
| `ev/memguard_e2e.sh` | 0cf90a89 | 870 B | VmHWM guard, end-to-end runs |
| `ev/e2e1.sh` | cee3791e | 929 B | one end-to-end run |
| `ev/runs.log` | 1c6298ae | 2081 B | run log |

**Dumps and records**

| file | md5 | size | what |
|---|---|---|---|
| `ev/wppdump_s1_-1.1_mu1e-06_sb0.001_x0.65.npz` | b06f27b6 | 28.8 MB |  |
| `ev/wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz` | 5a7bd812 | 14.3 MB |  |
| `ev/wppdump_s2_-1.1_mu3e-06_sb0.0001_x0.45.npz` | 0503be27 | 28.7 MB |  |
| `ev/wppdump_s2_-2.0_mu3e-05_sb0.0001_x0.25.npz` | 1ae803cd | 14.3 MB |  |
| `ev/levelV_s1_4_-1.1_vq_dDK_WPP.json` | cd280b4c | 128 kB |  |
| `ev/levelV_s1_4_-2.0_vq_dDK_WPP.json` | 957e33e6 | 128 kB |  |
| `ev/levelV_s2_4_-1.1_vq_dDK_WPP.json` | 69c73bb4 | 128 kB |  |
| `ev/levelV_s2_4_-2.0_vq_dDK_WPP.json` | 78a135c4 | 128 kB |  |
| `sg/sgdump_s1_-1.1_mu1e-06_t0.0042972_0.1_sb0.001_th0.75_x0.65_s1.npz` | 08d8fc6f | 7.4 MB | SLAB-G's, copied |
| `sg/sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz` | f2f9841f | 3.6 MB | SLAB-G's, copied |
| `sg/sgdump_s2_-1.1_mu3e-06_t0.00128916_0.03_sb0.0001_th0.875_x0.45_s1.npz` | 7b4273a4 | 7.3 MB | SLAB-G's, copied |
| `sg/sgdump_s2_-2.0_mu3e-05_t0.00187086_0.01_sb0.0001_th0.75_x0.25_s1.npz` | e337f8cf | 3.5 MB | SLAB-G's, copied |

**Results**

| file | md5 | size | what |
|---|---|---|---|
| `out/val_s1_-1.1.json` | 9c4a6c69 | 53 kB |  |
| `out/val_s1_-2.0.json` | e6c24a78 | 53 kB |  |
| `out/val_s2_-1.1.json` | 96166968 | 53 kB |  |
| `out/val_s2_-2.0.json` | bcb2b0e0 | 53 kB |  |
| `out/records.json` | d8667a12 | 423 B |  |
| `out/selftest.json` | 084fe1f6 | 4800 B |  |
| `out/costs_s1_-1.1.json` | 73618232 | 1375 B |  |
| `out/costs_s1_-2.0.json` | 5932bf41 | 1374 B |  |
| `out/costs_s2_-1.1.json` | e0fa5b56 | 1382 B |  |
| `out/costs_s2_-2.0.json` | 1ebd1d98 | 1374 B |  |
| `out/e2e_s1_-1.1_K50_SF.json` | 39a00860 | 1281 B |  |
| `out/e2e_s1_-2.0_K50_SF.json` | 59539985 | 1308 B |  |
| `out/e2e_s2_-1.1_K50_SF.json` | 14313611 | 1272 B |  |
| `out/e2e_s2_-2.0_K50.json` | de6e5960 | 1724 B |  |
| `out/time_costs_s1_-1.1.txt` | 4c1726ab | 58 B |  |
| `out/time_costs_s1_-2.0.txt` | 900ce52e | 58 B |  |
| `out/time_costs_s2_-1.1.txt` | 2ad93e66 | 58 B |  |
| `out/time_costs_s2_-2.0.txt` | 5e8176d5 | 58 B |  |
| `out/time_e2e_s1_-1.1_K50_SF.txt` | 996df669 | 60 B |  |
| `out/time_e2e_s1_-2.0_K50_SF.txt` | ba300f92 | 60 B |  |
| `out/time_e2e_s2_-1.1_K50_SF.txt` | cd4ea415 | 60 B |  |
| `out/time_e2e_s2_-2.0_K50.txt` | d3b6abd0 | 60 B |  |
| `out/time_records.txt` | 95ee00bf | 54 B |  |
| `out/time_selftest.txt` | 21cc79fe | 57 B |  |
| `out/time_val_s1_-1.1.txt` | 6e32aa1d | 56 B |  |
| `out/time_val_s1_-2.0.txt` | 6a50da33 | 56 B |  |
| `out/time_val_s2_-1.1.txt` | 33a8951d | 56 B |  |
| `out/time_val_s2_-2.0.txt` | 56c11d18 | 56 B |  |
| `ev/time_s1_-1.1.txt` | b46676b5 | 61 B |  |
| `ev/time_s1_-2.0.txt` | 25ca0bc3 | 62 B |  |
| `ev/time_s2_-1.1.txt` | 06e21153 | 61 B |  |
| `ev/time_s2_-2.0.txt` | beaa23ae | 62 B |  |
| `ev/memguard_e2e_s1_-1.1_K50_SF.max` | 940e79a7 | 25 B |  |
| `ev/memguard_e2e_s1_-2.0_K50_SF.max` | bc8a4855 | 25 B |  |
| `ev/memguard_e2e_s2_-1.1_K50_SF.max` | 1dd51d03 | 25 B |  |
| `ev/memguard_e2e_s2_-2.0_K50.max` | de62f881 | 25 B |  |
| `ev/memguard_j3.max` | 98e7c4b8 | 26 B |  |
| `ev/memguard_j4.max` | c17e620e | 26 B |  |

**Report tools and notes**

| file | md5 | size | what |
|---|---|---|---|
| `out/tables.py` | ed4514d8 | 3353 B | tables of §4.3 |
| `out/summ.py` | 72deb091 | 848 B | one validation in brief |
| `out/compose.py` | 26d727dc | 3170 B | assembles this report |
| `out/gen_sec53.py` | deffd44b | 3112 B | tables of §5.3 |
| `out/gen_sec7.py` | fa9d2fe3 | 3968 B | this section |
| `NOTES.md` | a14ae761 | 13 kB | working notes (still appended to after assembly) |

Superseded copies kept beside them: `out/wpp_pre_idcache.py.txt` (before the store), `out/wpp_pre_lean.py.txt`
(63e141a0, before lean builds), `out/integrals_slabg_0111cec2.py.txt` (SLAB-G's integrals before R-SLAB-G's fix),
`out/WPP_draft_0600.md` (the report draft of 06:00), `out/costs_s2_-2.0_old1206.json` (the costs run before the store),
`out/val_s{1,2}_-2.0_old1206.json` (the D_A validations of 2026-12-06, identical apart from CPU). The (2, D_A)
end-to-end run used `wpp_e2e.py` 0869d540, which differs from the listed one only by the switch that turns 𝔯_w off
(default on).
