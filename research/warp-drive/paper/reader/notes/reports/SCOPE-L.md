# SCOPE-L: S_F after K, the coupling part of C₁ and the recovery entry, scoped and priced

Scope only. I drafted no chapter text, edited no repository file and committed nothing. I read nothing under method/,
drive/, extracted/ or recovered/, and nothing of pgrd26/, dzfix/, bsolv/, prodprep/ or rig4l2/. I copied SCOPE-K's
program (levelK.py, md5 c0793d46), runner and records into scratchpad/scopel/, patched only the copy (levelL.py), and
read the chapter in place.
- **Jobs.** One at a time, each started under `nice -n 19` after `echo 10 > /proc/self/autogroup; echo 800 >
  /proc/self/oom_score_adj`, with OMP_NUM_THREADS = OPENBLAS_NUM_THREADS = MKL_NUM_THREADS = 1 and more than 4,000 MB
  available. Each chain waits for the previous one and for no levelL.py of mine, then runs under `timeout 5900`, each run
  under `timeout 1800`. Every run is at the writer's optimal μ for its case, on the writer's full grids. I started 32
  runs: 27 completed and are reported here, one failed on a name clash in my patch (13:47), and four I stopped (below);
  runs.done logs each.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - 13:48: chain 1 (9450) and its second run (10150–10152), and chain 2's waiting shell (9913), when chain 1's first run
    failed on a name clash in my patch (my dictionary ALT shadowed one of levelK's); the patch was corrected and every
    run below is after it;
  - 14:24 and 14:40: my waiting shells 11521 and 15189, to queue their chains again with more runs;
  - 14:47: my waiting shells 15106, 18498 and 18513 (and their sleeps), before any had started a run: six L4 D\* runs at
    about 22 minutes each would have overrun chain B's limit, so the queue was rebuilt as chains E1–E7 of at most five
    runs each;
  - 14:49: my waiting shells 19729 and 19734, to add the level-six recovery runs;
  - 16:14: the running n-rule run with w = 0.76 and no domination (python 2788), once the run with w = 0.76 alone had
    shown that weight to lose (−0.034), and my waiting shell 19712 (and its sleep), to queue the runs at w = 0.5 instead.
    The stopped run wrote no record.
  - 16:59: the run without domination at L4 s2 D_A (python 9817), 80 seconds in, because the n rule's inputs carry no μ
    and the same run at s1 had equalled K to every digit;
  - 17:02: my waiting shells 19719, 20113 and 20123 (chains E3, E6, E7), before any had started a run, to add the run of
    Lemma A with the cut (chain E2b) and to drop three level-six recovery runs whose upper figures the record's leads
    already give;
  - 17:24: my waiting shell 10435 (chain E3 again), to add the cut alone (chain E2c);
  - 19:35: the recovery run at L4 s2 D\* (python 26469), 50 seconds in, once the run at s1 D\* had met its lead one for
    one and the base at s2 had shown the closing beyond the lead.

  No run of mine overlapped another, and none was stopped by a limit.
- **Chapter 87.** HEAD 928c49a5 when I began (11,410 lines, md5 b6e4459e), and the same at 92ea9f62, a STATUS commit.
  HEAD is now 14638a77: round 26's merge (cdbcfb4b) appended 303 lines after line 11,410 (11,713 lines, md5 7a84b9cb),
  and its first 11,410 lines are still md5 b6e4459e, so every line cited here holds at all three heads.
- **DZ-FIX.** Every figure is measured with the present DZ1, ZT, DZ2 and Gram 𝔷; §4 says which are exposed.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopel/ (§5);
- **deduced**: an argument given here;
- **record**: SCOPE-K (notes/reports/SCOPE-K.md, its records copied to scopel/k/) or chapter 87, cited by line.

**Summary.**
- **S_F at level four D_A after K (task 1).** S_F is its quadratic parts alone, and 97 % of it is the word-by-word term
  of lem:tl5-hfd-words: 7^(n/2) (𝔠^♮_n − 𝔠^D_n + 1) 𝔨_B C_P over the 18 % / 45 % of the quadratic monomials (s1 / s2, at
  the peak) that are not of type D. Both integrals peak at one point, u\* and v = 2.75 / 2.26, where the i part is 76 %
  / 63 % of S_F and C_P is 𝔨_rec. Three factors are paid there that the type-D term does not pay: 7^(n/2) = 49, 𝔨_B = 𝔷
  = 5.46 / 4.68 on every monomial, and 𝔨_rec in C_P (computed, P13 and P13b). The levers, priced against the closing
  (computed ceilings; reaches deduced from the count's parts):
  - **S_F → 0** buys +0.377 / +0.553 (computed), of the +0.395 / +0.725 the closing holds after K;
  - **S4′, 𝔰_P by the kind of Φ₁**: 𝔨_rec is needed in S_F only where Φ₁ = D̂²h, which occurs only in the first sum of
    𝔠^(2♮) (17 / 38 of the 285 / 1,157). It reaches about +0.051 / +0.143 (deduced), most of the +0.069 / +0.169 that
    removing the recovery entry altogether buys at L4 D_A (computed): there the entry costs mostly through S_F;
  - **S2, 𝔨_B by the kind of Φ₂**: the curvature terms keep 𝔷 (all their factors have order 0), and they are 60 % / 29 %
    of the word-by-word part; 7/8 of the second sum's non-type-D part has Φ₂ = D̂Ψ_J. It reaches about +0.019 / +0.150
    (deduced);
  - **S2 and S4′ together** (one count, 𝔓 as a sum over the kinds): **+0.068 / +0.277**, computed as a uniform cut of
    S_F by their deduced reach (× 0.641 / × 0.357); after it the closing binds, with 𝔰_\* 0.057 / 0.049 away;
  - **S1, products over the words for every monomial**: about +0.28 to +0.33 / +0.40 to +0.51 (deduced), the largest and
    the largest text;
  - **the n rule** has nothing left: w = 0.6 is level with 0.5, w = 0.76 loses 0.034, and dropping domination changes
    nothing at w = 0.5 (computed).
- **The coupling part of C₁ (task 2).** Its same-level part, the blocks |K| = |C| that come from the recovery of D̂²Ψ
  one level down, is two thirds of the coupling row at s1 and a quarter at s2. Lemma A bounds that part with no Schur
  factor, ‖𝔄^=‖ ≤ ω cs (L m′)^(1/2), by counting the pairs (row, letter) that reach a column (m′ = 12, 7b, |B| or 14),
  which cuts it by factors 0.008–0.143 (deduced). In the program it buys +0.020 / +0.004 at L4 D_A, +0.022 / +0.009 at
  L4 D\* and +0.024 / +0.006 at L6 D_A and +0.039 / +0.016 at L6 D\* (computed): a little below the record's halving of
  the whole coupling part (+0.027 / +0.011 at L4 D\*), since the part from the level below stays. It is the only
  candidate that reaches every case.
- **A different construction of the recovery entry (task 3).** No construction found. The present one is at its floor:
  the Hessian is determined by the data (D̂ℒ_ZΨ)_(Z∈Γ) and the equation, and lem:tl5-hfz-rec's bound is attained at 𝔥 =
  0 (deduced). A new construction must change the data: a field with an E₁ component would lower K_♯^υ by (2 +
  3υ)^(1/2), 0.174–0.211 decade at the suprema, and one along E₀ of norm about λ_M^(1/2) by a further 0.258–0.463;
  neither is Killing, so each must carry a same-level coupling π^X · D̂²Ψ into the energy and eight letters into the
  families. The upper figures are the entry's lead over the next, 0.140 / 0.247 at L6 D_A, 0.307 / 0.358 at L6 D\* and
  0.297 / 0.347 at L4 D\* (deduced from the record); where computed, the figure takes the lead one for one: +0.2975
  against 0.297 at L4 s1 D\* and +0.139 against 0.140 at L6 s1 D_A. At L4 D_A removing the entry buys +0.069 / +0.169,
  and S4′ takes most of that without a new construction.
- **Ranking (§6).** (1) the count, S4′ first and S2 with it, at L4 D_A: +0.068 / +0.277, and +0.079 / +0.280 with Lemma
  A (computed, as a uniform cut); (2) Lemma A, in every case, by 0.004 to 0.039 decade; (3) S1 only if the round aims at
  L4 D_A beyond the count. Not recommended: the n rule (nothing left) and a new construction of the recovery (none
  found). After (1) and (2), L4 D_A is bound by 𝔰_\* at s1 and by the closing at s2; every other case is bound by the
  recovery entry, with its lead over the next, 0.14–0.36 decade, as the only room left.

## 1. What each part is made of, and what in it is wasted

### 1.1 S_F at level four D_A after K (task 1; computed, then deduced)

**What it is.** S_F is S_(F,s) of def:tl5-hfs-constants (87:5832–5833) in its forms with index d and j: 𝔤_(𝒥,s) 𝔎 is
replaced by 𝔎^D (def:tl5-hfd-constants, 87:7369–7371) and 𝔣₂ by 𝔣₂^(o,j), 𝔣₂^(i,j) (def:tl5-hfj-constants,
87:9227–9229). So

    S_F = μ^(−3/2) (∫_(−10)^(u*) sup_(Σ₁(t,v*)) (𝔞_o e^(φ/2)) dt + ∫_(1/2)^(v*) sup_(Σ₂(u*,t)) (𝔞_i e^(φ/2)) dt),
    𝔞_o = 𝔣₀ C_P + 𝔣₂^(o,j) 𝔎^D,   𝔞_i = 𝔣₁ C_P + 𝔣₂^(i,j) 𝔎^D,
    𝔎^D = (Σ_(j≤4) (Σ_(j′≤j) μ^((j−j′)/2) 𝔮_(jj′) (𝔠^(D,7)_(j′) C_P + 7^(j′/2) (𝔠^♮_(j′) − 𝔠^D_(j′) + 1) 𝔎))²)^(1/2),

with 𝔎 = max(2C_S 𝔨_A, C_P 𝔨_B) (87:5828) and C_P = C_P^v, the largest of C_P⁰, C₁ and 𝔨_rec (the entries of 𝔰_\* at
N = 4). In the program 𝔎 = C_P 𝔨_B everywhere (2C_S 𝔨_A leads at no point of either lattice), so 𝔎^D = C_P g_D with
g_D := (Σ_j (a_j + b_j 𝔨_B)²)^(1/2), a_j the type-D sums and b_j the word-by-word sums.

**Term by term (computed, P13 at K's optimum; decades of S_F, o / i / total).** Each row removes one part alone and
keeps every other part and the optimum's parameters (s1: μ 10⁻⁵, θ₁ 0.00187, θ₂ 0.01, 𝔰_♭ 3 × 10⁻⁴, x 0.14; s2: μ 3 ×
10⁻⁵, θ₁ 5.6 × 10⁻⁴, θ₂ 0.003, 𝔰_♭ 10⁻⁴, x 0.12):

| removed | s1: o / i / total | s2: total | what it is |
|---|---|---|---|
| the linear parts 𝔣₀C_P, 𝔣₁C_P | −0.0002 / −0.0001 / −0.0001 | −0.0001 | 3.6 decades below the rest |
| the quadratic parts 𝔣₂ 𝔎^D | −3.354 / −3.745 / −3.615 | −3.880 | S_F is these alone |
| the type-D sums a_j | −0.014 / −0.014 / −0.014 | −0.009 | 𝔠^(D,7) C_P: 3 % of g_D |
| the word-by-word sums b_j | −1.306 / −1.419 / **−1.389** | **−1.632** | 7^(j′/2) (𝔠^♮ − 𝔠^D + 1) 𝔨_B C_P: 97 % of g_D |
| 𝔨_B → 1 + 2𝔰_♭ (𝔷 out) | −0.429 / −0.468 / **−0.459** | **−0.576** | 𝔷 = 5.46 / 4.68 at the peak |
| 𝔨_rec from C_P | −0.107 / −0.169 / **−0.153** | **−0.229** | then C_P⁰ (s1) or C₁ (s2) leads |
| C_P := C_P⁰ only / C₁ only | −0.160 / −0.237 | −0.374 / −0.245 | |
| fx → 1 | −0.0035 | −0.004 | |
| 𝔣₂^(·,j) → 𝔣₂ of lem:tl5-hfv-conv | +0.616 / +0.711 / +0.690 | +0.668 | what the n rule already gains |

**Where the suprema sit.** Both integrals peak at one point: u = u\* = −2.02, v = 2.75 (s1) / 2.26 (s2), at the x slot
of the lattice the rule calls ix 2. The o integrand rises along t to its last value at u\* (half of the integral lies in
t > −2.22 at s1), and the i integral's supremum over Σ₂(u\*, t) sits at the last u for every t. The i integral leads the
o integral by 0.50 / 0.24 decade, so S_F is mostly the i part: 76 % / 63 %. At the peak:
- C_P is 𝔨_rec, leading C_P⁰ by 0.170 / 0.252 decade (at 𝔰_\*'s supremum, v = 3.30 / 2.63, by 0.086 / 0.241);
- g_D = 10^4.901 / 10^5.434 is the level-four term alone (the level-three term is 0.75 / 0.83 decade below and adds
  0.007 in the Euclidean sum);
- within level four the type-D term is 10^3.40 / 10^3.55 and the word-by-word term 10^4.889 / 10^5.43, 31× / 76× larger;
- 𝔠^♮_4 is 1,580 / 2,600 at the peak (P13b; over the s1 lattice its median is 1,354). The type-D monomials carry
  𝔠^D_4 = 1,295 / 1,444 of it (82 % / 55 %) and are bounded with 𝔠^(D,7)_4, which carries no 𝔨_B (over the s1 lattice its
  median is 1,871, 0.030 of 7²𝔠^D_4). The other 285 / 1,157 are bounded with 7² (𝔠^♮_4 − 𝔠^D_4 + 1) 𝔨_B = 13,987 × 5.46 /
  56,695 × 4.68 (the program's own sums, which check against the parts to the unit).

So **97 % of S_F is the 18 % / 45 % of the quadratic monomials that lem:tl5-hfd-words bounds word by word.**

**What is wasted (deduced).** In the term 7^(n/2) (𝔠^♮_n − 𝔠^D_n) 𝔓 of eq:tl5-hfd-words (87:7324–7327) three factors
are paid that the type-D term does not pay:
1. **7^(n/2) = 49**: "the Euclidean norm over the 7^n words I is at most 7^(n/2) times the largest" (87:7341).
   The type-D monomials avoid it by Minkowski over the decompositions, with each of the four subwords running freely
   over its own words (87:7349–7354): the low factor pays 7^(k_P/2), the background factors λ̂^♮(7μ), and the high
   factor sits in 𝒥_g with no factor at all. That bought 0.030 on the type-D part.
2. **𝔨_B = 𝔷 = 5.46 on every such monomial.** 𝔨_B = max(𝔷, 2) is the factor of the high factor Φ₂ in (∗)
   (87:5382, proved at 87:5384–5387; 𝔨_B at 87:5767 and 87:5779): 2 for H, 1 for h and D̂Ψ_C, and 𝔷 only for
   Φ₂ = Ψ_C = ℒ_ZΨ_(C′) with |C| ≥ 1, through |Ψ_C| ≤ |Z||D̂Ψ_(C′)| + 2|D̂Z||Ψ_(C′)|. The lemma takes the largest for
   every monomial.
3. **𝔠^♮_n − 𝔠^D_n itself**, the count of lem:tl5-hfs-quadratic (b) less its type-D part. By the kinds of eq:tl5-hfs-cn
   (87:5631–5634) at the peak (computed, P13b, s1 / s2):

   | kind of term in 𝔠^♮_4 | s1 | s2 | the solution factors (deduced from lem:tl5-hfs-quadratic (a), 87:5653–5700) |
   |---|---|---|---|
   | 5Σ⁵ λ^♮λ^♮Λ^R, the curvature terms | 171.1 | 330.4 | two of order 0 (H, h or Ψ_C): Φ₂ = Ψ_C |
   | 16Σ⁴ λ̂^♮λ̂^♮β₁^♮β₁^♮ less its type-D part | 69.0 | 775.6 | D̂Ψ_J and Ψ_C (from Γ′[π]⋆Ψ_C), or two Ψ_C |
   | 𝔰_♭𝔠^(3♮)₄, the cubic terms | 27.4 | 12.1 | q ≥ 3 |
   | Σ⁴ λ^♮λ^♮β₂^♮ − 1 | 17.0 | 38.0 | the only kind with D̂²Ψ (from ℒ^J D̂²h) |
   | the type-D part of the second kind | 1,295.3 | 1,443.8 | D̂Ψ_J D̂Ψ_J′ |

   The curvature terms lead the rest at s1 because Λ^R₀ is 2.04 at the peak (0.26 at 𝔰_\*'s supremum, where they are 22);
   at s2 the second kind leads because Λ₁ is 0.062 there against 0.007 at s1, and its non-type-D part is linear in Λ₁ (16
   · 5 · 2 · 64 Λ₁ = 72 at s1, against 69.0 measured).

The rest is not wasted: the linear parts, fx, the type-D sums and the levels below four together move S_F by under
0.02 decade.

**The levers on S_F, with their ceilings (computed) and what they would reach (deduced).**

| lever | what it changes | on S_F, s1 / s2 (decades) | text |
|---|---|---|---|
| S1: products over the words for every monomial | 7^(n/2) on the word-by-word part | ceiling −1.389 / −1.632 (b_j → 0, computed); about −1.2 / −1.4 if the other kinds gain as the type-D part did (deduced) | a new lemma in place of the word-by-word part of lem:tl5-hfd-words' proof |
| S2: 𝔨_B by the kind of Φ₂ | 𝔷 only where Φ₂ = Ψ_C | ceiling −0.459 / −0.576 (𝔨_B → 1 + 2𝔰_♭, computed); reach about −0.05 / −0.23 (deduced, below) | a count of 𝔠^♮ − 𝔠^D by the kind of Φ₂ |
| S4′: 𝔰_P by the kind of Φ₁ | 𝔨_rec only where Φ₁ = D̂²h | ceiling −0.153 / −0.229 (𝔨_rec out of S_F's C_P, computed); reach about −0.14 / −0.22 (deduced, below) | the same count, by the kind of Φ₁ |
| S3: the n rule's weight | w in the per-point choice of 𝔫 | w = 0.76: S_F +0.065 at s1 (the o part overtakes; the figure −0.034, computed); w = 0.6: S_F −0.0004, the figure +0.0000 (computed) | none: 𝔫 is free in lem:tl5-hfj-conv |
| S3′: the n rule without domination | 𝔣₂^(·,j) from either pair at any point | 0 at w = 0.5: the unconstrained choice is dominated at every point (computed at s1; deduced at s2, as the rule's inputs carry no μ) | the definition at 87:9200–9201 and the comparison |
| S4: the recovery entry itself | 𝔨_rec, everywhere | −0.153 / −0.229 on S_F (𝔨_rec → 0) | item 3 (§1.3) |
| all of S_F | | S_F → 0 | |

**What S2 and S4′ can reach (deduced from P13b).** The two levers need one count: 𝔠^♮_n − 𝔠^D_n split by the kinds of
Φ₁ and Φ₂ chosen in the proof of lem:tl5-hfs-products (87:5774–5786), so that 𝔓 becomes a sum over the kinds. What each
kind can drop:
- **The curvature terms keep 𝔷.** All their solution factors have order 0, so Φ₂ is the Ψ_C of largest order, and the
  bound |Ψ_C| ≤ 𝔷 (|D̂Ψ_(C′)|² + |Ψ_(C′)|²)^(1/2) (87:5384–5385) is where 𝔷 comes from. They are 60 % / 29 % of the rest.
- **The second kind mostly drops 𝔷.** Its non-type-D monomials are, in the leading terms (one letter on Γ′[π^Z], the
  rest on the two factors D̂h), D̂Ψ_J times Ψ_C, with orders k₄ + 1 and k₃ − 1, k₃ + k₄ = 4. Ψ_C has the larger order
  only at (k₃, k₄) = (4, 0), with weight 4 of Σ_k C(4, k) k = 32: so 7/8 of this kind has Φ₂ = D̂Ψ_J, with factor 1.
- **Only the fourth kind has Φ₁ = D̂²h** (the second derivative comes only from ℒ^J D̂²h, and q = 2 there, 87:5398–5401),
  so S4′ keeps 𝔨_rec at most on 17.0 / 38.0 of the 285 / 1,157.

Keeping 𝔷 and 𝔨_rec on the cubic and fourth kinds (an upper bound on what they keep), the word-by-word term at the peak
falls by 0.082 / 0.269 decade under S2 (of the 0.737 / 0.670 of the ceiling), by 0.145 / 0.242 under S4′ (of 0.156 /
0.253: 93 % / 95 %), and by 0.224 / 0.501 under both. Scaled to S_F by the ratio of the computed ceiling to the peak
ceiling, S2 reaches about −0.05 / −0.23, S4′ about −0.14 / −0.22 and both about −0.19 / −0.45 on S_F. **S2 is worth
little at s1**, where the curvature terms are most of the rest; at s2 it is worth as much as S4′.

### 1.2 The coupling part of C₁: what 𝔄 is made of, and a lemma (task 2; deduced, then computed)

**What the chapter bounds.** The family norms 𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙) are operator norms of maps whose rows are the
words C of a family (C = JB, or C ∈ 𝔙) and whose columns are the jets ξ_K with |K| ≤ |C| (def:tl5-hfz-constants
87:6626–6629, def:tl5-hfp-constants 87:6827–6833, lem:tl5-hfu-fam 87:7101–7105). Each is bounded by Schur's test with
the crude column sum c_B ≤ (number of rows) · r_B (lem:tl5-hfz-words, 87:6667 and its proof 87:6679–6681;
lem:tl5-hfp-words 87:6909 and 87:6930; lem:tl5-hfu-fam 87:7115 and 87:7131), so that 𝔞_𝔄 ≤ (rows)^(1/2) r_B with r_B ≤
2^(−1/2) α_𝔄^(N−1,μ) the largest weighted row sum. lem:tl5-hfxi-couplings (b) bounds the row sums through the terms of
one commutator (87:10037, 87:10046–10055). The program does exactly this: 𝔞_𝔄 = (43n/2)^(1/2) α_𝔄, with α_𝔄 from 𝒜^Ξ.

**What a row is made of.** By def:tl5-hf-coupling (87:4269–4270) the maps 𝔄_IJ with |J| = |I| come only from the
recovery of D̂²Ψ_(I′) with |I′| = |I| − 1. In the recursion they are the terms C(j, 1) ℳ′₀ = j ℳ′₀ of 𝒜^Ξ_(jj)
(87:10037), one for each letter of the row's word, and ℳ′₀ is a sum over the seven fields Z of per-field norms
(def:tl5-hfxi-terms, 87:10025–10027). The program bounds it by √7 times the norm with the seven members in l²
(`al[j][j] = j √7 cs`). At K's optimum, the μ-weighted row j = 3 of α_𝔄 (computed, P13) is:

| point | s1 D_A: row 3 (j′ = 0, 1, 2, 3) | same-level share | s2 D_A: row 3 | same-level share |
|---|---|---|---|---|
| the S_F peak | 2.7 × 10⁻⁷, 5.0 × 10⁻⁵, 4.31 × 10⁻³, 4.45 × 10⁻³ | 0.51 | | 0.22 |
| 𝔰_\*'s supremum | 9.9 × 10⁻⁸, 1.8 × 10⁻⁵, 1.55 × 10⁻³, 3.28 × 10⁻³ | 0.68 | 1.2 × 10⁻⁶, 1.0 × 10⁻⁴, 3.75 × 10⁻³, 1.34 × 10⁻³ | 0.26 |
| C₁'s supremum | 5.0 × 10⁻⁸, 1.2 × 10⁻⁵, 1.09 × 10⁻³, 2.85 × 10⁻³ | 0.72 | | |

So the same-level part is two thirds of the row at s1 and a quarter at s2, where the level below leads.

**Lemma A (deduced; the same-level part of a coupling map).** Write 𝔄 = 𝔄^= + 𝔄^<, 𝔄^= the blocks with |K| = |C|.
Then ‖𝔄‖ ≤ ‖𝔄^=‖ + ‖𝔄^<‖, ‖𝔄^<‖ is bounded by Schur's test as the chapter has it, with the row sums of the levels below,
and

    ‖𝔄^=‖ ≤ ω cs (L m′)^(1/2),

with cs the norm of the map from the seven jets (ξ_(ZK′))_(Z∈Γ) in l² over Z (the ℳ′₀ of 87:10026 with the sum over Z
replaced by the Euclidean norm), L the largest word length, ω ≤ μ^(1/2) the largest same-level weight, and m′ the largest
number of pairs (C, k), C a row and k a letter of it, with C ∖ k equal to a given word.

*Proof (sketch).*
1. 𝔄^= is a direct sum over the lengths |C|, since rows of length L map to columns of length L only; its norm is the
   largest over L. Every same-level weight is at most μ^(1/2): μ^((3−|J|)/2) in hfz, (𝔶_(|J|) μ^(3−|J|))^(1/2) ≤ μ^(1/2)
   in hfp as 𝔶_k ≤ μ^(k−2), and 𝔬_C μ^(−|C|/2) ≤ μ^(1/2) in hfu.
2. For one length, (𝔄^=ξ)_C = Σ_k T_k (ξ_(Z(C∖k)))_Z with ‖T_k‖ ≤ cs, so by the Cauchy–Schwarz inequality over k,
   |(𝔄^=ξ)_C|² ≤ L cs² Σ_k Σ_Z |ξ_(Z(C∖k))|². Summing over the rows, a column K = ZK′ is reached by the pairs (C, k) with
   C ∖ k = K′, at most m′ of them.
3. The counts: a letter of J, a rotation inserted into J′ at one of |J| ≤ 2 places, gives at most 2 × 6 = 12; a letter of
   B gives 7b for 𝔚_b (any of seven letters at b places), and at most |B| ≤ N − 3 for one word B (repeated letters); 𝔙₂
   gives 2 × 7 = 14.

Against the chapter's (rows)^(1/2) × (the same-level row sum, j √7 cs), the factor on the same-level part is (m′/(7 · L ·
rows))^(1/2) up to the weights (computed, at the program's j = N − 1):

| level | family | factor |
|---|---|---|
| 4 | {B} | 0.120 |
| 4 | Γ | 0.0548 |
| 4 | 𝔙₂ | 0.143 |
| 4 | 𝔙_Γ | 0.0548 |
| 6 | {B} | 0.0998 |
| 6 | 𝔚₁ | 0.0425 |
| 6 | 𝔚₂ | 0.0188 |
| 6 | 𝔚₃ | 0.0080 |

The same argument for k₁ (one row, 87:4486–4487) gives the same-level part in l² over Z as cs (L · mult)^(1/2) ≤ cs L,
mult ≤ L the repetitions of a column among the letters: 1/√7 of the row sum.

So the lemma removes the Schur factor from the same-level part and keeps it on the rest. 𝔞_𝔄(Γ) at L4 falls to about
0.32 + 0.68 × 0.055 = 0.36 of itself at s1 and 0.74 + 0.26 × 0.055 = 0.75 at s2 (deduced from the shares at 𝔰_\*'s
supremum). With the coupling's share of C₁^(Γ) (SCOPE-K §1.3: 0.123 / 0.048 at D\*, 0.086 / 0.074 at D_A, record) C₁
falls by about 0.036 / 0.005 decade at D\* and 0.025 / 0.008 at D_A, if the shares at D\* are those at D_A.

**Computed.** In the program (P15: SL_SCH=2 for the three families and SL_K1L2=1 for k₁) the lemma lowers the family
norms 𝔞_𝔄 of {B}, Γ and 𝔙₂ by median factors 0.63, 0.60 and 0.64 over the level-four lattice at s1 D_A (at most 0.9999,
where the level below leads), and the rule re-optimises the rest:

| case | Lemma A (computed) | after it | deduced in this section | record: the whole coupling part halved |
|---|---|---|---|---|
| L4 s1 D_A | +0.0201 | 𝔰_\* binds, the closing 0.002 away (capped) | C₁ −0.025 | |
| L4 s2 D_A | +0.0039 | the closing binds; it acts through C_P in S_F | C₁ −0.008 | |
| L4 s1 D\* | +0.0224 | 𝔰_\* binds | C₁ −0.036 | +0.027 |
| L4 s2 D\* | +0.0094 | 𝔰_\* binds | C₁ −0.005 | +0.011 |
| L6 s1 D_A | +0.0236 | 𝔐^(2) binds | | |
| L6 s2 D_A | +0.0057 | 𝔐^(2) binds | | |
| L6 s1 D\* | +0.0392 | 𝔐^(2) binds; it is built on the level-four C₁ | | |
| L6 s2 D\* | +0.0162 | 𝔐^(2) binds | | |

At level six the gains follow the same-level share: the family factors fall to medians 0.26–0.33 at s1 D\*,
0.76–0.78 at s2 D_A and 0.41–0.47 at s2 D\*, where the same-level part is a median 74 %, 24 % and 59 % of the old bound
(computed). 𝔐^(2) is built on the level-four C₁ (its C₁ part is 96 % of it at its supremum in the base at s1 D\*, 90 %
after the lemma; 92 % at s2 D_A and 98 % at s2 D\* after it, computed), so there the lemma lowers the binding entry
itself, through the level below; at D\* it does more than at level four (+0.039 / +0.016 against +0.022 / +0.009).

The family factors fall further at D\* (medians 0.30–0.36 at L4 s1 D\*, 0.43–0.48 at s2) than at D_A (0.60–0.64), as the
same-level part is a larger share there; the gains are nonetheless a little below the record's halving of the whole
coupling part at L4 D\*, because the lemma leaves the part from the level below as it is, and at the suprema that part
leads more often than at the median. The deduction from D_A's shares overstated s1 D\* (0.036 against 0.022) and
understated s2 D\* (0.005 against 0.009). Lemma A is the only candidate of this scope that reaches every case, and it
reaches each by 0.004 to 0.039 decade, the most at L6 s1 D\*.

### 1.3 A different construction of the recovery entry (task 3; deduced, then computed)

**What the entry is.** At level four 𝔨_rec^r = C₁^υ + 𝔷₁^υ μ^(1/2) C₁^r + 𝔷₂^υ μ C_S^h + (1 − 𝔰₁^v)⁻¹ μ 𝔯_♯ C_S^h
(eq:tl5-hfr-krec, 87:8640–8643), which at its supremum is K_♯^υ C₁^(Γ) to 1.6 / 2.3 % at D\* and 0.4 / 1.4 % at D_A
(SCOPE-K §1.3, record). At level six 𝔐_r^(2) = max_B 𝔨_rec^r(B) + (1 − 𝔰₁^v)⁻¹ α_𝔄^(m,μ) 𝔐_p^(m) (eq:tl5-hfr-low,
87:8593–8594) is 𝔨_rec^r(∅) to about 1 % and so K_♯^υ C₁^r(Γ) to about 3 % (SCOPE-K §1.2, record). In every case the
first factor is K_♯^υ = max(𝔨_T(υ) |T|⁻¹, 𝔨_R(υ) λ_M^(−1/2)) of lem:tl5-hfr-rec (87:8430–8436), with T leading at the
supremum in all eight cases (records n18, T_leads_at_sup).

**Why the present construction is at its floor (deduced, with SCOPE-K §1.2).** The recovery of lem:tl5-hf-recovery
(87:4213–4249) reads the columns B ≠ 1 of D̂²Ψ(p) off the data (D̂ℒ_ZΨ)_(Z∈Γ): the column of E₀ through T with |T|⁻¹, the
columns of the f_j through the rotations with c^ab_j; the column of E₁ by symmetry from the row of E₁; and the entry (1,
1) from the equation through the trace of the four diagonal entries (rem:tl5-hfr-what, 87:8732–8740). For this data the
Hessian is determined, so the best constant is the norm of that linear map, and lem:tl5-hfz-rec's bound (87:6581–6612)
is attained at 𝔥 = 0 by diag(a, 4a, −a, −a, −a), with |D̂²Ψ|² = 5X; the split υ of lem:tl5-hfr-rec only distributes
this between T and the rotations, and is optimal where υ is interior. So **no construction from the same seven fields
and the same norms can lower K_♯^υ**: a different construction has to change the data.

**What a different construction would have to prove.** Two levers are left, both outside Γ:
- **(b) the entry (1, 1) without the trace.** A commutator field X with an E₁ component would give the column of E₁ as
  data, and with all four columns read off the data |D̂²Ψ| ≤ max(|T|⁻¹, λ_M^(−1/2), |X¹|⁻¹) X_full^(1/2): K_♯^υ would
  fall to K_rec, by the factor K_♯^υ/K_rec = 𝔨_T(υ) at 𝔥 ≈ 0, that is (2 + 3υ)^(1/2) (87:8740). But E₁ is reached by none
  of the seven fields (87:8734–8735), and a field with X¹ ≠ 0 is not among the Killing fields Γ is made of. It would have
  to prove:
  1. an energy estimate for ℒ_XΨ in which the commutator [L̂, ℒ_X] = −π^X · D̂²Ψ + ⋯ (π^X the deformation tensor) enters:
     a same-level second-order coupling of size |π^X| times the new recovery factor, carried into 𝔩₀ (87:6681) and so
     into the entry itself with the factor (1 − 𝔰₁^v)⁻¹. The construction gains only where this coupling is below (K_♯^υ
     − K_new) C₁, about 0.6 C₁ at the suprema;
  2. families over eight letters: 43 → 73 words with |J| ≤ 2, so every Schur factor grows by (73/43)^(1/2) = 1.30 unless
     Lemma A replaces it on the same-level part, and 𝔚_b grows from 7^b to 8^b words at level six;
  3. the recovery without the trace: the (1 − 𝔥)⁻¹ and 𝔯_♯ terms of eq:tl5-hfz-rec move from the entry (1, 1) to the
     energy of ℒ_XΨ.
- **(c) the column of E₀ without |T|⁻¹.** T leads at every supremum, and |T|⁻¹ exceeds λ_M^(−1/2) there by 0.290 decade
  at L4 and L6 s1 D\* (|T|⁻¹ = 1.516, λ_M^(−1/2) = 0.777, record n18), 0.258 at L6 s2 D\* and 0.455 / 0.463 at s1 / s2
  D_A. Reading the E₀ column with a factor at the rotations' level would need a field along E₀ of norm about λ_M^(1/2)
  rather than |T| = 2√c Ω̂, which is not Killing either, with the same three needs as (b).

I found no construction that meets these needs within the chapter's framework. **No construction found.**

**Upper figures (deduced from the leads; computed where marked).** Where 𝔰_\* binds and the closing is far, the figure
rises one for one with the decade the entry falls: J moved 𝔨_rec 0.0095 decade at L4 s1 D\* and the figure +0.0095, and
𝔐^(2) 0.0090 at L6 s1 D\* and the figure +0.0089 (SCOPE-K §1.3 and §2.3, record). So the upper figure of a construction
is the smaller of the decade it takes from the entry and the entry's lead over the next, less what the closing caps:

| case | lead over the next (record) | (b) alone: log 𝔨_T(υ), υ at the supremum | upper figure, (b) alone (deduced) | (b) and (c) (deduced) | entry removed (computed) |
|---|---|---|---|---|---|
| L6 s1 D_A | 0.140 over C_P⁰ | 0.193 (υ = 1/7) | 0.140 | 0.140 | +0.1386 |
| L6 s2 D_A | 0.247 over C_P⁰ | 0.196 (0.155) | 0.196 | 0.247 | not run; the lead |
| L6 s1 D\* | 0.307 over C₁ | 0.203 (0.182) | 0.203 | 0.307 | not run; the lead (one for one) |
| L6 s2 D\* | 0.358 over C₁ | 0.211 (0.214) | 0.211 | 0.358 | not run; the lead |
| L4 s1 D\* | 0.297 over C₁ | 0.203 (0.182) | 0.203; the closing is 0.207 away after K | at most 0.297 | +0.2975 (𝔰_\* binds through C₁; the closing 0.193 away) |
| L4 s2 D\* | 0.347 over C₁ | 0.211 (0.214) | at most 0.211 | at most 0.347 | +0.347 (deduced: the lead, under the closing's 0.362; not run) |
| L4 s1 D_A | 0.086 over C_P⁰ at 𝔰_\*'s supremum | 0.174 (0.075) | at most 0.086; the closing is 0.012 away | | +0.069 (the closing binds after it) |
| L4 s2 D_A | 0.241 over C_P⁰ | 0.175 (0.081) | at most 0.175; the closing binds | | +0.169 (the closing binds) |

## 2. Price (computed, except where marked deduced)

Every run is at the writer's optimal μ for its case, on the writer's full grids, with the base K and J (SK_YP=1 SK_YT=1
SK_X1=2 SK_JNT=1 SK_THC=1 at level four, SK_JNT=1 at level six), and the rule re-optimises the rest. Gains are against
that base: _KPK at L4 D_A (−20.1442 / −19.0710), _LKJ at L4 D\*, _KJ1 at L6 (−26.4992 s1 D_A, −35.6698 s1 D\*,
−30.9507 s2 D\*) and _ZC's log (−24.3864, no J) at L6 s2 D_A.

### 2.1 Level four, D_A: the closing and S_F

| variant | s1 D_A | gain | s2 D_A | gain | after it (s1; s2) |
|---|---|---|---|---|---|
| K (base) | −20.1442 | | −19.0710 | | 𝔰_\* binds, closing 0.012 away; closing binds, 𝔰_\* 0.022 away |
| S_F × 0.5 (_LF5) | −20.0182 | +0.1260 | −18.8789 | +0.1921 | closing binds, 𝔰_\* 0.092 away, x 0.25; closing binds, 0.043, x 0.20 |
| **S_F → 0 (_LF0), the ceiling of every S_F lever** | −19.7676 | **+0.3766** | −18.5185 | **+0.5525** | 𝔰_\* binds, closing 0.056 away, x 0.40; closing binds (S_M alone), 𝔰_\* 0.020 away, x 0.55 |
| 𝔨_rec → 0 (_LK0), the ceiling of every recovery construction | −20.0756 | +0.0686 | −18.9023 | +0.1687 | closing binds, 𝔰_\* 0.057 away; closing binds, 0.019 |
| S3: the n rule's weight, w = 0.76 (_LNW) | −20.1778 | −0.0336 | | | closing binds, 𝔰_\* 0.006 away, x 0.12 |
| S3: w = 0.6 (_LNW6) | −20.1442 | +0.0000 | | | as K (S_F −0.0004) |
| S3′: w = 0.5 without domination (_LNF5) | −20.1442 | +0.0000 | = K (deduced) | 0 | as K, every digit |
| Lemma A (_LLA) | −20.1241 | +0.0201 | −19.0671 | +0.0039 | 𝔰_\* binds, closing 0.002 away; closing binds, 𝔰_\* 0.022 away |
| S_F cut by the reach of S2 and S4′ together (_LCT: × 0.641 / × 0.357) | −20.0760 | **+0.0682** | −18.7936 | **+0.2774** | closing binds, 𝔰_\* 0.057 away, x 0.20; closing binds, 𝔰_\* 0.049 away, x 0.25 |
| the same with Lemma A (_LLAc) | −20.0653 | +0.0789 | −18.7906 | +0.2804 | 𝔰_\* binds, closing 0.018 away, x 0.20; closing binds, 𝔰_\* 0.050 away, x 0.25 |
| record: K, no S_M (SCOPE-K) | −20.0410 | +0.1032 | −18.9849 | +0.0861 | |
| record: K, no closing (SCOPE-K) | −19.7490 | +0.3952 | −18.3462 | +0.7248 | |

S_F is +0.377 / +0.553 of the +0.395 / +0.725 the closing holds after K; S_M alone, once S_F is gone, costs 0.018 at s1.

_LCT is the price of S2 and S4′ together, computed for a uniform cut of S_F by their reach (§1.1, deduced); the levers
cut S_F by kind, not uniformly, so it is a model of them, not a run of them. At s1 it lands on _LK0's figure to 0.0004.

**The S_F levers between the computed points (deduced).** The figure is interpolated piecewise linearly in Δ log₁₀(S_F
+ S_M) through K, _LCT, _LF5 and _LF0, with S_F's share 0.690 / 0.786 at K's optimum and each lever's fall of S_F from
§1.1. The response is not linear: at s1 it is 0.55 per decade of S_F + S_M up to _LCT and 0.96 from _LCT to _LF5, so an
interpolation through K, _LF5 and _LF0 alone gave +0.085 where _LCT measures +0.068 (and +0.263 where it measures +0.277
at s2):

| lever | S_F falls (s1 / s2) | price s1 | price s2 | grade |
|---|---|---|---|---|
| S4′: 𝔰_P by the kind of Φ₁ (𝔨_rec only for Φ₁ = D̂²h) | 0.142 / 0.218 (ceiling 0.153 / 0.229) | +0.051 (ceiling +0.055) | +0.143 (+0.150) | reach from P13b (§1.1) |
| S2: 𝔨_B by the kind of Φ₂ (𝔷 only for Φ₂ = Ψ_C) | 0.051 / 0.230 (ceiling 0.459 / 0.576) | +0.019 (+0.184) | +0.150 (+0.329) | reach from P13b (§1.1) |
| S2 and S4′ (one count) | 0.193 / 0.448 (ceiling 0.612 / 0.805) | **+0.068** (+0.231) | **+0.277** (+0.403) | computed for the uniform cut (_LCT) |
| S1: products over the words for every monomial | about 0.8–1.2 / 0.8–1.4 | +0.28 to +0.33 | +0.40 to +0.51 | if the other monomials gain 0.15–0.03, the type-D ones having gained 0.030 |
| all of S_F | | +0.377 | +0.553 | computed (_LF0) |

S4′ reaches at L4 D_A most of what the recovery entry is worth there (+0.051 against _LK0's +0.069 at s1, +0.143 against
+0.169 at s2): at level four D_A the recovery entry costs mostly through S_F, and S4′ takes it out of S_F without a new
construction of the recovery. S2 reaches little at s1, where the curvature terms, which keep 𝔷, are most of the
word-by-word part, and as much as S4′ at s2.

Lemma A adds +0.020 / +0.004 alone and +0.011 / +0.003 on top of the cut: at s1 it lowers 𝔰_\*'s entry (𝔨_rec, through
C₁) until the closing caps it 0.002 away; at s2 the closing binds and it acts only through C_P in S_F.

### 2.2 Level four, D\*

| variant | s1 D\* | gain | s2 D\* | gain | after it (s1; s2) |
|---|---|---|---|---|---|
| K and J (base, _LKJ; at s1 = SCOPE-K's _KJ1 to every digit) | −27.0235 | | −23.9093 | | 𝔰_\* binds through 𝔨_rec, the closing 0.207 away; the same, 0.362 away |
| Lemma A (_LLA) | −27.0011 | +0.0224 | −23.8999 | +0.0094 | 𝔰_\* binds, the closing 0.205 away; the same, 0.353 away (x 0.80 → 0.45) |
| 𝔨_rec → 0 (_LK0), the ceiling of every recovery construction | −26.7261 | +0.2975 | not run | +0.347 (deduced) | 𝔰_\* binds through C₁, the closing 0.193 away; deduced: 𝔰_\* binds through C₁ |
| record: SCOPE-K's halving of the coupling part | | +0.027 | | +0.011 | |

### 2.3 Level six

| variant | s1 D_A | gain | s2 D_A | gain | s1 D\* | gain | s2 D\* | gain |
|---|---|---|---|---|---|---|---|---|
| base (J; _ZC's log at s2 D_A, no J) | −26.4992 | | −24.3864 | | −35.6698 | | −30.9507 | |
| Lemma A (_LLA) | −26.4755 | +0.0236 | −24.3807 | +0.0057 | −35.6306 | +0.0392 | −30.9344 | +0.0162 |
| 𝔐^(1), 𝔐^(2) → 0 (_LK0), the ceiling of every recovery construction | −26.3605 | +0.1386 | not run | 0.247 (deduced) | not run | 0.307 (deduced) | not run | 0.358 (deduced) |

## 3. What would be needed to draft each candidate

- **S3 and S3′, the n rule: nothing to draft.** lem:tl5-hfj-conv (87:9195–9221) holds for every 𝔫 (the remark at
  87:9104–9106; per point, with no continuity needed, 87:10272–10277), and its proof gives the second inequality of
  eq:tl5-hfj-conv with (𝔣^o, 𝔣^i) at every point (87:9216–9219), so the program may choose 𝔫 by any rule. It already
  chooses by w = 0.5; w = 0.6 is level with it and w = 0.76 loses, and at w = 0.5 the choice without domination is the
  dominated one at every point (computed, §2.1). The definition (87:9200–9201) and the comparison (87:9201–9202) stand.
- **Lemma A (one lemma, three bounds, one constant).**
  - Text: Lemma A beside lem:tl5-hfxi-couplings (87:10030–10060), with its proof (§1.2: three steps, the counts m′ = 12,
    7b or |B|, 14). The three family bounds take its form: lem:tl5-hfz-words (a) (87:6667, proof 87:6679–6681),
    lem:tl5-hfp-words (87:6909, 87:6930) and lem:tl5-hfu-fam (87:7115, 87:7131). The same-level part of α_𝔄 in k₁
    (87:4486–4487, and α_𝔄^(j,μ) at 87:5641) takes the l² form over Z, which needs ℳ′₀ defined with the Euclidean norm
    over Z (87:10025–10027).
  - Program: SL_SCH=2 and SL_K1L2=1 (levelL.py `aAf` at its five call sites and `k1weighted`).
  - The recursion 𝒜^Ξ itself is unchanged; the lemma splits its diagonal j ℳ′₀ from the rest.
- **S4′ and S2, 𝔓 by the kinds of Φ₁ and Φ₂ (one definition, one split, one proof sentence each).**
  - S4′ needs no new count. With m_P = 0 at N = 4 (87:5226), 𝔰_P = 𝔰_g^(0) holds the second-order quantity μ²|D̂²h|
    (87:5224–5225), which the program bounds by 𝔨_rec. The proof of lem:tl5-hfg-products uses it only for Φ₁ = D̂²Ψ_B,
    which forces q = 2 and Φ₂ = Ψ_C high (87:5398–5401); the second derivative comes only from ℒ^J D̂²h, that is from the
    first sum of 𝔠^(2♮)_n in eq:tl5-hfs-cn (87:5631), which the chapter already writes apart. So: define 𝔰_P′ as 𝔰_P
    without its second-order term and 𝔓′ with 𝔰_P′; in eq:tl5-hfd-words (87:7324) write 7^(n/2)((𝔠^♮_n − 𝔠^D_n −
    𝔠^(β)_n) 𝔓′ + 𝔠^(β)_n 𝔓) and 𝔠^(D,7)_n 𝔰_P′, 𝔠^(β)_n the first sum with its −1; one sentence in the proof of
    lem:tl5-hfs-products (87:5774–5786) and one in lem:tl5-hfd-words' (87:7339–7357), whose type-D Φ₁ is D̂Ψ_(I_P),
    first order. In the program, the fourth part of c2 apart and C_P^v without 𝔨_rec elsewhere.
  - S2 needs a count the chapter does not have: the second sum of 𝔠^(2♮)_n split by the order of its two factors (7/8 of
    its non-type-D part has Φ₂ = D̂Ψ_J, factor 1), with 𝔷 kept on the curvature sum, the cubic sum and the part with Φ₂ =
    Ψ_C. lem:tl5-hfs-products' proof already treats Φ₂ by kind (87:5779); 𝔓 becomes a sum over the kinds in
    eq:tl5-hfd-words and in 𝔎^D. In the program, c2's second part split by (k₃, k₄) and by the terms of β₁.
- **S1, products over the words for every monomial (a new lemma).** The word-by-word bound of the other monomials in the
  proof of lem:tl5-hfd-words (87:7339–7342) would be replaced by the argument it gives the type-D monomials
  (87:7344–7356) for each kind of non-type-D monomial: a decomposition of the letters into the subwords of every factor,
  the expansion terms of ℒ^K D̂h with their own letters, Minkowski over the decompositions, and the high factor in 𝒥_g.
  Each kind gets its own 𝔠^(·,7), and the comparison 𝔠^(·,7) ≤ 7^(n/2) 𝔠^· keeps the theorem's last clause. This is the
  largest text of the scope: as much as lem:tl5-hfd-words again, and its counts in the program.
- **The recovery (task 3).** No construction found (§1.3): nothing to draft.

## 4. Obstructions and caveats

- **DZ-FIX.** Every figure here is measured with the present DZ1, ZT, DZ2 and Gram 𝔷, which DZ-FIX is replacing.
  Exposed:
  - **S_F's level and S2's ceiling.** 𝔨_B = 𝔷 in S_F is the Gram 𝔷 (zfr = max((nX² + 4DT²)^(1/2), (K_max² +
    4DZ1²)^(1/2))), and S2's ceiling (−0.459 / −0.576) is log₁₀ of 𝔷/(1 + 2𝔰_♭) at the peak, so it moves one for one
    with 𝔷. Through S_F the closing moves, and with it what binds at L4 D_A and every ceiling there (_LF0, _LF5, the
    S1–S4 prices).
  - **Lemma A's gains.** DZ1 enters 𝔷 and the coupling rows α_𝔄 (through ℳ′, and 3 max|D̂Z| in k₁); DZ2 enters α_𝔄 and
    𝔨_rec (𝔷₂^υ). The same-level shares (0.68 / 0.26) and hence the computed gains are DZ-exposed; the factor table of
    §1.2 is not (it is counts).
  - **The leads of the recovery entry**, slightly: 𝔨_rec carries 𝔷₁^υ, 𝔷₂^υ (1.6 / 2.3 % of it at D\*), so the leads
    and the upper figures from them move by about that much.

  Not exposed: K_♯^υ and its ratios (|T|, λ_M and 𝔥 only), the floor argument of §1.3, the counts of Lemma A and the
  structure of the n rule.
- **Ceilings are not levers, and the reaches are deduced at one point.** b_j → 0, 𝔨_B → 1 + 2𝔰_♭, 𝔨_rec → 0 and S_F → 0
  are ceilings: what a lever could reach if it took everything of that kind. The reaches of S2 and S4′ are deduced from
  the count's parts at the peak of S_F only, scaled to S_F by the ratio of the computed ceiling to the peak ceiling, and
  they rest on three readings: the high factor chosen by order (87:5389–5392), the j = 1 terms leading the second sum
  (72 against 69.0 measured at s1), and the cubic and fourth kinds kept whole at 𝔷 and 𝔨_rec, which errs low. The
  curvature terms' share moves along the integral (60 % of the word-by-word part at the s1 peak, 25 % at 𝔰_\*'s
  supremum), so S2's reach at s1 is the least certain figure here. S1 is deduced only under the assumption that the
  other monomials gain as the type-D ones did.
- **The cut is a model of S2 and S4′.** _LCT and _LLAc scale S_F uniformly by the deduced reach; the levers cut it by
  kind, so their price at other points of the rule differs. The figure responds convexly at s1 (0.55 per decade of S_F
  + S_M up to the cut, 0.96 beyond it), which is why an interpolation through K, _LF5 and _LF0 overstated the cut by
  0.017 there.
- **S1 and S2 overlap.** S2's 𝔨_B multiplies S1's word-by-word part; after S1 the part S2 acts on is about 5 % of what it
  is now, so their ceilings do not add.
- **The closing response is not linear.** A cut of S_F moves the optimum (x, θ₁, θ₂ and 𝔰_♭ all moved in _LF5 and _LK0),
  so prices between the measured points (S_F × 1, the cut, × 0.5, × 10⁻⁶) are interpolated in log₁₀(S_F + S_M) and
  labelled deduced.
- **The one-point measurements.** The term-by-term table and the same-level shares are at K's optimum and at five
  points; the ceilings are re-optimised runs.

## 5. Files

All under scratchpad/scopel/ unless stated; nothing in the repository was written.
- **Program.** levelL.py (md5 4adf4f75), my copy of SCOPE-K's levelK.py (c0793d46, kept as levelK_c0793d46.py), generated
  by mkL_p13b.py (= mkL_4adf4f75.py) over it. Earlier states are kept as levelL_29b16ea2.py, levelL_0c9cb85a.py and
  levelL_3934132d.py, with their generators. Each switch is off by default, and then every number is levelK's (checked
  by _LDG against _KPK to every printed digit):
  - **P13 SL_DG** = μ,θ₁,θ₂,𝔰_♭,x: S_F term by term at that point of the rule (the rows of §1.1), the α_𝔄 rows at five
    points (the S_F peaks, 𝔰_\*'s, 𝔨_rec's and C₁'s suprema), and **P13b**, the parts of 𝔠^♮_N there. Diagnostic only.
  - **P14 SL_AAS**: every coupling row scaled (not used for a figure).
  - **P15 SL_SCH, SL_K1L2, SL_AAC**: Lemma A. SL_SCH=2 takes the same-level part with the counts m′ and the rest by
    Schur; SL_K1L2=1 takes k₁'s same-level part in l² over Z.
  - **P16 SL_KRS**: the recovery entry scaled (𝔨_rec in C_P at L4; the entries 𝔐^(1), 𝔐^(2) at L6, coupling included).
  - **P17 SL_NWF**: the n rule without the domination requirement.
  - G0U_SFS (levelK's own): S_F scaled in the closing.
- **Runner.** runL.sh and chainL.sh (runK/chainK with levelL); chainA.sh and chainE1.sh–chainE6.sh, chainE2b.sh and
  chainE2c.sh, written by mkchainE.py; runs.done logs every start, end and stop.
- **Readers.** anaL.py (a record: the rule's best, P13, the α rows), prL.py (figures and gains against a base), prS.py
  (the deduced prices of §2.1 by interpolation in log₁₀(S_F + S_M) through K, _LCT, _LF5 and _LF0), dumpn18.py (the
  recovery factors at the supremum).
- **Records.** levelV_s{1,2}_{4,6}_{-2.0,-1.1}_vq_dDK_L*.json, with logs j_s*_N*_*_vq_dDK_L*.log:
  - L4 D_A: _LDG (K with P13), _LF5 (S_F × 0.5), _LF0 (S_F → 0), _LK0 (recovery entry → 0), _LNW (w 0.76), _LNW6 (w
    0.6), _LNF5 (w 0.5 without domination, s1), _LLA (Lemma A, with P13b), _LCT (S_F × 0.641 / × 0.357), _LLAc (_LCT
    with Lemma A);
  - L4 D\*: _LKJ (the base), _LLA, _LK0;
  - L6: _LLA at all four cases, _LK0 at s1 D_A.
  - Bases copied from scopek/: k/ (_KPK, _KNC, _KNS, _KJ1, _ZSY, _ZC) and p25/.
- **Notes.** NOTES.md, the running log of this scope, with every stop and requeue.

## 6. Ranked recommendation

1. **The count: 𝔓 by the kinds of Φ₁ and Φ₂ (S4′ with S2), level four D_A.** +0.068 at s1 and +0.277 at s2, computed
   for a uniform cut of S_F by the two levers' deduced reach (× 0.641 / × 0.357); after it the closing binds at both
   seeds, with 𝔰_\* 0.057 / 0.049 away. It reaches no other case, because only at L4 D_A does the closing bind.
   - **S4′ first, and it needs no new count:** the second-order quantity of 𝔰_P, which the program bounds by 𝔨_rec, is
     used only for Φ₁ = D̂²h, and that occurs only in the first sum of 𝔠^(2♮), which eq:tl5-hfs-cn already writes
     apart. One definition (𝔰_P′, 𝔓′), one split in eq:tl5-hfd-words and a sentence in each of two proofs. It reaches
     about +0.051 / +0.143 (deduced), most of what removing the recovery entry altogether would buy at L4 D_A (+0.069 /
     +0.169, computed).
   - **S2 then, which needs the count:** the second sum of 𝔠^(2♮) split by the orders of its two factors, 𝔷 kept on
     the curvature and cubic sums. About +0.019 / +0.150 (deduced): little at s1, where the curvature terms keep 𝔷, as
     much as S4′ at s2.
   - The reaches are deduced at the peak of S_F (§4). The program should count by kind first and run the rule with the
     count, which replaces the cut by the levers themselves.
2. **Lemma A, every case.** +0.020 / +0.004 at L4 D_A (+0.011 / +0.003 on top of the count: _LLAc against _LCT), +0.022
   / +0.009 at L4 D\*, +0.024 / +0.006 at L6 D_A and +0.039 / +0.016 at L6 D\* (computed). The text is one lemma beside
   lem:tl5-hfxi-couplings with a three-step proof, the three family bounds in its form, and k₁'s same-level part in l²
   over Z (§3). It is the only item of this scope that reaches L4 D\* and level six, and it changes nothing that binds
   there: 𝔰_\* through the recovery entry. At L4 D\* it is a little below the record's halving of the whole coupling
   part (+0.027 / +0.011), since the part from the level below stays; at L6 D\* it does more than at L4 D\*, because
   𝔐^(2) is built on the level-four C₁ (90–98 % of it at its supremum, computed), which the lemma lowers. At D_A it
   shrinks the recovery entry's lead over C_P⁰ by what it takes (deduced).
3. **S1, products over the words for every monomial, level four D_A, only if the round aims there beyond the count.**
   The largest lever on S_F: about +0.28 to +0.33 / +0.40 to +0.51 from K (deduced), against the ceiling +0.377 / +0.553
   (S_F → 0, computed); after the count, S_F → 0 is still worth up to 0.31 / 0.28 more. Its text is as long as
   lem:tl5-hfd-words again, and S2 acts on the part it shrinks, so the two do not add.
4. **Not recommended:**
   - **the n rule (S3, S3′):** nothing left. w = 0.6 is level with 0.5, w = 0.76 loses 0.034, and at w = 0.5 the
     choice without domination is the dominated one at every point (computed);
   - **a different construction of the recovery entry:** none found (§1.3). The present one is at its floor for the
     seven fields; a new one must add a non-Killing field and carry its deformation tensor into the energy. Its upper
     figures are the entry's lead over the next, 0.140 / 0.247 at L6 D_A, 0.307 / 0.358 at L6 D\* and 0.297 / 0.347 at
     L4 D\* (record), met one for one where computed (+0.2975 at L4 s1 D\*, +0.1386 at L6 s1 D_A); at L4 D_A removing
     the entry buys +0.069 / +0.169 (computed), and S4′ already takes most of that without a new construction.

**What is left in each case.** In decades of the figure; "base" is K and J (at L6 s2 D_A, the record without J). The
next two columns are this scope's recommended items, computed; the last two are what the present construction still
holds beyond them, and the most a new construction of the recovery entry could buy before the next entry binds.

| case | base: figure; what binds | Lemma A | the count with Lemma A | still held in the present construction | a new recovery construction, at most |
|---|---|---|---|---|---|
| L4 s1 D_A | −20.1442; 𝔰_\* (𝔨_rec), the closing 0.012 away | +0.020 | +0.079; 𝔰_\* binds, the closing 0.018 away | S_F → 0: +0.377 from K, which only S1 approaches (+0.28 to +0.33, deduced); S_M at most +0.103 (record) | +0.069 from K (computed), most of it S4′'s already |
| L4 s2 D_A | −19.0710; the closing, 𝔰_\* 0.022 away | +0.004 | +0.280; the closing binds, 𝔰_\* 0.050 away | S_F → 0: +0.553 from K (S1: +0.40 to +0.51, deduced); S_M at most +0.086 (record) | +0.169 from K (computed), most of it S4′'s already |
| L4 s1 D\* | −27.0235; 𝔰_\* (𝔨_rec over C₁ by 0.297), the closing 0.207 away | +0.022 | — | nothing this scope found | +0.2975 (computed) |
| L4 s2 D\* | −23.9093; 𝔰_\* (𝔨_rec over C₁ by 0.347), the closing 0.362 away | +0.009 | — | nothing this scope found | +0.347 (deduced) |
| L6 s1 D_A | −26.4992; 𝔐^(2) over C_P⁰ by 0.140 | +0.024 | — | U, +0.0008 (record) | +0.139 (computed) |
| L6 s2 D_A | −24.3864 (without J); 𝔐^(2) over C_P⁰ by 0.247 | +0.006 | — | J, about +0.0014 (record, deduced) | 0.247 (deduced) |
| L6 s1 D\* | −35.6698; 𝔐^(2) over C₁ by 0.307 | +0.039 | — | nothing this scope found | 0.307 (deduced) |
| L6 s2 D\* | −30.9507; 𝔐^(2) over C₁ by 0.358 | +0.016 | — | nothing this scope found | 0.358 (deduced) |

A dash: the count does not reach the case, which the closing does not bind. The last column is counted from the base.
At D\* the next entry is C₁, which Lemma A lowers with the recovery entry, so the lead is about kept (deduced; I did
not measure the lead after the lemma); at D_A the next entry is C_P⁰, which Lemma A does not touch, so there the lead
shrinks by what Lemma A takes (deduced).

**Are the levers running out?** At level four D_A, not yet: after the count and Lemma A the figure is bound by 𝔰_\* at
s1 (the closing 0.018 away) and by the closing at s2 (𝔰_\* 0.050 away), and S_F still holds up to 0.31 / 0.28 against
the closing, which only S1 can reach. Everywhere else the figure is bound by 𝔰_\* through the recovery entry, Lemma A
takes 0.006 to 0.039 decade from it, and what is left is the entry's lead over the next, 0.14 to 0.36 decade, which only
a new construction of the recovery could buy; I found none (§1.3). These figures are measured with the present DZ1, ZT,
DZ2 and Gram 𝔷 (§4): the S_F levels, S2's reach and Lemma A's gains carry them; the recovery's floor, the counts and the
n rule's structure do not.
