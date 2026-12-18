# P-GRD27: writer's report (sec:tl5-hfaleph: the products of level four by kinds, and the couplings of one level in the Euclidean norm)

**In short:** SCOPE-L's ranking (1) and (2) are drafted as one section, Section 57.43. It covers both levels (N = 4 and
N ≥ 6):
- **The count at level four.** The bound 𝔓 of the products is split two ways:
  - by the kind of Φ₁ (S4′): 𝔰_P′, which leaves out μ² |D̂²h|, wherever Φ₁ is not a second derivative, including the
    type D monomials;
  - by the kind of Φ₂ (S2): the count is split in five.
- **Lemma A at both levels.** The part of the couplings of a word C at the level of C is taken on the Euclidean family
  of jets.

Not drafted, as directed: S1, the n rule, and a new construction of the recovery.

The section has two lemmas, a definition, two theorems and a remark. It is built on round 26's thm:tl5-hflambda4 and
thm:tl5-hflambda, with 𝔰₁ free as there and every choice of sec:tl5-hflambda kept. The section letter is ℵ. It occurs on
no line of chapter 87 (χ is reserved).

It gains in every computed case. Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*. All figures use the
present inputs, as the coordinator directed.

| | Gain | Round 26's figure |
|---|---|---|
| level four: the count and A (_MA) | **+0.100 / +0.339 / +0.022 / +0.009** | −20.144 / −19.071 / −27.024 / −23.909 |
| level six: A (_LUA) | **+0.024 / +0.006 / +0.039 / +0.016** | −26.498 / −24.382 / −35.670 / −30.951 |

- **Level four D_A: the count beats SCOPE-L's model.**
  - Counted: +0.099 / +0.338. Modelled: +0.068 / +0.277.
  - With A: +0.100 / +0.339, against +0.079 / +0.280 modelled.
- **Level four D*: the count moves only the closing condition.** The gain is Lemma A's. It equals SCOPE-L's Lemma A
  figures to the printed digits (−27.0011 / −23.8999).
- **A alone at level four D_A** also reproduces SCOPE-L (−20.1241 / −19.0671).
- **Level six D*** reproduces SCOPE-L's figures (−35.6306 / −30.9344).
- **Level six D_A** is on round 26's settings, which SCOPE-L's base lacked in part. The gains there are +0.0239 /
  +0.0061, against SCOPE-L's +0.0236 / +0.0057.

**Containment.**
- thm:tl5-hfaleph4 contains thm:tl5-hflambda4 for every choice of options, with the same choice on both sides. Through
  it, it contains thm:tl5-hfomega4 for every choice and thm:tl5-hfpi4 for a choice admissible in products.
- thm:tl5-hfaleph contains thm:tl5-hflambda for every υ with values in [υ_Λ, 7], either route and either option. Through
  it, it contains thm:tl5-hfomega.
- Exactly:
  - α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′) for every j and ν′, and 𝔎^ℵ ≤ 𝔎^D at N = 4;
  - every constant with index Λ is nondecreasing in these;
  - so η_ℵ ≥ η_Λ, A_ℵ ≤ A_Λ, B_ℵ ≤ B_Λ, Y_ℵ ≤ Y_Λ and 𝔰_*^ℵ ≤ 𝔰_*^Λ;
  - equality holds when α_𝔄^(j,ν′) is taken for α_𝔄^(j,ν′,ℵ) and 𝔎^D for 𝔎^ℵ.

Line numbers are quoted against HEAD e7165d65, as the brief named, and HEAD is still e7165d65. Chapter 87 has 11,713
lines, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa, and was last changed by cdbcfb4b. Nothing is committed. The only repository
file written is proofs/P-GRD27.md; `git status` shows it alone, untracked.

## 1. What each part became

### lem:tl5-hfaleph-kinds, with eq:tl5-hfaleph-counts and eq:tl5-hfaleph-words (S4′ and S2, at N = 4)

Definitions:
- 𝔰_P′ := max(μ |H|, μ^((|B|+2)/2) |Ψ_B| (|B| ≤ N − 2), μ^((|B|+3)/2) |D̂Ψ_B| (|B| ≤ N − 3)), so that 𝔰_P = max(𝔰_P′,
  μ² |D̂²h|).
- 𝔓′ := max(𝔨_A 𝔰_P⁰, 𝔨_B 𝔰_P′), which is at most 𝔓.
- β₁^≤(a, b) and β₁^>(a, b) split β₁^♮(b) − 1 by whether b − j ≤ a + 1.

The count is split into five kinds, each with its own bound:

| count | what it counts | takes |
|---|---|---|
| 𝔠^(β)_n | the part of the first sum of 𝔠^(2♮)_n with k₂ ≥ N − 1 and k₄ = 0 (𝔠^(β)₃ = 1, 𝔠^(β)₄ = 1 + 8λ^♮₁) | 𝔓 (the only kind that keeps it) |
| 𝔠^(o)_n | the rest of the first sum, the −1, and 𝔰_♭ 𝔠^(3♮)_n | 𝔓′ |
| 𝔠^(v)_n | the curvature sum and the products of two values | 𝔨_B 𝔰_P⁰ |
| 𝔠^(δ)_n | D̂Ψ_K with Ψ_C, \|C\| ≤ \|K\| + 1 | 𝔰_P⁰ |
| 𝔠^(𝔷)_n | the rest of those | 𝔨_B 𝔰_P′ |

The lemma's four parts:
- (a) Φ₁ is a second derivative only in the monomials of 𝔠^(β)_n. In a type D monomial, Φ₁ = D̂Ψ_(I_P) is a quantity of
  𝔰_P′.
- (b) The counts are nonnegative and add up to 𝔠^♮_n(ν′) − 𝔠^D_n(ν′).
- (c) eq:tl5-hfaleph-words is eq:tl5-hfd-words with two changes: 𝔠^(D,7)_n 𝔰_P′ on the type D part, and 𝔓^ℵ_n (+ 𝔓′
  for the term with H) on the rest.
- (d) 𝔓^ℵ_n ≤ 𝔠^(β)_n 𝔓 + (𝔠^♮_n − 𝔠^D_n − 𝔠^(β)_n) 𝔓′ ≤ (𝔠^♮_n − 𝔠^D_n) 𝔓. The middle term is S4′ alone.

### lem:tl5-hfaleph-level, with eq:tl5-hfaleph-alpha and eq:tl5-hfaleph-family (A, at every N)

Definitions:
- ℳ^ℵ: the largest over Z′ of the norms of v ↦ 𝔭²_((Z′)) · ℛ^V v on the Euclidean family, or any larger number.
- a_C^ℵ: the norm of the whole same-level map of C on the Euclidean family of jets.
- α_𝔄^(j,ν′,ℵ): α_𝔄^(j,ν′) with a_C^ℵ in place of the sum of the norms of the same-level blocks.

The lemma's three parts:
- (a) The same-level map of C is ξ ↦ ±Σ_k 𝔭²_((Z_k)) · ℛ^V((D_(Z(C∖k)))_Z). From this:
  - a_C^ℵ ≤ |C| ℳ^ℵ, and a_C^ℵ ≤ Σ_(|J|=|C|) ‖𝔄_CJ‖;
  - ℳ^ℵ ≤ ℳ′₀, and ℳ^ℵ ≤ the l² bound (SCOPE-L's cs);
  - α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′);
  - the bound through 𝒜^Ξ, with i ℳ^ℵ on the diagonal.
- (b) The four numbers k₁, and for N ≥ 6 the steps with 𝔐_n^(m) and 𝔐_r^(m), hold with α_𝔄^(j,ν′,ℵ).
- (c) ‖𝔉‖ ≤ μ^(1/2) ℳ^ℵ (L m′)^(1/2) + (r/2)^(1/2) α_𝔄^(<), with (L, r, m′) as follows:

  | family | L | r | m′ |
  |---|---|---|---|
  | 𝔞_𝔄(B) | \|B\| + 2 | 43 | 12 + \|B\| |
  | 𝔞_𝔄(𝔚) | b + 2 | 43n | 12 + b min(n, 7) |
  | 𝔞_𝔄(𝔙) | j | n | j min(n, 7) |

  Row by row, ‖𝔉‖ ≤ (r/2)^(1/2) α_𝔄^(j,μ,ℵ), so the chapter's bounds of 𝔞_𝔄 by α_𝔄 hold with α_𝔄^ℵ.

### def:tl5-hfaleph-constants, with eq:tl5-hfaleph-kd and eq:tl5-hfaleph-constants

- The constants with index Λ are formed with α_𝔄^(j,ν′,ℵ) in the numbers k₁ and 𝔐^(m), and so in everything formed
  from them.
- At N = 4:
  - C_P′ := max(C_P⁰, C₁);
  - 𝔎′ := max(C_P⁰ 𝔨_A, C_P′ 𝔨_B);
  - 𝔎^ℵ takes the place of 𝔎^D, with 𝔎^D_ϱ and 𝔎^D₀ kept.
- At N ≥ 6, 𝔎^ℵ := 𝔎^D.
- Then η_ℵ, A_ℵ, B_ℵ, Y_ℵ and 𝔰_*^ℵ.

### The two theorems and the remark

- **thm:tl5-hfaleph4:** N = 4, route (𝔰), any choice of options, closing condition eq:tl5-hfaleph-closing4.
- **thm:tl5-hfaleph:** N ≥ 6, either route and either option, υ in [υ_Λ, 7], closing condition eq:tl5-hfaleph-closing.
- The proofs are round 26's with two changes: the couplings of one level, and at N = 4 the products in Steps 2 and 3 of
  the bootstrap.
- **rem:tl5-hfaleph-what** covers:
  - what the count by kinds and the Euclidean norm change, and what is unchanged;
  - how lem:tl5-hfxi-theta carries over: index ℵ in place of Λ; α_𝔄^(j,ν′,ℵ) and the counts by kind involve none of 𝔰₁,
    𝔵^z, 𝔵^ψ or 𝔵^ψ_q; C_P′ takes no factor of absorption.

### Differences from SCOPE-L

All are stated in Comparison item 1.
- **No earlier line is edited.** Each in-place edit of SCOPE-L §3 becomes a new statement that cites the one it
  sharpens. Neither eq:tl5-hfd-words, nor ℳ′₀, nor α_𝔄 is edited.
- **𝔠^(β) is smaller than SCOPE-L's.** It is only the part of the first sum with k₂ ≥ N − 1 and k₄ = 0, because (a)
  proves Φ₁ is a second derivative only there. The scope took the whole first sum. The +1 term H^(αβ) D̂_αD̂_βΨ_J is
  bounded with 𝔨_A 𝔰_P⁰ ≤ 𝔓′, so 𝔎^ℵ carries (𝔠^(o) + 1) 𝔎′.
- **S2 splits the third sum of eq:tl5-hfs-cn** (2𝔮̂), not "the second sum" as SCOPE-L wrote. The second sum is the
  curvature sum.
- **Lemma A: ℳ′₀ and α_𝔄 are not edited.** ℳ^ℵ, a_C^ℵ and α_𝔄^(j,ν′,ℵ) are new. The per-row bound (r/2)^(1/2) α_𝔄^ℵ
  is added because without it 𝔩₀ ≤ 43^(1/2) k₁^z (87:6667, 6682) would not follow for the new k₁^z.
- **The counts m′** are stated as 12 + |B|, 12 + b min(n, 7) and j min(n, 7). SCOPE-L had 12, 7b, |B| or 14.
- **Citation corrections:**
  - the two proofs are 87:5774–5785 and 87:7330–7359 (SCOPE-L: 5774–5786 and 7339–7357);
  - the k₁ sites with index Λ are 87:5641–5643, 6615–6619, 6822, 8501, 8282 and 8594, not 87:4486–4487. Those, with
    87:5309, are the forms of the first theorems and are not changed.

## 2. File, labels, containment, checks

**File.** research/warp-drive/paper/reader/proofs/P-GRD27.md, md5 c5a14de2f6426e55b40033115a933071, 687 lines, copied
once. It has four parts:
- chapter text, lines 1–307 (identical to the checked section, md5 ee081114e8b7f6f60520f237bc06bcaf);
- ### Placement at 309;
- ### Comparison and the factors for the evaluation at 382 (items 1–4);
- ### Crosswalk rows at 671.

The drafts are in scratchpad/pgrd27/:
- sources: sec2.md, tail_src.md, item3_src.md, item4_src.md and crosswalk.txt;
- build.py assembles them and wrap.py wraps the tail;
- NOTES.md and runs.done are there too.

**Placement.**
- The section goes at the end of ch:ten-l5, after rem:tl5-hflambda-what. That is the only place, because it cites
  Section 57.42 by label.
- The pointer line is appended after 87:11713: "[[sec:tl5-hfaleph]] sharpens the products and the couplings of one level
  ([[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]])." It is 117 characters, 100 once resolved.
- New numbers:
  - Section 57.43;
  - Lemmas 57.336 (kinds) and 57.337 (level);
  - Definition 57.338;
  - Theorems 57.339 and 57.340;
  - Remark 57.341;
  - displays (57.242)–(57.249).
- After the merge the chapter has 12,022 lines (md5 60f400d7960e156f4c7dbde60f2fe1ac): the pointer at 87:11714, a blank
  line at 87:11715, and the section at 87:11716–12022.
- No printed number changes.
- Item 5 states the re-basing if another section is merged first, including one that drafts S1.

**Index ℵ.**
- ℵ occurs on no line of chapter 87. It is neither Latin, Greek nor Fraktur, so it cannot be taken for a later section
  letter.
- None of the new symbols occurs in chapter 87: 𝔰_P′, 𝔓′, C_P′, 𝔎′, 𝔠^(β), 𝔠^(o), 𝔠^(v), 𝔠^(δ), 𝔠^(𝔷), β₁^≤, β₁^>, 𝔓^ℵ,
  ℳ^ℵ, a_C^ℵ, α_𝔄^(<), 𝔉^= and 𝔉^<. No label has the prefix tl5-hfaleph.
- The near-clashes are all local to a statement or proof. They are listed in the Comparison:
  - 𝔉, beside eq:tl5-dn-field at 87:3301;
  - m′, beside 87:4445, 4957, 9718 and 9971;
  - a_C^ℵ, beside the curvature component a_C at 87:1383;
  - r, L, 𝔠^(o), 𝔠^(v) and the primes.

**Labels (15):**
- sec:tl5-hfaleph;
- lem:tl5-hfaleph-kinds, eq:tl5-hfaleph-counts, eq:tl5-hfaleph-words;
- lem:tl5-hfaleph-level, eq:tl5-hfaleph-alpha, eq:tl5-hfaleph-family;
- def:tl5-hfaleph-constants, eq:tl5-hfaleph-kd, eq:tl5-hfaleph-constants;
- thm:tl5-hfaleph4, eq:tl5-hfaleph-closing4;
- thm:tl5-hfaleph, eq:tl5-hfaleph-closing;
- rem:tl5-hfaleph-what.

The section cites 38 external labels, every one defined in chapter 87.

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels.
- **α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′)** for every j and ν′, as a_C^ℵ ≤ Σ_(|J|=|C|) ‖𝔄_CJ‖.
  - α_𝔄^(j,ν′) enters k₁^(j,μ) and k₁^(j,ν′) (87:5641–5643, 6615), so 𝔨_A = 2k₁^μ + 2 (87:5767). It also enters
    k₁^(j,ν′,z) (87:6618–6619), k₁^(j,ν′,p) (87:6822) and k₁^(j,ν′,r) (87:8501).
  - At N ≥ 6 it enters 𝔐_n^(m) (87:8282), 𝔐_r^(m) (87:8594), and the ϱ and η₀ parts of their steps (87:8309–8315,
    8612–8617).
  - Lemma (b) covers each of these uses.
  - Its other sites are bounds of 𝔞_𝔄 (87:6667, 6681–6682, 6909, 6930, 7115, 7131–7133, 10049–10053), which hold with
    α_𝔄^ℵ by the last claim of (c), and text (87:6571, 6767, 8392).
  - The forms α_𝔄 and α_𝔄^(j) (87:4486, 5309) of the first theorems are not changed.
- **At N = 4, 𝔎^ℵ ≤ 𝔎^D** formed with the same numbers.
  - The counts of the inner sum add up to those of 𝔎^D (lemma (b)).
  - Each factor is at most C_P^v or 𝔎:
    - C_P′ ≤ C_P^v (87:6372);
    - 𝔎′ ≤ 𝔎 (87:5828);
    - C_P⁰, 𝔨_B C_P⁰ and 𝔨_B C_P′ are at most 𝔎′, as 𝔨_B = max(𝔷, 𝔤₁) ≥ 1 (87:6390).
  - 𝔎^D (87:7370–7371) enters 𝔞_(o,s) and 𝔞_(i,s) (87:7367–7368, with 87:5829), and so S_F.
  - 𝔎^D_ϱ and 𝔎^D₀ (87:7373), which enter 𝔟_(o,s) and 𝔟_(i,s), are kept.
- **Monotonicity.** Every constant with index Λ is nondecreasing in the numbers k₁, in 𝔐_n^(m), in 𝔐_r^(m) and, at
  N = 4, in 𝔎^D. So η_ℵ ≥ η_Λ, A_ℵ ≤ A_Λ, B_ℵ ≤ B_Λ, Y_ℵ ≤ Y_Λ and 𝔰_*^ℵ ≤ 𝔰_*^Λ.
- **Equality** holds when α_𝔄^(j,ν′) is taken for α_𝔄^(j,ν′,ℵ) and 𝔎^D for 𝔎^ℵ.
- The closing conditions of sec:tl5-hflambda stay valid beside the new ones.

**Checks.** On a fresh `git archive` of e7165d65 (scratchpad/pgrd27/tree2/), merged as the Placement says, run from
that tree's reader directory:
- `lint.py --chapters`: 62 files, 5,511 labels, 0 hits;
- `assemble.py --check`: labels 5,511, 0 problems;
- the in-memory check: `[] 0`;
- line lengths:
  - the section's lines are at most 120 characters, both raw and once the labels resolve;
  - the pointer is 117 characters raw and 100 resolved;
  - the longest resolved line in the paper is 121 characters, and it was there before this section;
- no wrapped line of the section starts with "+ ", "- ", "* ", "> ", "#", "=" or "|" (checked with Python);
- the heading resolves to "### 57.43 …";
- no file or program names, no code and no AI language in the chapter text.

Plain assemble.py was never run.

**Crosswalk rows (15).** They are at lines 1, 24, 40, 61, 113, 121, 142, 189, 202, 212, 214, 219, 260, 265 and 279 of
the file, and build.py checks each row's line against its label. They appear in proofs/P-GRD27.md under ### Crosswalk
rows (file lines 673–687), as follows:

    sec:tl5-hfaleph paper/reader/proofs/P-GRD27.md@PENDING:1        P-GRD27, section        new; at the end of
    ch:ten-l5, after rem:tl5-hflambda-what; at N = 4 the products over the words of one length bounded by the kinds of
    the two chosen factors (s_P' = s_P without mu^2 |D^2 h| wherever Phi_1 is not a second derivative, type D included;
    the factor of Phi_2 by its kind, the count split in five), entering K^D; at N = 4 and N >= 6 the couplings of the
    level of C in the recovery of a word C taken on the Euclidean family of the jets (a_C^aleph <= |C| M^aleph; no Schur
    factor on that part in the families), entering the numbers k_1 and M_n^(m), M_r^(m); containment of round 26 for
    every choice of options and every upsilon in [upsilon_L, 7] lem:tl5-hfaleph-kinds
    paper/reader/proofs/P-GRD27.md@PENDING:24       P-GRD27, Lemma  N = 4: s_P' = max(mu |H|, mu^((|B|+2)/2) |Psi_B|
    (|B| <= N - 2), mu^((|B|+3)/2) |D Psi_B| (|B| <= N - 3)), P' = max(k_A s_P^0, k_B s_P'); beta_1^<=(a, b),
    beta_1^>(a, b); c^(beta)_n the part of the first sum of c^(2nat)_n with k_2 >= N - 1, k_4 = 0 (0 for n <= 2, 1 for n =
    3, 1 + 8 nu'^(1/2) lambda_1 for n = 4); c^(o), c^(v), c^(delta), c^(z); P^aleph_n = c^(beta) P + c^(o) P' + c^(v)
    k_B s_P^0 + c^(delta) s_P^0 + c^(z) k_B s_P'; (a) Phi_1 is a second derivative only in the monomials of c^(beta),
    and the type-D Phi_1 = D Psi_(I_P) is a quantity of s_P'; (b) the counts are nonnegative and add up to c^nat_n -
    c^D_n; (c) eq:tl5-hfaleph-words; (d) P^aleph_n <= c^(beta) P + (c^nat - c^D - c^(beta)) P' <= (c^nat - c^D) P
    eq:tl5-hfaleph-counts      paper/reader/proofs/P-GRD27.md@PENDING:40       P-GRD27, display        c^(o)_n = the
    first sum - 1 - c^(beta)_n + s_flat c^(3nat)_n; c^(v)_n = 5 Sigma^5 lambda lambda Lambda^R + 16 Sigma^4 lambda^
    lambda^ (beta_1 - 1)(beta_1 - 1); c^(delta)_n = 16 Sigma^4 lambda^ lambda^ (beta_1^<=(k_3, k_4) + beta_1^<=(k_4,
    k_3)); c^(z)_n the same with beta_1^> eq:tl5-hfaleph-words       paper/reader/proofs/P-GRD27.md@PENDING:61
    P-GRD27, display        (sum_(|I|=n) mu^n |N^L_I|^2)^(1/2) <= mu^(-3/2) (c^(D,7)_n(mu) s_P' + 7^(n/2) P^aleph_n(mu))
    J_g + 7^(n/2) d_n; (sum_(|J|=j') mu^n |L^J N(h)|^2)^(1/2) <= mu^((n-j'-3)/2) (c^(D,7)_j'(mu) s_P' + 7^(j'/2)
    (P^aleph_j'(mu) + P')) J_g + 7^(j'/2) d'_j' (j' < n) lem:tl5-hfaleph-level
    paper/reader/proofs/P-GRD27.md@PENDING:113      P-GRD27, Lemma  N >= 1: M^aleph the largest over Z' of the norms of
    v -> p^2_(Z') . R^V v on the Euclidean family (or any larger number); a_C^aleph the norm of (xi_J)_(|J|=|C|) ->
    sum_J A_CJ xi_J on the Euclidean family of jets; alpha_A^(j,nu',aleph); (a) the same-level map of C is xi -> +-sum_k
    p^2_(Z_k) . R^V((D_(Z(C\k)))_Z), a_C^aleph <= |C| M^aleph and <= sum_(|J|=|C|) ||A_CJ||, M^aleph <= M'_0 and <=
    max_Z' (sum_Z ||.||^2)^(1/2), alpha^aleph <= alpha, and the bound through A^Xi; (b) the bounds that k_1^(j,nu'),
    k_1^(j,nu',z), k_1^(j,nu',p), k_1^(j,nu',r) give and, for N >= 6, the steps with M_n^(m), M_r^(m) hold with
    alpha^aleph; (c) ||F|| <= mu^(1/2) M^aleph (L m')^(1/2) + (r/2)^(1/2) alpha^(<), with L = |B| + 2, r = 43, m' = 12 + |B|
    for a_A(B), L = b + 2, r = 43n, m' = 12 + b min(n, 7) for a_A(W), L = j, r = n, m' = j min(n, 7) for a_A(V); and ||F||
    <= (r/2)^(1/2) alpha^(j,mu,aleph), so the chapter's bounds of a_A by alpha hold with alpha^aleph
    eq:tl5-hfaleph-alpha     paper/reader/proofs/P-GRD27.md@PENDING:121      P-GRD27, display
    alpha_A^(j,nu',aleph) = sqrt 2 max_(|C|<=j) (nu'^(1/2) a_C^aleph + sum_(|J|<|C|) nu'^((|C|+1-|J|)/2) ||A_CJ||)
    eq:tl5-hfaleph-family    paper/reader/proofs/P-GRD27.md@PENDING:142      P-GRD27, display        ||F|| <= mu^(1/2)
    M^aleph (L m')^(1/2) + (r/2)^(1/2) alpha_A^(<) def:tl5-hfaleph-constants
    paper/reader/proofs/P-GRD27.md@PENDING:189      P-GRD27, Definition     constants with index aleph: those with index
    Lambda formed with alpha_A^(j,nu',aleph) in place of alpha_A^(j,nu') in k_1^(j,nu'), k_1^(j,nu',z), k_1^(j,nu',p),
    k_1^(j,nu',r) and, for N >= 6, in M_n^(m) and M_r^(m), and in every constant formed from these; for N = 4 with
    K^aleph in place of K^D, where C_P' = max(C_P^0, C_1), K' = max(C_P^0 k_A, C_P' k_B); K^D_rho and K^D_0 kept;
    K^aleph = K^D for N >= 6; eta_aleph, A_aleph, B_aleph, s_*^aleph[Y], Y_aleph, s_*^aleph eq:tl5-hfaleph-kd
    paper/reader/proofs/P-GRD27.md@PENDING:202      P-GRD27, display        K^aleph = (sum_(j<=N) (sum_(j'<=j)
    mu^((j-j')/2) q_(jj') (c^(D,7)_j'(mu) C_P' + 7^(j'/2) (c^(beta)_j' K + (c^(o)_j' + 1) K' + c^(v)_j' k_B C_P^0 +
    c^(delta)_j' C_P^0 + c^(z)_j' k_B C_P')))^2)^(1/2) eq:tl5-hfaleph-constants
    paper/reader/proofs/P-GRD27.md@PENDING:212      P-GRD27, display        Y_aleph = 2 A_aleph/(1 + (1 - 4 A_aleph
    B_aleph)^(1/2)), s_*^aleph = s_*^aleph[Y_aleph] thm:tl5-hfaleph4        paper/reader/proofs/P-GRD27.md@PENDING:214
    P-GRD27, Theorem        N = 4: thm:tl5-hflambda4 (route s) with any choice of options and the constants with index
    aleph; Y_sigma <= Y_aleph; each constant at most its index-Lambda counterpart with the same choice, equal for
    alpha_A^(j,nu') and K^D; the hypotheses of thm:tl5-hflambda4 imply these, and through it those of thm:tl5-hfomega4
    for every choice and those of thm:tl5-hfpi4 for a choice admissible in products eq:tl5-hfaleph-closing4
    paper/reader/proofs/P-GRD27.md@PENDING:219      P-GRD27, display        closing condition at N = 4: 4
    eta_aleph^(-3/2)(delta_w + eta_aleph^(-1/2)(eps^aleph + eps_M^aleph))(S_F^aleph + S_M^aleph) < 1 thm:tl5-hfaleph
    paper/reader/proofs/P-GRD27.md@PENDING:260      P-GRD27, Theorem        N >= 6: thm:tl5-hflambda (either route,
    either option) with upsilon in [upsilon_L, 7] and the constants with index aleph; Y_sigma <= Y_aleph; each constant
    at most its index-Lambda counterpart with the same upsilon, equal for alpha_A^(j,nu'); the hypotheses of
    thm:tl5-hflambda imply these, and through it those of thm:tl5-hfomega (upsilon in [1/7, 7]) eq:tl5-hfaleph-closing
    paper/reader/proofs/P-GRD27.md@PENDING:265      P-GRD27, display        closing condition at N >= 6: 4
    eta_aleph^(-3/2)(delta_w + eta_aleph^(-1/2) eps^aleph) S_F^aleph < 1 rem:tl5-hfaleph-what
    paper/reader/proofs/P-GRD27.md@PENDING:279      P-GRD27, Remark what changes: at N = 4 each monomial takes the
    factor of Phi_2 and the quantity of Phi_1 of its kind, only c^(beta) needing P, and C_P' (no k_rec, no factor of
    absorption) takes the place of C_P^v on the type-D part and the low kinds; the couplings of the level of C come only
    from p^2_(Z_k) . R^V acting on the first derivatives of the words Z(C\k), so their part of k_1 is nu'^(1/2)
    a_C^aleph <= nu'^(1/2) |C| M^aleph, and in the families Schur's factor stays only on the levels below; the unchanged
    parts; lem:tl5-hfxi-theta holds for thm:tl5-hfaleph4 and thm:tl5-hfaleph with index aleph, (c), (d) and (g) as
    stated in rem:tl5-hflambda-what

## 3. Gains (computed)

**Assumptions.**
- Every supremum is taken at one point, and each gain is that of a run at the parameters named.
- Each run is at round 26's optimum μ for its case (10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ at both levels). The rest of the
  optimum is chosen again by the rule. Other values of μ were not rerun.
- **The evaluator.** The runs are mine, one at a time at nice 19 with one thread, on SCOPE-L's evaluator (levelL.py,
  md5 4adf4f75).
  - My copy is levelM.py (md5 53d00325), generated by mkM.py with every replacement asserted.
  - It adds P-GRD26's diagnostic block P10x, inside a try and written only to the record.
  - It adds two switches, both off by default: P27_S4 = 1 (S4′) and P27_S2 = 1 (S2, the count by kinds).
  - Lemma A is SCOPE-L's SL_SCH = 2 and SL_K1L2 = 1, unchanged.
- **Settings are round 26's:**
  - level four as its _LA records: SH_ROT, SH_SM, SH_SMR, SH_YCOL and SH_YCON = 1, SH_CSTAR = 0.375, SK_YT = 1,
    SK_YP = 1, SK_X1 = 2, SK_JNT = 1;
  - level six as _LU: SH_ROT = 1, SH_CSTAR = 0.375, SK_JNT = 1, SK_ULO = 0.11181.
- **Switch-off reproduction.** With every switch off, levelM.py reproduces round 26's records to every printed digit:
  - level four, seed 1 D_A: −20.1442, with all 5,136 leaves of the record equal except the new diagnostic keys;
  - level six, seed 1 D_A: −26.4984, with all 4,151 leaves equal except those keys.
- **The evaluator's forms.**
  - With P27_S2, its counts are those of eq:tl5-hfaleph-counts and it forms 𝔎^ℵ of eq:tl5-hfaleph-kd.
  - With P27_S4 alone, it forms the middle term of lemma (d).
  - It asserts the identity of lem:tl5-hfaleph-kinds (b) at every point; the relative error is at most 6.1 × 10⁻¹³.
  - With SL_K1L2 = 1, the level-of-C part of each α_𝔄 is |C| times the l² bound of ℳ^ℵ.
  - With SL_SCH = 2, each family norm is the smaller of round 26's and eq:tl5-hfaleph-family, with m′ at least the
    text's.
- **Inputs:** the present DZ1, DZ2, ZT and Gram 𝔷, as the coordinator directed. DZ-FIX's proved inputs were not used.
- Peak memory was 1,053–1,844 MB per run.

Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

| | Result | Gain |
|---|---|---|
| level four: the count and A (_MA) | −20.0439 / −18.7321 / −27.0011 / −23.8999 | **+0.1003 / +0.3389 / +0.0224 / +0.0094** |
| level six: A (_LUA) | −26.4744 / −24.3757 / −35.6306 / −30.9344 | **+0.0239 / +0.0061 / +0.0392 / +0.0162** |

Round 26's figures: level four −20.1442 / −19.0710 / −27.0235 / −23.9093; level six −26.4984 / −24.3817 / −35.6698 /
−30.9507.

### Level four D_A, lever by lever (levers as counted, against the model)

| run | seed 1 D_A | seed 2 D_A | gain |
|---|---|---|---|
| S4′ alone (_M4) | −20.0845 | −18.9196 | +0.0597 / +0.1514 |
| S4′ and S2 (_M2) | −20.0453 | −18.7332 | +0.0989 / +0.3378 |
| S4′, S2 and A (_MA) | −20.0439 | −18.7321 | +0.1003 / +0.3389 |
| A alone (_LLA) | −20.1241 | −19.0671 | +0.0201 / +0.0039 |
| SCOPE-L's model: S2 and S4′ (a uniform cut of S_F, × 0.641 / × 0.357) | | | +0.068 / +0.277 |
| SCOPE-L's model: S2, S4′ and A | | | +0.079 / +0.280 |
| SCOPE-L's measured A | −20.1241 | −19.0671 | +0.0201 / +0.0039 |

- **The count beats the model** by 0.031 / 0.061, or 0.021 / 0.059 with A. The reasons, deduced:
  - 𝔠^(β) is only about 2 % of the count of the monomials not of type D. The scope's reach took the whole first sum
    (17 / 38 of its 285 / 1,157) as needing 𝔨_rec.
  - The value kinds take 𝔨_B 𝔰_P⁰, 𝔰_P⁰ or 𝔨_B 𝔰_P′, each at most 𝔓′. 𝔰_P⁰ lies below 𝔓′ by at least the factor
    max(𝔨_A, 𝔨_B). The model did not count this.
  - The count acts point by point, where the model cut S_F by one factor, so the optimum moves to where 𝔎^D was
    largest.
- **𝔎^D at its peak** (log₁₀ new/old):

  | lever | seed 1 | seed 2 | medians |
  |---|---|---|---|
  | S4′ alone | −0.246 | −0.258 | −0.001 / −0.002 |
  | S4′ and S2 | −0.394 | −0.717 | −0.062 / −0.140 |

  S4′ acts only near the peak of S_F, where 𝔨_rec leads C_P^v. The value kinds act everywhere.
- **A adds little on top of the count:** +0.0014 / +0.0011, where alone it gives +0.020 / +0.004. With the count, the
  closing binds, and A acts mostly through 𝔨_rec and 𝔰_*.

### Level four D_A: what binds after the round

- **The closing binds** in both seeds, with 𝔰_* 0.044 / 0.065 decades away. In round 26, 𝔰_* bound at seed 1 with the
  closing 0.012 away, and the closing bound at seed 2 with 𝔰_* 0.022 away.
- **S_F and S_M** (log₁₀):
  - S_F falls 14.309 → 14.116 and 13.316 → 12.778;
  - S_M moves 13.960 → 14.006 and 12.752 → 12.773;
  - so they are now level, S_F the larger by 0.110 / 0.005;
  - their sum falls 14.469 → 14.365 and 13.421 → 13.077.
- **𝔨_rec leads 𝔰_*'s supremum**, by 0.049 / 0.175 over C_P⁰ (round 26: 0.064 / 0.166).
- **The optimum moves** (θ, 𝔰_♭ and the split are kept):

  | | x | ϑ₁ | ϑ₂ | 𝔰₁ |
  |---|---|---|---|---|
  | seed 1 | 0.14 → 0.2 | 0.00187 → 0.00561 | 0.01 → 0.03 | 7.50 × 10⁻⁵ → 1.16 × 10⁻⁴ |
  | seed 2 | 0.12 → 0.3 | 0.000561 → 0.00187 | 0.003 → 0.01 | 2.25 × 10⁻⁵ → 5.85 × 10⁻⁵ |

- **The ϱ figure** falls to −19.894 / −18.720, so f is stricter by only 0.150 / 0.012 (round 26: 0.372 / 0.526). At
  seed 2 the ϱ target is 0.012 decade from binding.
- **Family norms with A** (log₁₀ new/old, median; never above round 26's):
  - 𝔞_𝔄(B): −0.200 / −0.107;
  - 𝔞_𝔄(𝔚), 7 words: −0.219 / −0.116;
  - 𝔞_𝔄(𝔙₂): −0.195 / −0.106.

### Level four D*

- **𝔰_* binds**, as in round 26.
- **The gain is Lemma A's alone.** _MA and _LLA agree to every printed digit (−27.0011 / −23.8999), and both equal
  SCOPE-L's Lemma A figures.
- **𝔨_rec leads**, by 0.285 / 0.338 over C₁. At seed 1, A lowers 𝔨_rec by 0.022 (20.401 → 20.379).
- **The count** lowers S_F by 0.526 / 0.706 (20.488 → 19.962, 17.333 → 16.627) but moves only the closing:
  - the closing is now 0.621 / 0.944 away (0.205 / 0.353 with A alone; round 26: 0.207 / 0.362);
  - 𝔎^ℵ against 𝔎^D is at most −0.705 / −1.027;
  - 𝔠^(v)₄ is larger in D*: medians 73.89 / 47.87, against 15.26 / 9.16 in D_A.
- **At seed 2 the optimum moves:** x 0.8 → 0.45, θ 0.8125 → 0.875, split 0.95 → 0.9. The ϱ figure, −23.897, is now
  0.003 above f (round 26: 0.039), so the ϱ target is about to bind.

### Level six (A only; the count acts only at N = 4)

- **𝔰_* binds** in all four cases, as in round 26.
  - The closing is 2.849 / 2.173 / 5.253 / 4.517 decades away (round 26: 2.853 / 2.174 / 5.259 / 4.518).
  - The optimum is round 26's in all four.
- **Lemma A lowers the recovery entry 𝔐^(2) itself**, which leads 𝔰_*'s supremum. In log₁₀:
  - 𝔐^(2) goes 20.323 → 20.299, 17.752 → 17.746, 27.501 → 27.462 and 23.571 → 23.555;
  - C₁ goes 20.065 → 20.048, 17.484 → 17.481, 27.193 → 27.176 and 23.212 → 23.204;
  - C_P⁰ is unchanged;
  - S_F goes 17.126 → 17.106, 15.696 → 15.690, 23.361 → 23.329 and 19.421 → 19.405.
- **𝔐^(2)'s lead** is now 0.114 / 0.236 over C_P⁰ in D_A, and 0.286 / 0.351 over C₁ in D*. In round 26 it was 0.138 /
  0.242 / 0.308 / 0.359.
- **Family norms with A** (log₁₀ new/old, median; the largest ratio is 1 in every case):
  - 𝔞_𝔄(B): −0.202 / −0.106 / −0.478 / −0.331;
  - 𝔞_𝔄(𝔚) with 7, 49 and 343 words: −0.219 to −0.229 / −0.114 to −0.118 / −0.538 to −0.578 / −0.364 to −0.385.
- **Against SCOPE-L:**
  - its model is +0.024 / +0.006 / +0.039 / +0.016;
  - it measured +0.0236 / +0.0057 / +0.0392 / +0.0162 on its own base;
  - in D* its base equals round 26's figure (U adds nothing there), and its figures are reproduced to the printed digits;
  - in D_A its base lacked SK_ULO (and SK_JNT at seed 2). On round 26's settings the gains are +0.0239 / +0.0061.

### The kinds

These are n = 4 medians over the points, at the optimum μ and 𝔰_♭ = 10⁻⁴. The identity of lemma (b) holds to 6.1 ×
10⁻¹³. 𝔠^(δ)/(𝔠^(δ) + 𝔠^(𝔷)) ≈ 0.87 (SCOPE-L: 7/8).

| case | 𝔠^(β)₄ | 𝔠^(o)₄ | 𝔠^(v)₄ | 𝔠^(δ)₄ | 𝔠^(𝔷)₄ | 𝔠^D₄ | 𝔠^♮₄ |
|---|---|---|---|---|---|---|---|
| seed 1 D_A | 1.01 | 22.64 | 15.26 | 11.55 | 1.69 | 1,283 | 1,337 |
| seed 2 D_A | 1.015 | 22.81 | 9.163 | 17.37 | 2.589 | 1,284 | 1,339 |
| seed 1 D* | 1.011 | 22.97 | 73.89 | 12.27 | 1.79 | 1,283 | 1,399 |
| seed 2 D* | 1.013 | 22.97 | 47.87 | 15.35 | 2.235 | 1,284 | 1,379 |

### Level-four targets

These are f/10 and ϱ/10, in the order seed 1 D_A, seed 2 D_A, seed 1 D*, seed 2 D*.

| | f/10 | ϱ/10 |
|---|---|---|
| this section | −21.044 / −19.732 / −28.001 / −24.900 | −20.894 / −19.720 / −27.833 / −24.897 |
| round 26 | −21.144 / −20.071 / −28.024 / −24.909 | −20.772 / −19.545 / −27.855 / −24.871 |

f is still the stricter target in all four cases, by 0.150 / 0.012 / 0.168 / 0.003.

### What binds after the round, in each case

| case | what binds | runner-up and margin |
|---|---|---|
| L4 s1 D_A | the closing | 𝔰_* 0.044 away (through 𝔨_rec); ϱ 0.150 |
| L4 s2 D_A | the closing | 𝔰_* 0.065 away; ϱ 0.012 |
| L4 s1 D* | 𝔰_* through 𝔨_rec (0.285 over C₁) | the closing 0.621 away |
| L4 s2 D* | 𝔰_* through 𝔨_rec (0.338 over C₁) | ϱ 0.003 away; the closing 0.944 |
| L6 s1 D_A | 𝔰_* through 𝔐^(2) (0.114 over C_P⁰) | the closing 2.849 away |
| L6 s2 D_A | 𝔰_* through 𝔐^(2) (0.236 over C_P⁰) | the closing 2.173 away |
| L6 s1 D* | 𝔰_* through 𝔐^(2) (0.286 over C₁) | the closing 5.253 away |
| L6 s2 D* | 𝔰_* through 𝔐^(2) (0.351 over C₁) | the closing 4.517 away |

## 4. What is left open

- **Level four D_A.**
  - At the present optimum, a smaller S_F + S_M pays at most 0.044 / 0.065 before 𝔰_* binds. At seed 2 it pays at most
    0.012 before the ϱ target binds.
  - With the optimum free, the ceiling of every S_F lever is SCOPE-L's −19.768 / −18.519 (S_F → 0, without A; its
    record _LF0). That is 0.276 / 0.214 above this round.
  - Of SCOPE-L's levers, only S1 (the products over the words for every monomial) approaches that ceiling. Placement
    item 5 says how the count by kinds is re-based on it.
- **Level four D* and level six: the recovery entry binds** (𝔨_rec, and 𝔐^(2), which is built on the level-four C₁).
  - The count has no further use there.
  - A lower recovery entry, which means a new construction of the recovery, pays up to about its lead (deduced): 0.285 /
    0.338 at level four D*, and 0.114 / 0.236 / 0.286 / 0.351 at level six.
  - At level-four seed 2 D* the ϱ target is 0.003 away at the present optimum.
- **Monomials with two high factors** (k = (0, 3, 0, 1) at N = 4, for example) are counted in 𝔠^(o) with 𝔓′. They
  belong to 𝔑^M_I, not 𝔑^L_I. Counting them only enlarges the bound, so the lemma holds as stated. A count over 𝔑^L_I
  alone would lower 𝔠^(o)₄; not priced.
- **The per-row family bound (r/2)^(1/2) α_𝔄^ℵ** of lemma (c) is not taken by the evaluator, which keeps round 26's
  (r/2)^(1/2) α_𝔄 where that is the smaller; the largest family ratio is 1 in every run. Not priced.
- **The evaluator's 𝔩₀ errs upward.** It is formed with round 26's α_𝔄 in place of α_𝔄^ℵ. It is a diagnostic only
  (G0M_P = 1) and enters no figure. Recorded, not changed.
- **DZ-FIX.**
  - Every figure uses the present inputs, as directed. The text does not depend on them.
  - S_F and the kinds 𝔠^(v) and 𝔠^(𝔷) carry 𝔨_B = max(𝔷, 𝔤₁), so the figures do depend on them.
  - DZ-FIX reports +0.10 to +0.26 decades of loosening at level four with its proved inputs.
  - The combination of rounds 26 and 27 with those inputs is to be evaluated separately.
- **SCOPE-L's settings.**
  - Its level-six Lemma A runs lacked SK_ULO = 0.11181 (and SK_JNT = 1 at seed 2 D_A), so its level-six D_A figures are
    not like for like with round 26's.
  - Its level-four D* runs carried SK_THC = 1, which does not act there; its figures are reproduced.
  - The runs here use round 26's settings exactly.

## Process

- No Workflow tool and no subagents were used.
- Every job ran under these conditions:
  - the autogroup/oom prefix, nice 19 and one thread;
  - one job at a time, with explicit timeouts (each chain under 100 minutes);
  - started only when more than 4,000 MB was available (chainM2.sh waits for MemAvailable).
- Six chains ran, 21:22–01:05, for 18 runs:
  - 5 at level four seed 1 D_A, including the switch-off;
  - 4 at seed 2 D_A;
  - 2 at each D*;
  - 3 at level six D_A, including the switch-off;
  - 2 at level six D*.
- Each run took 9–21 minutes.
- Directories and processes I was told not to touch were not touched. method/, drive/, extracted/ and recovered/ were
  not read. The coordinator's note was followed: DZ-FIX's inputs were not used.
- No job of mine is still running. Nothing is committed.

Files:
- research/warp-drive/paper/reader/proofs/P-GRD27.md (the deliverable; md5 c5a14de2f6426e55b40033115a933071, 687 lines)
- scratchpad/pgrd27/NOTES.md and scratchpad/pgrd27/runs.done
- in scratchpad/pgrd27/:
  - the sources: sec2.md, tail_src.md, item3_src.md, item4_src.md and crosswalk.txt, with build.py and wrap.py;
  - the scripts levelM.py, mkM.py and anaM.py;
  - the records levelV_*_{LA,M4,M2,MA,LLA,LU,LUA}.json, with round 26's baselines in p26/;
  - the scratch trees tree/ (first check) and tree2/ (final check).
