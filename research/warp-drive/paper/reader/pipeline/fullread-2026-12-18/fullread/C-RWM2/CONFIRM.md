# C-RWM2: confirming read of the final repair of thm:loc-t5 (printed Chapter 53)

Reader: C-RWM2. Input: R-RWM2's `patches.final.json` (11 patches, md5 9651b0da5decbf49f6599022699f2eed) and
`optional-nonneg.json` (2 patches, md5 048e6dc3d4e01c27f05edc5da63ab1fe), R-RWM2's `REVIEW.md`
(7831723460a743f1300167fd9d6a3f71). The text was built with `sh $S/merge/run_trial24.sh $S/fullread/C-RWM2/base`.
`base-run.log` is byte-identical to `merge/trial24.log`: 81 lists, 463 applied, 0 conflicts, 2 skipped ids, and no
new line over 120. All 13 R-RWM2 patches applied. Line numbers below are those of the applied text
`checks/work/83-localised-data.md`.

## Verdicts

| Item | Subject | Verdict | Highest grade found | Confidence |
|---|---|---|---|---|
| 1 | RWM2-c: U′ (= U_2), its properties, reading back to U | CONFIRMED WITH CHANGES | n | 90% |
| 2 | RRWM2-d and (d)'s application of the lemma | CONFIRMED (one wording change, carried from item 1) | n | 90% |
| 3 | optional-nonneg.json: exactness, every use of q_A ≥ 0 | CONFIRMED WITH CHANGES | **m** | 85% |
| 4 | lem:loc-t5-tubes note | n, patched | n | 85% |
| 5 | Read-through of sec:loc-t5; R-RWM2's constants table | CONFIRMED (table); n items recorded, unpatched | n | 85% |
| Set | The 13 patches + 4 new, as `patches.final.json` (17) | **CONFIRMED WITH CHANGES** | m | 85–90% |

Nothing is graded M, and there is no REPAIR NEEDED. The single m was opened by the restatement in
optional-nonneg.json and is closed by four sentences (CRWM2-cut).

## Item 1: RWM2-c, U′ and reading back to U

**What the lemma needs of U_2.** lem:loc-t5-uniqueness (3868) needs:
- a smooth G-invariant state on a neighbourhood 𝒪 of R′ that solves eq:class-system in the gauge relative to Ĝ′;
- Θ_2^A = div_(g_2) P_2^A wherever the phase of A is defined;
- the phase of A defined near the union of the curves of P_1^A from 𝒦_A^+, and near the support of its density;
- a density that vanishes on the past faces off a compact 𝒦_A^0 in the interior of 𝒦_A″;
- agreement with U_1, to all orders, on the past faces, with the components of family A only on 𝒦_A^+.

**What R-RWM2 printed.** U_2 was "the state U with each Θ_A replaced by div_g P_A on 𝒯_A^♯ (the U′ of the proof of
lem:loc-t5-constraints)".
- It has U's metric, phases and densities, so it solves eq:class-system as U does. That system (def:class-system)
  is in (g, u_A, q_A) alone, so Θ_A does not enter it.
- On 𝒯_A^♯ it has Θ_A = div_g P_A.
- It agrees with U to all orders on N near 𝒦_A^♯, because by lem:loc-t5-past Δ_A := Θ_A − div_g P_A vanishes with all
  its derivatives on N ∩ {ζ_A = 1} ⊃ 𝒦_A^♯.

**Defect (n).** The replacement was made only on 𝒯_A^♯. The constraints proof shows Δ_A = 0 only on {κ_A = 1} ⊃ 𝒯_A,
and supp κ_A ⊂ 𝒯_A^♯. Between 𝒯_A and ∂𝒯_A^♯, Δ_A is not known to vanish, so the U_2 printed can jump in its Θ_A
component across ∂𝒯_A^♯. The lemma states "U_i smooth … on a neighbourhood 𝒪".

In substance this is harmless. The lemma's proof uses family A of U_2 only where its phase is defined and through q_A,
which vanishes off 𝒯_A. But the hypothesis as stated was not met.

The fix is to replace Θ_A everywhere. P_A = g⁻¹p_A is defined, and div_g P_A is smooth, on the whole domain, whether or
not p_A is closed there. This U′ is smooth and global. It is also what the chapter's earlier, parallel definition says
(3027: "let U′ be U with Θ_A replaced by div_g P_A").

The constraints proof's uses of U′ survive the change:
- the bounds (M, c) come from the norm of lem:loc-t5-existence, which controls div_g P_A everywhere;
- "U − U′ has the components Δ_B only" holds globally;
- the leaves and arcs used lie in supp κ_A ⊂ 𝒯_A^♯, where div_g P_A = □_g(−u_A).

So:
- CRWM2-uprime: "Let U′ be U with each Θ_A replaced by div_g P_A, which is □_g(−u_A) on 𝒯_A^♯."
- RWM2-c: "U_2 the U′ of the proof of lem:loc-t5-constraints, the state U with each Θ_A replaced by div_g P_A".

**Hypotheses on 𝒦_A^0, 𝒦_A″, 𝒦_A^+ and the phases.** Each is checked in (c).
- 𝒦_A^0 must lie in the interior of 𝒦_A″ relative to the faces. 𝒦_A″ contains the η-neighbourhood of 𝒦_A^0 in the
  past faces, and 𝒦_A″ ⊂ int 𝒦_A′ needs 𝒦_A^0 ⊂ int 𝒦_A′. That holds because 𝒦_A ⊂ int 𝒦_A′ in N and the past faces of
  R′ lie in the edges, that is, in N. The text did not say so. I added (n): "which lies in the interior of 𝒦_A′ as
  these faces lie in the edges of Q1".
- The cap condition at δ_3 and the crossing on 𝒦_A″ and 𝒦_A^+ follow from (F-a) and (F-b) for 𝒦_A′, with ε and ε_2
  small depending only on allowed quantities, as printed.
- The phases of A are defined near the curves of P_1^A from 𝒦_A^+ for U_1 (hypothesis on 𝒯_A^g), and for U on the
  curves of P_A from 𝒦_A^♯, which contain the points of N within η_2 of 𝒦_A′, by continuous dependence. U_2's phase is
  U's.
- Density: that of U_2 is U's. It vanishes on the past faces off 𝒦_A^0, and U's phase is defined near its support,
  which lies in 𝒯_A.

**Reading the conclusion back to U is valid.** The lemma gives U_2 = U_1 on R′, the components of A on 𝒯_A, and that
U_2's density of A vanishes off 𝒯_A. U and U_2 share:
- the metric;
- the adapted phases and the p_B;
- the densities.

They differ only in Θ_B, which by the constraints lemma equals div_g P_B on 𝒯_B for U. So U and U_1 agree on R′ in
everything step (4) of lem:loc-axis-unique uses, and step (4) concludes. The phases of the further families on all
of 𝒯_A^g follow by carrying them along the same metric from the same initial covectors. This is R-RWM2's own n #5,
and I confirm it.

**Wording (n).**
- "while that proof gives this for U only where its κ_A equal 1" was ungrammatical. It is now "which the lemma assumes
  wherever its phase of A is defined and that proof gives for U only where κ_A = 1".
- "how deep 𝒦_A lies in 𝒦_A′" is now "how deep 𝒦_A^0 lies in 𝒦_A′". η is chosen against 𝒦_A^0, the set the
  η-neighbourhood is taken of.

## Item 2: RRWM2-d and (d)

(d) applies the lemma with:
- U_1 = Ů on R′, which solves eq:class-system in the gauge relative to g_e = Ĝ there;
- U_2 as in (c);
- 𝒦_A″ := ∅.

With 𝒦_A″ = ∅ the lemma's sets are also empty: 𝒯_A = ∅, and 𝒦_A^+ may be taken empty. The density hypothesis then
reads "U_2's density of A vanishes on the past faces". It does: (d) takes u′ < u_K and v′ < v_K, so the past faces
of R′ = [0, u′] × [0, v′] × S³ lie where the data are the background's, and the further densities vanish there "as the
data do".

The other hypotheses also hold:
- The phase of U_2 is defined near the support of its density, as in (c).
- "Family A of U_1 crosses the face on 𝒦_A^+" is vacuous.
- Agreement on the past faces holds for the non-family components and is required of the family components on
  𝒦_A^+ = ∅ only.

The conclusion is U_2 = U_1 = Ů on R′ with U's further densities vanishing on R′, and that reading back to U is as in
item 1. Ψ is the identity by the last statement of lem:loc-axis-gauge.

The only change is the naming of U_2: "the U′ of the proof of lem:loc-t5-constraints, as in (c)". This keeps (d)
consistent with (c) after item 1's fix. **CONFIRMED.**

## Item 3: optional-nonneg.json

**Exactness.** The constraints lemma now says "q_A ≥ 0 for every family where u_in ≤ v_1 and u_out ≤ u_1". These are
Ψ's coordinates, and the proof gives exactly that: the density is transported homogeneously along each curve and keeps
its sign from N. A curve carrying density that reaches {u_in ≤ v_1, u_out ≤ u_1} starts on N ∩ Q1, because u_in and
u_out equal v and u on N and do not decrease along it.

**Defect (n) in the proof.** "A curve" includes the transport curves of ξ_A P_A + (1 − ξ_A) P̄_A where ξ_A < 1. These
need not be g-causal, so du_in and du_out need not be nonnegative along them. Such curves carry zero density: they do
not start in 𝒦_A, and the curves from 𝒦_A lie in {ξ_A = 1}. But the sentence as printed claimed monotonicity for
every curve.

RRWM2-nonneg-b now reads "a curve on which q_A does not vanish is one of P_A, and if it reaches a point where u_in ≤ v_1
and u_out ≤ u_1 it starts on N ∩ Q1, …".

**Every use of "q_A ≥ 0".**
- *thm:loc-t5 (a)* (4016) needs q_A ≥ 0 on Ψ⁻¹(Q1) for the class solution in the form eq:loc-double-null on Q1. This is
  exactly what the restated lemma gives, because Ψ = (u_out, u_in, ω′). The text said "nonnegative on Q1" without
  saying which coordinates. CRWM2-nonneg-c (n) adds ", as Ψ = (u_out, u_in, ω′)".
- *thm:loc-t5 (c)/(d)* need only the data's sign on the past faces, which is never in question.
- *prop:loc-t5-cut (a)* (**m**). The proof said "[[thm:loc-t5]] and its proof give U, a class solution on 𝒯 ⊃ D′".
  D′ = F ∩ {λ ≤ 0} is given in the original coordinates, not in Ψ's. Before optional-nonneg, the q_A ≥ 0 that "class
  solution" requires rested on the old "q_A ≥ 0 on Q1". After the restatement nothing covers D′, which need not lie in
  {u_in ≤ v_1, u_out ≤ u_1}.

  The proposition also uses data χ_c q_A, and never says that χ_c ≥ 0. So the sign on N ∖ N_c, where χ_c = 1, is the
  one that matters, and an argument has to reach only that part of N.

  CRWM2-cut gives the argument in the proposition's own terms, which the proof already uses in (b) for the phases:
  > "U, a solution of eq:class-system on 𝒯 ⊃ D′, and Ψ; D′ ∩ N ⊂ N ∖ N_c, where the data are the given ones. Its
  > densities are nonnegative on D′: they keep their sign along the curves of the P_A that carry them (the proof of
  > lem:loc-t5-constraints), and such a curve, followed backwards from a point of D′, decreases λ, dλ being future
  > timelike for g, so it stays in D′ until it meets D′ ∩ N, where the densities are the given ones."

  This needs no new estimate. dλ future timelike for g is already asserted in (b) ("for both metrics"), and "a past
  causal curve from a point of D′ decreases λ and stays in D′ until it meets D′ ∩ N" is (b)'s own last sentence.
- No other use of "q_A ≥ 0" was found in sec:loc-t5. rem:loc-t5-scope makes no claim about the sign.

**Verdict: CONFIRMED WITH CHANGES.** The claim in Ψ's coordinates is exact. One use, the cut proposition, needed more
than the restatement supplied, and it now gets it in four sentences.

## Item 4: the lem:loc-t5-tubes note

**Question.** Is a statement about the background's future causal vectors applied to g's P_A in a way that needs ε small
against something the theorem does not allow?

**Finding (n).** lem:loc-t5-tubes (3357) is stated for vectors future causal for the background, with ε_t depending on
the background, the ů_A and 𝒦′. All three are allowed. It is cited five times (3391, 3696, 3902, 3979, 4105).
3391 takes its 𝒲 for 𝒦′ := 𝒦_A^♯, which is a statement about the background. 3979 and 4105 are descriptive. Only two
uses bear on the question:

1. *End of lem:loc-t5-existence* (3696), to g's P_A: "they avoid 𝒲 by lem:loc-t5-tubes". Here the citation is
   redundant. The sentence has just shown that the curves stay in the neighbourhood of 𝒯̊_A on which ξ_A = 1, and
   supp ξ_A misses 𝒲 by the construction of ξ_A.

   The citation would otherwise ask for P_A to be within ε_t of the background's causal cone. That holds for ε small
   depending on the background, the ů_A and 𝒦_A^♯, all allowed. So the citation is not wrong, but it brings in a metric
   comparison the sentence does not need.

   CRWM2-exist removes it: "… and so avoid 𝒲, as supp ξ_A does. ∎"

2. *In the Triangles argument* it is used "by the proof" with g_1, for which ũ and ṽ are null coordinates, so the
   causality there is exact and no ε comparison enters.

The lemma's own proof uses causality only to exclude curves that leave F and return. A backward-first-exit argument
does not need that.

**Verdict:** graded n and patched by one sentence (CRWM2-exist). The tubes lemma itself is left as printed. Its
statement in terms of "future causal" for an unnamed metric is recorded below as n item (h), unpatched.

## Item 5: read-through of sec:loc-t5 (3280 to prop:loc-t5-cut) and the constants table

**Constants table.** R-RWM2 states that ε_0, C and ε_2 depend only on:
- k;
- u_1, v_1 and δ_1;
- the background;
- the ů_A;
- the 𝒦_A′.

Followed through every "for ε small" from the setting to (d), this is **CONFIRMED**.

The depth-dependent quantities η and δ_3, which measure how deep 𝒦_A^0 lies in 𝒦_A′, enter only
lem:loc-t5-uniqueness, which assumes no smallness. They do not feed back into ε_0 or ε_2.

η_2 is fixed with 𝒦_A^♯ (3379), by 𝒦_A′ and the background, before ε is chosen. U_2 = U′ brings in no constant, since it is U with one component
recomputed.

The cut proposition's ε depends also on N_0, N_c, λ and the C^(m_1) norms of the χ_c, as it states. CRWM2-cut adds no
dependence.

**Pre-existing n items, recorded and not patched.** None affects a conclusion.

| # | Site | Item |
|---|---|---|
| a | constraints proof, *The sets* | 𝒦_A″ uses the extended 𝒦_A of lem:loc-t5-jets (a) by forward reference; acceptable, as R-RWM2 #8 says. |
| b | constraints proof, the Δ_A row | κ_A (the weight) shares its letter with κ_A1, κ_A2, κ_A⊥ (null second fundamental form components). |
| c | lem:loc-t5-uniqueness proof | the integer N in Φ_N shares its letter with N (the edges). |
| d | sec:loc-t5 | δ_2 is used both for the cap radius of the constraints proof and in the lemma's hypothesis. (c) says "δ_3 in place of the δ_2 there", which resolves it locally. |
| e | sec:loc-t5 | 𝒯_A means the constraints lemma's set and also the uniqueness lemma's set (curves of P_1^A from 𝒦_A″). (c) says "the 𝒯_A of lem:loc-t5-constraints" where it matters. |
| f | thm proof (c) | in "through its points within δ_3 of the axes", "its" means 𝒦_A″'s points before 𝒦_A″ is complete. It reads as the closure it is meant to be. |
| g | prop:loc-t5-cut (a) | "class solution with N_f families" on D′ includes the phases of the further families of 𝒢 whose data were cut. |
| h | lem:loc-t5-tubes | "future causal" names no metric in the statement; ε_t is vestigial for its two uses (item 4). |

No sentence was found that fails to parse, no label is undefined (lint 0), and no notation is renumbered.

## The combined set: `patches.final.json`, 17 patches in merge order

The old strings of R-RWM2's 13 patches are unchanged, and each new text was edited on the unwrapped sentence and then
re-filled at 120 columns. The four new patches have whole-line olds.

| id | Source | Change by C-RWM2 |
|---|---|---|
| W-RW49M2-2, RWM2-jets-a, RWM2-jets-proof, W-RW49M2-5, RWM2-sets, RWM2-lem-hyp, RWM2-lem-boot, RWM2-lem-end, RWM2-a | R-RWM2 | none |
| RWM2-c | R-RWM2 | U_2 named as U′, global; 𝒦_A^0 ⊂ int 𝒦_A′ stated; κ_A grammar; depth of 𝒦_A^0 (item 1) |
| RRWM2-d | R-RWM2 | U_2 named as U′, as in (c) (item 2) |
| RRWM2-nonneg-a | R-RWM2 optional | none |
| RRWM2-nonneg-b | R-RWM2 optional | density-carrying curves are curves of P_A (item 3) |
| CRWM2-uprime | new | constraints proof: U′ global, □_g(−u_A) on 𝒯_A^♯ (item 1) |
| CRWM2-nonneg-c | new | theorem proof (a): ", as Ψ = (u_out, u_in, ω′)" (item 3) |
| CRWM2-cut | new | prop:loc-t5-cut proof (a): solution, then sign of densities on D′ (item 3, m) |
| CRWM2-exist | new | lem:loc-t5-existence end: avoid 𝒲 as supp ξ_A does (item 4) |

It replaces both `R-RWM2/patches.final.json` and `R-RWM2/optional-nonneg.json` in run_trial24.sh's order, between
merge/extra/rr32-note.json and merge/extra/xopen-item1.json.

## Checks run, all under C-RWM2/

1. `sh $S/merge/run_trial24.sh $S/fullread/C-RWM2/base`: `base-run.log` is identical to `merge/trial24.log` (81 lists,
   463 applied, 0 conflicts, 2 skipped, no new line > 120).
2. `checks/run_base0.sh`: run_trial24's lists through rr32-note.json into `checks/base0`. Result: rc 0, 77 lists, 389
   applied, 0 conflicts. This is the input the set applies to, and chapter 83 there is identical to R-RWM2's base0.
3. `checks/make_set.py`: builds `patches.final.json` and asserts that each old occurs exactly once at its turn.
4. `checks/check_set.py ../patches.final.json --selftest` (`checks/check_set.log`): **17 patches, 0 problems**, and
   all five negative controls are caught (duplicated old, line over 120, wrapped line starting '*', file name,
   undefined label). R-RWM2's two original files pass the same checker against the same base0 (13 patches,
   0 problems).
5. `checks/apply_and_check.sh` applies run_trial24's order with this set in place of R-RWM2's two files:
   - `apply-run.log`: **80 lists, 467 applied (= 463 − 13 + 17), 0 conflicts, 2 skipped ids, new lines > 120: []**.
   - In `checks/tree/` (assemble.py, lint.py, STYLE.md and OUTLINE.md copied from the reader directory beside
     chapters/):
     - `python3 assemble.py --check`: **labels 5511, computations cited 0, problems 0** (rc 0).
     - `python3 lint.py --chapters`: **62 files, 5511 labels, 0 hits** (rc 0).
   - Only 83-localised-data.md differs from `base/`. `checks/diff-83.txt` shows exactly the seven intended sites.
   - The 38 new lines are at most 120 characters, none starts with a forbidden character, and none has a file name.
6. merge/check.sh was not used, and nothing was written in the repository.

## Confidence

About 85–90% for the set as a whole.

The least certain points are:
- whether the lemma's proof somewhere needs U_2 = U′ to have the further family's Θ_A close to U_1's off the phase's
  domain. I found no such use. The global U′ makes the question moot for smoothness.
- whether some reader would prefer the cut proposition's sign argument placed in the theorem rather than in the
  proposition. As placed, it uses only what (b) of the same proof already asserts.
