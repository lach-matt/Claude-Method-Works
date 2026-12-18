### 1.2 The coupling part of C₁: what 𝔄 is made of, and a lemma (task 2; deduced, then computed)

**What the chapter bounds.** The family norms 𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙) are operator norms of maps whose rows are the
words C of a family (C = JB, or C ∈ 𝔙) and whose columns are the jets ξ_K with |K| ≤ |C| (def:tl5-hfz-constants
87:6626–6629, def:tl5-hfp-constants 87:6827–6833, lem:tl5-hfu-fam 87:7101–7105). Each is bounded by Schur's test with
the crude column sum c_B ≤ (number of rows) · r_B (lem:tl5-hfz-words, 87:6667 and its proof 87:6679–6681;
lem:tl5-hfp-words 87:6909 and 87:6930; lem:tl5-hfu-fam 87:7115 and 87:7131), so that 𝔞_𝔄 ≤ (rows)^(1/2) r_B with r_B ≤
2^(−1/2) α_𝔄^(N−1,μ) the largest weighted row sum. lem:tl5-hfxi-couplings (b) bounds the row sums through the terms of one
commutator (87:10037, 87:10046–10055). The program does exactly this: 𝔞_𝔄 = (43n/2)^(1/2) α_𝔄, with α_𝔄 from 𝒜^Ξ.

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
