# P-CONT: existence beyond the strip, the continuation statement (draft for merge)

Written by P-CONT on 2026-12-13, finished 04:27 UTC (`date -u`). A draft in the scratchpad: no repository file has been
edited and nothing is committed. It is to be checked independently before anything is merged.

**Fixed copy.** This is R-P-CONT's fixed copy of that draft (2026-12-13, finished @@TIME@@ UTC), with every finding of
the review `S/reader/reviews/R-P-CONT.md` applied; the review lists each change by finding. Elsewhere the text is
P-CONT's draft, md5 78999e4d365dcfd76a063bcf4cfdbfad (the copy committed as `proofs/P-CONT.md` at eeb34c03, md5
606cabd51dcfa6fb5bf0912f56390b26, is the same draft with five long instruction lines rewrapped).

## 0. Head

**What it is.** A new theorem, `thm:tl5-beyond`, with a lead paragraph and a full proof, stating existence of the vacuum
spacetime beyond the strip of `thm:ten-l5` (b) for the three cases (1, D_A), (2, D*) and (1, D*) of Appendix C, on the
tilted domain D^κ(D) of each case's region, in the wave gauge, with uniqueness; and the old and new text of every site
that must change so that the paper says one thing about what is claimed beyond the strip (12 sites in 5 files, plus the
insertion).

**The decision it implements.** `notes/DECISIONS.md`, entry of 2026-12-13, third and fourth items (SCOPE-W C10 (b) and
(c)): the continuation statement concludes about the background and the vacuum family, with the approximant ĝ an
instrument of the proof and not the subject of the conclusion; a result on D* restricts to D_A; the remarks that say no
existence is claimed beyond the strip, and chapter 01's sentence, are brought into line; the double-null form is not
claimed (parked in `notes/parked/DOUBLE-NULL.md`), and the remark says in one sentence that it would need
`thm:tl5-dn`'s hypotheses for ĝ, which are not established. How I read "about the background and the vacuum family" is
item 1 of section 5: part (a) of the theorem names only the seed, the problem's data and the vacuum metric; ĝ enters
only parts (b) and (c), as the reference metric of the gauge and of uniqueness, which the brief asks to be stated.

**Merge condition (the decision's own):** merged only when the certificates it rests on are complete, that is when every
marker of section 4 closes for every case the theorem states (section 6 gives the text if the cases close at different
times). Before that it also needs, in the tree: Appendix C (`proofs/P-APPC2.md`) merged as `app:approximant` by its
Placement items 1 to 3, with the change of site 2.14 made in it before or at its merge
(the three rate markers, and what the targets marker must close with); and S-DATA's `lem:appc-data` merged into Appendix
C with its markers admitted (`notes/reports/S-DATA.md` l.355 and l.424–447). `P-APPCPEND`, which the draft listed as a
prerequisite, is already merged (commit 56924576). Of the 71 labels the new text cites, 69 are defined at
the md5s below (in chapters/ or in `proofs/P-APPC2.md`); `thm:tl5-beyond` is defined here, and `lem:appc-data` is
S-DATA's proposed label.

**Written against** (branch ccr-af9edcf6-9a60sz; HEAD 1699697a when finished; the md5s of these files were the same at
712a9292 and 9e501f27, when the reading began):

| file | md5 |
|---|---|
| chapters/87-ten-l5.md (12,093 lines) | 102eaeba528380ac7603eeddbef2c08b |
| chapters/01-introduction.md | 4e6e04811fbff3a08f48bec349c51434 |
| chapters/00-front.md | 4aff1eb53a06d5866215971edc4d3d64 |
| chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 |
| chapters/90-scope.md | 6c2ae85849c0545e8bcda3128e836eee |
| proofs/P-APPC2.md (Appendix C) | a0e957744ba5f030344d021d992104e3 |
| notes/DECISIONS.md | 0a9eb3735967b03ae47ff8187437f044 |
| notes/reports/SCOPE-W.md | e9aa2a37d7b00bfe8f5e21a8135b4be5 |
| notes/reviews/R-SCOPE-W.md | 547fcd4cb9bbcfb1e7f297658a1ca4ca |
| notes/reports/S-DATA.md | 14cc57cfa82233d548f35dd6521c5a07 |
| notes/reports/S-DATA-LEMMAS.md | 8463185c9d1c4fcabb66f09eb39644d4 |
| WRITER-BRIEF.md | e78d2faab1864b4db0e4a1c1af80876b |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 |

**How to merge.** Every old text below was copied by line range, by program, from the file with the md5 given; every
new text has lines of at most 120 characters and passes `lint.py` with no hit other than references to labels defined
elsewhere and the pending markers of section 4. In chapters/87-ten-l5.md apply the changes from the bottom up, so the
line numbers hold: 12092–12093, 4766–4773, 3617–3631, the insertion after 3615, 3574–3579, 3544–3546, 2548–2549,
2010–2013 (site 2.15), 602–604, 21–23. The other four files have one site each, and Appendix C's change (site 2.14) is
made in `proofs/P-APPC2.md` before or at its merge. If a file's md5 differs at merge, locate each site by its old
text. Optional bookkeeping (OUTLINE.md, crosswalk) is at the end of section 2.

## 1. The new statement and its proof (insertion)

**Where.** chapters/87-ten-l5.md (md5 102eaeba528380ac7603eeddbef2c08b), in `sec:tl5-beyond`: insert the text below
after line 3615 (the line ending "is the closing condition [[eq:tl5-hf-closing]], linear in that amplification."),
preceded by one blank line. The existing blank line 3616 then separates it from `rem:tl5-beyond`. Nothing is deleted.
The lead paragraph is chapter text, the first lines of the insertion; the theorem follows it.

Line 3615 as it stands (unchanged, for location):

```text
is the closing condition [[eq:tl5-hf-closing]], linear in that amplification.
```

Inserted text (105 lines):

```text
For three explicit backgrounds the hypotheses of the last of the level-four existence theorems, [[thm:tl5-hfaleph4]],
hold, and it gives, through [[lem:tl5-continuation]], a vacuum metric on the first stage for −10 ≤ u ≤ −11/10, less two
thin slivers cut off by the tilts. The backgrounds are the approximants of [[app:approximant]], one for each of the
cases (1, D_A), (2, D*) and (1, D*) named there by the seed of [[def:tl5-seeds]] and by one of the regions
D_A = [−10, −2] × [1/2, 7/2] and D* = [−10, −11/10] × [1/2, 7/2] in (u, v) of [[eq:appc-regions]]. For D one of these
regions let u* be its upper end in u, so that u* = −2 or u* = −11/10, put v* := 7/2 and κ = κ′ := 1/100, so that
κ_m = 1/100, let N₀ := [−10, u*] × {1/2} × S³ and N₁ := {−10} × [1/2, 7/2] × S³, and let D^κ(D) be the tilted domain D^κ
of [[def:tl5-wg-domains]], the set of points of [−10, u*] × [1/2, 7/2] × S³ with τ₁ := u + (v − 1/2)/100 ≤ u* and
τ₂ := v + (u + 10)/100 ≤ 7/2, and D^κ_s(D) := D^κ(D) ∩ {τ₂ ≤ s}. The tilts satisfy the two conditions of that
definition, as 3/100 < u* + 10 and (u* + 10)/100 < 3 = v* − 1/2; so N₀ ∪ N₁ ⊂ D^κ(D), and D^κ(D) is D × S³ less two
slivers, of width at most 3/100 in u along u = u* and at most 9/100 in v along v = 7/2. As τ₁ ≤ −2 implies τ₁ ≤ −11/10
and D_A ⊂ D*, D^κ(D_A) ⊂ D^κ(D*).

**Theorem {#thm:tl5-beyond}** (Existence beyond the strip, on the first stage.) Let (σ, D) be one of the cases (1, D_A),
(2, D*) and (1, D*), and u*, N₀, N₁ and D^κ(D) as above.

(a) There is a smooth G-invariant Lorentzian metric g on D^κ(D) with Ric(g) = 0 that induces the data of the first stage
at the seed σ ([[cor:tl5-cip-staged]] (a), with v* = 7/2): the seed's on N₀, and on N₁ those of [[def:tl5-problem]], the
incoming waves of [[eq:cone-data]] at λ = 10 l5. That is, (a)–(c) of [[def:tl5-cip-development]] hold for g on N₀ ∪ N₁
with ι the inclusion; in particular N₀ and N₁ are null for g, which induces on them the metrics of the data.

(b) Let ĝ be the approximant of the case ([[def:appc-approximant]]), u⁺ ∈ (u*, −1), g_N the data of the first stage with
u⁺ in place of u* ([[cor:tl5-wg-data-first-stage]]), and G^♯ the data in the wave gauge for g_N of [[thm:tl5-wg-data]].
The reduced problem formed with ĝ and G^♯ ([[def:tl5-wg-solution]]) has a solution on D^κ(D), and for every
s ∈ (1/2, 7/2] every solution on D^κ_s(D) is the restriction of it. That solution is a metric g as in (a), and it is in
the wave gauge relative to ĝ, Υ(g) = 0.

(c) At each seed, the restriction to D^κ(D_A) of the solution of (b) for D* is a metric as in (a) for D_A. It is the
solution on D^κ(D_A) of the reduced problem formed as in (b) with u* = −2, with the approximant of the case at D* and
with u⁺ ∈ (−11/10, −1), and every solution of that problem on a D^κ_s(D_A) is its restriction.

*Proof.* Fix the case, and ĝ, u⁺, g_N and G^♯ as in (b); write D^κ for D^κ(D) and D^κ_s for D^κ_s(D). The sets N⁺, N₀⁺
and 𝒪̂ and the quantities η₀, δ_w, ϱ and the others are those of the results cited.

*Step 1 (ĝ is a background on a set containing D̄ and N⁺).* The fields of ĝ, formed with the parameters of the case
([[sec:appc-parameters]]) [[pending:computational-appc-parameters]], are defined and smooth on {u < −1}
([[def:appc-approximant]]). Let 𝒪 be the set of (u, v) with u < −1, that is ξ < 0 in the chart of [[app:approximant]],
at which R > 0 for every x ∈ [−1, 1]; it is open, as R is continuous and [−1, 1] is compact. It contains D. Indeed,
every element (i, j) of the case has a point of its use interval U_ij in D^κ, and so carries targets and a certificate
([[sec:appc-norm]]): at the corner of U_ij of least ξ and least v, u = −10 for the first elements in ξ and
u = −1 + sinh(c_(i−1) − d)/500 for the others, which is less than −4.18 in the case (1, D_A) and less than −1.48 in the
cases (2, D*) and (1, D*), and v ≤ 2 − 3/80 ([[def:appc-layouts]]); so τ₁ < −4.16 < −2 in the first case and
τ₁ < −1.46 < −11/10 in the other two, and τ₂ < 2.05 < 7/2, there. The certificate of each element is given by
[[prop:appc-element-bound]] under the hypotheses of [[lem:appc-analytic]], which hold with the numbers r_s and q_R of
[[sec:appc-spot]] [[pending:computational-appc-1a]] [[pending:computational-appc-2d]] [[pending:computational-appc-1d]]
[[pending:computational-appc-spot]]; so the field R of F_ij, R_s + (v − 1/2)⁴ G^R_ij, is at least r_s − q_R > 0 on the
box 𝔅 of [[sec:appc-box]], which contains U_ij, for every x ∈ [−1, 1]. At a point of D, R = Σ χ_i ψ_j
(R_s + (v − 1/2)⁴ G^R_ij) by [[eq:appc-seedform]] and Σ χ_i ψ_j = 1, and by [[lem:appc-pou]] (b) the weights χ_i ψ_j are
nonnegative and vanish unless the point lies in U_ij; so R > 0 there. On N₀⁺, v = 1/2 and so R = R_s by
[[eq:appc-seedform]], and R_s > 0 at (u, 1/2) for every u ≤ −1 ([[lem:tl5-seed]] (a)); so [−10, u⁺] × {1/2} ⊂ 𝒪, as
u⁺ < −1. Hence 𝒪̂ := 𝒪 × S³ is a G-invariant open set that contains D̄ and N⁺, and by [[lem:appc-approximant]] (a),
applied with this 𝒪, ĝ is a smooth Lorentzian metric of the class on 𝒪̂ in double-null form, invariant under the T²
action and the two reflections, that is under G: a background ([[def:tl5-wg-background]]) with u* < −1 and N⁺ ⊂ 𝒪̂.

*Step 2 (G^♯ is data in the wave gauge).* As u* < u⁺ < −1 < u₀ ([[lem:tl5-seed]] (a)) and v* = 7/2,
[[cor:tl5-wg-data-first-stage]] applies: g_N is smooth data in the gauge on N⁺ satisfying the constraints, and G^♯ is
data in the wave gauge for g_N if (X) and (T) of [[thm:tl5-wg-data]] hold. By [[lem:appc-approximant]] (b) the five
fields of ĝ agree at every point of N₀⁺ with the seed's, with their partial derivatives of order at most 3 in v and of
all orders in u and x; so the components of ĝ have there the seed's values and first partial derivatives, and
[[thm:tl5-xt]] (a) gives (X) and (T) on N₀⁺. On N₁, with ε₀ and ε₁ as in [[lem:tl5-xt-gauge]] (c) and a number K̄₁ ≥ K₁,
the case satisfies 2ε₀ + 4.996 · 3 · e^(3K̄₁) ε₁ < 1/100 [[pending:computational-appc-gauge-1a]]
[[pending:computational-appc-gauge-2d]] [[pending:computational-appc-gauge-1d]]. This is [[eq:tl5-xt-condition-general]]
at v* = 7/2 and κ_m = 1/100, and it gives ε₀ < 1/200 ≤ 1/4; so [[thm:tl5-xt]] (c) gives (X) and (T), and G^♯ is data in
the wave gauge for g_N. Hence [[thm:tl5-wg]] applies to ĝ, κ, κ′, g_N and G^♯, and so does [[lem:tl5-continuation]],
whose hypotheses on these objects are those of [[thm:tl5-wg]].

*Step 3 (the hypotheses of [[thm:tl5-hfaleph4]]).* Take N = 4 and the setting of that theorem with the data and the
choice of options of the case ([[sec:appc-outcomes]]): the μ of the case, Θ_Ω, U_Ω and the choice of options stated
there, fixed with the other choices, and the exponent θ, ϑ₁, ϑ₂, 𝔰₁, 𝔰_♭, 𝔵^(z,Ξ), the rates a_o, a_i, the free
functions of [[lem:tl5-hfxi-choices]], the numbers of [[eq:appc-split]], r_ℵ and s_ℵ, and numbers k₃^Ξ ≥ sup_(D^κ) k₃
and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)] with 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ), k₃ and 𝔰_(θ,Θ) being as in
[[def:tl5-hftheta-constants]], all of which are entered with the targets [[pending:computational-appc-targets]]. By (b)
of [[lem:tl5-hfxi-theta]], which holds in the setting of [[thm:tl5-hfaleph4]] ([[rem:tl5-hfaleph-what]]), 𝔰₁ satisfies
[[eq:tl5-hftheta-s1]], as that setting asks. By [[lem:appc-closing]], (a) and (c) of [[thm:tl5-hfaleph4]] hold if
ϱ ≤ ϱ^♯/10, 𝒮[s₄[2R̂ic]] ≤ s_ℵ ε^♯/10, δ_w ≤ ε^♯ and η₀ ≤ η₀^♯. The first two hold because every certificate of the case
lies below its allocated target [[pending:computational-appc-1a]] [[pending:computational-appc-2d]]
[[pending:computational-appc-1d]]: by [[sec:appc-norm]] this gives ϱ ≤ ϱ_t and 𝒮[s₄[2R̂ic]] ≤ 2f 𝒮₀[𝒢], and ϱ_t ≤ ϱ^♯/10
and 2f 𝒮₀[𝒢] ≤ s_ℵ ε^♯/10 by the definition of the targets ([[sec:appc-outcomes]]). The last two are [[lem:appc-data]]
[[pending:lem-appc-data]], with the enclosures of η₀ and δ_w of the case [[pending:computational-appc-data-1a]]
[[pending:computational-appc-data-2d]] [[pending:computational-appc-data-1d]], η₀ and δ_w being formed with the G^♯ of
Step 2. Hypothesis (b), that (1 − ϑ₁) a_o and (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N), follows by (a) of
[[lem:tl5-hfxi-rates]], as in its (c), from the positive semidefiniteness of the matrices 𝔘_ℓ formed there with these
rates on the sets of a finite covering of D^κ, which holds for the case [[pending:computational-appc-rates-1a]]
[[pending:computational-appc-rates-2d]] [[pending:computational-appc-rates-1d]]. As the left side of
[[eq:tl5-hf-admissible]] is nondecreasing in the rates, E_o^N and E_i^N being nonnegative, and 0 < 1 − ϑ₁ < 1
and 0 < 1 − ϑ₂ < 1, a_o and a_i are then admissible for (𝔅_N, E_o^N, E_i^N), as the setting asks.

*Step 4 (the solution).* By [[thm:tl5-hfaleph4]] the reduced problem has a solution g on D^κ, with Y_σ(g) ≤ Y_ℵ for
every σ ∈ [1/2, 7/2], and the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^ℵ in place of 𝔰_*: g is a G-invariant
vacuum metric in the wave gauge, with |g − ĝ|_k̂ < κ_m/2 and 𝔰 ≤ 𝔰_*^ℵ ≤ (31/40) 𝔰₁ on D^κ ([[lem:appc-closing]]).
Through the proofs it repeats, back to those of [[thm:tl5-hfc]] and [[thm:tl5-hf4]], that theorem obtains g from
[[lem:tl5-hfc-cont]], the form of [[lem:tl5-continuation]] with a threshold below 2A, applied with y_σ the weighted norm
Y_σ of [[def:tl5-hf-norm]]. By (F4_W) of [[thm:tl5-wg]], g has on N₀ ∪ N₁ = N⁺ ∩ D^κ the partial derivatives of all
orders of G^♯ and satisfies (a)–(c) of [[def:tl5-cip-development]] there with ι the inclusion, for the data g_N, which
are the seed's on N₀ and those of [[def:tl5-problem]] on N₁. So g is a metric as in (a), and (b) holds, since by (F2_W)
every solution on a D^κ_s coincides there with g.

*Step 5 (the region D_A).* Let D = D*, and keep ĝ, u⁺ ∈ (−11/10, −1), g_N and G^♯. With u* = −2 the same tilts satisfy
the conditions of [[def:tl5-wg-domains]], ĝ is a background, as 𝒪̂ contains D̄ for D* and so for D_A, and u⁺ lies in
(−2, −1). G^♯ is formed from ĝ and from g_N on N⁺ alone ([[thm:tl5-wg-data]]), and N⁺ and g_N do not depend on u*; and
(W1)–(W4) of [[def:tl5-wg-data]], stated there with N₀⁺ and N⁺ in place of N₀ and N, are conditions at the points of N⁺
alone. So G^♯ is data in the wave gauge for g_N with u* = −2 as well, and [[thm:tl5-wg]] applies in that setting. The
restriction of g to D^κ(D_A) ⊂ D^κ(D*) is smooth and tilted, satisfies Ric^W = 0, and equals G^♯ at the points of
N₀ ∪ N₁ for u* = −2: it is a solution of the reduced problem on D^κ(D_A). By (F4_W) it is a metric as in (a) for D_A,
and by (F2_W) every solution on a D^κ_s(D_A) is its restriction. ∎
```

## 2. The sites, old and new text

Each old text is lines a–b of the file as it stands at the md5 given; the new text replaces exactly those lines.

### 2.1. chapters/87-ten-l5.md, lines 21–23 (md5 102eaeba528380ac7603eeddbef2c08b)

The opening of the chapter, its summary of what is proved (the second paragraph, from "the data at 10 l5 are smooth on
two stages").

Old (lines 21–23, 3 lines):

```text
([[cor:tl5-cip-staged]]), and a continuation lemma states what existence on a given region beyond the seed would further
need ([[lem:tl5-continuation]]). No existence is proved beyond the strip, and [[rem:tl5-beyond]] says why. Numerical
observations, which no proof uses, are kept as remarks.
```

New (7 lines):

```text
([[cor:tl5-cip-staged]]), and a continuation lemma reduces existence on a given region beyond the seed to an a priori
estimate and a closing condition ([[lem:tl5-continuation]]). For explicit backgrounds, defined by an exactly specified
rule in [[app:approximant]], the hypotheses of the last existence theorem of the chapter at level four hold
([[thm:tl5-hfaleph4]]). So at either seed a smooth vacuum metric that induces the data on the two cones u = −10 and
v = 1/2 exists on the tilted domain of the region {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}, in the wave gauge relative to such
a background ([[thm:tl5-beyond]]); [[rem:tl5-beyond]] says what is not claimed beyond the strip. Numerical observations,
which no proof uses, are kept as remarks.
```

### 2.2. chapters/87-ten-l5.md, lines 602–604 (md5 102eaeba528380ac7603eeddbef2c08b)

The closing paragraph of the statement of `thm:ten-l5`.

Old (lines 602–604, 3 lines):

```text
Existence beyond v = 1/2 is asserted only on the strip of (b), whose width s − 1/2 is not estimated:
[[lem:tl5-continuation]] states what existence on a given region would need, and [[rem:tl5-beyond]] why the bounds
proved in this chapter do not provide it.
```

New (4 lines):

```text
Beyond the strip of (b), whose width s − 1/2 is not estimated, [[thm:tl5-beyond]] gives at either seed a smooth vacuum
metric on the tilted domain of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2} × S³ that induces the seed's data on {v = 1/2} and
those of [[def:tl5-problem]] on N ∩ {1/2 ≤ v ≤ 7/2}. It is in the wave gauge relative to an explicit background, it is
not asserted to be a solution in the sense of [[def:tl5-problem]], and [[rem:tl5-beyond]] says what else is not claimed.
```

### 2.3. chapters/87-ten-l5.md, lines 2548–2549 (md5 102eaeba528380ac7603eeddbef2c08b)

The last sentence of `rem:tl5-wg-continuation`: the passage to the double-null gauge becomes conditional.

Old (lines 2548–2549, 2 lines):

```text
strict inequality if |h| < κ_m/2. A solution obtained on D^κ in this way is put into the double-null gauge by
[[thm:tl5-dn]].
```

New (2 lines):

```text
strict inequality if |h| < κ_m/2. A solution obtained on D^κ in this way is put into the double-null gauge by
[[thm:tl5-dn]] when the hypotheses of that theorem hold.
```

### 2.4. chapters/87-ten-l5.md, lines 3544–3546 (md5 102eaeba528380ac7603eeddbef2c08b)

The paragraph that introduces `lem:tl5-continuation` in `sec:tl5-beyond`.

Old (lines 3544–3546, 3 lines):

```text
The following lemma reduces existence beyond the seed to an a priori estimate on the whole region and a closing
condition; the local existence, uniqueness and continuation of the reduced problem in the wave gauge that it uses are
[[thm:tl5-wg]]. [[thm:tl5-hf]] proves the estimate, with explicit constants, for solutions close to a background.
```

New (4 lines):

```text
The following lemma reduces existence beyond the seed to an a priori estimate on the whole region and a closing
condition; the local existence, uniqueness and continuation of the reduced problem in the wave gauge that it uses are
[[thm:tl5-wg]]. [[thm:tl5-hf]] proves the estimate, with explicit constants, for solutions close to a background, and
[[thm:tl5-beyond]] gives existence on explicit regions with three explicit backgrounds.
```

### 2.5. chapters/87-ten-l5.md, lines 3574–3579 (md5 102eaeba528380ac7603eeddbef2c08b)

The discussion after `lem:tl5-continuation`, from "(F3_W) requires" (line 3573 is unchanged): the passage to the
double-null gauge becomes conditional.

Old (lines 3574–3579, 6 lines):

```text
(F3_W) requires, and (H1), (H2) and (H4) are used only for solutions with y_σ ≤ 2A for all σ. By [[thm:tl5-wg]] (F4_W)
the solution is a G-invariant vacuum metric in the wave gauge, and [[thm:tl5-dn]] puts it into the gauge of
[[sec:cone-constraint]] on a region D′ whose loss against D̄ is the tilt plus an explicit multiple of the
C²-distance of g to ĝ on the slice. For the problem of [[def:tl5-problem]] with u* < u₀ the data of the first stage
of [[cor:tl5-cip-staged]] (a), with v* ≤ 7/2, are such data g_N, and [[cor:tl5-wg-data-first-stage]] gives data in the
wave gauge for them under two explicit conditions on the background along N⁺.
```

New (7 lines):

```text
(F3_W) requires, and (H1), (H2) and (H4) are used only for solutions with y_σ ≤ 2A for all σ. By [[thm:tl5-wg]] (F4_W)
the solution is a G-invariant vacuum metric in the wave gauge, and, where the hypotheses of [[thm:tl5-dn]] hold, that
theorem puts it into the gauge of [[sec:cone-constraint]] on a region D′ whose loss against D̄ is the tilt plus an
explicit multiple of the C²-distance of g to ĝ on the slice. For the problem of [[def:tl5-problem]] with u* < u₀ the
data of the first stage of [[cor:tl5-cip-staged]] (a), with v* ≤ 7/2, are such data g_N, and
[[cor:tl5-wg-data-first-stage]] gives data in the wave gauge for them under two explicit conditions on the background
along N⁺.
```

### 2.6. chapters/87-ten-l5.md, lines 3617–3631 (md5 102eaeba528380ac7603eeddbef2c08b)

`rem:tl5-beyond`, rewritten in full: what is claimed beyond the strip, on which regions, and what is not claimed
(other regions, the double-null form, the relation to the strip solution, the family of `thm:main`).

Old (lines 3617–3631, 15 lines):

```text
**Remark {#rem:tl5-beyond}** (Why existence beyond the seed is claimed only on a strip.) [[lem:tl5-continuation]]
concerns smooth data, for which the local theory holds in the double-null gauge ([[thm:tl5-cip]]) and in the wave gauge
([[thm:tl5-wg]]). The data of [[def:tl5-problem]] are not smooth: env is C³ and not C⁴ at v = 1/2 and v = 7/2
([[rem:envelope-regularity]]), and so are the fields P and Q on N there. But for u* < u₀ the problem splits into the seed
and two stages with smooth data, whose solutions glue in class C³ ([[cor:tl5-cip-staged]]); so the regularity of the data
is no obstruction: (F1) of [[thm:tl5-cip]] gives the strip of [[thm:ten-l5]] (b), and the lemma applies stage by stage.
What is missing for a given region is the verification of the hypotheses of [[thm:tl5-hf]] for a background there: that
theorem gives (H1), (H2) and (H4) and reduces (H3) to inequalities between suprema and integrals of explicit functions of
the background, of its residual and of the data on N. The estimate (H1) is one on all of D^κ_s, axes included. An
estimate for the linearised problem on a truncated domain of dependence that avoids the axes would not give (H1): no such
domain contains a region of the form D^κ_s, since D^κ_s contains the axes. The residual bounds of [[sec:tl5-residuals]]
hold at points and on boxes of the region Π of [[eq:tl5-region]], which is not of the form D^κ_s, and are not bounds of
the quantities ε_w and ϱ of [[def:tl5-hf-constants]] over a region D^κ_s. So the hypotheses of [[thm:tl5-hf]] are
established in this paper for no background at 10 l5, and no existence is claimed beyond the strip of [[thm:ten-l5]] (b),
whose width is not estimated.
```

New (33 lines):

```text
**Remark {#rem:tl5-beyond}** (What is claimed beyond the strip.) [[lem:tl5-continuation]] concerns smooth data, for
which the local theory holds in the double-null gauge ([[thm:tl5-cip]]) and in the wave gauge ([[thm:tl5-wg]]). The data
of [[def:tl5-problem]] are not smooth: env is C³ and not C⁴ at v = 1/2 and v = 7/2 ([[rem:envelope-regularity]]), and so
are the fields P and Q on N there. But for u* < u₀ the problem splits into the seed and two stages with smooth data,
whose solutions glue in class C³ ([[cor:tl5-cip-staged]]); so the regularity of the data is no obstruction: (F1) of
[[thm:tl5-cip]] gives the strip of [[thm:ten-l5]] (b), and the lemma applies stage by stage. For a given region it needs
the hypotheses of one of the existence theorems of this chapter for a background there, which give (H1), (H2) and (H4)
and reduce (H3) to inequalities between suprema and integrals of explicit functions of the background, of its residual
and of the data on N. The estimate (H1) is one on all of D^κ_s, axes included. An estimate for the linearised problem on
a truncated domain of dependence that avoids the axes would not give (H1): no such domain contains a region of the form
D^κ_s, since D^κ_s contains the axes. The residual bounds of [[sec:tl5-residuals]] hold at points and on boxes of the
region Π of [[eq:tl5-region]], which is not of the form D^κ_s, and are not bounds of the quantities ε_w and ϱ of
[[def:tl5-hf-constants]] over a region D^κ_s. Those of [[app:approximant]] hold on boxes that cover the regions of its
cases, axes included, and bound the corresponding quantities of [[thm:tl5-hfaleph4]] over D^κ
([[sec:appc-norm]], [[lem:appc-closing]]); this is what [[thm:tl5-beyond]] uses. Its proof gives more than it states:
the solution of its part (b) lies within an explicit distance of the explicit metric ĝ, |g − ĝ|_k̂ < κ_m/2 and
𝔰 ≤ (31/40) 𝔰₁ on D^κ(D), 𝔰 being the quantity that [[thm:tl5-hf4]] bounds.

Beyond the strip of [[thm:ten-l5]] (b), existence is claimed on the regions of [[thm:tl5-beyond]] and on no others: not
at points with u > −11/10, nor in the two slivers along u = u* and v = 7/2 that the tilts remove, nor beyond v = 7/2, on
the second stage. The metric of [[thm:tl5-beyond]] is in the wave gauge relative to ĝ. Putting it into the gauge of
[[sec:cone-constraint]] would need the hypotheses of [[thm:tl5-dn]] for ĝ, which are not established; so it is not
claimed to be a solution of [[def:tl5-problem]], nor to agree after a change of coordinates with the solution of
[[thm:ten-l5]] (b) where both are defined, nor to join the seed across v = 1/2 in a common chart. The two metrics that
the theorem gives on D^κ(D_A) at the first seed, from (1, D_A) and from (1, D*), are in the wave gauges of different
backgrounds and are not claimed to be isometric. The hypotheses verified are those of [[thm:tl5-hfaleph4]] at level
four, whose constants are at most those of [[thm:tl5-hflambda4]] with the same choice of options, so that the hypotheses
of that theorem imply its, the converse not being asserted; the hypotheses of [[thm:tl5-hf]], at a level N ≥ 6, and
those of [[thm:tl5-hf4]] are established in this paper for no background at 10 l5. Finally, the metric is a vacuum
spacetime for the problem at the prescribed wavelength, with the seed on N₀ and the incoming waves of [[eq:cone-data]]
at λ = 10 l5 on N₁. It is not asserted to be a member of the family of [[thm:main]], whose envelopes are smooth
([[rem:envelope-regularity]]); at 10 l5 there is no separation of scales ([[thm:ten-l5]] (a)); and no estimate of its
distance to a Vaidya metric, and none uniform in λ, is asserted.
```

### 2.7. chapters/87-ten-l5.md, lines 4766–4773 (md5 102eaeba528380ac7603eeddbef2c08b)

The paragraph after `thm:tl5-hf` on the constants: "which this paper does not provide" is replaced by where the paper
does provide enclosures.

Old (lines 4766–4773, 8 lines):

```text
e^((Φ_o(u*) + Φ_i(v*))/2), and the closing condition is linear in it. No numerical value of them is used or stated in
this paper: for a given background they are suprema and integrals of explicit functions over D^κ, and establishing the
inequalities (a)–(c) for a background at 10 l5 requires enclosures of those functions, of the residual Ric(ĝ) and of
the data on N, which this paper does not provide. The hypotheses (X) and (T) of [[thm:tl5-wg-data]] that give G^♯, and
those of [[thm:tl5-dn]], are conditions on the background of the same kind. The derivatives of G^♯ − ĝ on N₀ transverse
to N₀ need not vanish, so η₀ and the terms on N₀ in δ_w are small only for a background whose transverse derivatives on
N₀ of order at most N are close to those of G^♯. [[thm:tl5-hfg]] gives the conclusions of [[thm:tl5-hf]] under
sharpened constants: graded background bounds, and μ^(−3/2) in place of the factor μ^(−N) of S_F ([[sec:tl5-hfg]]).
```

New (10 lines):

```text
e^((Φ_o(u*) + Φ_i(v*))/2), and the closing condition is linear in it. No numerical value of them is used or stated in
this paper: for a given background they are suprema and integrals of explicit functions over D^κ, and establishing the
inequalities (a)–(c) for a background at 10 l5 requires enclosures of those functions, of the residual Ric(ĝ) and of the
data on N. The paper gives such enclosures at level four only, for the constants of [[thm:tl5-hfaleph4]] and the
backgrounds of [[app:approximant]] ([[thm:tl5-beyond]]). The hypotheses (X) and (T) of [[thm:tl5-wg-data]] that give
G^♯, and those of [[thm:tl5-dn]], are conditions on the background of the same kind. The derivatives of G^♯ − ĝ on N₀
transverse to N₀ need not vanish, so η₀ and the terms on N₀ in δ_w are small only for a background whose transverse
derivatives on N₀ of order at most N are close to those of G^♯. [[thm:tl5-hfg]] gives the conclusions of [[thm:tl5-hf]]
under sharpened constants: graded background bounds, and μ^(−3/2) in place of the factor μ^(−N) of S_F
([[sec:tl5-hfg]]).
```

### 2.8. chapters/87-ten-l5.md, lines 12092–12093 (md5 102eaeba528380ac7603eeddbef2c08b)

The last sentence of `rem:tl5-hfaleph-what` (line 12091 is unchanged).

Old (lines 12092–12093, 2 lines):

```text
N ≥ 6, the proof of (g) hold as stated there. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of
[[thm:tl5-hfaleph4]] and [[thm:tl5-hfaleph]] are established in this paper for no background at 10 l5.
```

New (3 lines):

```text
N ≥ 6, the proof of (g) hold as stated there. The hypotheses of [[thm:tl5-hfaleph4]] hold for the three backgrounds of
[[app:approximant]], with the data and the choices of their cases ([[thm:tl5-beyond]]); as for [[thm:tl5-hf]] and
[[thm:tl5-hf4]], those of [[thm:tl5-hfaleph]] are established in this paper for no background at 10 l5.
```

### 2.9. chapters/01-introduction.md, lines 158–160 (md5 4e6e04811fbff3a08f48bec349c51434)

The introduction's sentence on the prescribed wavelength (Appendix C's Placement item 3 names it).

Old (lines 158–160, 3 lines):

```text
high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a
prescribed wavelength of 10 l5; there existence holds where the solution is the seed and on a strip beyond it whose
width is not estimated ([[thm:ten-l5]]). [[ch:scope]] collects these statements.
```

New (5 lines):

```text
high-frequency theorem, whose expansion parameter is the wavelength over the curvature length, does not apply at a
prescribed wavelength of 10 l5; there existence holds where the solution is the seed and on a strip beyond it whose
width is not estimated ([[thm:ten-l5]]), and, at either seed, on the region {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2} less two
slivers of width at most 3/100 in u and 9/100 in v, in the wave gauge relative to an explicit reference metric
([[thm:tl5-beyond]]). [[ch:scope]] collects these statements.
```

### 2.10. chapters/00-front.md, lines 38–39 (md5 4aff1eb53a06d5866215971edc4d3d64)

The last clause of the abstract.

Old (lines 38–39, 2 lines):

```text
curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5
there is no separation of scales, existence holding where the solution is the seed and on a strip beyond it.
```

New (3 lines):

```text
curves of g_λ cross the boundary in a layer whose width tends to zero with λ; and at the physical wavelength 10 l5 there
is no separation of scales, existence holding where the solution is the seed, on a strip beyond it, and, in the wave
gauge relative to an explicit reference metric, on an explicit region crossed by the incoming wave.
```

### 2.11. chapters/03-theorems.md, lines 401–404 (md5 96b8f1503762381ac56b273b9ce5a9e6)

The item "Physical wavelengths" of the list of results (a list item with a two-space continuation indent).

Old (lines 401–404, 4 lines):

```text
- *Physical wavelengths.* An upper bound for λ0 at a numerical point, and an approximate value, which is not proved, of
  the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5
  there is no separation of scales, and existence holds where the solution is the seed and on a strip beyond it whose
  width is not estimated ([[thm:ten-l5]]).
```

New (5 lines):

```text
- *Physical wavelengths.* An upper bound for λ0 at a numerical point, and an approximate value, which is not proved, of
  the first stage's mean correction there ([[prop:lambda0]], [[rem:m22-value]]); at the prescribed wavelength 10 l5
  there is no separation of scales, and existence holds where the solution is the seed, on a strip beyond it whose width
  is not estimated ([[thm:ten-l5]]), and at either seed on the tilted domain of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}, in
  the wave gauge relative to an explicit reference metric ([[thm:tl5-beyond]]).
```

### 2.12. chapters/90-scope.md, lines 260–266 (md5 6c2ae85849c0545e8bcda3128e836eee)

The paragraph of the scope chapter on existence at 10 l5.

Old (lines 260–266, 7 lines):

```text
([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. No existence is claimed beyond the strip: the
continuation lemma, which applies stage by stage, needs an a priori estimate on a whole region, the axes included, and a
closing condition, and the residual bounds proved hold at points and on boxes of a region not of that form
([[lem:tl5-continuation]], [[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of
its constraint ([[lem:tl5-cip-shift]]). The size of the constant of a linear estimate on a numerical solution at the
first seed, and with it how far the closing condition of the continuation lemma lies from the residual bounds proved, is
a numerical observation that no proof uses ([[rem:tl5-constants]]).
```

New (13 lines):

```text
([[cor:tl5-cip-staged]]). So the regularity of the data is no obstruction. Beyond the strip the continuation lemma,
which applies stage by stage, needs an a priori estimate on a whole region, the axes included, and a closing condition
([[lem:tl5-continuation]]). The residual bounds proved for the two explicit metrics of [[sec:tl5-residuals]] hold at
points and on boxes of a region not of that form; those of the explicit reference metrics of [[app:approximant]] hold on
boxes that cover the region, and with them the hypotheses of the last existence theorem at level four of [[ch:ten-l5]]
hold. So at either seed a smooth vacuum metric that induces the data exists on the tilted domain
of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}, the region less two slivers of width at most 3/100 in u and 9/100 in v, in the
wave gauge relative to such a metric ([[thm:tl5-beyond]]). It is not claimed in the double-null gauge, which would need
the hypotheses of [[thm:tl5-dn]] for the reference metric, nor on any other region beyond the strip
([[rem:tl5-beyond]]). Beyond v = 1/2 the shift on the outgoing data cone is the solution of its constraint
([[lem:tl5-cip-shift]]). The size of the constant of a linear estimate on a numerical solution at the first seed, and
with it how far the closing condition of the continuation lemma lies from the residual bounds of [[sec:tl5-residuals]],
is a numerical observation that no proof uses ([[rem:tl5-constants]]).
```

### 2.13. Optional bookkeeping (not chapter text)

- **OUTLINE.md l.130** reads "Chapter 87: {#thm:ten-l5} existence at 10 l5 where the solution is the seed, and why not
  beyond." If the outline lists exported keys, add `{#thm:tl5-beyond}`. A suggested text: "Chapter 87: {#thm:ten-l5}
  existence at 10 l5 where the solution is the seed and on a strip beyond it; {#thm:tl5-beyond} existence on the first
  stage for three explicit backgrounds."
- **The crosswalk of chapter 87** (row 191 is `rem:tl5-beyond`). Add a row for `thm:tl5-beyond` in the file's form: the
  label, the source as the proof file and commit at which this draft is merged, the source name, and a note. A
  suggested note: "new: existence beyond the strip for (1, D_A), (2, D*), (1, D*), wave gauge; DECISIONS 2026-12-13".
  Update row 191's note to "rewritten: what is claimed beyond the strip".

### 2.14. proofs/P-APPC2.md, lines 1316–1320 and Placement item 2 (md5 a0e957744ba5f030344d021d992104e3)

Appendix C, before or at its merge (review findings M1 and M2): hypothesis (b) of `thm:tl5-hfaleph4` gets markers of its
own, and the closing of the targets marker names the numbers through which Step 3 shows the condition on 𝔰₁.
Lines 1316–1320 are appendix text (the paragraph after `lem:appc-closing`); Placement item 2 is merge instruction.

Old (lines 1316–1320, 5 lines):

```text
The certificates, held against their targets as in [[sec:appc-norm]], give the first two hypotheses of
[[lem:appc-closing]], since the printed ϱ_t is at most ϱ^♯/10 and the printed f gives 2f 𝒮₀[𝒢] ≤ s_ℵ ε^♯/10. The other
two are conditions on the data of [[thm:tl5-hfaleph4]]. Its hypothesis (b), on the rates, is not shown by the
certificates: it is a condition on the rates of the case, which follows by (a) of [[lem:tl5-hfxi-rates]] from one on
each set of a finite covering of D^κ, and the rates are entered with the targets [[pending:computational-appc-targets]].
```

New (7 lines):

```text
The certificates, held against their targets as in [[sec:appc-norm]], give the first two hypotheses of
[[lem:appc-closing]], since the printed ϱ_t is at most ϱ^♯/10 and the printed f gives 2f 𝒮₀[𝒢] ≤ s_ℵ ε^♯/10. The other
two are conditions on the data of [[thm:tl5-hfaleph4]]. Its hypothesis (b), on the rates, is not shown by the
certificates: it is a condition on the rates of the case, which follows by (a) of [[lem:tl5-hfxi-rates]] from one on
each set of a finite covering of D^κ. The rates are entered with the targets [[pending:computational-appc-targets]], and
that condition is shown for each case on a covering of its tilted domain [[pending:computational-appc-rates-1a]]
[[pending:computational-appc-rates-2d]] [[pending:computational-appc-rates-1d]].
```

Placement item 2: at the end of the bullet of `[[pending:computational-appc-targets]]`, which ends at line 1472
("... and the numbers 𝒢^ϱ_ij are entered with the certificates."), add:

```text
  The marker closes only with, for each case, numbers k₃^Ξ ≥ sup_(D^κ) k₃ and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)] bounded as in
  [[lem:tl5-hfxi-theta]] (b), with 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ), so that 𝔰₁ satisfies
  [[eq:tl5-hftheta-s1]], and with the numbers of [[eq:appc-split]] proved bounds of the constants with index ℵ.
```

and after that bullet, before the bullet of `[[pending:computational-appc-1a]]` (line 1473), insert:

```text
- [[pending:computational-appc-rates-1a]], [[pending:computational-appc-rates-2d]] and
  [[pending:computational-appc-rates-1d]]: hypothesis (b) of [[thm:tl5-hfaleph4]] for each case, which the certificates
  of the residual do not give. For each case: a finite covering 𝒰₁, …, 𝒰_L of the tilted domain, and on each set the
  matrices 𝔐̄_ℓ, Ē_(o,ℓ), Ē_(i,ℓ) and the numbers α_ℓ, β_ℓ of [[lem:tl5-hfxi-rates]] for 𝔐 := 𝔅_N, ℰ_o := E_o^N,
  ℰ_i := E_i^N with N = 4 and the rates (1 − ϑ₁) a_o and (1 − ϑ₂) a_i of the case, each bound proved, with 𝔘_ℓ positive
  semidefinite on every set. For (1, D_A) the inputs are the enclosures of the rate test that the author's decision
  of 2026-12-13 runs (E); for (2, D*) and (1, D*) no run is planned yet.
```

### 2.15. chapters/87-ten-l5.md, lines 2010–2013 (md5 102eaeba528380ac7603eeddbef2c08b)

The overview of `sec:tl5-wg` (review finding n). The passage to the double-null gauge is said to hold under conditions,
as at sites 2.3 and 2.5. Recommended: the solution of `thm:tl5-beyond` is close to ĝ, and the sentence as it stands
reads as putting every solution close to ĝ into the double-null gauge.

Old (lines 2010–2013, 4 lines):

```text
[[sec:tl5-dn]] then puts a solution close to ĝ into the double-null gauge of [[sec:cone-constraint]] on an explicit
region ([[thm:tl5-dn]]). We use the notation of [[sec:tl5-cip-form]]: 𝒬 = ℝ² × S³, the group G = O(2) × O(2)
acting on S³, charts y of S³ with indices A, B, C running over 1, 2, 3, the regions N₀, N₁, N = N₀ ∪ N₁ and
S = N₀ ∩ N₁ of [[def:tl5-cip-data]], and D̄:
```

New (4 lines):

```text
[[sec:tl5-dn]] then puts a solution close to ĝ into the double-null gauge of [[sec:cone-constraint]] on an explicit
region, under explicit conditions on the two metrics ([[thm:tl5-dn]]). We use the notation of [[sec:tl5-cip-form]]:
𝒬 = ℝ² × S³, the group G = O(2) × O(2) acting on S³, charts y of S³ with indices A, B, C running over 1, 2, 3, the
regions N₀, N₁, N = N₀ ∪ N₁ and S = N₀ ∩ N₁ of [[def:tl5-cip-data]], and D̄:
```

## 3. The proof in outline, with the labels it rests on

- **Lead paragraph.** The regions are `eq:appc-regions`; the tilted domain is `def:tl5-wg-domains` with
  κ = κ′ = 1/100 and v* = 7/2; its two conditions hold as 3/100 < u* + 10 and (u* + 10)/100 < 3; and
  D^κ(D_A) ⊂ D^κ(D*) because τ₁ ≤ −2 implies τ₁ ≤ −11/10 and D_A ⊂ D*.
- **Step 1: ĝ is a background on 𝒪̂ ⊃ D̄ ∪ N⁺.** ĝ is defined by `def:appc-approximant`, with the parameters of
  `sec:appc-parameters`. R > 0 on D follows from three things:
  - `lem:appc-analytic` (Re R ≥ r_s − q_R > 0 on each element's box), through `prop:appc-element-bound`, `sec:appc-box`
    and `sec:appc-spot`, for every element. Every element's use interval meets D^κ, by `def:appc-layouts`, so every
    element carries targets and a certificate (`sec:appc-norm`). The corners, recomputed by the reader with rational
    bounds, are u = −4.181156, −2.066352, −3.175470 and −1.485411.
  - `eq:appc-seedform`, with Σ χ_i ψ_j = 1.
  - `lem:appc-pou` (b): the weights are nonnegative and supported in U_ij.

  On N₀⁺, R = R_s > 0 by `eq:appc-seedform` and `lem:tl5-seed` (a). Then `lem:appc-approximant` (a) gives
  `def:tl5-wg-background`.
- **Step 2: G^♯ is data in the wave gauge.** `cor:tl5-wg-data-first-stage` applies, with u* < u⁺ < −1 < u₀ by
  `lem:tl5-seed` (a). (X) and (T) hold on N₀⁺ by `thm:tl5-xt` (a), from `lem:appc-approximant` (b) (contact of order
  4 with the seed). On N₁ they hold by `thm:tl5-xt` (c), through `eq:tl5-xt-condition-general` at v* = 7/2 and
  κ_m = 1/100 with ε₀ and ε₁ of `lem:tl5-xt-gauge` (c), under the gauge markers. So `thm:tl5-wg` and
  `lem:tl5-continuation` apply.
- **Step 3: the hypotheses of `thm:tl5-hfaleph4`, at N = 4, in the setting of `sec:appc-outcomes`.**
  - The setting: 𝔰₁ satisfies `eq:tl5-hftheta-s1` by `lem:tl5-hfxi-theta` (b), which `rem:tl5-hfaleph-what` carries
    to `thm:tl5-hfaleph4`, with k₃^Ξ and 𝔰_θ^Ξ entered with the targets.
  - `lem:appc-closing` gives (a) and (c) from four inputs. The first two are ϱ ≤ ϱ^♯/10 and
    𝒮[s₄[2R̂ic]] ≤ s_ℵ ε^♯/10, from the certificates held against their targets (`sec:appc-norm`). The last two are
    δ_w ≤ ε^♯ and η₀ ≤ η₀^♯, from `lem:appc-data`.
  - (b), on the rates, comes from `lem:tl5-hfxi-rates` (a): the matrices 𝔘_ℓ are positive semidefinite on a finite
    covering, under the rate markers of site 2.14. (b) also gives the admissibility of a_o, a_i that the setting asks,
    the condition being nondecreasing in the rates.
- **Step 4: the solution.**
  - `thm:tl5-hfaleph4` gives the solution, with the other conclusions of `thm:tl5-hf4`; `lem:appc-closing` gives
    𝔰 ≤ 𝔰_*^ℵ ≤ (31/40) 𝔰₁.
  - Through the proofs it repeats, back to `thm:tl5-hfc` and `thm:tl5-hf4`, it obtains g from `lem:tl5-hfc-cont`,
    the form of `lem:tl5-continuation` with a threshold below 2A, with y_σ = Y_σ of `def:tl5-hf-norm`.
  - `thm:tl5-wg` (F4_W) gives (a)–(c) of `def:tl5-cip-development` on N₀ ∪ N₁ = N⁺ ∩ D^κ, which is part (a). (F2_W)
    gives the uniqueness of (b).
- **Step 5: the region D_A.**
  - The same ĝ, u⁺ ∈ (−11/10, −1), g_N and G^♯ serve with u* = −2. G^♯ depends only on ĝ and g_N on N⁺
    (`thm:tl5-wg-data`), and (W1)–(W4) of `def:tl5-wg-data`, stated with N₀⁺ and N⁺, are pointwise conditions on N⁺
    alone.
  - The restriction is therefore a solution of the reduced problem on D^κ(D_A). (F4_W) gives part (a) for D_A, and
    (F2_W) gives its uniqueness.

## 4. The markers the statement depends on

The theorem is written to be true as stated once every marker below closes and the prerequisite merges of section 0 are
made. It proposes three new markers, the rate markers of site 2.14, which Appendix C carries once that change is made.

Already carried by Appendix C (`proofs/P-APPC2.md`, a0e95774):

| marker | used in | for |
|---|---|---|
| `[[pending:computational-appc-parameters]]` | Step 1 | the parameters with which the rule defines each case's ĝ |
| `[[pending:computational-appc-1a]]`, `-2d`, `-1d` | Steps 1 and 3 | every element certified for each case: R > 0 on D (Step 1); the first two hypotheses of `lem:appc-closing` (Step 3) |
| `[[pending:computational-appc-spot]]` | Step 1 | r_s and q_R, which are the parameters of the certificates |
| `[[pending:computational-appc-targets]]` | Step 3 | the setting of `thm:tl5-hfaleph4` (rates, 𝔰₁ with k₃^Ξ and 𝔰_θ^Ξ, ϑ₁, ϑ₂, r_ℵ, s_ℵ, the split) |

Proposed by S-DATA in the form R-S-DATA asked for (`notes/reports/S-DATA.md` l.424–435), not yet in the tree:

| marker | used in | for |
|---|---|---|
| `[[pending:lem-appc-data]]` | Step 3 | the proof of `lem:appc-data` |
| `[[pending:computational-appc-data-1a]]`, `-2d`, `-1d` | Step 3 | enclosures of η₀ and δ_w for each case (η₀ ≤ η₀^♯, δ_w ≤ ε^♯) |
| `[[pending:computational-appc-gauge-1a]]`, `-2d`, `-1d` | Step 2 | enclosures of ε₀, ε₁ and K̄₁ for each case, and the condition of `thm:tl5-xt` (c) |

Proposed by this fixed copy (site 2.14), to be added to Appendix C:

| marker | used in | for |
|---|---|---|
| `[[pending:computational-appc-rates-1a]]`, `-2d`, `-1d` | Step 3 | hypothesis (b) of `thm:tl5-hfaleph4` for each case: 𝔘_ℓ positive semidefinite on a finite covering of D^κ |

**Which markers each part needs.** Each case of parts (a) and (b) needs `parameters`, `targets`, `spot` and
`lem-appc-data`, together with that case's suffixed markers in the four families `appc`, `appc-data`, `appc-gauge` and
`appc-rates` (`-1a` for (1, D_A), `-2d` for (2, D*), `-1d` for (1, D*)).

Part (c) uses only the D* cases. At the first seed it needs `-1d`, not `-1a`; at the second seed it needs `-2d`. So
D_A is covered at both seeds even if (1, D_A) never closes, and (1, D_A) is then a second, independent route at the
first seed.

## 5. What I could not settle

1. **How to read "concludes about the background and the vacuum family".**
   - In chapter 87, "background" is the technical name of ĝ (`def:tl5-wg-background`). The decision cannot mean that,
     since it makes ĝ "not the subject of the conclusion".
   - I followed SCOPE-W l.251: "If it names ĝ, the restriction gives the D_A statement with (1, D*)'s ĝ".
   - So part (a) names only the seed, the problem's data and the vacuum metric. ĝ appears in (b) and (c), because the
     brief asks for the gauge and for uniqueness, and both are relative to ĝ.
   - The closeness the proof gives, |g − ĝ|_k̂ < κ_m/2 and 𝔰 ≤ (31/40) 𝔰₁, is stated in `rem:tl5-beyond`, not in the
     theorem. If the author wants it in (b), Step 4 already proves it: add one clause.
2. **Hypothesis (b) of `thm:tl5-hfaleph4`, the admissibility of the rates, has no certificate named for it.**
   - `lem:appc-closing` does not give (b).
   - Appendix C (l.1318–1320) says only that (b) "follows by (a) of `lem:tl5-hfxi-rates` from one on each set of a
     finite covering of D^κ, and the rates are entered with the targets `[[pending:computational-appc-targets]]`".
   - Step 3 cites that marker and says what must be shown: the matrices 𝔘_ℓ are positive semidefinite on each set of
     the covering.
   - The decision of 2026-12-13 (first item) provides enclosures of the rate test's inputs for (1, D_A) only.
   - For (2, D*) and (1, D*) I found no plan that certifies the rate test. Either the targets marker's closing must
     include the rate test for every case, or Appendix C should admit a marker of its own for it, for example
     `[[pending:computational-appc-rates]]` with the three suffixes. If so, Step 3's second citation of the targets
     marker becomes that marker.
   - *Settled by the review (M1).* No certificate covers (b) for any case. The fixed copy adds
     `[[pending:computational-appc-rates-1a]]`, `-2d` and `-1d` (site 2.14), and Step 3 cites them. SCOPE-W does plan
     E per case for D* (l.95–150), but no decision runs it.
3. **R > 0 on the region is used but not stated in Appendix C.**
   - `lem:appc-approximant` assumes R > 0 on an open 𝒪 ⊂ {ξ < 0} containing the region. Step 1 derives that from the
     element bounds of `lem:appc-analytic` and the partition of unity.
   - That needs every element certified, while Appendix C asks for a certificate only of an element whose use interval
     meets D^κ.
   - I showed that every element's use interval meets D^κ, by the corner of least ξ and least v (`def:appc-layouts`).
     The corner's u is −10 for the first elements. For the others it is −1 + sinh(c_(i−1) − d)/500, which I computed
     as about −4.1812 for (1, D_A), −2.0664 for (2, D*), and −3.1755 and −1.4854 for (1, D*). The corner's v is 1/2 or
     2 − 3/80.
   - A checker should recompute these corners from the breakpoints c_i and d of `def:appc-layouts`. If a later layout
     adds an element near u*, the claim "every element" must be checked again.
   - A one-line corollary in Appendix C ("under the certificates, R ≥ min(r_s − q_R) > 0 on the region") would let
     Step 1 cite it instead.
   - *The review* recomputed the corners with rational bounds: −4.181156, −2.066352, −3.175470, −1.485411; τ₁ is at
     most −4.1665 and −1.4708 there and τ₂ at most 2.0477. "Meets" is what is needed: each certificate covers its whole
     box 𝔅 ⊃ U_ij, and the U_ij cover the region.
4. **K̄₁ is enclosed per case, not taken from `lem:tl5-xt-k1`.** That lemma bounds K₁ only when ĝ = g_N on N₁, which is
   false for an approximant. Step 2 takes K̄₁ ≥ K₁ from the gauge markers, which S-DATA (l.431–432, B6 at l.495) lists
   as enclosing ε₀, ε₁ and K̄₁. I did not check how K̄₁ is defined in `thm:tl5-xt` beyond what the brief and S-DATA say.
   *Settled by the review.* `thm:tl5-xt` (c) itself takes any K̄₁ ≥ K₁, K₁ given by the formula of `lem:tl5-xt-gauge`
   (a); Step 2 is right as written.
5. **u⁺ is fixed below −1.**
   - Appendix C's fields are defined only for u < −1, so the theorem takes u⁺ ∈ (u*, −1). That is S-DATA's
     (u*, min(u₀, −1)), since u₀ > −0.77.
   - For D* this leaves (−11/10, −1). The data and gauge enclosures must be formed with a u⁺ in that interval.
   - I did not establish that G^♯ on N₀ ∪ N₁ is independent of u⁺, so the uniqueness in (b) and (c) is stated for a
     fixed u⁺.
   - *Settled by the review.* G^♯ at the points of N is given by `thm:tl5-wg-data` from ĝ and g_N on N⁺ alone, and
     (W1)–(W4) are conditions on N⁺ alone; so the solution does not depend on the choice of u⁺ ∈ (u*, −1), and the
     statement may keep "u⁺ ∈ (u*, −1)" as it is.
6. **Uniqueness is within the reduced problem relative to ĝ, and nothing geometric across gauges is claimed.** The
   remark says plainly that each of the following is not claimed:
   - the metric is not claimed to be a solution in the sense of `def:tl5-problem`, which asks for the double-null form;
   - it is not claimed to agree with the strip solution of `thm:ten-l5` (b) after a change of coordinates;
   - it is not claimed to join the seed across v = 1/2 in a common chart;
   - the two metrics on D^κ(D_A) at the first seed, from (1, D_A) and from (1, D*), are not claimed to be isometric.

   I believe each could be proved (by geometric uniqueness for the characteristic problem in the wave gauge), but no
   result of the paper gives it.
7. **Which data.**
   - Part (a) says the data on N₁ are those of `def:tl5-problem`, "the incoming waves of `eq:cone-data` at
     λ = 10 l5", which is that definition's own wording.
   - The draft does not say they are the data of `thm:main`. Chapter 87 says its envelope is C³, "not an envelope of
     `thm:main`", and the remark keeps that: the metric is not asserted to be a member of `thm:main`'s family.
   - So "the high-frequency limit's vacuum member" is read as the vacuum spacetime of the problem at the prescribed
     wavelength. There is no separation of scales there, and no estimate against Vaidya or uniform in λ is claimed.
8. **A forward reference.**
   - `thm:tl5-beyond` stands in `sec:tl5-beyond` (l.3542), as C10 (b) and the brief ask. Its proof uses
     `thm:tl5-hfaleph4` (l.12000) and Appendix C.
   - This is not circular: `thm:tl5-hfaleph4`'s chain rests on `lem:tl5-continuation` and `lem:tl5-hfc-cont`, never on
     `thm:tl5-beyond`.
   - If the coordinator prefers no forward reference, the theorem can stand as a corollary after `rem:tl5-hfaleph-what`
     (after l.12093). The sentence at 87:3544–3546 would then point forward to it, and nothing else changes.
   - *Settled by the review.* The decision places the statement in sec:tl5-beyond; the placement after l.12093
     would not follow it and is not proposed.
9. **If the cases close at different times.**
   - The summary sites (the abstract, 01, 03, 87:21 and 87:602, 90) are written for both D* cases, "at either seed …
     {−10 ≤ u ≤ −11/10, …}".
   - The decision merges the statement "only when the certificates it rests on are complete". If that is read case by
     case and (1, D_A) closes first, the theorem must be cut to that case. The summary sites would then read "at the
     first seed, on the tilted domain of {−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}". I have not drafted that variant.
   - *Drafted by the review:* section 6 below.
10. **Provisional numbers.**
    - The targets, the parameters (P-APPC2 l.1374) and η₀^♯ (a model value until R₀, r_M0 and L_η are built, S-DATA
      §1.6) are provisional.
    - The statement quotes none of them. It fixes only the regions, κ = κ′ = 1/100 and v* = 7/2. The proof quotes the
      inequality of `thm:tl5-xt` (c) at those values, and the remark quotes (31/40) 𝔰₁ from `lem:appc-closing`.
    - So changes to the numbers alter nothing in the text, provided the closing numbers satisfy the inequalities.
11. **Sites checked and left unchanged.** Each still reads true with the new theorem:
    - the 24 sentences, other than 87:3630 and 12093 (both rewritten), saying that the hypotheses of a theorem of the
      hf chain "are established in this paper for no background at 10 l5": 87:5183, 5599, 5934, 6193, 6470, 6512, 6608,
      6815, 7099, 7293, 7481,
      7720, 7858, 8053, 8254, 8444, 8805, 9119, 9379, 9684, 9936, 11085, 11476, 11779. None names
      `thm:tl5-hfaleph4`. They stay true: the theorems they name have constants at least the ℵ ones, so their hypotheses
      are stronger, and the paper establishes them for no background;
    - 87:1997, which cites `rem:tl5-beyond` for what the lemma needs; the new remark keeps that paragraph;
    - 87:2010–2011, which describes what `thm:tl5-dn` does under its hypotheses;
    - 87:4747–4751 and 5155–5160, where the passage to the double-null gauge is already conditional ("If moreover the
      hypotheses of `thm:tl5-dn` hold");
    - 01:198–200, the appendix sentence, which is changed by Appendix C's own Placement item 3 and not here.

    The appendix's Placement item 3 says that `rem:tl5-beyond` and the closing remarks of `sec:tl5-beyond` "will cite
    `app:approximant` when the continuation theorem is stated; that change belongs to the file that states it". This
    draft does that: the lead, the theorem, `rem:tl5-beyond` and 87:21 cite it.
12. **Not checked by me.**
    - Whether a multi-step proof may stand in `sec:tl5-beyond`. The step heads follow the chapter's own form, for
      example "*Step 1 (a metric near q).*" at 87:2424.
    - Whether `assemble.py --check` passes with the insertion. I did not run it, since the prerequisite labels are not
      yet in the tree.

## 6. If the cases close at different times (added by the review)

The decision merges the statement only when the certificates it rests on are complete. Read case by case, the theorem is
merged with the cases whose markers have all closed, and the text changes as below. In every variant the abstract
(site 2.10), sites 2.3, 2.5, 2.14 and 2.15, and the parts of the remark on the double-null form, the strip solution, the
seed and `thm:main` stand as they are. When the remaining cases close, the text becomes the fixed copy as it stands.

**Variant A: (1, D_A) alone.** Markers: `parameters`, `spot`, `targets`, `lem-appc-data`, and the `-1a` marker of each
of the families `appc`, `appc-data`, `appc-gauge` and `appc-rates`.

- Lead paragraph, as chapter text:

```text
For an explicit background the hypotheses of the last of the level-four existence theorems, [[thm:tl5-hfaleph4]], hold,
and it gives, through [[lem:tl5-continuation]], a vacuum metric on the first stage at the first seed for
−10 ≤ u ≤ −2, less two thin slivers cut off by the tilts. The background is the approximant of [[app:approximant]] of
the case (1, D_A), named there by the first seed of [[def:tl5-seeds]] and the region D_A = [−10, −2] × [1/2, 7/2] in
(u, v) of [[eq:appc-regions]]. Put u* := −2, v* := 7/2 and κ = κ′ := 1/100, so that κ_m = 1/100, let
N₀ := [−10, −2] × {1/2} × S³ and N₁ := {−10} × [1/2, 7/2] × S³, and let D^κ(D_A) be the tilted domain D^κ of
[[def:tl5-wg-domains]], the set of points of [−10, −2] × [1/2, 7/2] × S³ with τ₁ := u + (v − 1/2)/100 ≤ −2 and
τ₂ := v + (u + 10)/100 ≤ 7/2, and D^κ_s(D_A) := D^κ(D_A) ∩ {τ₂ ≤ s}. The tilts satisfy the two conditions of that
definition, as 3/100 < 8 and 8/100 < 3; so N₀ ∪ N₁ ⊂ D^κ(D_A), and D^κ(D_A) is D_A × S³ less two slivers, of width at
most 3/100 in u along u = −2 and at most 8/100 in v along v = 7/2.
```

- Theorem: "Let (σ, D) be one of the cases (1, D_A), (2, D*) and (1, D*), and u*, N₀, N₁ and D^κ(D) as above."
  becomes "Let σ be the first seed and D = D_A, and u*, N₀, N₁ and D^κ(D_A) as above."; (a) and (b) stand with D = D_A;
  (c) is deleted.
- Proof: in Step 1 the corner clause keeps the case (1, D_A) only ("which is less than −4.18; so τ₁ < −4.16 < −2 and τ₂
  < 2.05 < 7/2, there"); the `-2d` and `-1d` markers are deleted in Steps 1 to 3; Step 5 is deleted.
- Sites 2.1, 2.2, 2.9, 2.11 and 2.12: "at either seed" becomes "at the first seed", "{−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}"
  becomes "{−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}", and "9/100 in v" becomes "8/100 in v".
- Site 2.4: "gives existence on explicit regions with three explicit backgrounds" becomes "gives existence on an
  explicit region with an explicit background".
- Site 2.6: "not at points with u > −11/10" becomes "not at the second seed, nor at points with u > −2"; the
  sentence "The two metrics that the theorem gives on D^κ(D_A) … are not claimed to be isometric." is deleted; "on
  D^κ(D)" becomes "on D^κ(D_A)".
- Site 2.7: "the backgrounds of [[app:approximant]]" becomes "the background of the case (1, D_A) of
  [[app:approximant]]".
- Site 2.8: "for the three backgrounds of [[app:approximant]], with the data and the choices of their cases"
  becomes "for the background of the case (1, D_A) of [[app:approximant]], with the data and the choices of that case".
- Site 2.12 also: "those of the explicit reference metrics of [[app:approximant]] hold on boxes that cover the region"
  becomes "those of an explicit reference metric of [[app:approximant]] at the first seed hold on boxes that cover such
  a region".

**Variant B: (2, D*) and (1, D*), before (1, D_A).** Markers: `parameters`, `spot`, `targets`, `lem-appc-data`, and
the `-2d` and `-1d` markers of the four families. Part (c) then carries D_A at both seeds.

- Lead: "For three explicit backgrounds" becomes "For two explicit backgrounds", and "one for each of the cases
  (1, D_A), (2, D*) and (1, D*)" becomes "one for each of the cases (2, D*) and (1, D*)"; the rest stands, D_A staying
  defined for part (c).
- Theorem: "one of the cases (1, D_A), (2, D*) and (1, D*)" becomes "one of the cases (2, D*) and (1, D*)"; (a) to (c)
  stand.
- Proof: in Step 1 the corner clause keeps the D* cases only; the `-1a` markers are deleted.
- Sites 2.1, 2.2, 2.7, 2.9, 2.11 and 2.12 stand. Site 2.4: "three" becomes "two". Site 2.8: "the three backgrounds of
  [[app:approximant]], with the data and the choices of their cases" becomes "the backgrounds of the cases (2, D*) and
  (1, D*) of [[app:approximant]], with the data and the choices of those cases".
- Site 2.6: the sentence on the two metrics on D^κ(D_A) at the first seed is deleted, as there is then one, from
  (1, D*).

**Variant C: one D* case, alone or with (1, D_A).** As Variant B with the one D* case, and:

- (2, D*) alone: the summary sites say "at the second seed" for "at either seed"; the remark adds "nor at the first
  seed"; part (c) holds at the second seed only, "At each seed" becoming "At the second seed".
- (1, D*) alone: as the line above with the seeds exchanged; part (c) holds at the first seed.
- (1, D_A) and (2, D*): the summary sites say "at the first seed on the tilted domain of {−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}
  and at the second on that of {−10 ≤ u ≤ −11/10, 1/2 ≤ v ≤ 7/2}", the slivers "at most 3/100 in u and 9/100 in v"; part
  (c) holds at the second seed only; the remark says "not at points with u > −2 at the first seed, nor with u > −11/10
  at the second", and the sentence on the two metrics is deleted.
- (1, D_A) and (1, D*): the summary sites say "at the first seed" for "at either seed"; part (c) holds at the first
  seed, and the sentence on the two metrics stands; the remark adds "nor at the second seed".
