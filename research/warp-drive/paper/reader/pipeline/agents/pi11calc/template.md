### The roots of L̂_b(0) that come from □^C, and the parameter exponents (proof file P-I11)

This file repairs the parameter exponents of [[ch:s22]]. The proof of [[lem:iii-i11-2-1]] listed, below the real part
3, only the root 2 among the indicial roots of L̂_b(0) that the zero energy solves meet. The list of
[[prop:iii-f1-2-3]] contains after its semicolons also the roots ι^C_(·,+) − 1 that come from □^C; they have real part
above 1, at every γ_C ≥ 10⁶ at least four of them lie in (1, 2), they enter û_0 with coefficients that are not zero in
general, and their u-exponents μ + 1 are not in the set Λ of [[def:iii-i10-1-1]] as it stands (notes/reports/V-I11.md,
confirmed in notes/reviews/R-V-I11.md). The change adds the generator 1 + 𝒵 to Λ, 𝒵 the set of the indicial roots of
L̂_b(0) with 0 < Re < 3, adds [[lem:s22-c-roots]], which locates four of these roots, and rewrites the sentences that
used the omitted roots. Section 3 (the placement) is chapter text; the other sections are notes for merging and are not
chapter text. Section 4 gives, for every site of Λ, Λ_*, ℰ_par, 𝒩, ℰ_♯, E′ and the Λ-valued claim, the reason why the
statement there holds after the change, and the complete argument for each result that the error reached.

Every old text below is copied from the chapters at HEAD {{HEAD}} (chapters 40–44, 46, 60, 62, 63, 65 and 71 are the
same at dff79ca7) and occurs exactly once, as whole lines. Line numbers are those of HEAD and serve only to find the
place. No two items overlap. Item 6a and the hypothesis of item 7 on q′ come from the reading notes/reviews/R-P-I11.md
(its m1), as do the texts of items 4 and 6 (its n1, n2).

#### 1. The change, and where it departs from the drafts of V-I11 §4

*The generator.* 𝒵 := {μ an indicial root of L̂_b(0) at ∂X : 0 < Re μ < 3}, and Λ gains the generator 1 + 𝒵 (item 1).
By [[prop:iii-f1-2-3]] (a) and its list (the proof of item 7), 𝒵 consists of the root 2 of type s0 and the roots
ι^C_(·,+) − 1 with real part below 3 at the types s0, s1, sl and vl, l ≥ 2. The real part 3 is the bound of every zero
energy solve: [[lem:iii-i11-2-1]] has q′ ≤ 5, so the roots it meets have real part in (q − 2, q′ − 2) ⊂ (0, 3). Taking
all of (0, 3), and not only the roots met at level 0 (real part below 2 + ε_+ − ε), keeps Λ independent of ε_+, as (G⁺)
and (Ex1) need: they decrease ε_+ after Λ is fixed.

*The texts.* Items 1–10 and 6a are in [[ch:s22]], items 11–13 in [[ch:s23]] and [[ch:s24]]. They follow V-I11 §4.1–§4.9,
corrected and completed as follows.

1. §4.6, the logarithmic count. The draft kept "each either a generator's or a column exponent's (at most k̄_0 …)". The
   generators 1 + 𝒵 are not bounded by k̄_0 (k̄_0 bounds ℰ⁰_src ∪ ℰ_++ ∪ 𝒢 ∪ (2 + ℰ_col) only); their orders enter as
   raises. Item 6 says so, including where nothing else contributes at λ (the order is then at most the multiplicity
   of the root less 1, so below l_*).
2. §4.7, the statement of [[lem:iii-i11-2-1]]. The draft's last clause "in u-exponents at level j these are Λ-valued"
   needs the forcing's u-exponents in Λ; item 7 states the condition and names the u-exponents of the three parts of
   E′. Its last sentence still records the Λ-valuedness, which the proof of [[lem:iii-j1-1-1]] cites ("the last
   sentence of that lemma").
3. §4.7, the proof. The draft's sentence "a root met raises the logarithmic order at its exponent by at most l_*" is
   dropped: the extended union of a root with the forcing at the same exponent raises by up to l_* + 1, and the count
   belongs to [[lem:iii-i10-1-2]] (c). The list of the other entries now gives the bounds of each.
4. §4.7, [[lem:s22-c-roots]]. The draft assumed (C1) and cited [[prop:is-mult]] of [[ch:explicit-constants]] for the
   polynomials. Item 7 derives (C1) from [[lem:iv4-1-3]] (a) at γ_C ≥ 10⁶, cites [[lem:iv4-1-3]] and its proof for the
   polynomials (so that [[ch:s22]] does not rest on the chapter that another writer is revising), assumes z_Υ ∈ (0, ½],
   which [[prop:iii-f1-2-3]] needs, makes the bound for P_1(5/2) explicit, and gives the count that identifies the two
   real roots of P̃_1 with ι^C_(s1,+,1), ι^C_(s1,+,2) through [[prop:s14-scalar-every-h]]. The only citation of
   [[ch:explicit-constants]] left is [[lem:ec-lb-ind]] for the root ι₂; its proof uses only [[ch:s14]] and
   [[ch:s15]].
5. §4.9, Step 6. The draft's parenthesis said that the s1 towers of the roots met at level 0 are treated at level 2,
   at α_0 = μ with rate μ ∈ (1, 2). A root with Re μ < 1 + η_1 is treated at level 1 (as the tower at α_0 = μ + 1), and
   a root with Re μ ∈ (2, 2 + ε_+ − ε) gives a tower of rate above α − 2, the root 2 giving the boost row (s1, 3, ·).
   Item 9 covers both. The sentence is needed, not optional: it is the point where Step 6 met the false claim.
6. Four changes the drafts do not have. (a) Item 10: the proof of [[lem:iii-i12-2-3]] (a) says "p_1 ∈ 𝒜^(2−) (the next
   roots are at least 2)"; the roots ι^C_(·,+) − 1 in (1, 2) make the parenthesis false, and the proof needs only
   p_1 ∈ 𝒜¹. (b) Item 12: the proof of [[prop:iii-j3-4-3]] excluded a root of real part 2 + ε_+ or 1 + ε_+ only for
   roots with |μ| ≤ 50; [[eq:iii-f1-2-2]] says nothing about the others. With the repaired Λ, (Ex1) excludes every
   such root. (c) Items 11–13: [[lem:iii-i11-2-1]] names its orders q, q′ and now calls the roots μ; the proofs of
   [[lem:iii-j1-1-1]] and [[prop:iii-j3-4-3]] still called the orders μ, μ′. (d) Items 6a and 7: the proof of
   [[lem:iii-i11-2-1]] expands up to q′ − 2 by [[lem:iii-a-1-4]], which assumes that q′ − 2 is not the real part of a
   root. The old statement allowed every q′ ∈ (q, 5] and is false at q′ = 4 and 5, where q′ − 2 is the root 2, resp. 3
   (R-P-I11 m1), values used nowhere; and its sentence "below the real part 3 the only such root is 2" made the orders
   q′ − 2 = 2 + ε_+ − ε and 1 + ε_+ − ε of the levels 0 and 1 look safe, while [[eq:iii-f1-2-2]] keeps only the roots
   with |μ| ≤ 50 off them. Item 7 states the hypothesis, and its proof says where it is used; item 6a puts the ε at which
   it fails at the levels 0 and 1 into the finite set that [[sec:iii-i11-1]] excludes. [[def:iii-i13-1-1]] (c) takes ε
   off a finite set "as there", and [[def:uc-choice]] with the conditions that [[sec:iii-i11-1]] places on it, so both
   inherit the exclusion; at the levels 2 and 3, q′ − 2 ∈ (0, 1), and in [[ch:s24]] items 12 and 13 verify it at ε = 0.
7. §4.1–§4.5 and §4.8 are kept, rewrapped; §4.2 says "consists of" for 𝒵 (proved in item 7) and adds that 𝒵 does not
   depend on the class 𝒳 or on ℰ^C_I, which [[lem:iii-i10-1-2]] (b), [[rem:half-class-changes]] and
   [[prop:own-same-index-sets]] use.

#### 2. The enlarged Λ: finiteness, conjugation, independence, and the conditions that quantify over it

(i) *𝒵 is finite.* The indicial family of L̂_b(0) at ∂X has the form of [[lem:iii-f1-2-4]] (each matrix is −ι² Id
plus lower powers of ι, [[sec:iii-f1-2]]). That lemma, with the strip |Re ι| ≤ 3, makes it invertible on W_π for all
but finitely many irreducible π, and on each of these finitely many W_π its determinant is a polynomial of degree
2 dim W_π with leading coefficient ±1; so the strip contains finitely many roots. Hence 1 + 𝒵 is finite, and with
[[lem:iii-i10-1-2]] (a) (item 4) Λ ∩ {Re ≤ R} is finite for every R.

(ii) *Conjugation.* L_b is real, so the indicial family satisfies N(ῑ) = conj N(ι), and 𝒵 is closed under conjugation.
Λ is defined as the smallest set closed under conjugation that contains its generators, so nothing changes there.

(iii) *Independence.* 𝒵 is determined by the indicial roots of L̂_b(0), that is by the parameters of [[sec:iii-f1-1]]
(γ_Υ, e_Υ, z_Υ and v_C, e_C, γ_C), which [[thm:vi-c-2-1]] fixes in its steps (1)–(2); it does not depend on b ((P2) of
[[lem:iii-i15-1-1]]), on ε_K, ε_+, η_1, η_2, α, ε, on the class 𝒳 (ℰ_+, a_+, a_K) or on the data class (ℰ_0, ℓ_0,
ℓ_I and ℰ^C_I). So Λ is fixed, as before, once ℰ^C_I is fixed in step (3) of [[thm:vi-c-2-1]], before the constants of
step (4); and Λ, ℰ_par, 𝒩, ℰ_♯ and ℰ^♮ do not depend on b ([[sec:s22-setting]], item (iii) of the proof of
[[thm:iii-i15-3-1]]).

(iv) *Below 2 nothing moves.* Re μ > 1 for μ ∈ 𝒵 ([[prop:iii-f1-2-3]] (a)), so every element of Λ that involves
1 + 𝒵 has real part above 2. Hence Λ ∩ {Re ≤ 2}, π_1ℳ = Λ ∩ {Re < 2}, ℰ_♯ ∩ {Re ≤ 2}, ℳ_rot, 𝒩_ι, the motions
ℳ_(α′), the rows with Re λ ≤ 2 and ℰ⁰_src (whose row part is ℰ_rows ∩ {Re < 2}) are the same sets, and so are 𝒴⁰(β),
𝒴^♮(β) below the real part 2 and every admissibility condition of [[sec:iii-i8-1]] (levels below 3).

(v) *(G).* Λ ∩ {2 < Re ≤ 4} is finite, so δ_G := min({Re λ − 2 : λ ∈ Λ, 2 < Re λ ≤ 3} ∪ {Re λ − 3 : λ ∈ Λ,
3 < Re λ ≤ 4}) is positive, and the first two windows of (G) miss Λ for ε_K < δ_G. The third window: if
Re(λ + d_c) ∈ (2, 2 + ε_K] with λ ∈ Λ and d_c ∈ {d_c0, d_c1}, then Re λ ≤ 2 + ε_K − d_c < 2 once d_c > ε_K, and
λ ∈ π_1ℳ, a set that does not move by (iv); and d_c > ε_K follows from (G) at λ = 2 as before. So
[[def:iii-i10-1-3]] keeps its sentence "This is possible by [[lem:iii-i10-1-2]] (a), as Λ does not depend on ε_K", and
ε_K < ε_Υ is unaffected. The only integer in 𝒵 is 2 (the integer entries of the list below 3), and 1 + 2 = 3; a
root μ ∈ 𝒵 with |μ| ≤ 50 other than 2 has d(Re μ, ℤ) ≥ ε_ind > ε_K ([[eq:iii-f1-2-2]]), so 1 + μ meets neither of the
first two windows; the roots with |μ| > 50, which [[eq:iii-f1-2-2]] does not control, are finitely many in the strip
and are covered by δ_G.

(vi) *The admissible α* ([[def:iii-i10-1-3]]). The exclusions over λ_0 ∈ Λ with Re λ_0 < 2 are unchanged by (iv). The
exclusion set of [[sec:iii-i11-1]] asks the conditions [[eq:iii-g4-4-2]] of [[prop:iii-g4-4-4]] at the finitely many
α_0 treated at levels 1 and 2 (their u-exponents lie in Λ ∩ {Re < 3 + η_2}, finite) and of [[prop:iii-g4-5-1]] at level
3. At every α_0 treated the conditions other than the root condition hold, whatever α_0 is: at level 1,
Re α_0 ∈ [2, 2 + η_1) ⊂ (1, 2 + ε_ind) and ℓ_zf = α − 2 − ε ∈ (2, 2 + ε_K), so ℓ_zf − Re α_0 + 2 > 2 − η_1 > 0,
ℓ_zf − min(Re α_0 − 2, 0) = ℓ_zf < 3 and ℓ_zf ∉ ℕ₀; at level 2, Re α_0 ∈ [1 + η_1, 2 + η_2) ⊂ (1, 2 + ε_ind) and
ℓ_zf = α − 3 − ε ∈ (1, 1 + ε_K), so ℓ_zf − Re α_0 + 2 > 1 − η_2 > 0, ℓ_zf − min(Re α_0 − 2, 0) < 2 + ε_K − η_1 < 3 and
ℓ_zf ∉ ℕ₀. The root condition ℓ_zf − Re α_0 + 2 ≠ −μ excludes, for each of the finitely many α_0, the finitely many ε′
at which it fails (it can fail only for a real root μ ∈ (−3, 0); these are finitely many by (f) of
[[prop:iii-f1-2-3]]). So the exclusion set stays finite
and the admissible α stay dense in (4 + ε_K − ε′_0, 4 + ε_K]. No condition on d(Re α_0, ℤ) enters, so the roots of 𝒵
with |μ| > 50 need none.

(vii) *η_1, η_2, δ_+.* [[sec:iii-i11-1]] takes η_1 < η_2 in (ε_K, ε_+), η_1 < ε_g, with no element of Λ of real part
2 + η_1 or 3 + η_2: finitely many values are excluded, by (i). [[sec:iii-i12-1]] then takes η_2 ∈ (ε_+ − δ_+, ε_+)
off that finite set. The ε of [[sec:iii-i11-1]] avoids, besides its finite set, the ε at which 2 + ε_+ − ε or
1 + ε_+ − ε is the real part of an indicial root of L̂_b(0) (item 6a): finitely many, as the roots in the strip
|Re ι| ≤ 3 are, by (i).

(viii) *(G⁺) and (Ex1).* ε_+ < min{Re λ − 3 : λ ∈ Λ, 3 < Re λ ≤ 4}, a positive number by (i), independent of ε_+ by
(iii); [[def:iii-j-g-plus]]'s "Λ does not depend on the constants" and [[def:iii-j3-1-3]]'s "a smallness condition"
hold as written. The roots in 𝒵 with real part in (2, 3) (for instance the vector type roots ι^C_(vl,+) − 1) give
elements 1 + μ of Λ in (3, 4) and so enter this minimum.

(ix) *(A_J), (Ex2)–(Ex4), (A_K).* (A_J) quantifies over λ₀ ∈ Λ with Re λ₀ < 3 + ε_+, a finite set by (i); each λ₀
excludes the α with α − Re λ₀ ∈ {−Re μ} ∪ Re π_1ℰ_K, a discrete set; so the admissible α meeting (A_J) stay dense
([[def:iii-j-a-j]]). (Ex3)–(Ex4) and (A_K) exclude finitely many α or ε_K, as [[lem:iii-j3-1-4]] says: its proof uses
"Λ and the tf-exponents α_0 of levels 1–2, Λ-valued below 3 and finitely many", which (i) and F1 of Section 4 give.

(x) *The admissible levels* ([[def:iii-i13-1-1]]). The real parts of the rates of the triples (τ, λ, k), λ ∈ Λ, form a
discrete set by (i); (a)–(c) exclude finitely many β in every bounded interval; the levels stay dense; β ≠ 4 by (a);
every admissible α ≥ 3 of [[def:iii-i10-1-3]] is admissible there, by (G) as written (a rate in
(2 + ε_K − ε′_0, 2 + ε_K] would be Re λ − 1, Re λ or Re λ + d_c in that interval, against the three windows).

(xi) *The numbers of [[def:iii-i10-1-1]].* η_0 and J_* do not change (the increments do not). l_* bounds, at real part
at most 5, the multiplicities of the indicial roots of L̂_b(0), which includes the roots of 𝒵. k̄_0 bounds
ℰ⁰_src ∪ ℰ_++ ∪ 𝒢 ∪ (2 + ℰ_col) below 2λ_♯, sets that do not involve 𝒵. n(λ) and k̄(λ) are those of the enlarged Λ.

(xii) *The class.* (H3) for the new rows, (λ, k) + ℱ ⊂ ℰ_+, and ℰ_+ ⊃ (ℰ_♯ ∪ ℰ^♮) ∩ {Re < 3 + ε_+} of
[[sec:iii-i14-1]] are conditions on ℰ_+ alone, imposed with (H1), by [[lem:iii-i10-1-2]] (b) (item 5); the least
ℰ_src of [[eq:iii-i9-1-3]] and 𝒴_1(α), 𝒴_2(α) grow with ℰ_rows, while 𝒴⁰(α) does not change, by (iv).

{{PLACEMENT}}

#### 4. Why every statement holds after the change

The proofs in the chapters use the omitted roots through four facts, which the change makes true.

*F1 ([[lem:iii-i10-1-2]] (c)).* In the constructions of [[sec:iii-i10-3]] and [[sec:iii-i11-3]], applied to sources in
𝒴⁰(α) (and, by [[lem:iii-i13-1-3]] (b), in 𝒴^♮(β)), every exponent (λ, k) produced with 2 ≤ Re λ ≤ 3 + ε_+ has λ ∈ Λ
and k ≤ k̄(λ). Proof: the operations are those of (c) (item 3). Each operation other than the indicial roots maps Λ into
Λ, as before. The zero energy solve of level j ([[lem:iii-i11-2-1]] with q_j − 2 ∈ (0, 1) and q′ − 2 at most
2 + ε_+ − ε, not the real part of a root: by item 6a at the levels 0 and 1, and as q′ − 2 ∈ (0, 1) at the levels 2 and
3) meets roots with real part in (q_j − 2, q′ − 2) ⊂ (0, 3), which lie in 𝒵 and give the u-exponents
μ + j + 1 ∈ (1 + 𝒵) + j ⊂ Λ. Concretely: level 0 (window (1 − ε, 2 + ε_+ − ε)) meets the root 2 and the roots
ι^C_(·,+) − 1 with real part below 2 + ε_+ − ε, among them the four of [[lem:s22-c-roots]]; level 1 (window
(η_1, 1 + ε_+ − ε)) meets only roots with real part in (1, 1 + ε_+ − ε), which by [[eq:iii-f1-2-2]] and ε_+ < ε_ind
have |μ| > 50, and which give μ + 2 = (1 + μ) + 1 ∈ Λ; levels 2 and 3 (windows in (0, 1)) meet none
([[prop:iii-f1-2-3]] (a)). The ℕ₀-shifts of [[lem:iii-a-1-4]] add (1, 0). The logarithmic orders: item 6, the
induction on n(λ) with the roots counted among the raises at their exponents, at most J_* per exponent as the text
counts (a root met belongs to one Taylor level).

*F2 ([[lem:iii-i11-2-1]]).* The u-exponents of E′ are Λ-valued when those of the forcing are (item 7).

*F3 (Step 6 of the proof of [[prop:iii-i11-3-1]]).* Let μ ∈ 𝒵 be met at level 0. Step 1 and [[lem:iii-i11-2-2]] give
g_1 the tf-exponent μ + 1 (from E′ + 1). If Re μ < 1 + η_1, level 1 treats it by [[prop:iii-g4-4-4]] at α_0 = μ + 1
(Section 2 (vi): its hypotheses hold), and the s1 tower there has the rate α_0 − 1 = μ and the u-exponent 1 + μ. If
Re μ ≥ 1 + η_1, the zero energy solve of level 1 gives û_1 the exponent μ − 1 and [[lem:iii-i11-2-2]] gives g_2 the
tf-exponent μ (from E − 1 and E′ + 1); level 2 treats it if Re μ < 2 + η_2, and its s1 tower has the rate α_0 = μ and
the u-exponent α_0 + 1 = 1 + μ. In both cases 1 + μ ∈ 1 + 𝒵 ⊂ Λ, 2 < Re(1 + μ), and the logarithmic order k of the
tower is at most k̄(1 + μ) by F1. By (G), Re(1 + μ) ∉ (3, 3 + ε_K], so the rate Re μ is below α − 2 exactly when
Re(1 + μ) ≤ 3; then (1 + μ, k) ∈ ℰ_par ([[eq:iii-i10-1-2]]: λ = 1 + μ ∈ Λ, 2 ≤ Re λ ≤ 3, k ≤ k̄(λ)), the row
ν = (s1, 1 + μ, k) has Re e_ν = Re μ ≤ 2, so ν ∈ 𝒩, and ν ∈ 𝒩_σ as Re λ ≥ 2. The same holds for the exponents
α_0 + ℰ_ind of the rounds of level 2 (u-exponents in Λ + ℰ_ind ⊂ Λ). Item 9 writes this into Step 6. Before the change,
1 + μ ∉ Λ for the roots μ ≠ 2, and Step 6's "with (λ, k) ∈ ℰ_par by [[lem:iii-i10-1-2]] (c)" had no proof for these
towers (R-V-I11 §2, the paragraph on [[thm:iii-i11-4-1]]).

*F4 ([[lem:iii-i12-2-3]] (a)).* The reduction ends in p_1 ∈ 𝒜¹ ∩ ker L_0, and 𝒜¹ ⊂ H̄_b^(s,α) near ∂X for α < 1
([[sec:iii-f3-1]]: H_b^(∞,a) ⊂ 𝒜^a, and 𝒜^a ⊂ H_b^(∞,a′) for a′ < a with the b-density), so p_1 lies in the domain
[[eq:iii-f3-4-1]] at a weight α ∈ (0, 1), and [[prop:iii-f3-4-1]] (1) applies (item 10). The claim p_1 ∈ 𝒜^(2−) is not
used; it holds a posteriori, as ġ(ḃ) and h(S) lie in 𝒜² ([[eq:iii-f3-4-2]]).

##### 4.1 The results the error reached, with their proofs after the change

*[[thm:iii-i11-4-1]] (the elimination; Step 6 of the proof of [[prop:iii-i11-3-1]]).* The proof uses: [[prop:iii-i8-4-1]]
for P_4 at an admissible α′ ∈ (2, 3), which involves only 𝒫_(α′) and the motions ℳ_(α′), unchanged by Section 2 (iv);
[[lem:iii-i11-3-2]], that is [[prop:iii-i10-3-1]] and [[prop:iii-i11-3-1]]; [[cor:iii-i10-2-3]], for any finite set
of rows; [[lem:iii-i9-2-6]] (b)–(d), stated in [[sec:iii-i9-1]] for every row of 𝒩 and every ℰ_par with
[[eq:iii-i9-1-2]], which the enlarged ℰ_par satisfies ([[lem:iii-i10-1-2]] (b)); and the finite dimension of the space
of the W⃗. The enlarged 𝒩 contains the s1 rows (s1, λ, k) with λ ∈ Λ, 2 < Re λ ≤ 3, generated with 1 + 𝒵, of rate
Re λ − 1 ∈ (1, 2] and coefficient space 𝒮_1 (conjugate pairs for non-real λ, [[sec:iii-i9-1]]). Step by step:
[[prop:iii-i10-3-1]] does not meet the roots (it works at ι⁺ and ℐ⁺; its exponents below 2 are π_1ℳ); in
[[prop:iii-i11-3-1]], Steps 0–5 hold with the Λ-valued exponents of F1 and F2, the conditions of [[prop:iii-g4-4-4]] by
Section 2 (vi), and Step 6 by F3 (item 9): the towers of rate below α − 2 other than those of v^rot are rows of 𝒩_σ,
so [[eq:iii-i11-3-1]] holds, and with it [[eq:iii-i11-3-2]]. In the proof of [[thm:iii-i11-4-1]]: in *The map*, the rows
of K⁺-rate below α′ − 2 are those of ℳ_(α′), as every new row has rate above 1 > α′ − 2; in *At (0, 0)*, m_ν(W_ν) of a
new row lies in [[eq:iii-i8-4-2]] at α′ (rate above 1, different from α′ − 2), so p⃗′_(0,0,α′)(L_(b₀)m_ν(W_ν)) = 0 and
C(W⃗) = C(0) − W⃗; in *Near (0, 0)*, T_(h,p⃗) → id on the finite-dimensional space of the W⃗ of the enlarged 𝒩′; the
uniqueness, linearity, bounds and continuity are those of the text. So [[thm:iii-i11-4-1]] holds, with 𝒫 the parameter
space of [[sec:iii-i9-1]] for the enlarged ℰ_par. The two type-s1 towers of K⁺-rate in (1, 2) of R-V-I11 §3 are the
rows (s1, 1 + μ, k) for the two roots μ = ι^C_(s1,+,j) − 1 of [[lem:s22-c-roots]], and the elimination removes them;
whether their transition face coefficients vanish is not needed.

*[[thm:iii-i12-3-1]] (the expansion at K⁺).* Step 0 uses [[thm:iii-i11-4-1]] (above). Step 1 (v): the ι⁺-exponents of
the zero energy pieces σ^jχ_zf û_j are j + 1 plus the exponents of û_j at ∂X ([[lem:iii-i12-2-1]] (b)), that is their
u-exponents, Λ-valued by F2 (for û_0, the roots of 𝒵 give 1 + μ ∈ Λ). (vi): the pieces of [[prop:iii-g4-4-4]] at the
levels 1 and 2 have the ι⁺-exponents of the u-exponents of the treated α_0, in Λ by F1. (vii): 3 ∈ Λ and the closure
of Λ. Step 2: every exponent of a y_i lies in ℰ_♯, by F1 (λ ∈ Λ and k ≤ k̄(λ) above 2) and [[prop:iii-i10-3-1]] (in ℳ
below 2). Step 3 applies [[lem:iii-i12-2-4]], whose proof uses [[lem:iii-i12-2-3]] (a) (F4). Step 4: the exponents of
the a_ψ lie in ℰ_♯ − d_ψ by the clause *Exponents* of [[lem:iii-i12-2-4]], Step 2, Λ + ℰ_ind ⊂ Λ and
k̄(λ + w) ≥ k̄(λ) + l_*. Step 5: the ι⁺-index set ℰ_♯ for every piece, by the same facts. So [[eq:iii-i12-3-1]]–
[[eq:iii-i12-3-3]] hold. In the example of R-V-I11 §2 (scalar type 3 at (h, p⃗) = (0, 0)), the ι⁺-term of u at 1 + μ_*,
μ_* the type-s3 root of 𝒵 in (1, 1 + 10γ_C⁻¹), is admitted: 1 + μ_* ∈ 1 + 𝒵 ⊂ Λ, Re(1 + μ_*) ≥ 2, and its logarithmic
order is at most k̄(1 + μ_*) by F1, so it lies in ℰ_♯ = {(λ, k) : λ ∈ Λ, Re λ ≥ 2, k ≤ k̄(λ)} ∪ ℳ ([[sec:iii-i12-1]]).

*[[prop:iii-i13-2-1]] and [[lem:iii-i13-2-2]].* The proof of [[prop:iii-i13-2-1]] runs Steps 0–3 of
[[prop:iii-i11-3-1]] "unchanged", so with item 8, F1 and F2; its own conditions at levels 1 and 2 are written for every
α_0 in the ranges (Section 2 (vi)). Its Step 6, for β < 4: the s1 towers of F3 have the rate Re μ; those with
Re μ < β − 2 are rows of 𝒩_σ ∩ 𝒩_β (F3, Re e_ν = Re μ); those with Re μ ≥ β − 2 have Re μ > β − 2 by
[[def:iii-i13-1-1]] (a), Re μ being the real part of the rate of the triple (s1, 1 + μ, k), 1 + μ ∈ Λ, and are
O(t_*^(−β+2+3ε)), the small ε avoiding [β − 2 − 3ε, β − 2) by the same definition. Before the change 1 + μ ∉ Λ and (a)
did not exclude β − 2 = Re μ. For β > 4 Step 6 is that of [[prop:iii-i11-3-1]] (F3). [[lem:iii-i13-2-2]] is the proof
of [[lem:iii-i11-3-2]] with [[prop:iii-i13-2-1]]; [[lem:iii-i13-2-3]] and [[prop:iii-i13-2-4]] follow as written
([[lem:iii-i13-1-3]] (b) extends F1 to 𝒴^♮(β)). Both statements hold.

*[[thm:iii-i14-3-1]] (the forward solutions with the augmented background).* Step 1: [[prop:iii-i8-4-1]] at α_1 < 3,
unchanged. Step 2: [[lem:iii-i13-2-2]] at the levels β_k (above), whose new rows now include the s1 rows (s1, λ, k) of
the enlarged 𝒩 with Re λ − 1 ∈ [β_k − 2, β_(k+1) − 2), finitely many; the levels are admissible in
[[def:iii-i13-1-1]] (Section 2 (x)). Step 3: −id + A_k is inverted on the coordinates of the new rows of each level,
whatever their number. Step 4′: the uniqueness in [[thm:iii-i11-4-1]] and [[thm:iii-i12-3-1]] (both hold). Step 4:
[[thm:iii-i12-3-1]] with F = G̃_0 gives h′ := ũ with the ι⁺-data (ℰ_♯, 3 + η_2 − 2ε) and q′ ∈ 𝒬, the polyhomogeneous
coefficients of rate at most 2 vanishing as every term of χ_K u_exp has K⁺-order at least α − 2 − ε. So
[[eq:iii-i14-3-2]] holds, with ℰ_♯ of [[sec:iii-i12-1]] for the enlarged Λ.

*[[cor:iii-i15-2-10]] ([[thm:iii-i12-3-1]] at b).* Its proof uses the proof of [[thm:iii-i12-3-1]] through its
hypothesis and "the ι⁺-exponents produced lie in ℰ_♯"; at b these are F1 and F2 at b, as the indicial roots, so 𝒵,
Λ and ℰ_♯, do not depend on b ((P2)). Steps 3–4 use [[lem:iii-i15-2-9]] (c), whose proof refers to
[[lem:iii-i12-2-3]] (F4). So it holds.

*[[lem:iii-j1-1-1]] (the ι⁺-order under (G⁺)).* The tf-exponents of the sources at level 2 lie in Λ − 1 by F1; by
(G⁺) for the enlarged Λ none has real part in (2, 2 + ε_+]; the right-hand side of the level-2 solve has its exponents
above 2 + ε_+ by F2 ("the last sentence of that lemma records them Λ-valued", which item 7 keeps); no indicial root has
real part in (0, 1); and no element of Λ lies in [3 + η^0_2, 3 + ε_+] by (G⁺). So the proof holds as written (item 11
only renames the order).

*[[thm:iii-j-2-4]] (approximate solutions from data).* The construction runs over Λ_* = Λ ∩ {Re < 3 + ε_+}, finite;
each step uses [[cor:iii-g3-3-1]] at ℓ_K(λ₀), admissible by (A_J); no indicial root of L̂_b(0) enters it (it is a
construction at ι⁺ and ι⁺ ∩ K⁺). At λ₀ ∈ (1 + 𝒵) + (increments), the assignment of [[sec:s23-step]] is the one at any
λ₀: an s1 term of rate at most 2 + ε_K has Re λ₀ ≤ 3 and is assigned to (s1, λ₀, i) ∈ 𝒩, as (λ₀, i) ∈ ℰ_♯
([[lem:iii-j-2-3]]) and Re λ₀ ≤ 3 give (λ₀, i) ∈ ℰ_par; the s0, s2, c0, c1 terms of rate above 2 (rate Re λ₀ or
Re λ₀ + d_c, above 2 + ε_K by (G)) go to q. [[lem:iii-j-2-3]] uses only n(λ₀) ≥ n(λ) + 1 and k̄. So the theorem holds
for the enlarged Λ; Λ_* now contains the exponents 1 + μ, which [[thm:iii-j1-2-1]] needs.

*[[thm:iii-j1-2-1]] (linear forward solutions).* Step 0: [[thm:iii-i14-3-1]] with [[lem:iii-j1-1-1]] gives h′ with the
ι⁺-data (ℰ_♯, (3 + ε_+)−). Step 2 treats every λ₀ ∈ Λ_* = π_1ℰ_♯ ∩ {Re < 3 + ε_+} ([[sec:iii-j1-1]];
π_1ℰ_♯ = Λ by [[lem:iii-i10-1-2]] (a)), Cases A and B being those of any λ₀ (the rows at λ₀ have rate at most 3, the
s1 formal solution order Re λ₀ + 1 ≤ 4); after the finitely many λ₀, h′ has no ι⁺-term below 3 + ε_+. Before the
change, the term of h′ at an exponent 1 + μ ∉ Λ_* was never removed, and Step 3 ("h′ has no ι⁺-term below 3 + ε_+")
had no proof. So the theorem holds.

*[[prop:iii-i15-2-5]], [[thm:iii-i15-3-1]], [[cor:s25-tame]], [[cor:iii-i15-3-2]] (at a general b).* At b the rows
are built at b, the same Λ, ℰ_par, 𝒩 and ℰ_♯ serve ((P2), (P3)), the level-by-level elimination with the direct bound
of Step 3 of the proof of [[prop:iii-i15-2-5]] works for every finite set of rows (the new rows have rate above 1 >
α_1 − 2, as its item (3) requires), and [[cor:iii-i15-2-10]] holds. So they hold.

*[[ch:s24]].* (Ex1) is (G⁺) for the enlarged Λ, with the consequence that [[def:iii-j3-1-3]] states, by F1. The proof
of [[prop:iii-j3-4-3]] needed, at its levels 0–1, that no root has real part 2 + ε_+ or 1 + ε_+; item 12 proves it for
every root (a root with that real part lies in 𝒵, and 1 + μ, resp. 2 + μ, would be an element of Λ of real part
3 + ε_+). Its Step 7 (β_ι = 3 + ε_+ not in Re π_1E_ι), [[prop:iii-j3-4-6]] (z + d_ψ Λ-valued, not 3 + ε_+),
[[prop:iii-j3-5-2]], [[prop:iii-j3-5-4]] and [[thm:iii-j3-5-5]] use (Ex1) with F1, F2, and hold. [[lem:iii-j3-1-4]]
holds by Section 2 (viii)–(ix), and the tame theorems of [[sec:iii-j2-4]] by their inventories (Λ_* finite).

##### 4.2 The table of the sites

Every site in the chapters that uses Λ, Λ_*, [[def:iii-i10-1-1]], [[lem:iii-i10-1-2]], E′, ℰ_par, 𝒩 (the rows),
ℰ_♯ or the Λ-valued claim, outside [[ch:explicit-constants]]. Λ also names other objects in many chapters (a Lipschitz
bound, a boost, Lebesgue constants, the cosmological constant, Λ²); those were read and are not listed. Status: H = holds
by its proof as written, given F1–F4; I n = text changed by item n; P = holds, the complete proof in Section 4.1.

{{TABLE}}

#### 5. The sites of [[ch:explicit-constants]], for the writer of that chapter

These evaluate or use Λ at the computational point. None is changed here. After item 1, Λ contains 1 + 𝒵, and at the
computational point 1 + (𝒵 ∖ {2}) = {ι ∈ Z : Re ι < 4}, Z the set of [[prop:is-iota]]; R-V-I11 §4 and V-I11 §5 give an
element of the enlarged Λ with real part in (3, 3 + 1.67488·10⁻¹⁷) (exact arithmetic), so (G) and (G⁺) fail at the ε_K,
ε_+ of [[def:uc-choice]]. Line numbers at HEAD.

{{CH71}}

#### 6. Sites outside [[ch:explicit-constants]] that quote its upper bound

These do not use Λ directly; they quote [[thm:uc-integer]] or [[prop:uc-data-order]] (d), whose choice
[[def:uc-choice]] is not admissible for the enlarged Λ (Section 5). After the change their upper bounds are not
established by the chapters as they stand; they are not shown false either. The lower bounds they quote stand
(R-V-I11 §4, *Lower bounds*). proofs/P-UB1.md proves an admissible choice for the enlarged Λ at the computational
point (ε_K = 1.6747·10⁻¹⁷), and proofs/P-UB2.md evaluates the upper-bound chain of [[ch:explicit-constants]] at its
proved inputs and drafts the texts of these sites; this file gives none, and none of its items touches these chapters.
So this file is to be merged together with those texts, or after them: merged alone, it would leave these sites
stating an upper bound that the chapters no longer prove (R-P-I11, o3).

- The front matter (chapters/00-front.md:37): "1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰".
- [[ch:introduction]] (chapters/01-introduction.md:156): "d < 1.57157 × 10⁵⁰ at one admissible choice …
  ([[thm:uc-integer]])".
- [[ch:theorems]] (chapters/03-theorems.md:316–319): d below 1.57157 × 10⁵⁰, K below 3.45745 × 10⁵¹; and 363–364:
  "explicit upper bounds for d and N_NM … ([[thm:uc-integer]])".
- [[ch:scope]] (chapters/90-scope.md:76–79): d below 1.57157 × 10⁵⁰, N_NM below 3.30029 × 10⁵¹, K below
  3.45745 × 10⁵¹.

#### 7. Crosswalk rows

New row, for crosswalk/41-s22-kerr-face.tsv, directly after the row of lem:iii-i11-2-1 (line 24), its four fields
separated by tabs:

{{XROW}}

Notes to append to existing rows (after a "; " if the note field is not empty):

- crosswalk/41-s22-kerr-face.tsv, def:iii-i10-1-1: "the set Z of the indicial roots of L_b(0) with 0 < Re < 3 and the
  generator 1 + Z added; the paragraph on 1 + Z (P-I11 items 1, 2)".
- crosswalk/41-s22-kerr-face.tsv, lem:iii-i10-1-2: "(a)-(c) with the generator 1 + Z; a root met at level j enters at
  mu + j + 1; its order counted as a raise (P-I11 items 3-6)".
- crosswalk/41-s22-kerr-face.tsv, sec:iii-i11-1: "eps also off the values at which 2 + eps_+ - eps or 1 + eps_+ - eps
  is the real part of an indicial root of L_b(0) (P-I11 item 6a)".
- crosswalk/41-s22-kerr-face.tsv, lem:iii-i11-2-1: "the roots iota^C - 1 below 3 of prop:iii-f1-2-3 kept, they lie in
  Z; u-exponents Lambda-valued through 1 + Z; q' - 2 assumed off the real parts of the roots (P-I11 item 7)".
- crosswalk/41-s22-kerr-face.tsv, prop:iii-i11-3-1: "Step 1 lists the roots of Z met at level 0; Step 6: their s1
  towers are the rows (s1, 1 + mu, k) (P-I11 items 8, 9)".
- crosswalk/41-s22-kerr-face.tsv, lem:iii-i12-2-3: "(a): p_1 in A^1 suffices for prop:iii-f3-4-1 (P-I11 item 10)".
- crosswalk/42-s23-augmentation.tsv, lem:iii-j1-1-1: "the order of the zero energy solve written q' (P-I11 item 11)".
- crosswalk/43-s24-tame.tsv, prop:iii-j3-4-3: "levels 0-1: no root at real part 2 + eps_+ or 1 + eps_+, by (Ex1) and
  1 + Z in Lambda; orders written q, q' (P-I11 items 12, 13)".

#### 8. The scratch merge

{{SCRATCH}}
