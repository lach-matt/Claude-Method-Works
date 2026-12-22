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
t > −2.22 at s1), and the i integral's supremum over Σ₂(u\*, t) sits at the last u for every t. The i integral leads the o
integral by 0.50 / 0.24 decade, so S_F is mostly the i part: 76 % / 63 %. At the peak:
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
