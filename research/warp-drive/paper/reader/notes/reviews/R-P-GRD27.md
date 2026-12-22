# R-P-GRD27: an independent review of proofs/P-GRD27.md (sec:tl5-hfaleph)

**File reviewed.** research/warp-drive/paper/reader/proofs/P-GRD27.md at 3dead260, md5
c5a14de2f6426e55b40033115a933071, 687 lines. Its parts are:
- the chapter text, P:1–307 (15 labels);
- the Placement, P:309–380;
- the Comparison, P:382–669;
- the crosswalk rows, P:671–687 (15 rows).

The writer's report is notes/reports/P-GRD27.md (md5 4b80fb65). The scope it follows is notes/reports/SCOPE-L.md (md5
3a674cb9). The program and the records are under scratchpad/pgrd27/ (read only), with round 26's records copied to
scratchpad/pgrd27/p26/. R-P-GRD26 gives the form of this reading. Citations are P:n for the proof file and 87:n for the
chapter.

**Base.** chapters/87-ten-l5.md at 3dead260, md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa, 11,713 lines. The Placement quotes it
at e7165d65; the chapter is the same file at both commits, with sec:tl5-hflambda as Section 57.42 at 87:11413–11713.

**Verdict: CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 1 nit. Both minor findings and the nit are in the chapter
text, and the fixed copy repairs all three without moving a label line.
- **lem:tl5-hfaleph-kinds holds** (§2):
  - Φ₁ is a second derivative only in the part 𝔠^(β) of the first sum (k₂ ≥ N − 1, k₄ = 0), which is 1 + 8ν′^(1/2)
    λ^♮₁ at n = 4 and 1 at n = 3;
  - the five counts add up to 𝔠^♮_n − 𝔠^D_n;
  - each kind's f₂ f₁ is the one stated.
- **lem:tl5-hfaleph-level holds** (§3):
  - (a) the map of the level of C, a_C^ℵ ≤ |C| ℳ^ℵ, and ℳ^ℵ at most ℳ′₀ and the l² bound;
  - (b) every k₁ and 𝔐 site takes the jets of the level of C through 𝒥_g or L_g;
  - (c) the split, Schur's bound on the lower part only, and the counts L, r and m′ of the three families.
- **The definition and both theorems are complete and monotone** (§4, §5). One step of the proof of thm:tl5-hfaleph4
  cites a bound too weak for it (m1); the step holds with the bound the chapter's zeroth-order step gives.
- **The Remark** says exactly what is proved, except that it lists 𝔎^D_ϱ and 𝔎^D₀ as unchanged (m2). The definition
  keeps their forms, with the constants with index ℵ in them: 𝔎^D₀ changes at level four through 𝔨_A, and at N ≥ 6 both
  change through C_(P,ϱ) and C_(P,0). The carry-over of lem:tl5-hfxi-theta is right (§6).
- **The Comparison.** Every figure was reproduced from the records (§7). I reran one case: level four, seed 1 D_A,
  P27_S4 and P27_S2 (_M2). It reproduces the writer's record in all 5,695 leaves. Each switch computes the text's
  constant or bounds it from above. With the switches off the evaluator reproduces round 26.
- **The findings.**
  - m1 (P:240–243): Step 3 bounds the part with η₀ of 𝔰_P⁰ by C_(P,0) η₀. 𝔎₀ multiplies 𝔨_A only by C_(P,0)⁰, so that
    does not give 𝔓′ ≤ 𝔎′ e^(φ/2) Y_s + 𝔎_ϱ ϱ + 𝔎₀ η₀. The step needs 𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s + C_(P,0)⁰ η₀, which is
    87:7976.
  - m2 (P:298): rem:tl5-hfaleph-what lists 𝔎^D_ϱ and 𝔎^D₀ among the things that are unchanged.
  - n1 (P:181): "K′ = JB′ with B is B′ with a letter put …", a slip of grammar.

## 1. Mechanics

The scratch tree is `git archive HEAD` of paper/reader at 3dead260, under scratchpad/rpgrd27/. The Placement is applied
by my merge script, adapted from R-P-GRD26's.
- **What the merge script does.**
  - It reads item 2's old and new texts from the proof file, the new text up to the first blank line.
  - It checks that the old text occurs once and ends the chapter.
  - It appends the pointer line, one blank line and P:1–307.
  - It appends the 15 rows to the crosswalk, with @SCRATCH in place of @PENDING.
- **Where the scripts are.**
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd27/tools/ holds:
  - merge.py;
  - check.sh (a fresh tree from HEAD, the merge and the three checks);
  - form.py (numbers, lengths, forbidden starts, labels, rows and patterns);
  - fix27.py (the fixed copy).
  The record printer prM.py, the leaf comparison leafcmp.py and kd.py are in scratchpad/rpgrd27/ itself, and the rerun
  is in scratchpad/rpgrd27/run/.
- **Placement.**
  - Item 2's two old lines occur once, at 87:11712–11713, and they end the chapter.
  - The pointer line has 117 characters, as stated. Once its three labels resolve it has 100: "Section 57.43 sharpens
    the products and the couplings of one level (Theorem 57.339, Theorem 57.340)."
  - The chapter becomes 12,022 lines, md5 60f400d7960e156f4c7dbde60f2fe1ac, as item 3 states (60f400d7).
  - Lines 1–11713 are the base byte for byte. Line 11714 is the pointer line, 11715 is blank, and 11716–12022 are
    P:1–307 byte for byte.
- **Checks** (merged tree):
  - `python3 lint.py --chapters`: 62 files, 5,511 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,511, 0 problems;
  - the in-memory assembled lint: `[] 0`.
- **Numbers.** 0 of the 5,496 existing numbers change. The 15 added are those item 3 states:
  - Section 57.43;
  - Lemmas 57.336 (kinds) and 57.337 (level);
  - Definition 57.338;
  - Theorems 57.339 (thm:tl5-hfaleph4) and 57.340 (thm:tl5-hfaleph);
  - Remark 57.341;
  - the displays (57.242)–(57.249).
- **Item 4, the place.** The conclusion is right. The section cites four labels of Section 57.42:
  sec:tl5-hflambda, lem:tl5-hflambda-mixed, def:tl5-hflambda-constants and rem:tl5-hflambda-what. It extends the two
  theorems of that section, so the end of the chapter is the earliest place. Lemma A could follow lem:tl5-hfxi-couplings
  as a statement, but a round does not renumber. That is weighed correctly.
- **Items 4 and 5, the list of labels.** P:1–307 cite 38 external labels (a grep for `[[`). Every one is named in items
  4 and 5 and defined in chapter 87, so the count of 38 is right. The fixed copy cites one more, thm:tl5-hff (m1), and
  raises the count to 39.
- **Form** (§8).

## 2. lem:tl5-hfaleph-kinds (P:24–111) and eq:tl5-hfaleph-counts

**The setting.** 𝔰_P′ is the maximum of the quantities of orders zero and one, so 𝔰_P⁰ ≤ 𝔰_P′ ≤ 𝔰_P = max(𝔰_P′, μ²
|D̂²h|) at level four (m_P = 0). With 𝔨_B ≥ 1, this gives 𝔓′ ≤ 𝔓.

**(a).** The three sums of 𝔠^(2♮)_n are those of the second expansion of lem:tl5-hfg-quadratic (87:5631–5636):
- the first, Σ⁴ λλβ₂ − 1, over ĝ⁻¹, h, ĝ⁻¹ and D̂²h;
- the second, 5 Σ⁵ λλΛ^R, over the curvature terms;
- the third, 16 Σ⁴ λ̂λ̂β₁β₁, over ĝ⁻¹, ĝ⁻¹, D̂h and D̂h.
R₃ is counted by 𝔠^(3♮)_n with q ≥ 3.
- **Where the second derivative is.** A second derivative of the solution occurs only in ℒ^(I₄)D̂²h. There it is the
  term D̂²Ψ_(I₄), the term 1 of β₂^♮(k₄). By the proof of lem:tl5-hfg-products it is Φ₁ only if q = 2, Φ₂ = Ψ_C with
  |C| ≥ N − 1 and |B| ≤ m_P = 0. That forces C = I₂, k₂ ≥ N − 1 and k₄ = 0, as stated.
- **The type D monomials.** Φ₁ = D̂Ψ_(I_P) is low, so it is a quantity of 𝔰_P′ with the weight μ^((k_P+3)/2).
- **The values of 𝔠^(β).** At n = 3 the only k is (0, 3, 0, 0), which gives 1. At n = 4 the k are (0, 4, 0, 0),
  (1, 3, 0, 0) and (0, 3, 1, 0), with multinomial weights 1, 4 and 4. This gives 1 + 8λ^♮₁, and 1 + 8ν′^(1/2) λ^♮₁ in
  the form with ν′. The writer's report omits the ν′; P:34–35 and P:42 are right.

**(b).** The algebra is exact:
- β₁β₁ − 1 = (β₁ − 1)(β₁ − 1) + (β₁ − 1) + (β₁ − 1);
- β₁^♮(k₃) − 1 splits as β₁^≤(k₄, k₃) + β₁^>(k₄, k₃) on b − j ≤ a + 1 with (a, b) = (k₄, k₃), and likewise for k₄;
- the first sum less 1 splits into 𝔠^(β)_n and the rest.
Nonnegativity holds: the rest of the first sum contains the term β₂^♮(n) of k = (0, 0, 0, n), which is not in
𝔠^(β)_n (k₂ = 0 < N − 1), and β₂^♮(n) − 1 ≥ 0. The forms with ν′ scale each Λ_a and Λ^R_a by ν′^(a/2) on both sides.

**(c).** I followed the proof of lem:tl5-hfd-words and of lem:tl5-hfs-products monomial by monomial. The f₂ table is
that of (∗) of lem:tl5-hfg-products with eq:tl5-hfs-m2: 𝔨_A for a second derivative, 𝔷 for Ψ_C, 1 for h and D̂Ψ_C,
and 𝔨_B for H. So:
- f₂ f₁ ≤ 𝔓 on 𝔠^(β);
- ≤ 𝔓′ on the rest of the first sum and on R₃. Where Φ₂ is a second derivative there, Φ₁ carries no D̂, since the
  solution factors carry at most two, so f₂ f₁ ≤ 𝔨_A 𝔰_P⁰;
- ≤ 𝔨_B 𝔰_P⁰ on the second sum and on the two-value part of the third;
- on the D̂Ψ_K-with-a-value part, the high factor is the one of larger order (D̂Ψ_K on a tie):
  - if |C| ≤ |K| + 1, Φ₂ = D̂Ψ_K with f₂ = 1 and Φ₁ = Ψ_C, giving 𝔰_P⁰;
  - otherwise Φ₂ = Ψ_C with f₂ = 𝔷 ≤ 𝔨_B and Φ₁ = D̂Ψ_K, giving 𝔨_B 𝔰_P′.
  The two cases are exactly the j with b − j ≤ a + 1 and b − j > a + 1, with b = |K′| and a = |K|, so β₁^≤ and β₁^>
  count them.
The second inequality's extra term H^(αβ) D̂_αD̂_βΨ_J is bounded with 𝔨_A 𝔰_P⁰ ≤ 𝔓′, which is the "+ 𝔓′" of
eq:tl5-hfaleph-words.

**(d).** It follows from 𝔰_P⁰ ≤ 𝔨_B 𝔰_P⁰ ≤ 𝔨_B 𝔰_P′ ≤ 𝔓′ ≤ 𝔓 and (b).

## 3. lem:tl5-hfaleph-level (P:113–187), eq:tl5-hfaleph-alpha and eq:tl5-hfaleph-family

**(a).** By the expression of L̂Ψ_I in the proof of lem:tl5-hfxi-couplings, the jets of words of length |C| enter only
through the terms (k, ∅), whose operator is 𝔭_((Z_k)) and whose word is C∖k. So the map of a_C^ℵ is Σ_k 𝔭²_((Z_k)) ·
ℛ^V((D_(Z(C∖k)))_Z), up to sign. For fixed k the words Z(C∖k) are distinct, so each term has a norm at most ℳ^ℵ on the
Euclidean family, and a_C^ℵ ≤ |C| ℳ^ℵ.
- a_C^ℵ ≤ Σ_J ‖𝔄_CJ‖ by the triangle inequality, so α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′) (87:5641, 6615).
- ℳ^ℵ ≤ ℳ′₀ and ℳ^ℵ ≤ the l² bound, by the two Cauchy–Schwarz forms of |Σ T_Z v_Z|.
- The 𝒜^Ξ bound follows with lem:tl5-hfxi-couplings (b) (87:10049).

**(b).** I read every site where α_𝔄 enters a number k₁ or 𝔐:
- k₁ (87:4486–4487), k₁^(j) (5309–5310) and k₁^(j,μ) (5641–5643);
- k₁^(j,ν′) (6615) and k₁^(j,ν′,z) (6619);
- k₁^(j,ν′,p) (6822) and k₁^(j,ν′,r) (8501);
- 𝔐_n^(m) (8282, with its parts with ϱ and η₀ at 8309–8315);
- 𝔐_r^(m) (8594, 8612–8617).
In each, the jets of the level of C are bounded through 𝒥_g, as in eq:tl5-hfs-m2 and eq:tl5-hfq-m2. In the steps at low
levels they are bounded through L_g or (2𝔐^(m))^(1/2) times one jet, and both are Euclidean norms over the words. So the
part of the level of C is ν′^(1/2) a_C^ℵ Q in place of ν′^(1/2) Σ_J ‖𝔄_CJ‖ Q, with the factor √2 kept, and the rest of
each proof stands.

**(c).** The weights are as stated:
- μ^((|B|+3−|K|)/2) for 𝔞_𝔄(B), with |B| + 3 ≥ |JB| + 1;
- (𝔶_|J| μ^(b+3−|K|))^(1/2) for 𝔞_𝔄(𝔚), with 𝔶_k ≤ μ^(k−2);
- 𝔬_C μ^(−|K|/2) for 𝔞_𝔄(𝔙), with 𝔬_C² ≤ μ^(|C|+1).
So on the columns of the level of C the weight is at most μ^(1/2).
- **The lower part.** Schur's bound on 𝔉^< is (r/2)^(1/2) α_𝔄^(<), as in lem:tl5-hfz-words (a).
- **The same level.** On 𝔉^= the Cauchy–Schwarz inequality over the ≤ L letters, and at most m′ incidences per column,
  give μ^(1/2) ℳ^ℵ (L m′)^(1/2).
- **The counts.**
  - Deleting a letter of J leaves J′B. J is J′ with one of six letters at one of |J| ≤ 2 places: at most 12.
  - Deleting a letter of B leaves JB′. That gives at most |B| for one word, and at most b min(n, 7) for n words of
    length b.
  - For 𝔙 it is at most j min(n, 7).
  - The rows number 43, 43n and n.
- **The last bound.** The row norm is at most μ^(1/2) a_C^ℵ + Σ_(|K|<|C|) … ≤ 2^(−1/2) α_𝔄^(j,μ,ℵ). So the replacement
  in lem:tl5-hfz-words, lem:tl5-hfp-words and lem:tl5-hfu-fam holds, and with it 𝔩₀ ≤ 43^(1/2) k₁^z (87:6667,
  6681–6682).
- **A slip.** P:181 reads "and then K′ = JB′ with B is B′ with a letter put at one of its |B| places", which does not
  parse (n1). The count is right.

## 4. def:tl5-hfaleph-constants (P:189–212) and thm:tl5-hfaleph4 (P:214–258)

**The definition.** It forms the constants with index Λ with α_𝔄^(j,ν′,ℵ) in every k₁ and, at N ≥ 6, in 𝔐_n^(m) and
𝔐_r^(m), and in every constant formed from these. At N = 4 it then puts 𝔎^ℵ in place of 𝔎^D.
- C_P⁰ and C₁ are the entries of C_P^v without the factor in front. Its form at index Λ is fx · max(C_P⁰, C₁, 𝔨_rec),
  with C_P⁰ = max(𝔤₁ C_S^h, C_S^f) from index f on (87:7925–7927), or C_P^(0,a) from index a (87:8969, 8997).
- So C_P′ ≤ C_P^v and 𝔎′ ≤ 𝔎.
- 𝔨_B C_P⁰, C_P⁰ and 𝔨_B C_P′ are at most 𝔎 (𝔨_B = max(𝔷, 𝔤₁) ≥ 1, 87:6390).
- With (b) of the kinds lemma, each inner term of 𝔎^ℵ is at most the one of 𝔎^D (87:7370–7371): 𝔠^(D,7) C_P′ ≤
  𝔠^(D,7) C_P, and the five counts times factors at most 𝔎 add up to at most (𝔠^♮ − 𝔠^D) 𝔎, plus 𝔎′ ≤ 𝔎 for the "+1".
  So 𝔎^ℵ ≤ 𝔎^D.
- The constants with index ℵ are nondecreasing in these numbers, as in the last claims of thm:tl5-hflambda4.
- η, A, B, Y and 𝔰_* compare as stated.
- Equality holds when α_𝔄^(j,ν′) and 𝔎^D are taken.
- The closing conditions of sec:tl5-hflambda remain valid.

**The proof, the couplings.** This is Lemma A (b) at each site, which is right (§3).

**The proof, the products.** Step 2 with eq:tl5-hfaleph-words in place of eq:tl5-hfd-words is right.
- **Step 3 on 𝔰_P⁰** (P:240–243). The step bounds 𝔰_P⁰ by C_P⁰ e^(φ/2) Y_s "plus a part with η₀ at most C_(P,0) η₀"
  and concludes 𝔓′ ≤ 𝔎′ e^(φ/2) Y_s + 𝔎_ϱ ϱ + 𝔎₀ η₀. The conclusion needs 𝔨_A times the η₀ coefficient of 𝔰_P⁰ to be
  at most 𝔎₀. But 𝔎₀ = max(2C_(0,0) 𝔨_A, C_(P,0)^♮ 𝔨_B) (87:5828), with C_(P,0)⁰ in place of 2C_(0,0) from index f on
  (87:7925–7927), so its 𝔨_A entry carries C_(P,0)⁰, not C_(P,0). C_(P,0) = C_(P,0)^v = 2 max(C_(P,0)⁰, C_(1,0),
  𝔨_rec^0) in its form (87:6373 with lem:tl5-hfc-h, 87:7721–7723) is at least 2C_(P,0)⁰. So 𝔨_A C_(P,0) exceeds 𝔎₀
  whenever 𝔨_A > 𝔨_B, and the bound as written does not give the step (m1).
- **How the step holds.** The zeroth-order step gives 𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s + C_(P,0)⁰ η₀ (proof of thm:tl5-hff,
  87:7963 and 7976; 87:7825). With it:
  - 𝔨_A C_(P,0)⁰ ≤ 𝔎₀;
  - 𝔨_B C_(P,0)⁰ ≤ 𝔨_B C_(P,0) ≤ 𝔎₀;
  - C_(P,0)⁰ ≤ C_(P,0) 𝔨_B ≤ 𝔎₀, as 𝔨_B ≥ 1;
  - and 𝔰_P′ ≤ C_P′ e^(φ/2) Y_s + C_(P,ϱ) ϱ + C_(P,0) η₀ is right, as C_(1,ϱ) ≤ C_(P,ϱ)^v and C_(1,0), C_(P,0)⁰ ≤
    C_(P,0)^v.
  So every step of the paragraph holds, and so does the theorem. The evaluator forms 𝔎₀ this way (levelM.py line 2131:
  KK0 = max(CP00v · kA, CP0 · kB)), so the figures are unaffected.
- **Minkowski over j.** It gives 𝔎^ℵ, and the coefficients of ϱ and η₀ are at most those of thm:tl5-hfd by (b).

## 5. thm:tl5-hfaleph (P:260–277)

The proof of thm:tl5-hflambda applies with the change of the couplings at every level and for each option of
def:tl5-hft-constants, the low-level steps with 𝔐_n^(m) and 𝔐_r^(m) among them. There are no products to change at
N ≥ 6, and S_M = ε_M = 0. The last claims follow as at level four, and the implications from thm:tl5-hflambda and
thm:tl5-hfomega, the latter with υ in [1/7, 7], are right.

## 6. rem:tl5-hfaleph-what (P:279–307)

The account of the products and of the couplings is right:
- 𝔠^(β) ≤ 1 + 8μ^(1/2) λ^♮₁;
- C_P′ replaces C_P^v there and on type D;
- Φ₂ = D̂Ψ_K with the factor 1, or a value with 𝔷;
- the Euclidean family of the columns, with Schur's factor only below;
- the constants change through the numbers k₁ and, at N ≥ 6, 𝔐_n^(m) and 𝔐_r^(m) alone;
- thm:tl5-hfaleph4 holds for every choice of options.
The carry-over of lem:tl5-hfxi-theta is right. α_𝔄^(j,ν′,ℵ) and the counts involve neither 𝔰₁ nor 𝔵^z, 𝔵^ψ, 𝔵^ψ_q.
𝔰₁ enters k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r) through (1 − 𝔰₁^v)⁻¹ as before. C_P′ takes no factor of absorption.
So (c), (d) and the proof of (g) hold as rem:tl5-hflambda-what states.

**The list of what is unchanged** (P:298–300). It includes "𝔎^D_ϱ, 𝔎^D₀". 𝔎^D₀ is 𝔎^D formed with C_(P,0) and 𝔎₀
(87:7373). At level four, 𝔎₀'s 𝔨_A = 2k₁^μ + 2 (87:5767), and k₁^μ = k₁^(N−1,μ) (87:5643) is formed with α_𝔄^ℵ. The
definition lists 𝔨_A among the constants formed again (P:194), so 𝔎^D₀ changes, downward. 𝔎^D_ϱ does not change at level
four:
- C_(1,ϱ) (87:4501) has k₂ and no k₁, and so do 𝔨_rec^ϱ (87:6369) and its forms;
- C_(1,0) (87:4502) and 𝔨_rec^0 have no k₁ either, so C_(P,0)^v is unchanged too;
- 𝔨_B, 𝔮_(jj′) and the counts are unchanged.
At N ≥ 6 both change: C_(P,ϱ)^♮ and C_(P,0)^♮ are C_((∞,ϱ),μ)^(m_P) and C_((∞,0),μ)^(m_P) (87:5821–5822), formed with
k₁^(m,μ) (87:5313, 5721–5722). In the low-level steps their parts with ϱ and η₀ carry α_𝔄^(m,ν′) (87:8309–8315,
8612–8617), which Lemma A (b) replaces. The definition is right ("𝔎^D_ϱ and 𝔎^D₀ being kept in their forms with index
ℵ", P:204), and so are Placement item 5 and the Comparison ("kept"). Only the Remark says unchanged (m2). P:287–288
("whose 𝔎^D_ϱ and 𝔎^D₀ are kept") is right.

## 7. The Comparison

**The records reproduced.** I read each record with prM.py, the writer's anaM.py and kd.py.
- **The baselines** (round 26, p26/): level four −20.1442 / −19.0710 / −27.0235 / −23.9093, and level six −26.4984 /
  −24.3817 / −35.6698 / −30.9507.
- **Level four, _MA:** −20.04387 / −18.73210 / −27.00114 / −23.89989. The gains are +0.1003 / +0.3389 / +0.0224 /
  +0.0094.
- **Lever by lever, level four D_A:**
  - _M4: −20.0845 / −18.9196 (+0.0597 / +0.1514);
  - _M2: −20.0453 / −18.7332 (+0.0989 / +0.3378);
  - _LLA: −20.1241 / −19.0671 (+0.0201 / +0.0039);
  - D*: _MA = _LLA = −27.0011 / −23.8999.
- **Level six, _LUA:** −26.47443 / −24.37569 / −35.63061 / −30.93444, gains +0.0239 / +0.0061 / +0.0392 / +0.0162.
  These are SCOPE-L's D* figures to the printed digits. In D_A, SCOPE-L's base lacked SK_ULO (and SK_JNT at seed 2), as
  stated.
- **The counts** (P:427–434). Medians at n = 4, seed 1 D_A, μ = 10⁻⁵, 𝔰_♭ = 10⁻⁴: B 1.01, O 22.64, V 15.26, D 11.55,
  Z 1.693, beside 𝔠^D₄ 1,283 and 𝔠^♮₄ 1,337. The relative error of the identity is at most 6.1 × 10⁻¹³. 𝔠^(δ)/(𝔠^(δ) +
  𝔠^(𝔷)) = 0.87.
- **Other figures.**
  - 𝔎^D at the peak: −0.246 / −0.258 with S4′ and −0.394 / −0.717 with S2.
  - log₁₀ S_F 14.309 → 14.166 → 14.116 and 13.316 → 13.097 → 12.778. The first is v[23] − log₁₀(8√2) = 14.30851,
    printed with %.3f.
  - S_M, the sums, and the moved optima (x, ϑ₁, ϑ₂, 𝔰₁, θ, 𝔰_♭ and the split).
  - The entries of 𝔰_*'s supremum and the leads: 0.049 / 0.175 over C_P⁰ at level four D_A; 0.285 / 0.338 over C₁ in
    D*; at level six, 𝔐^(2) 0.114 / 0.236 over C_P⁰ and 0.286 / 0.351 over C₁.
  - The figure of ϱ, the targets, and the family-norm ratios with the largest ratio 1.
  These agree with the records to the printed digits.
- **What binds.** At level four D_A after the round the closing binds in both seeds, with 𝔰_* 0.044 / 0.065 away and
  S_F and S_M level. In D*, 𝔰_* binds through 𝔨_rec. At level six, 𝔰_* binds through 𝔐^(2) in all four. These are the
  records' bind flags and margins.

**The comparison with SCOPE-L.** notes/reports/SCOPE-L.md prices the count as +0.068 / +0.277 (+0.079 / +0.280 with
Lemma A), by a uniform cut of S_F (× 0.641 / × 0.357), with "17.0 / 38.0 of the 285 / 1,157" taken as needing 𝔨_rec.
The Comparison quotes this correctly. The reasons it deduces for the count doing better are borne out by the records:
- 𝔠^(β) is about 2 % of the non-D count;
- the value kinds are below 𝔓′;
- the count acts point by point, and the optimum moves to where 𝔎^D was largest.

**The rerun.** I copied levelM.py (md5 53d00325) and ceq.py into scratchpad/rpgrd27/run/. I ran level four, seed 1
D_A, u* = −2.0, with round 26's _LA settings and P27_S4 = 1, P27_S2 = 1 (the case _M2), by a copy of the writer's
runM.sh with only the directory changed.
- **The run.** One thread, nice 19, under the autogroup and OOM settings. It started with about 12,300 MB available,
  under a 2,300 s timeout, and finished in about three minutes with rc 0. Its peak memory was not measured; the writer
  logs 1,053–1,844 MB for such runs.
- **The result.** Figure −20.0453, x 0.2, ϑ₂ 0.03, 𝔰_♭ 3 × 10⁻⁴, θ 0.6875, split 0.99. leafcmp.py finds all 5,695
  leaves equal to the writer's _M2 record (numbers to 10⁻⁹ relative).

**The switches**, read from levelM.py and its generator mkM.py.
- **P27_S4.** C_P′ = max(CP0v, C1) on every monomial but those of 𝔠^(β) and on type D, where CP0v = T_CP0S · max(G1X
  · CShm, CSfm) is C_P⁰. This is the middle term of the kinds lemma (d).
- **P27_S2.** The five counts formed with μ, and 𝔎^ℵ of eq:tl5-hfaleph-kd with the run's 𝔎, 𝔨_A, 𝔨_B, C_P⁰ and C₁.
  The identity (b) is asserted at every point.
- **SL_K1L2 = 1.** candk = cand − (1 − 1/√7) ν^(1/2) al[jp][jp], with the diagonal al[j][j] = j √7 · cs from
  couplings() at s = 0. So the part of the level of C is |C| times the l² bound of ℳ^ℵ, which is (a).
- **SL_SCH = 2.** min(old, top + √nn · DL), with top = μ^(1/2) cs √((N − 1) mt), mt = 12 + (N − 3), 12 + 7b or 14, and
  nn = 43n or 49. This is eq:tl5-hfaleph-family with L taken as N − 1, which is at least the text's L, so it errs
  upward.
- **ell_z.** l0 = K1M[mu][N−1] + (AAF − 1) · FA · ALM[mu] errs upward.
- **𝔎^D_ϱ and 𝔎^D₀.** They are formed with the run's 𝔨_A (KK0 = max(CP00v · kA, CP0 · kB)), so "round 26's" at P:549
  means round 26's form, as the definition has it.
- **The switches off.** levelM.py reproduces round 26. The writer's _LA has 5,136 leaves and _LU 4,151. Each equals the
  p26 record except for the two keys of the new diagnostics (sla, sl).

## 8. Form

- **The index ℵ.** ℵ occurs on no line of chapter 87 at the base. Other chapters use it (24, 28, 29, 37, 38, 65, 71:
  ℵ-adapted, d_ℵ, exponents −ℵ). None uses A_ℵ, B_ℵ, Y_ℵ, η_ℵ, 𝔰_*^ℵ or a superscript ℵ, and chapter 87's indices are
  its own.
  None of 𝔰_P′, 𝔓′, C_P′, 𝔎′, 𝔠^(β), 𝔠^(o), 𝔠^(v), 𝔠^(δ), 𝔠^(𝔷), β₁^≤, β₁^>, 𝔓^ℵ, ℳ^ℵ, a_C^ℵ, α_𝔄^(<), 𝔉^= or 𝔉^<
  occurs in chapter 87, and no label has the prefix tl5-hfaleph. The near-clashes listed (𝔉 beside the field of
  87:3301, a_C^ℵ beside a_C of 87:1383, and the others) are as stated and harmless.
- **Lengths.**
  - The section's lines are at most 120, raw and resolved.
  - The pointer line is 117 raw and 100 resolved.
  - The paper's longest resolved line is 121, before and after the merge.
  - In the notes only the TSV rows exceed 121, as in every earlier file.
- **Labels.** There are 15, lowercase ASCII, each defined once.
- **Wrapped starts.** No line of P:1–307 begins with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- **Patterns.** The chapter text has no file name, program, code or AI language. The evaluator's switches and file
  names occur only in the Comparison. The two hits of `\bI\b` (P:59, 236) are the multi-index I.
- **Placement.** The pointer line is item 2 as stated. Item 3's counts are those of §1. Items 4 and 5 list every
  external label cited. The base named is e7165d65, while HEAD is 3dead260. The chapter is the same file, and item 3's
  numbers and checks are the same on a fresh tree of 3dead260, so the line needs no change.
- **Crosswalk rows.** There are 15, one per label, and each @PENDING:n is the label's line. The fixed copy moves no
  label line, so the rows stand.

## 9. Findings

**m1 (minor), P:240–243, proof of thm:tl5-hfaleph4, Step 3: the part with η₀ of 𝔰_P⁰.**
- **The text.** "𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s plus a part with η₀ at most C_(P,0) η₀, …; so 𝔓′ ≤ 𝔎′ e^(φ/2) Y_s + 𝔎_ϱ ϱ +
  𝔎₀ η₀, 𝔨_B 𝔰_P⁰ and 𝔰_P⁰ are at most … + 𝔎₀ η₀ …".
- **Why.** 𝔓′ takes 𝔨_A 𝔰_P⁰. 𝔎₀'s entry with 𝔨_A is C_(P,0)⁰ 𝔨_A (87:5828 with 87:7925–7927), and C_(P,0) ≥
  2C_(P,0)⁰ (87:6373). So 𝔨_A C_(P,0) η₀ is not at most 𝔎₀ η₀ when 𝔨_A > 𝔨_B, and the bound cited does not give the
  inequality drawn from it. The inequality holds with the bound the zeroth-order step gives, C_P⁰ e^(φ/2) Y_s +
  C_(P,0)⁰ η₀ (87:7963, 7976), as §4 shows. The theorem and the figures stand.
- **Fix (applied).** "𝔰_P⁰ ≤ C_P⁰ e^(φ/2) Y_s + C_(P,0)⁰ η₀, as in the proof of [[thm:tl5-hff]], and 𝔰_P′ ≤ … being at
  most those of 𝔰_P; so, as 𝔎₀ = max(C_(P,0)⁰ 𝔨_A, C_(P,0) 𝔨_B) and 𝔨_B ≥ 1, 𝔓′ ≤ …". P:240–247 are rewrapped with
  their count unchanged. Placement item 5 names thm:tl5-hff and counts 39 labels.

**m2 (minor), P:298, rem:tl5-hfaleph-what: 𝔎^D_ϱ and 𝔎^D₀ said to be unchanged.**
- **The text.** "The recursion of [[lem:tl5-hfxi-couplings]], the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, 𝔎^D_ϱ, 𝔎^D₀, the
  products … are unchanged."
- **Why.** 𝔎^D₀ contains 𝔎₀ and so 𝔨_A = 2k₁^μ + 2, which the definition forms again (P:194). At N ≥ 6, 𝔎^D_ϱ and
  𝔎^D₀ contain C_(P,ϱ) and C_(P,0), formed with k₁^(m,μ) and, in the low-level steps, α_𝔄^(m,ν′) (§6). The definition
  keeps their forms with the constants with index ℵ (P:204), so the theorems are right and only the Remark misdescribes
  them.
- **Fix (applied).** "…, the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, the forms of 𝔎^D_ϱ and 𝔎^D₀, whose constants are those
  with index ℵ, the products …". P:298–307 are rewrapped with their count unchanged.

**n1 (nit), P:181, proof of lem:tl5-hfaleph-level (c): a slip of grammar.**
- **The text.** "or it deletes a letter of B, and then K′ = JB′ with B is B′ with a letter put at one of its |B|
  places".
- **Fix (applied).** "and then K′ = JB′, where B is B′ with a letter put at one of its |B| places". P:181–187 are
  rewrapped with their count unchanged.

**Not graded.**
- The writer's report gives 𝔠^(β)₄ = 1 + 8λ₁ without ν′^(1/2). This is in the report only; the proof file is right.
- "14.309" (P:571, 582) is v[23] − log₁₀(8√2) = 14.30851. Another reading of S_F in the record gives 14.3084, which is
  the same to the fourth digit.
- Placement item 3's md5 of the merged chapter changes with the fixed chapter text. The fixed copy carries the new one.

## 10. The fixed copy

/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd27/P-GRD27.fixed.md,
md5 d936cea843d8d923a46acff340d648d8, 687 lines.
- **How it was made.** It was made by
  /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rpgrd27/tools/fix27.py.
  Each replacement is exact and asserted to occur once. Each is made in the tail of a paragraph, from the edited line to
  the paragraph's end, and that tail is rewrapped greedily at 120 with its number of lines asserted unchanged. No
  wrapped line may start with a forbidden string, and "N ≥ 6" and "(1 − 𝔰₁^v)⁻¹" are kept on one line.
- **What changes.**
  - Chapter text: P:181 (n1), P:240–247 (m1) and P:298–307 (m2). Every other line of P:1–307 is byte for byte the file
    reviewed, and no label line moves.
  - Placement item 3 (P:344): the merged chapter's md5, 60f400d7 → 6a21e38a.
  - Placement item 5 (P:370–371): thm:tl5-hff added, 38 → 39 labels.
  - The Comparison and the crosswalk rows are byte for byte the same.
- **Tested** on a fresh scratch tree of 3dead260 with the fixed copy merged:
  - the chapter is 12,022 lines, md5 6a21e38a6e4bbb56249271238b9ee6dd;
  - `python3 lint.py --chapters`: 62 files, 5,511 labels, 0 hits;
  - `python3 assemble.py --check`: labels 5,511, 0 problems;
  - the in-memory assembled lint: `[] 0`;
  - numbers: 0 of the 5,496 change, and the 15 added are as before;
  - lengths: the section is at most 120 raw and resolved, and in the notes only the TSV rows exceed 120;
  - no forbidden starts;
  - 15 labels and 15 rows, matching;
  - 39 external labels, all named in items 4 and 5 and all defined.
- **What I did and did not touch.**
  - The repository was not touched, and nothing was committed. Its HEAD is still 3dead260, and git status is clean.
  - I read the writer's records only (scratchpad/pgrd27/, with p26/). I reran one case in my own directory,
    scratchpad/rpgrd27/run/, from a copy of the writer's evaluator.
  - These were not touched: scratchpad/bsolv/, prodprep/, rig4l/, rig4l2/, rig5w/, scopel/ and dzfix/, the running
    processes, and method/, drive/, extracted/ and recovered/.
  - The rerun was my one job. Every other step (merges, lint, record readers) took seconds.

## Verdict

**CONFIRMED WITH THE FIXED COPY.** 0 Major, 2 minor, 1 nit, all in the chapter text and all repaired in the fixed copy.
- At level four the products are bounded by the kinds of their factors, with 𝔓 only on 𝔠^(β), and 𝔎^ℵ ≤ 𝔎^D.
- At both levels the couplings of the level of C are taken on the Euclidean family, with a_C^ℵ ≤ |C| ℳ^ℵ and Schur's
  factor only on the levels below.
- Every constant is at most the one it replaces, so the earlier closing conditions stay valid.
- One step of the level-four proof cites the wrong η₀ coefficient (m1). The Remark misstates what is unchanged (m2).
The section should be merged from the fixed copy.
