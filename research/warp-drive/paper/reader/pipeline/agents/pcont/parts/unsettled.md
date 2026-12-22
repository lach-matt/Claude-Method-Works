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
4. **K̄₁ is enclosed per case, not taken from `lem:tl5-xt-k1`.** That lemma bounds K₁ only when ĝ = g_N on N₁, which is
   false for an approximant. Step 2 takes K̄₁ ≥ K₁ from the gauge markers, which S-DATA (l.431–432, B6 at l.495) lists
   as enclosing ε₀, ε₁ and K̄₁. I did not check how K̄₁ is defined in `thm:tl5-xt` beyond what the brief and S-DATA say.
5. **u⁺ is fixed below −1.**
   - Appendix C's fields are defined only for u < −1, so the theorem takes u⁺ ∈ (u*, −1). That is S-DATA's
     (u*, min(u₀, −1)), since u₀ > −0.77.
   - For D* this leaves (−11/10, −1). The data and gauge enclosures must be formed with a u⁺ in that interval.
   - I did not establish that G^♯ on N₀ ∪ N₁ is independent of u⁺, so the uniqueness in (b) and (c) is stated for a
     fixed u⁺.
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
9. **If the cases close at different times.**
   - The summary sites (the abstract, 01, 03, 87:21 and 87:602, 90) are written for both D* cases, "at either seed …
     {−10 ≤ u ≤ −11/10, …}".
   - The decision merges the statement "only when the certificates it rests on are complete". If that is read case by
     case and (1, D_A) closes first, the theorem must be cut to that case. The summary sites would then read "at the
     first seed, on the tilted domain of {−10 ≤ u ≤ −2, 1/2 ≤ v ≤ 7/2}". I have not drafted that variant.
10. **Provisional numbers.**
    - The targets, the parameters (P-APPC2 l.1374) and η₀^♯ (a model value until R₀, r_M0 and L_η are built, S-DATA
      §1.6) are provisional.
    - The statement quotes none of them. It fixes only the regions, κ = κ′ = 1/100 and v* = 7/2. The proof quotes the
      inequality of `thm:tl5-xt` (c) at those values, and the remark quotes (31/40) 𝔰₁ from `lem:appc-closing`.
    - So changes to the numbers alter nothing in the text, provided the closing numbers satisfy the inequalities.
11. **Sites checked and left unchanged.** Each still reads true with the new theorem:
    - the 24 sentences, other than 87:3630 and 12093 (both rewritten), saying that the hypotheses of a theorem of the
      hf chain "are established in this paper for no background at 10 l5": 87:5183, 5599, 5934, 6193, 6470, 6512, 6608, 6815, 7099, 7293, 7481,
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
