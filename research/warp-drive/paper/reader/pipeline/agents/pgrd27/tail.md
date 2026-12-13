### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter
text. Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD e7165d65 (the chapter 11,713 lines, md5 7a84b9cb),
where sec:tl5-hflambda (P-GRD26) is merged as Section 57.42 at 87:11413–11713, which ends the chapter. Line numbers
serve only to find the place; each was checked against that file with Python. The chapter was last changed by cdbcfb4b
(round 26's merge); the commits after it to e7165d65 change notes and STATUS.md only.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hfaleph) through the last line of
[[rem:tl5-hfaleph-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hflambda-what]], the
closing remark of sec:tl5-hflambda (line 11714 once item 2 is applied), with one blank line before it, as a sibling
"###" section. No number already printed changes. It is the only place the dependences allow (item 4).

*2. The last sentence of [[rem:tl5-hflambda-what]] (87:11712–11713).* Old:

comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hflambda4]] and [[thm:tl5-hflambda]] are established in this paper for no background at 10 l5.

New (one line added, of 117 characters, 100 resolved; the two old lines are unchanged):

comparison with index ψ passing through the constants with index Π. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the
hypotheses of [[thm:tl5-hflambda4]] and [[thm:tl5-hflambda]] are established in this paper for no background at 10 l5.
[[sec:tl5-hfaleph]] sharpens the products and the couplings of one level ([[thm:tl5-hfaleph4]], [[thm:tl5-hfaleph]]).

The fuller "sharpens the products of level four by kinds and the couplings of one level" would be 140 characters; the
section's heading and the titles of its theorems say which products and which couplings.

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts,
eq:tl5-hfd-words, the proofs of lem:tl5-hfs-products and lem:tl5-hfd-words, 𝔎^D of def:tl5-hfd-constants, α_𝔄^(j,μ) of
def:tl5-hfs-bounds, α_𝔄^(j,ν′) of def:tl5-hfz-constants, the four families of numbers k₁, 𝔐_n^(m), 𝔐_r^(m), ℳ′₀ of
def:tl5-hfxi-terms and the three bounds of the norms 𝔞_𝔄 among them, and the new statements are made in
lem:tl5-hfaleph-kinds, lem:tl5-hfaleph-level and def:tl5-hfaleph-constants by reference to them. Merged at HEAD e7165d65
the section is Section 57.43, with Lemmas 57.336 (kinds) and 57.337 (level), Definition 57.338, Theorems 57.339
(thm:tl5-hfaleph4) and 57.340 (thm:tl5-hfaleph), Remark 57.341 and the displays (57.242)–(57.249), after
(57.237)–(57.241) of sec:tl5-hflambda; the chapter has 12,022 lines, the pointer line at 87:11714, a blank line at
87:11715 and the section, 307 lines, at 87:11716–12022 (merged chapter md5 60f400d7). Checks on a tree from git archive
of e7165d65 so merged: lint.py --chapters 62 files, 5,511 labels, 0 hits; assemble.py --check 0 problems; the in-memory
check of the assembled text [] 0; the longest resolved line of the paper 121 characters, the section's lines at most 120
characters before and after the labels resolve, the pointer line 100 once resolved; no wrapped line of the section
starts with "+ ", "- ", "* ", "> ", "#", "=" or "|" (checked with Python).

*4. The place.* The section extends thm:tl5-hflambda4 and thm:tl5-hflambda and uses sec:tl5-hflambda,
lem:tl5-hflambda-mixed, def:tl5-hflambda-constants and rem:tl5-hflambda-what by label, all in Section 57.42, so after
sec:tl5-hflambda is the earliest place, and it is the end of the chapter. There is no other place to weigh for the
section: before sec:tl5-hflambda every one of these citations would point forward. SCOPE-L §3 puts Lemma A "beside
lem:tl5-hfxi-couplings (87:10030–10060)". lem:tl5-hfaleph-level uses only labels at or before lem:tl5-hfxi-couplings
(def:tl5-hf-coupling, def:tl5-hfs-bounds, eq:tl5-hfs-m2, eq:tl5-hfq-m2, def:tl5-hfz-constants, lem:tl5-hfz-words,
def:tl5-hfp-constants, lem:tl5-hfp-words, lem:tl5-hfu-fam, eq:tl5-hfn-low, eq:tl5-hfr-low, def:tl5-hfxi-terms,
lem:tl5-hfxi-couplings), so as a statement it could follow lem:tl5-hfxi-couplings in sec:tl5-hfxi; but inserted there it
would renumber every statement and display after it, which a round does not do. It is stated in this section, beside
lem:tl5-hfxi-couplings by reference, with 𝔭_K, ℛ^V and ℳ′₀ taken from def:tl5-hfxi-terms, and its (a) ends with the
bound through 𝒜^Ξ of lem:tl5-hfxi-couplings.

*5. Order and re-basing.* The section is built on round 26's theorems as merged at e7165d65, thm:tl5-hflambda4 and
thm:tl5-hflambda: its constants are those with index Λ formed with α_𝔄^(j,ν′,ℵ) in place of α_𝔄^(j,ν′) and, at level
four, with 𝔎^ℵ in place of 𝔎^D; 𝔎^D_ϱ and 𝔎^D₀, the choice of options and, at N ≥ 6, υ with values in [υ_Λ, 7] are kept.
Besides the labels of sec:tl5-hflambda in item 4 it uses by label lem:tl5-hfs-products, lem:tl5-hfd-words,
eq:tl5-hfd-words, thm:tl5-hfd, lem:tl5-hfv-rec, lem:tl5-hfpsi-point, def:tl5-hfs-bounds, eq:tl5-hfs-cn, eq:tl5-hfs-m2,
lem:tl5-hfg-quadratic, lem:tl5-hfs-quadratic, lem:tl5-hfg-products, prop:tl5-hfs-bootstrap, def:tl5-hf-coupling,
def:tl5-hfxi-terms, lem:tl5-hfxi-couplings, lem:tl5-hfxi-theta, eq:tl5-hfn-low, eq:tl5-hfr-low, def:tl5-hfz-constants,
lem:tl5-hfz-words, def:tl5-hfp-constants, lem:tl5-hfp-words, lem:tl5-hfu-fam, eq:tl5-hfq-m2, def:tl5-hft-constants,
lem:tl5-hfomega-mixed, thm:tl5-hfomega4, thm:tl5-hfomega, thm:tl5-hfpi4, thm:tl5-hf4 and thm:tl5-hf, 38 labels with
those of item 4 (listed with Python; every one is defined in chapter 87). If another section is merged after
sec:tl5-hflambda first, this section goes after that one instead, the pointer line of item 2, unchanged, is appended to
that section's closing remark in place of rem:tl5-hflambda-what, and the numbers of item 3 rise by its counts. If such a
section changes a statement this one uses by label, the section is re-based on it: if it changes 𝔎^D, the counts 𝔠^♮_n,
𝔠^D_n or 𝔠^(D,7)_n, the entries of C_P^v, or the numbers k₁, 𝔐_n^(m) and 𝔐_r^(m), then def:tl5-hfaleph-constants and the
proofs of lem:tl5-hfaleph-kinds (c), lem:tl5-hfaleph-level (b) and thm:tl5-hfaleph4 follow it. A section that drafts
SCOPE-L's S1 (the products over the words for every monomial) replaces the word-by-word bound that lem:tl5-hfaleph-kinds
(c) keeps for the monomials not of type D, and the count by kinds is then re-based on it, each kind taking a count with
the factor 7 inside. The last sentences of [[rem:tl5-hfaleph-what]] cite lem:tl5-hfxi-theta and rem:tl5-hflambda-what,
through which its parts (c), (d) and (g) carry over; if these change, so do those sentences.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hfaleph4 acts at N = 4 on thm:tl5-hflambda4 (route (𝔰), any choice of options);
thm:tl5-hfaleph acts at N ≥ 6 on thm:tl5-hflambda (either route of eq:tl5-hff-routes, either option of
def:tl5-hft-constants, υ with values in [υ_Λ, 7]). Both keep every choice of sec:tl5-hflambda (υ, 𝔲₀, 𝔲₁, the families
of forms per face, 𝔫, ϑ₁, ϑ₂, 𝔰₁, Θ_Ω and, at N = 4, U_Ω and a choice of options) and add none. The changes are sharper
bounds of fixed terms: at level four the bound of the products over the words of one length, by the kinds of the two
chosen factors, the quantity of Φ₁ by its order (S4′: 𝔰_P′ in place of 𝔰_P wherever Φ₁ is not a second derivative, the
monomials of type D among them) and the factor of Φ₂ by its kind (S2: the count split in five, eq:tl5-hfaleph-counts),
entering 𝔎^D and so S_F; and at both levels the part of the level of C of the couplings in the recovery of a word C,
taken on the Euclidean family of the jets (A), entering the numbers k₁, 𝔨_A and, at N ≥ 6, 𝔐_n^(m) and 𝔐_r^(m), so the
first-order constants, the recovery entries, 𝔰_* and S_F.

**Containment.** With the same choices, each new theorem contains the one it extends, for every choice of options at N =
4 and every υ with values in [υ_Λ, 7] at N ≥ 6, and through it every earlier theorem at its levels where that one
contains it (at N = 4 thm:tl5-hfomega4 for every choice and thm:tl5-hfpi4 for a choice admissible in products; at N ≥ 6
thm:tl5-hfomega). Exactly where:
- α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′) for every j and ν′, as a_C^ℵ ≤ Σ_(|J|=|C|) ‖𝔄_CJ‖ (lem:tl5-hfaleph-level (a)). α_𝔄^(j,ν′)
  (def:tl5-hfz-constants, 87:6615, which is α_𝔄^(j,μ) of def:tl5-hfs-bounds, 87:5641, with ν′ in place of μ) enters the
  constants in k₁^(j,μ) and k₁^(j,ν′) (87:5642–5643, 6615), so 𝔨_A = 2k₁^μ + 2 (87:5767), in k₁^(j,ν′,z) (87:6618–6619),
  k₁^(j,ν′,p) (87:6822) and k₁^(j,ν′,r) (87:8501), and at N ≥ 6 in 𝔐_n^(m) (eq:tl5-hfn-low, 87:8282) and 𝔐_r^(m)
  (eq:tl5-hfr-low, 87:8594) and the parts with ϱ and η₀ of their steps (87:8309–8315, 8612–8617); (b) of the lemma
  covers each of these uses. Its other sites are bounds of the norms 𝔞_𝔄 by it, in lem:tl5-hfz-words (87:6667, proof
  87:6681–6682), lem:tl5-hfp-words (87:6909, proof 87:6930), lem:tl5-hfu-fam (87:7115, proof 87:7131–7133) and
  lem:tl5-hfxi-couplings (87:10049–10053), which hold with α_𝔄^(j,μ,ℵ) by the last claim of (c), so that 𝔩₀ ≤ 43^(1/2)
  k₁^z (87:6667, 6682) and the bound of 𝔩(𝔙) (87:7115, 7133) hold with the new k₁^z and k₁^(j,μ,p); and text (87:6571,
  6767, 8392). The forms α_𝔄 and α_𝔄^(j) (87:4486, 5309) of the first theorems are not changed;
- at N = 4, 𝔎^ℵ ≤ 𝔎^D formed with the same numbers: the counts of the inner sum add up to those of 𝔎^D
  (lem:tl5-hfaleph-kinds (b)), and each factor is at most C_P^v or 𝔎. C_P′ = max(C_P⁰, C₁) is at most C_P^v (87:6372,
  its factor in front at least 1); so 𝔎′ ≤ 𝔎 (87:5828, in its forms with index Λ, 𝔨_B = max(𝔷, 𝔤₁) ≥ 1 by
  def:tl5-hfv-constants, 87:6390), and C_P⁰, 𝔨_B C_P⁰ and 𝔨_B C_P′ are at most 𝔎′. 𝔎^D (def:tl5-hfd-constants,
  87:7370–7371) enters the constants in 𝔞_(o,s) and 𝔞_(i,s) (87:7367–7368, with 87:5829), so S_F; 𝔎^D_ϱ and 𝔎^D₀
  (87:7373), which enter 𝔟_(o,s) and 𝔟_(i,s), are kept, the coefficients of ϱ and η₀ of the inner sum being at most
  those that the proof of thm:tl5-hfd takes;
- every constant with index Λ is nondecreasing in the numbers k₁, in 𝔐_n^(m) and 𝔐_r^(m) and, at N = 4, in 𝔎^D (the last
  claims of thm:tl5-hflambda4 and thm:tl5-hflambda and of the theorems they extend); η is nonincreasing in 𝔯, A and B
  nonincreasing in η and nondecreasing in ε, ε_M, S_F and S_M; Y_ℵ ≤ Y_Λ, the smaller root being nondecreasing in A and
  B; 𝔰_*^ℵ ≤ 𝔰_*^Λ.

The reduction is by inequality, with equality when α_𝔄^(j,ν′) is taken for α_𝔄^(j,ν′,ℵ) and 𝔎^D for 𝔎^ℵ (the last claims
of thm:tl5-hfaleph4 and thm:tl5-hfaleph); the closing conditions of sec:tl5-hflambda stay valid beside the new ones, as
no earlier theorem is changed; the hypotheses of thm:tl5-hflambda4 imply those of thm:tl5-hfaleph4 with the same choice
of options, for every choice, and those of thm:tl5-hflambda imply those of thm:tl5-hfaleph with the same υ. Both levels
are kept, with the routes, the options, the free 𝔰₁ and every choice of sec:tl5-hflambda.

**The count, checked.** The identity of lem:tl5-hfaleph-kinds (b) is asserted by the evaluator at every point of every
run at level four, for every n ≤ 4, μ and 𝔰_♭ of its grid: the five counts add up to 𝔠^♮_n(μ) − 𝔠^D_n(μ) with a relative
error at most 6.1 × 10⁻¹³ (computed). At n = 4, seed 1 D_A, μ = 10⁻⁵ and 𝔰_♭ = 10⁻⁴, the medians over the points are
𝔠^(β)₄ = 1.01, 𝔠^(o)₄ = 22.64, 𝔠^(v)₄ = 15.26, 𝔠^(δ)₄ = 11.55 and 𝔠^(𝔷)₄ = 1.69, beside 𝔠^♮₄ = 1,337 and 𝔠^D₄ = 1,283
(computed). So of the count of the monomials not of type D about 2 % keeps 𝔓, about 42 % takes 𝔓′, and the rest, the
products of two values and those of D̂Ψ_K with a value, take 𝔨_B 𝔰_P⁰, 𝔰_P⁰ or 𝔨_B 𝔰_P′; of the products of D̂Ψ_K with a
value, 𝔠^(δ)₄ is 0.87 of the count (SCOPE-L's 7/8). The monomials of type D, by far the largest count, take C_P′ in
place of C_P^v through 𝔰_P′.

**The index ℵ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ, Ξ,
Φ, Π, Ω and Λ; χ is reserved; Γ, Δ and Υ are chapter symbols; Σ and ι are never superscripts. ℵ is the letter chosen. It
occurs on no line of chapter 87 at HEAD e7165d65 (checked with Python), so no constant, coefficient or label can be read
in its place; it is neither Latin, Greek nor Fraktur, the three alphabets of the chapter's indices, so it cannot be
taken for a later section letter either; and it is one glyph, in the third place of a superscript as z, p and r are in
k₁^(j,ν′,z), k₁^(j,ν′,p) and k₁^(j,ν′,r). No label has the prefix tl5-hfaleph, and none of 𝔰_P′, 𝔓′, C_P′, 𝔎′, 𝔠^(β),
𝔠^(o), 𝔠^(v), 𝔠^(δ), 𝔠^(𝔷), β₁^≤, β₁^>, 𝔓^ℵ, ℳ^ℵ, a_C^ℵ, α_𝔄^(<), 𝔉^= or 𝔉^< occurs in chapter 87 (checked with Python).
The labels are ASCII, prefix tl5-hfaleph. Near-clashes a reader may flag, all local to a statement or a proof:
α_𝔄^(j,ν′,ℵ), with the Fraktur 𝔄 of the couplings beside ℵ; 𝔉, the map of a family in lem:tl5-hfaleph-level (c), beside
the field 𝔉 of eq:tl5-dn-field (87:3301); m′ there beside the proof-local m′_k and m′ of 87:4445, 4957, 9718 and 9971;
r, the number of rows, beside the section letter r and Schur's r_B of lem:tl5-hfz-words, which the lemma does not use;
L, the largest length of a row, beside L_g; a_C^ℵ beside the curvature component a_C (87:1383); 𝔠^(o) and 𝔠^(v) beside
the options o and the section letter v, which they do not index; and 𝔓′ and C_P′, primes as on 𝔨₂′ and 𝔷′.

**Both constraints.** Level four: the count by kinds enters 𝔎^ℵ only, so S_F and the closing (B_ℵ); 𝔎^D_ϱ and 𝔎^D₀ are
kept. Lemma A enters the numbers k₁ at both levels, so 𝔨_A, the first-order constants and every constant formed from
them, 𝔨_rec, the entries of 𝔰_*, C_P^v, 𝔎, 𝔎^ℵ and S_F among them; at N ≥ 6 it enters 𝔐_n^(m) and 𝔐_r^(m) too, so
C_(∞,μ)^(m), 𝔰_* and S_F. Unchanged: the recursion 𝒜^Ξ and ℳ′₀, the counts 𝔠^♮_n, 𝔠^D_n and 𝔠^(D,7)_n, the zeroth-order
constants, the products 𝔑^M_I and S_M's coefficients, the recovery at p except through k₁, the thresholds and 𝔰₁, the
weights, the forms and the rates.

1. Scoped first (notes/reports/SCOPE-L.md, §1.1, §1.2, §3 and §6 ranking (1) and (2); its sites in chapter 87 at
   928c49a5, which are the same lines at e7165d65, round 26's merge having appended after line 11,410). The draft
   follows SCOPE-L's recommendation, the count by kinds with S4′ first at level four and Lemma A at both levels, and its
   §3 plans, with these differences. Each in-place edit of SCOPE-L §3 is a statement of this section citing the one it
   sharpens; no earlier line is edited.
   - S4′. SCOPE-L §3 defines 𝔰_P′ and 𝔓′ and writes into eq:tl5-hfd-words (87:7324) 7^(n/2)((𝔠^♮_n − 𝔠^D_n − 𝔠^(β)_n) 𝔓′
     + 𝔠^(β)_n 𝔓) and 𝔠^(D,7)_n 𝔰_P′, with 𝔠^(β)_n "the first sum with its −1", and adds a sentence to each of the
     proofs of lem:tl5-hfs-products and lem:tl5-hfd-words. The draft states 𝔰_P′ and 𝔓′ in lem:tl5-hfaleph-kinds, the
     two sentences as its (a), and the split display as eq:tl5-hfaleph-words in its (c), with (d) the comparison with
     eq:tl5-hfd-words. Its 𝔠^(β)_n is smaller than the scope's: only the part of the first sum with k₂ ≥ N − 1 and k₄ =
     0, as (a) proves that Φ₁ is a second derivative only there, so 𝔠^(β)₃ = 1 and 𝔠^(β)₄ = 1 + 8μ^(1/2) λ^♮₁. The term
     H^(αβ) D̂_αD̂_βΨ_J, the +1 of the second inequality, is bounded with 𝔨_A 𝔰_P⁰ ≤ 𝔓′, so 𝔎^ℵ carries (𝔠^(o) + 1) 𝔎′.
     With S4′ alone (S2 not taken) the bound is the middle term of (d), (𝔠^♮ − 𝔠^D − 𝔠^(β)) 𝔓′ + 𝔠^(β) 𝔓, which is what
     the evaluator's S4′ run computes (§3). SCOPE-L cites the two proofs as 87:5774–5786 and 87:7339–7357; they are
     87:5774–5785 and 87:7330–7359, the monomials of type D at 87:7344–7356.
   - S2. SCOPE-L §3 splits "the second sum of 𝔠^(2♮)_n" by the orders of its two factors, the sum of 2𝔮̂; in
     eq:tl5-hfs-cn (87:5631–5633) that is the third sum, the second being the curvature sum 5 Σ⁵ λλΛ^R. The draft splits
     the third sum exactly, by the terms of β₁^♮(k₃) β₁^♮(k₄) − 1 (lem:tl5-hfaleph-kinds (b)): the products of two
     values, (β₁^♮ − 1)(β₁^♮ − 1), take 𝔨_B 𝔰_P⁰ with the curvature sum (𝔠^(v)); the products of D̂Ψ_K with a value Ψ_C
     take 𝔰_P⁰ when |C| ≤ |K| + 1 (𝔠^(δ), Φ₂ = D̂Ψ_K with the factor 1) and 𝔨_B 𝔰_P′ otherwise (𝔠^(𝔷), Φ₂ = Ψ_C with 𝔷 ≤
     𝔨_B), the tie going to D̂Ψ_K, as in the proof of lem:tl5-hfg-products a monomial of 𝔑^L_I has at most one high
     factor. SCOPE-L's "𝔷 kept on the curvature sum, the cubic sum and the part with Φ₂ = Ψ_C" is so: the curvature sum
     keeps 𝔨_B (with 𝔰_P⁰, its Φ₁ being a value), the cubic sum is in 𝔠^(o) with 𝔓′, and the part with Φ₂ = Ψ_C is
     𝔠^(𝔷).
   - The model. SCOPE-L priced S2 and S4′ together as a uniform cut of S_F by their deduced reach (× 0.641 / × 0.357):
     +0.068 / +0.277 at level four D_A, and +0.079 / +0.280 with Lemma A (its §6). The draft's count is run in the
     evaluator itself, kind by kind, with its own 𝔠^(β) (§3).
   - Lemma A. SCOPE-L §3 makes Lemma A one lemma beside lem:tl5-hfxi-couplings, the three family bounds in its form, and
     the same-level part of α_𝔄 in k₁ (87:4486–4487 and 87:5641) in l² over Z, "which needs ℳ′₀ defined with the
     Euclidean norm over Z (87:10025–10027)". The draft edits neither ℳ′₀ nor α_𝔄: it defines in lem:tl5-hfaleph-level
     ℳ^ℵ (the largest norm of the map v ↦ 𝔭²_((Z′)) · ℛ^V v on the Euclidean family, or any larger number), a_C^ℵ (the
     norm of the whole same-level map of a word C on the Euclidean family of jets) and α_𝔄^(j,ν′,ℵ); (a) gives a_C^ℵ ≤
     |C| ℳ^ℵ, ℳ^ℵ ≤ ℳ′₀ and ℳ^ℵ at most SCOPE-L's cs, the l² norm over Z; (b) proves that every use of the numbers k₁
     and 𝔐^(m) holds with α_𝔄^(j,ν′,ℵ), since the proofs bound the jets of one length through 𝒥_g or L_g, Euclidean
     norms over the words; and def:tl5-hfaleph-constants puts it into k₁^(j,ν′), k₁^(j,ν′,z), k₁^(j,ν′,p), k₁^(j,ν′,r),
     𝔐_n^(m) and 𝔐_r^(m). SCOPE-L lists the k₁ sites as 87:4486–4487 and 87:5641; the constants with index Λ use the
     forms with μ and ν′ (87:5641–5643, 6615–6619, 6822, 8501, 8282, 8594), and the forms of 87:4486 and 87:5309 are
     those of the first theorems, not changed. The three family bounds are one display, eq:tl5-hfaleph-family, with the
     counts m′ = 12 + |B|, 12 + b min(n, 7) and j min(n, 7) (SCOPE-L: 12, 7b, |B| or 14, its program 12 + (N − 3), 12 +
     7b and 14), the length L of the rows and their number r. The draft adds what the scope does not state: the last
     claim of (c), ‖𝔉‖ ≤ (r/2)^(1/2) α_𝔄^(j,μ,ℵ), row by row, so that the chapter's bounds of 𝔞_𝔄 by α_𝔄 (87:6667, 6909,
     7115, 10049–10053) hold with α_𝔄^ℵ; without it 𝔩₀ ≤ 43^(1/2) k₁^z (87:6667, 6682) would not follow for the new
     k₁^z. The recursion 𝒜^Ξ is unchanged, as the scope says; (a) splits its diagonal i ℳ′₀ off and puts i ℳ^ℵ in its
     place.
   - Not drafted, as directed: S1, the n rule, and a new construction of the recovery.
2. What is drafted.
   - lem:tl5-hfaleph-kinds: 𝔰_P′ and 𝔓′; β₁^≤ and β₁^>; 𝔠^(β)_n, the part of the first sum of 𝔠^(2♮)_n with k₂ ≥ N − 1
     and k₄ = 0; 𝔠^(o)_n, 𝔠^(v)_n, 𝔠^(δ)_n and 𝔠^(𝔷)_n (eq:tl5-hfaleph-counts); 𝔓^ℵ_n(ν′). (a) The quantity of Φ₁: a
     second derivative only in the monomials of 𝔠^(β)_n; the Φ₁ of type D in 𝔰_P′. (b) The counts are nonnegative and
     add up to 𝔠^♮_n(ν′) − 𝔠^D_n(ν′). (c) eq:tl5-hfaleph-words: eq:tl5-hfd-words with 𝔰_P′ on the type D part and 𝔓^ℵ_n
     (+ 𝔓′ for the term with H) on the rest. (d) 𝔓^ℵ_n ≤ 𝔠^(β)_n 𝔓 + (𝔠^♮_n − 𝔠^D_n − 𝔠^(β)_n) 𝔓′ ≤ (𝔠^♮_n − 𝔠^D_n) 𝔓,
     so the new right sides are at most the old.
   - lem:tl5-hfaleph-level: ℳ^ℵ, a_C^ℵ and α_𝔄^(j,ν′,ℵ) (eq:tl5-hfaleph-alpha). (a) The same-level map of C is ξ ↦ ±Σ_k
     𝔭²_((Z_k)) · ℛ^V((D_(Z(C∖k)))_Z); a_C^ℵ ≤ |C| ℳ^ℵ and ≤ Σ_(|J|=|C|) ‖𝔄_CJ‖; ℳ^ℵ ≤ ℳ′₀ and ≤ the l² bound;
     α_𝔄^(j,ν′,ℵ) ≤ α_𝔄^(j,ν′) and the bound through 𝒜^Ξ. (b) The bounds of the four numbers k₁ and, for N ≥ 6, the
     steps with 𝔐_n^(m) and 𝔐_r^(m) hold with α_𝔄^(j,ν′,ℵ). (c) The family bound eq:tl5-hfaleph-family, its counts for
     𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙), and the bound row by row with α_𝔄^(j,μ,ℵ).
   - def:tl5-hfaleph-constants: the constants with index ℵ, with α_𝔄^(j,ν′,ℵ) in the numbers k₁ and 𝔐^(m) and, at N = 4,
     C_P′, 𝔎′ and 𝔎^ℵ (eq:tl5-hfaleph-kd) in place of 𝔎^D; η_ℵ, A_ℵ, B_ℵ, Y_ℵ and 𝔰_*^ℵ (eq:tl5-hfaleph-constants).
   - thm:tl5-hfaleph4 (N = 4, route (𝔰), any choice of options, closing condition eq:tl5-hfaleph-closing4) and
     thm:tl5-hfaleph (N ≥ 6, either route and option, υ in [υ_Λ, 7], closing condition eq:tl5-hfaleph-closing), on round
     26's thm:tl5-hflambda4 and thm:tl5-hflambda with 𝔰₁ free as there; the proofs are round 26's with two changes, the
     couplings of one level and, at N = 4, the products in Steps 2 and 3 of the bootstrap.
   - rem:tl5-hfaleph-what: what the count by kinds and the Euclidean norm change, what is unchanged, and how
     lem:tl5-hfxi-theta carries over to thm:tl5-hfaleph4 and thm:tl5-hfaleph: with index ℵ in place of index Λ, Θ_Ω, U_Ω
     and the choice fixed; α_𝔄^(j,ν′,ℵ) and the counts by kind involve none of 𝔰₁, 𝔵^z, 𝔵^ψ and 𝔵^ψ_q; C_P′ takes no
     factor of absorption.
3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the evaluator's supremum over its grid points, at one of them, and
     each gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the
     optimum may move, so the gains are figures of these runs and not bounds of the theorems at other choices;
   - one μ: every run is at round 26's optimum μ for its case (10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ at both levels), the
     rest of the optimum chosen again by the rule; the other values of μ were not rerun, so the gains are those at these
     μ;
   - the runs are mine, one at a time at nice 19 with one thread: SCOPE-L's evaluator (scratchpad/scopel/levelL.py, md5
     4adf4f75; kept as scratchpad/pgrd27/levelL_4adf4f75.py), copied to scratchpad/pgrd27/levelM.py (md5 53d00325) by a
     generator whose every replacement is asserted (scratchpad/pgrd27/mkM.py), with P-GRD26's diagnostic block P10x
     inside a try, written only to the record, and two switches, both off by default: P27_S4 = 1 (S4′) and P27_S2 = 1
     (S2, the count by kinds); Lemma A is SCOPE-L's SL_SCH = 2 and SL_K1L2 = 1, unchanged. Settings are round 26's: at
     level four those of its records _LA (SH_ROT, SH_SM, SH_SMR, SH_YCOL and SH_YCON = 1, SH_CSTAR = 0.375, SK_YT = 1,
     SK_YP = 1, SK_X1 = 2, SK_JNT = 1), at level six those of _LU (SH_ROT = 1, SH_CSTAR = 0.375, SK_JNT = 1, SK_ULO =
     0.11181). Records scratchpad/pgrd27/levelV_s*_4_*_vq_dDK_M4.json (S4′), _M2 (S4′ and S2), _MA (S4′, S2 and A) and
     _LLA (A alone) at level four and levelV_s*_6_*_vq_dDK_LUA.json (A) at level six, with the records _LA and _LU of
     every switch off at seed 1 D_A, logged in scratchpad/pgrd27/runs.done with each run's peak memory (1,053–1,844 MB);
     the baselines are round 26's records, copied to scratchpad/pgrd27/p26/;
   - with every switch off levelM.py reproduces round 26's records to every printed digit: level four seed 1 D_A (record
     _LA) −20.1442, all 5,136 leaves of the record equal except the keys of the new diagnostics, and level six seed 1
     D_A (record _LU) −26.4984, all 4,151 leaves equal except those keys;
   - the evaluator's forms against the text's (deduced from levelM.py): with P27_S2 its counts are those of
     eq:tl5-hfaleph-counts formed with μ, 𝔠^(β) the part of the first sum with k₂ ≥ N − 1 and k₄ ≤ m_P = 0, and in place
     of 𝔎^D it forms 𝔎^ℵ of eq:tl5-hfaleph-kd with its own 𝔎, 𝔨_A, 𝔨_B and the entries C_P⁰ and C₁ of C_P^v; with P27_S4
     alone it forms the middle term of lem:tl5-hfaleph-kinds (d), the rest of the count with 𝔎′; 𝔎^D_ϱ and 𝔎^D₀ are
     round 26's; it asserts the identity of lem:tl5-hfaleph-kinds (b) at every point (above, the count, checked). With
     SL_K1L2 = 1 the part of the level of C of each α_𝔄 is |C| times the l² bound of ℳ^ℵ in lem:tl5-hfaleph-level (a)
     (the evaluator's diagonal of 𝒜^Ξ is j √7 times that bound, and it keeps 1/√7 of it), the levels below as in round
     26; with SL_SCH = 2 each family norm is the smaller of round 26's (r/2)^(1/2) α_𝔄, with round 26's α_𝔄, and the
     bound of eq:tl5-hfaleph-family with L = N − 1 (2 for 𝔙), m′ = 12 + (N − 3), 12 + 7b or 14 and r = 43n or 49, each
     at least the text's for its family;
   - the inputs: the present DZ1, DZ2, ZT and Gram 𝔷, as the coordinator directed, so that the gains compare like for
     like with SCOPE-L's model and round 26's records; DZ-FIX reports (notes/reports/DZ-FIX.md, 564c697e) that with its
     proved inputs the level-four figures loosen by +0.10 to +0.26 decades, and rounds 26 and 27 with those inputs are
     to be evaluated separately;
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; baselines round 26's figures: level four −20.1442 /
     −19.0710 / −27.0235 / −23.9093, level six −26.4984 / −24.3817 / −35.6698 / −30.9507.

   - Level four, thm:tl5-hfaleph4 (route (𝔰)), S4′, S2 and A on round 26's settings, a choice admissible in products
     (records _MA): −20.044 / −18.732 / −27.001 / −23.900, gains **+0.100 / +0.339 / +0.022 / +0.009** (+0.1003 /
     +0.3389 / +0.0224 / +0.0094).
   - Level four D_A, lever by lever, the optimum chosen again in each run: S4′ alone (_M4) −20.0845 / −18.9196, gains
     +0.0597 / +0.1514; S4′ and S2 (_M2) −20.0453 / −18.7332, +0.0989 / +0.3378; with A (_MA) +0.1003 / +0.3389, A
     adding +0.0014 / +0.0011 to the count; A alone (_LLA) −20.1241 / −19.0671, +0.0201 / +0.0039, SCOPE-L's Lemma A
     figures to the printed digits. 𝔎^D at the peak (the largest ratio over the points, log₁₀ new/old at the x of 𝔎^D)
     falls by 0.246 / 0.258 with S4′ and by 0.394 / 0.717 with S2 as well (medians 0.001 / 0.002 and 0.062 / 0.140:
     C_P^v is led by 𝔨_rec, which S4′ removes, only near the peak of S_F, and the factors of the value kinds act
     everywhere); log₁₀ S_F falls 14.309 → 14.166 → 14.116 and 13.316 → 13.097 → 12.778 at the moved optima.
   - Against SCOPE-L's model: it priced the count as +0.068 / +0.277, and +0.079 / +0.280 with Lemma A, as a uniform cut
     of S_F (× 0.641 / × 0.357); counted, the count gives +0.099 / +0.338, and +0.100 / +0.339 with A, more than the
     model by 0.031 / 0.061 and 0.021 / 0.059. Deduced reasons: 𝔠^(β) is only the part of the first sum with k₂ ≥ N − 1
     and k₄ = 0, about 2 % of the count of the monomials not of type D, where the scope's reach took the whole first sum
     (17 / 38 of its 285 / 1,157) as needing 𝔨_rec; the value kinds take 𝔨_B 𝔰_P⁰, 𝔰_P⁰ or 𝔨_B 𝔰_P′, each at most 𝔓′,
     and 𝔰_P⁰ below 𝔓′ by the factor max(𝔨_A, 𝔨_B) at least, which the model did not count; and the count acts point by
     point where the model cut S_F by one factor, so the optimum moves to where 𝔎^D was largest. With Lemma A on the
     count the closing binds in both seeds, so A, which acts mostly through 𝔨_rec and 𝔰_*, adds +0.001 where alone it
     gives +0.020 / +0.004.
   - What binds at level four D_A after the round: the closing in both seeds, 𝔰_* 0.044 / 0.065 decades away (round 26:
     𝔰_* at seed 1 with the closing 0.012 away, the closing at seed 2 with 𝔰_* 0.022 away). log₁₀ S_F falls 14.309 →
     14.116 and 13.316 → 12.778 and log₁₀ S_M moves 13.960 → 14.006 and 12.752 → 12.773 at the moved optimum, so S_F and
     S_M are now level, S_F the larger by 0.110 / 0.005, and the sum falls 14.469 → 14.365 and 13.421 → 13.077. The
     optimum moves (seed 1: the grid level x of 𝔵^z 0.14 → 0.2, ϑ₁ 0.00187 → 0.00561, ϑ₂ 0.01 → 0.03, 𝔰₁ 7.50 × 10⁻⁵ →
     1.16 × 10⁻⁴, θ 0.6875, 𝔰_♭ 3 × 10⁻⁴ and the split 0.99 kept; seed 2: x 0.12 → 0.3, ϑ₁ 0.000561 → 0.00187, ϑ₂ 0.003
     → 0.01, 𝔰₁ 2.25 × 10⁻⁵ → 5.85 × 10⁻⁵, θ 0.75, 𝔰_♭ 10⁻⁴ and the split 0.99 kept). 𝔨_rec leads 𝔰_*'s supremum, by
     0.049 / 0.175 over C_P⁰ (round 26: 0.064 / 0.166); the entries rise with the moved x (C_P⁰ 13.038 → 13.122, C₁
     12.867 → 12.944, 𝔨_rec 13.102 → 13.171; 11.198 → 11.313, 11.124 → 11.243, 11.364 → 11.487). The figure of ϱ falls
     from −19.772 / −18.545 to −19.894 / −18.720 at the moved optimum, so f is the stricter by 0.150 / 0.012 (round 26:
     0.372 / 0.526): at seed 2 D_A the target of ϱ is 0.012 decade from binding.
   - The family norms with Lemma A (the evaluator's 𝔞_𝔄 against round 26's, log₁₀, median / largest over the points, at
     the optimum μ): 𝔞_𝔄(B) −0.200 / 0.000 and −0.107 / 0.000, 𝔞_𝔄(𝔚) with 7 words −0.219 / 0.000 and −0.116 / 0.000,
     𝔞_𝔄(𝔙₂) −0.195 / 0.000 and −0.106 / 0.000; the largest ratio is 1 where round 26's bound is the smaller and is
     kept.
   - Level four D*: 𝔰_* binds in both, as in round 26, and the gain is Lemma A's alone: with the count and A (_MA) and
     with A alone (_LLA) the figures are the same to every printed digit, −27.0011 / −23.8999, gains +0.0224 / +0.0094,
     SCOPE-L's Lemma A figures (−27.0011 / −23.8999). 𝔨_rec leads 𝔰_*'s supremum, by 0.285 / 0.338 over C₁. At seed 1
     the optimum is round 26's, and A lowers 𝔨_rec by 0.022 (log₁₀ 20.401 → 20.379) with C₁ (20.104 → 20.093); at seed 2
     the optimum moves (x 0.8 → 0.45, θ 0.8125 → 0.875, the split 0.95 → 0.9), with the entries at the new x (𝔨_rec
     16.462, C₁ 16.124, C_P⁰ 16.069), and the figure of ϱ, −23.897, is now 0.003 above f (round 26: 0.039), so at seed 2
     D* the target of ϱ is about to bind. The count lowers S_F by 0.526 / 0.706 (log₁₀ 20.488 → 19.962 and 17.333 →
     16.627; with A alone 20.465 / 17.308) and moves only the closing, now 0.621 / 0.944 decades away (0.205 / 0.353
     with A alone; round 26: 0.207 / 0.362); 𝔎^ℵ against 𝔎^D at most −0.705 / −1.027 (medians −0.081 / −0.165), the
     count of the curvature and value kind 𝔠^(v)₄ being larger in D* (medians 73.89 / 47.87, against 15.26 / 9.16 in
     D_A).
   - Level six, thm:tl5-hfaleph (Lemma A; the count acts only at N = 4), on round 26's settings (records _LUA): −26.474
     / −24.376 / −35.631 / −30.934, gains **+0.024 / +0.006 / +0.039 / +0.016** (+0.0239 / +0.0061 / +0.0392 / +0.0162).
     𝔰_* binds in all four, as in round 26, the closing 2.849 / 2.173 / 5.253 / 4.517 decades away (round 26: 2.853 /
     2.174 / 5.259 / 4.518), and the optimum is round 26's in all four. The recovery entry 𝔐^(2) leads 𝔰_*'s supremum,
     and Lemma A lowers it itself: log₁₀ 20.323 → 20.299, 17.752 → 17.746, 27.501 → 27.462 and 23.571 → 23.555, its lead
     now 0.114 / 0.236 over C_P⁰ in D_A and 0.286 / 0.351 over C₁ in D* (round 26: 0.138 / 0.242 / 0.308 / 0.359); C₁
     falls 20.065 → 20.048, 17.484 → 17.481, 27.193 → 27.176 and 23.212 → 23.204, C_P⁰ is unchanged, and log₁₀ S_F falls
     17.126 → 17.106, 15.696 → 15.690, 23.361 → 23.329 and 19.421 → 19.405. The family norms with A (median, log₁₀
     new/old): 𝔞_𝔄(B) −0.202 / −0.106 / −0.478 / −0.331, and 𝔞_𝔄(𝔚) with 7, 49 and 343 words −0.219 to −0.229, −0.114 to
     −0.118, −0.538 to −0.578 and −0.364 to −0.385, the largest ratio 1 in every case. Against SCOPE-L: its model is
     +0.024 / +0.006 / +0.039 / +0.016, which it measured as +0.0236 / +0.0057 / +0.0392 / +0.0162 on its own base; in
     D* that base is round 26's figure and its figures are reproduced to the printed digits (−35.6306 / −30.9344); in
     D_A its base lacked SK_ULO (and SK_JNT at seed 2, item 4), and on round 26's settings the gains are +0.0239 /
     +0.0061.
   - The targets at level four (the evaluator's convention, one tenth is the figure minus 1), in the order (1, D_A), (2,
     D_A), (1, D*), (2, D*), at the optimum of each run: f/10 −21.044 / −19.732 / −28.001 / −24.900, ϱ/10 −20.894 /
     −19.720 / −27.833 / −24.897; round 26: f/10 −21.144 / −20.071 / −28.024 / −24.909, ϱ/10 −20.772 / −19.545 / −27.855
     / −24.871.
   - What binds after the round, and what would pay next (deduced from these runs, at their optimum μ):
     - level four D_A: the closing binds, 𝔰_* 0.044 / 0.065 decades away, S_F and S_M level; a smaller S_F + S_M pays at
       most that much at the present optimum before 𝔰_* binds through 𝔨_rec, and at seed 2 the target of ϱ is 0.012
       decade away. With the optimum free the ceiling of every lever on S_F is SCOPE-L's −19.768 / −18.519 (S_F → 0,
       without A, its record _LF0), 0.276 / 0.214 above this round; of SCOPE-L's levers only S1, the products over the
       words for every monomial, approaches it, and the count by kinds is re-based on it (Placement, item 5);
     - level four D*: 𝔰_* binds through 𝔨_rec, 0.285 / 0.338 over C₁, and the closing is 0.621 / 0.944 away, so the
       count has no further use there; a lower 𝔨_rec, that is a new construction of the recovery, pays up to about its
       lead (SCOPE-L's ceiling from round 26's base: +0.2975 computed, +0.347 deduced), and at seed 2 the target of ϱ is
       0.003 away at the present optimum;
     - level six: 𝔰_* binds through 𝔐^(2) in all four, the closing 2.2 to 5.3 decades away; 𝔐^(2) leads by 0.114 / 0.236
       over C_P⁰ and by 0.286 / 0.351 over C₁, and it is built on the level-four C₁ (SCOPE-L §2.3), so the next gain is
       a lower 𝔐^(2), through the recovery at level six or through C₁; the count by kinds does not reach it;
     - so after this round the recovery entry binds in every case but level four D_A, where the closing binds with 𝔰_*
       within 0.07 decade (and at seed 2 the target of ϱ within 0.012); Lemma A has taken the part of the couplings on
       the words of one length, and what is left of α_𝔄 is its part on the shorter words, unchanged.
4. Found on the way, not drafted (what would be needed).
   - The monomials with two high factors. The counts of eq:tl5-hfaleph-counts, like 𝔠^♮_n − 𝔠^D_n before them, count
     every monomial of the second expansion, those with two high factors among them, which belong to 𝔑^M_I and not to
     𝔑^L_I: at N = 4, for instance, the monomial of the first sum with k = (0, 3, 0, 1), Ψ_(I₂) with |I₂| = 3 against
     the term D̂²Ψ_(I₄) with |I₄| = 1, both of order 3. These fall in 𝔠^(o) with 𝔓′; the bound of 𝔑^L_I does not need
     them, and counting them only enlarges it, so lem:tl5-hfaleph-kinds (c) holds as stated. A count over 𝔑^L_I alone
     would lower 𝔠^(o)_n at n = 4; not priced.
   - The per-row bound of the families is not taken. With SL_SCH = 2 the evaluator takes for each family norm the
     smaller of round 26's (r/2)^(1/2) α_𝔄, with round 26's α_𝔄, and eq:tl5-hfaleph-family; the last claim of
     lem:tl5-hfaleph-level (c) allows (r/2)^(1/2) α_𝔄^(j,μ,ℵ) as well, which is below the first. Where round 26's bound
     is the smaller (the largest ratio of the family norms is 1 in every run, §3) the text gives less than the evaluator
     takes. Not priced; it acts only where eq:tl5-hfaleph-family is not the smaller.
   - The evaluator's 𝔩₀. Its 𝔩₀ of lem:tl5-hfz-words (a) is formed with k₁^z in its new form and with ((43/2)^(1/2) − 1)
     times round 26's α_𝔄 in place of α_𝔄^ℵ, which is at least the text's 𝔩₀ formed with α_𝔄^ℵ, so it errs upward; in
     these runs it is formed only beside the route the evaluator takes for C₁ (G0M_P = 1), and enters no figure (deduced
     from levelM.py). Recorded, not changed.
   - The inputs. The runs use the evaluator's present DZ1, DZ2, ZT and Gram 𝔷, as the coordinator directed, not DZ-FIX's
     proved inputs (564c697e). The text does not depend on them; the figures of §3 do, S_F through 𝔨_B = max(𝔷, 𝔤₁) and
     the kinds 𝔠^(v), 𝔠^(𝔷) that keep 𝔨_B among them, and DZ-FIX reports that its inputs loosen the level-four figures
     by +0.10 to +0.26 decades, driven by DZ2. The combination is to be evaluated separately.
   - Two settings of SCOPE-L's runs differ from round 26's. Its level-six runs of Lemma A lacked SK_ULO = 0.11181 (and
     SK_JNT = 1 at seed 2 D_A), and its level-four D* runs of Lemma A carried SK_THC = 1, so its level-six D_A figures
     are not like for like with round 26's records; the runs here use round 26's settings exactly, with SL_SCH = 2 and
     SL_K1L2 = 1 added (records _LUA and _LLA). At level four D_A and D* and at level six D*, where SCOPE-L's settings
     agree with round 26's in what acts (U adds nothing in D*), its figures are reproduced to the printed digits (§3).
   - SCOPE-L's citations. Its plan cites the proofs of lem:tl5-hfs-products and lem:tl5-hfd-words as 87:5774–5786 and
     87:7339–7357 (they are 87:5774–5785 and 87:7330–7359), calls the sum of 2𝔮̂ "the second sum" (it is the third of
     eq:tl5-hfs-cn) and places the k₁ sites at 87:4486–4487 and 87:5641 (the constants with index Λ use 87:5641–5643,
     6615–6619, 6822 and 8501); none changes a plan.
