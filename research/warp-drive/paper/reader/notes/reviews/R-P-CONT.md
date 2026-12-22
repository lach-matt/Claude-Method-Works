# R-P-CONT: reading of P-CONT's draft of the continuation statement

Read by R-P-CONT on 2026-12-13 and finished at 05:08 UTC (`date -u`). This is a line-by-line reading of
`S/pcont/P-CONT.md` (md5 78999e4d365dcfd76a063bcf4cfdbfad, 676 lines). I edited no repository file and committed
nothing. Below, S stands for the scratchpad.

**Read against** the files the draft names, each at the md5 the draft gives. I checked them at the start and again at
the end, when HEAD was 6eaba9e9, and they had not changed:

| file | md5 |
|---|---|
| chapters/87-ten-l5.md | 102eaeba528380ac7603eeddbef2c08b |
| chapters/01-introduction.md | 4e6e04811fbff3a08f48bec349c51434 |
| chapters/00-front.md | 4aff1eb53a06d5866215971edc4d3d64 |
| chapters/03-theorems.md | 96b8f1503762381ac56b273b9ce5a9e6 |
| chapters/90-scope.md | 6c2ae85849c0545e8bcda3128e836eee |
| proofs/P-APPC2.md (Appendix C) | a0e957744ba5f030344d021d992104e3 |
| notes/DECISIONS.md | 0a9eb3735967b03ae47ff8187437f044 |

The copy committed as `proofs/P-CONT.md` (eeb34c03, md5 606cabd51dcfa6fb5bf0912f56390b26) is the same draft. It
differs only in five rewrapped instruction lines (25 diff lines), none of them chapter text, so this reading covers it
too.

**Fixed copy:** `S/rpcont/P-CONT.fixed.md`. Every finding below is applied in it, and it lists the changes in its head
and in sections 2.14, 2.15 and 6.

## Verdict

**CONFIRMED WITH THE FIXED COPY.**

The theorem `thm:tl5-beyond` is true as stated, on condition that its markers close. The draft's proof is right in
structure and in almost every detail. However, two of the hypotheses of `thm:tl5-hfaleph4` that it relies on are not
carried in the draft to a certificate or to a lemma:

- hypothesis (b), on the rates (M1);
- the condition the theorem's setting places on 𝔰₁ (M2).

The fixed copy carries both. M1 needs a new marker family, `appc-rates`, which has to be added to Appendix C. The draft
itself raised that question in its section 5, item 2, and left it open. Every old text matches its file byte for byte.
With the fixed copy applied to a copy of the tree, `assemble.py --check` reports one problem: S-DATA's `lem:appc-data`
is undefined. That label is a prerequisite the merge condition already names. `lint.py` adds no hit beyond references
to labels defined in other files and the pending markers.

## Findings

Line numbers are those of the draft (P-CONT.md, md5 78999e4d) unless a file is named.

### M (false or unproved claim, missing hypothesis or certificate)

**M1. Hypothesis (b) of `thm:tl5-hfaleph4` has no certificate for any case.**

- *Where:* Step 3, l.146–148; section 4, l.551 and l.561; merge condition, l.23–24.
- *What is wrong:*
  - Step 3 says that (1 − ϑ₁)a_o and (1 − ϑ₂)a_i are admissible because the matrices 𝔘_ℓ are positive semidefinite on
    a finite covering of D^κ. It cites `[[pending:computational-appc-targets]]` for this.
  - That marker does not certify it. Appendix C l.1316–1320 says hypothesis (b) "is not shown by the certificates" and
    that "the rates are entered with the targets". The targets marker supplies the rates. It does not show the
    positive semidefiniteness.
  - No other marker covers it. The decision of 2026-12-13 provides enclosures for the rate test of (1, D_A) only (E),
    and it runs no D* references or pilots.
  - So the theorem would merge with a hypothesis that no closing marker covers. At D* it would also be a hypothesis
    for which no run is planned.
  - The draft saw the question (section 5, item 2, l.592–598) but left Step 3 citing the targets marker.
- *Fix (applied):*
  - Step 3's last sentence now ends "which holds for the case [[pending:computational-appc-rates-1a]]
    [[pending:computational-appc-rates-2d]] [[pending:computational-appc-rates-1d]]".
  - New site 2.14 changes Appendix C l.1316–1320 to name those three markers. It also adds a Placement bullet saying
    what each marker closes with: for each case, a finite covering of the tilted domain and, on each set, the proved
    bounds 𝔐̄_ℓ, Ē_(o,ℓ), Ē_(i,ℓ), α_ℓ and β_ℓ of `lem:tl5-hfxi-rates` for (𝔅₄, E_o⁴, E_i⁴) and those rates, with 𝔘_ℓ
    positive semidefinite on every set.
  - The bullet also records that the inputs for (1, D_A) are E's enclosures, and that for the D* cases no run is
    planned.
  - Section 4 and the merge condition list the family.

**M2. Step 3 does not show two conditions of `thm:tl5-hfaleph4`'s setting: the condition on 𝔰₁ and the admissibility
of a_o and a_i.**

- *Where:* Step 3, l.135–139.
- *What is wrong:*
  - The setting of `thm:tl5-hfaleph4` (87:12000) is inherited down to `thm:tl5-hftheta`. It asks for two things:
    - 𝔰₁ satisfies `eq:tl5-hftheta-s1`: 0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)) and
      𝔰₁ · sup (5/8)(1 − 𝔰₁)⁻¹ k₃ < 1, where the supremum is over D^κ;
    - a_o and a_i are admissible for (𝔅₄, E_o⁴, E_i⁴) (`def:tl5-hf4-constants`).
  - Step 3 lists 𝔰₁ and 𝔵^(z,Ξ) among the choices "entered with the targets", and then applies `lem:appc-closing`,
    whose own setting is that of `thm:tl5-hfaleph4`. It never shows the first condition. The supremum of k₃ over D^κ is
    not among the quantities that any marker certifies.
  - Hypothesis (b) concerns (1 − ϑ₁)a_o and (1 − ϑ₂)a_i, not a_o and a_i, so the second condition is not shown either.
- *Fix (applied):*
  - Step 3 now also takes numbers k₃^Ξ ≥ sup_(D^κ) k₃ and 𝔰_θ^Ξ ∈ (0, 𝔰_(θ,Θ)] satisfying
    𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_θ^Ξ) and 𝔰₁ < 8/(8 + 5k₃^Ξ), entered with the targets.
  - It cites `lem:tl5-hfxi-theta` (b), which holds in the setting of `thm:tl5-hfaleph4` by `rem:tl5-hfaleph-what`
    (87:12087–12088), for `eq:tl5-hftheta-s1`. As an aside, 𝔰₁ < 8/(8 + 5k) is equivalent to
    𝔰₁(5/8)(1 − 𝔰₁)⁻¹k < 1.
  - For a_o and a_i, Step 3 now adds that the left side of `eq:tl5-hf-admissible` is nondecreasing in the rates, as
    87:5111 uses, and that 0 < 1 − ϑ₁, 1 − ϑ₂ < 1. So (b) gives the setting's admissibility.
  - Site 2.14's Placement change makes the targets marker close only with k₃^Ξ and 𝔰_θ^Ξ as in
    `lem:tl5-hfxi-theta` (b), and with the numbers of `eq:appc-split` as proved bounds of the constants with index ℵ.
    That is the author's decision of 2026-12-04, which Placement item 2 records.

### m (gap or mislabel that changes no claim)

**m1. A prerequisite that is already merged.**

- *Where:* merge condition, l.25.
- *What is wrong:* the merge condition lists `P-APPCPEND` "before or with" Appendix C. It was merged at 56924576.
- *Fix (applied):* the fixed copy says so and drops it from the prerequisites.

**m2. Step 1 attributes to `sec:appc-norm` a rule that is not there.**

- *Where:* Step 1, l.106–107.
- *What is wrong:*
  - The draft says that an element "needs a certificate when its use interval U_ij has a point in D^κ
    ([[sec:appc-norm]])".
  - The appendix states the converse: "an element with no point of U_ij in the tilted domain needs no targets"
    (P-APPC2 l.1221).
  - Step 1 needs only that every element has such a point and so carries targets and a certificate, and the corner
    computation shows that.
- *Fix (applied):* "Indeed, every element (i, j) of the case has a point of its use interval U_ij in D^κ, and so carries
  targets and a certificate ([[sec:appc-norm]]): at the corner …".

**m3. The front sites say "relative to an explicit background".**

- *Where:* site 2.9 (01, l.417), site 2.10 (00, l.437), site 2.11 (03, l.460) and site 2.12 (90, l.485–489).
- *What is wrong:*
  - Outside chapter 87, "background" is the paper's name for the Vaidya metric. The abstract (00:13) says "The
    background is five-dimensional Vaidya", and 03:381 speaks of "the explicit two-dust background".
  - In 87, "background" is the technical term of `def:tl5-wg-background`.
  - The abstract and the summaries would therefore read as putting the gauge relative to a Vaidya-type metric. The
    decision itself makes ĝ "not the subject of the conclusion".
- *Fix (applied):*
  - Sites 2.9 to 2.11 say "relative to an explicit reference metric".
  - Site 2.12 says "the explicit reference metrics of [[app:approximant]]", "relative to such a metric" and "the
    hypotheses of [[thm:tl5-dn]] for the reference metric".
  - In 87, "background" stays.

**m4. The new `rem:tl5-beyond` asserts an unproved converse and names its comparison vaguely.**

- *Where:* site 2.6, l.339–340.
- *What is wrong:*
  - The remark says `thm:tl5-hfaleph4`'s constants are "at most those of the theorems it sharpens, so that their
    hypotheses imply its and not conversely".
  - The chapter proves the comparison with `thm:tl5-hflambda4` for the same choice of options (87:12082–12083). It
    proves no failure of the converse.
- *Fix (applied):* "whose constants are at most those of [[thm:tl5-hflambda4]] with the same choice of options, so that
  the hypotheses of that theorem imply its, the converse not being asserted".

### n (wording)

- **n1** (l.69–70). In the lead:
  - "the level-four existence theorem [[thm:tl5-hfaleph4]]" becomes "the last of the level-four existence theorems,
    [[thm:tl5-hfaleph4]]", since there are several;
  - "for u ≤ −11/10" becomes "for −10 ≤ u ≤ −11/10".
- **n2** (Step 4, l.154–158). The descriptive sentence on how the theorem obtains g is shortened to the chain of proofs
  and `lem:tl5-hfc-cont`. Its second half, on (H1)–(H4), restated the proofs it cites and is dropped. No claim of the
  step uses it.
- **n3** (Step 5, l.167–168). "(W1)–(W4) … are conditions at the points of N⁺ and of N₀ ∪ N₁, which for u* = −2 is part
  of …" becomes "(W1)–(W4) of [[def:tl5-wg-data]], stated there with N₀⁺ and N⁺ in place of N₀ and N, are conditions at
  the points of N⁺ alone". This is what the definition says, and it makes the independence from u* immediate.
- **n4** (site 2.6, l.335–338). The remark's "bound the corresponding quantities … over D^κ" now cites `sec:appc-norm`
  beside `lem:appc-closing`. The 𝔰 of "𝔰 ≤ (31/40) 𝔰₁" is now defined as "the quantity that [[thm:tl5-hf4]] bounds".
- **n5** (site 2.12, l.486). In chapter 90, "the last existence theorem of the chapter at level four" is ambiguous. It
  becomes "the last existence theorem at level four of [[ch:ten-l5]]".
- **n6** (87:2010–2013, not in the draft).
  - The overview of `sec:tl5-wg` says, without conditions, that `sec:tl5-dn` "puts a solution close to ĝ into the
    double-null gauge … on an explicit region".
  - With `thm:tl5-beyond` in place, the solution is close to ĝ, so the sentence reads as giving the double-null form
    that sites 2.3, 2.5 and the remark withhold.
  - New site 2.15 adds "under explicit conditions on the two metrics". It is recommended, not required, since the
    sentence is literally conditional on `thm:tl5-dn`.
- **n7** (l.26–27). The label count is wrong: the draft cites 62 labels, of which 60 are defined. With the fixed copy's
  additions it cites 71, of which 69 are defined. The two undefined are `thm:tl5-beyond` (defined by the insertion) and
  `lem:appc-data` (S-DATA's).
- **n8** (section 5). Items 2, 4, 5 and 8 are settled by this reading, and item 9 is drafted (section 6 of the fixed
  copy). The fixed copy marks each.
- **n9**. Six instruction lines exceed 120 characters (l.58, 178, 262, 289, 350, 659) and are rewrapped. The draft's
  other lines over 120 are the verbatim old text of 87:3617–3631 (121 characters, as the chapter has them) and table
  rows. Both are left as they are.

## What was checked (CHECK items 1–8)

**1. The statement.**

- *Part (a).* It names the seed, the problem's data and the vacuum metric only, so it meets "concludes about the
  background and the vacuum family" in the only reading the decision allows. In 87, "background" is ĝ, which the
  decision makes "not the subject of the conclusion".
- *Parts (b) and (c).* ĝ enters only here, as the reference of the gauge and of uniqueness. That is what the brief asks
  to be stated.
- *Regions and tilts.*
  - D_A = [−10, −2] × [1/2, 7/2] and D* = [−10, −11/10] × [1/2, 7/2] lie in {u < −1}, where ĝ's fields are defined.
  - With κ = κ′ = 1/100, the conditions of `def:tl5-wg-domains` hold: 3/100 < u* + 10 and (u* + 10)/100 < 3.
  - N₀ ∪ N₁ ⊂ D^κ(D).
  - The slivers are of width at most 3/100 in u and (u* + 10)/100 ≤ 0.089 < 9/100 in v.
  - D^κ(D_A) ⊂ D^κ(D*), because τ₁ ≤ −2 implies τ₁ ≤ −11/10.
- *First stage.* v* = 7/2 is within `cor:tl5-cip-staged` (a), which allows v* ∈ (1/2, 7/2], and u* < u₀ for both seeds.
- No sentence of the chapter beyond the twelve sites contradicts the statement. I searched for "strip", "no existence"
  and "10 l5". The draft's list (section 5, item 11) of 24 sentences of the hf chain saying "established in this paper
  for no background at 10 l5" was checked:
  - none of them names `thm:tl5-hfaleph4`;
  - each names a theorem whose constants are at least those with index ℵ, so its hypotheses are stronger and stay
    unestablished;
  - the two sentences that would become false, 87:3630 and 87:12092–12093, are rewritten at sites 2.6 and 2.8.
- 87:5178–5181 concerns the vanishing condition, not η₀ < 𝔰₁. `rem:tl5-constants` stands.

**2. The proof, step by step.**

- *Step 1.*
  - The corner values were recomputed with rational bounds. At the corner of least ξ and least v, u is at most
    −4.181156 or −2.066352 for D_A, and at most −3.175470 or −1.485411 for D*.
  - That gives τ₁ ≤ −4.1665 (D_A) and τ₁ ≤ −1.4708 (D*), and τ₂ ≤ 2.0477. All the draft's inequalities hold.
  - "Meets" suffices: each certificate covers the box 𝔅 ⊃ U_ij, and R > 0 is needed on all of D̄.
  - The partition-of-unity argument (`lem:appc-pou` (b), `eq:appc-seedform`) and the seed's R_s > 0 on N₀⁺ are right.
  - Its one flaw is m2.
- *Step 2.*
  - `thm:tl5-xt` (a) gives (X) and (T) on N₀⁺ from the agreement of the jets (`lem:appc-approximant` (b), order 3 in v).
  - 2ε₀ + 4.996 · 3 · e^(3K̄₁) ε₁ < 1/100 is `eq:tl5-xt-condition-general` at v* − 1/2 = 3 and κ_m = 1/100.
  - It gives ε₀ < 1/200 ≤ 1/4, as `lem:tl5-xt-gauge` (c) needs.
  - Correct.
- *Step 3.*
  - The use of `lem:appc-closing` is correct.
  - Its four inputs are each carried to a marker: certificates against targets, `sec:appc-norm`, and `lem:appc-data`
    with the enclosures.
  - The gaps are M1 and M2.
- *Step 4.*
  - The conclusions are those of `thm:tl5-hfaleph4`, with `thm:tl5-hf4`'s carried by it.
  - (F4_W) gives the jets of G^♯ on N₀ ∪ N₁ = N⁺ ∩ D^κ, and so (a)–(c) of `def:tl5-cip-development`.
  - (F2_W) gives uniqueness on every D^κ_s.
  - Correct, apart from n2.
- *Step 5.*
  - G^♯ depends only on ĝ and g_N on N⁺, and N⁺ and g_N do not depend on u*.
  - (W1)–(W4) are conditions on N⁺ alone.
  - So the D* data serve for u* = −2, and the restriction is the solution there by (F2_W) and (F4_W).
  - Correct, apart from n3.

**3. The rate hypothesis for D*.** This is M1.

- As the draft stood, no marker certified hypothesis (b) at any case.
- For (1, D_A), E's enclosures are the planned inputs.
- For (2, D*) and (1, D*), the decision of 2026-12-13 schedules nothing that certifies it. It runs no D* references or
  pilots, and E is for (1, D_A).
- So the D* cases, and with them part (c) and every "at either seed" of the sites, wait on a run the author has not yet
  scheduled. Section 6 of the fixed copy gives the text for merging (1, D_A) alone (Variant A) if that is how the
  markers close.

**4. The forward reference and circularity.**

- The statement sits in `sec:tl5-beyond` after `thm:tl5-hf` and before the level-four chain. It cites
  `thm:tl5-hfaleph4` (87:12000) and Appendix C ahead of itself.
- None of those cite `thm:tl5-beyond` or `rem:tl5-beyond`. Neither do `lem:tl5-continuation`, `thm:tl5-wg`,
  `thm:tl5-wg-data` or `thm:tl5-xt`. So there is no circle.
- The placement is the decision's ("in sec:tl5-beyond"). Placing it after 87:12093 would avoid the forward reference
  but contradict the decision. The chapter already makes forward references of this kind: `rem:tl5-constants`
  (87:3633), right after the insertion point, cites `def:tl5-hf-rates` (87:3876) and lemmas of the hf chain.

**5. The sites.**

- All twelve old texts match their files byte for byte. The two new sites (2.14, 2.15) also match, at application.
- After the change the paper says one thing beyond the strip:
  - the abstract, chapters 01, 03 and 90 and the four sentences of 87 that said no existence is claimed now state the
    theorem's scope;
  - the double-null form is withheld at sites 2.3, 2.5, 2.6 and (with n6) 2.15.
- Sites 2.9 to 2.12 needed m3, and site 2.6 needed m4 and n4.

**6. The variants.** The draft has no text for cases merging one at a time, and the decision merges only on complete
certificates. Section 6 of the fixed copy gives three variants:

- *A:* (1, D_A) alone, with a full lead text (slivers 8/100 in v, since u* + 10 = 8).
- *B:* the two D* cases first. Part (c) then carries D_A at both seeds.
- *C:* one D* case, alone or with (1, D_A).

Each variant names its markers and every sentence that changes in the theorem, the proof and the sites. Part (c) needs
`-1d` at the first seed and `-2d` at the second, not `-1a`. So (1, D_A) is an independent second route at the first
seed.

**7. Labels, markers, assemble and lint.** These were run only on a copy, `S/rpcont/tree/`, which has chapters/,
assemble.py, lint.py and OUTLINE.md, with `chapters/97-approximant.md` made from P-APPC2 l.1–1353 (Placement item 1).

- *Baseline* (copy without the change): `assemble.py --check` gives labels 5604, problems 0, exit 0.
- *With the fixed copy applied:*
  - `assemble.py --check` gives labels 5605 (the new theorem) and one problem: undefined `lem:appc-data` at
    87-ten-l5.md:3701. That is S-DATA's label, a stated prerequisite. Exit 1, as expected until S-DATA merges.
  - `lint.py` was run on each changed file against the same file unchanged. The new hits are only references to labels
    defined in another file (`app:*`, `sec:appc-*`, `lem:appc-*` and the others in 97; `thm:tl5-beyond`,
    `sec:tl5-residuals` and `thm:tl5-dn` in 87) and `[[pending:…]]` lines.
- *Labels:* lowercase. One new definition, `thm:tl5-beyond`.
- *Markers:*
  - `parameters`, `spot`, `targets` and `appc-1a/2d/1d` are already in Appendix C.
  - `lem-appc-data`, `appc-data-1a/2d/1d` and `appc-gauge-1a/2d/1d` are S-DATA's proposed markers.
  - `appc-rates-1a/2d/1d` are new (M1).

**8. Chapter-text rules.** All added chapter text (198 lines across the six files) was checked:

- every line is at most 120 characters, counted in characters, not bytes;
- there is no file or program name and no code;
- labels are lowercase;
- there is no AI language;
- it is in the chapter's own form (the step heads follow the multi-step proofs of 87).

The one "We" in added text is the retained old sentence of 87:2011.

## Merge condition, as it should stand

The theorem is merged with exactly the cases whose markers have all closed, in the text of the fixed copy or of its
section 6 variant for those cases.

1. For each case stated, every marker below closes:
   - `[[pending:computational-appc-parameters]]`;
   - `[[pending:computational-appc-spot]]`;
   - `[[pending:computational-appc-targets]]`, including k₃^Ξ, 𝔰_θ^Ξ and the proved bounds of `eq:appc-split`, as
     site 2.14 adds to Placement item 2;
   - `[[pending:lem-appc-data]]`;
   - that case's suffix (`-1a` for (1, D_A), `-2d` for (2, D*), `-1d` for (1, D*)) in each of the four families
     `computational-appc`, `computational-appc-data`, `computational-appc-gauge` and the new
     `computational-appc-rates`.
2. Appendix C (`proofs/P-APPC2.md`) is merged as `app:approximant` by its Placement items 1 to 3, with site 2.14
   applied before or at that merge.
3. S-DATA's `lem:appc-data` is merged into Appendix C with its markers admitted.
4. `P-APPCPEND` is already merged (56924576), so nothing more is needed for it.
5. For the D* cases, a rate-test run for (2, D*) and (1, D*) has to be scheduled by the author, since none is planned.
   Until then only Variant A can close.

## Files

- Review: `S/reader/reviews/R-P-CONT.md` (this file).
- Fixed copy: `S/rpcont/P-CONT.fixed.md`.
- Working files: `S/rpcont/` holds `NOTES.md` (resume notes), `chkold.py` (old-text match), `corners.py` (corner
  bounds), `build/` (the wrap and the stages of the fixed copy), `tree/` and `treebase/` (the copies on which assemble
  and lint ran), `lint_*.txt` and `lintbase_*.txt`.
