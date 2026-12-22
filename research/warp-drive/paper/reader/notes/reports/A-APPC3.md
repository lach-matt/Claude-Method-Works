# A-APPC3: Appendix C re-pinned to round 25 (thm:tl5-hfomega4)

**The new file.** scratchpad/appc3/P-APPC2.new.md, md5 **9801b41928e0c6616ba6e7c1bcef1c66**, **1,505 lines** (wc -l),
with the addendum of §6. The first version, md5 503c45fd, 1,491 lines, is kept as scratchpad/appc3/P-APPC2.new.v1.md.
The source was proofs/P-APPC2.md, md5 65a9059d, 1,470 lines. The copy was made by scratchpad/appc3/mk_appc3.py. That
script asserts the source md5, asserts that each old text occurs as quoted, applies the replacements bottom-up and then
recomputes the PENDING numbers. The full diff against HEAD is in scratchpad/appc3/appc3.diff, and the addendum's diff
against the first version in scratchpad/appc3/appc3b.diff.

No repository file was edited and nothing was committed. HEAD moved to 6e80a5e5 while I worked. That commit changes only
STATUS.md: P-APPC2.md is still 65a9059d and chapter 87 is still b6e4459e.

## 1. Decision: the free choice, in all four cases

**The figures pinned** are rounded down to two decimals. They are given as log₁₀ of the target. The record values are
f/10 and ϱ/10.

| case | ϱ_t | f | record f/10 | record ϱ/10 | round 24's ϱ_t / f |
|---|---|---|---|---|---|
| (1, D_A) | 10^(−20.79) | 10^(−21.17) | −21.16075 | −20.78804 | −21.54 / −21.55 |
| (2, D*) | 10^(−24.88) | 10^(−24.92) | −24.91580 | −24.87698 | −24.74 / −24.96 |
| (1, D*) | 10^(−27.87) | 10^(−28.04) | −28.03298 | −27.86434 | −27.92 / −28.15 |
| (2, D_A) | 10^(−20.14) | 10^(−20.18) | −20.17133 | −20.13792 | −20.23 / −20.48 |

**Every figure was checked against the records** (read only):
- **D_A:** pgrd25/levelV_s{1,2}_4_-2.0_vq_dDK_ZSC.json give f −20.16075 and −19.17133, and ϱ −19.78804 and −19.13792.
- **D*:** the free choice is SCOPE-H's scopeh/levelV_s{1,2}_4_-1.1_vq_dDK_ZS.json. Round 25's admissible ZSY runs give
  the same f and ϱ to all five decimals of the record:
  - (2, D*): −23.91580 and −23.87698;
  - (1, D*): −27.03298 and −26.86434.
- **The admissible runs, for comparison** (ZSY):
  - (1, D_A): f −20.29665, ϱ −20.28806;
  - (2, D_A): f −19.30498, ϱ −19.05652.
- **Round 24** (base/_w5s): the targets the appendix carried until now.

The brief's table agrees with all of these. I reran pgrd25/targets.py over the three sets of records, from the
scratchpad root, with -I and nice 19.

**c_\*, as the logs print it:**
- D_A: every log prints "c_* 0.375 (grid 0.3778024487)", and the records give c_* κ/2 = 0.001875;
- D*: every log prints "c_* 0.0867768595 (grid 0.0867768595)", and the records give 4.3388429752 × 10⁻⁴, with κ/2 =
  0.005. That is 3/8 and 21/242. SCOPE-H's ZS records in D* give the same 4.3388429752 × 10⁻⁴.
- SCOPE-H's own ZS records in D_A have the grid value 0.37780, not 3/8. So D_A is pinned from ZSC, where c_* is exactly
  3/8. ZS would give ϱ/10 −20.791 in (1, D_A); rounded down, that is the same −20.79.

**Reasons.**
1. **The appendix needs one theorem, not a chain of containments.** thm:tl5-hfomega4 holds for every choice of options
   (R-P-GRD25 §5: no step uses 𝔜′_(o,t) ≤ 𝔜′_(∘,t) or 𝔜_(o,t) ≤ 𝔜_(∘,t)). So a residual within the free targets meets
   the theorem's closing conditions with that choice. The certificate never uses containment. Only the Placement's
   paragraph about later sharpenings did.
2. **The admissible choice would not save that paragraph.** Containment needs admissibility in the text's sense.
   - For the evaluator's admissible runs, the text's condition on 𝔜′ is certified (𝔲 ≥ 𝔲_M) and the condition on 𝔜 is
     not.
   - So keeping "the hypotheses of thm:tl5-hfpi4 imply its own" for that choice would overclaim.
   - Even with admissibility shown, containment compares the theorems at the same data, and the optimum has moved in
     every case. That is why the (2, D*) ϱ_t is stricter than round 24's under either choice.
3. **Per case:**
   - **(1, D_A):** free is better in both targets: f is 0.136 looser and ϱ_t 0.500 looser.
   - **(2, D*) and (1, D*):** both choices give the same figures, so one rule serves.
   - **(2, D_A):** a trade. Free has f 0.134 looser and ϱ_t 0.081 stricter. I kept free there for two reasons: one rule
     for all four cases, and the optimum is the optimum of the figure f, which is the stricter target in every case. See
     §5.
4. **How the choice is defined.** The appendix text now names it in the chapter's terms, as the evaluation made it:
   - Θ_Ω = {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995}, the evaluator's default SH_THS, unset in every record;
   - U_Ω is the 97 constant functions 10^(7k/96 − 2), k = 0, …, 96, the evaluator's SH_UGS, log-uniform from 10⁻² to 10⁵;
   - the option at each t is the one of least evaluated 𝔜_(o,t), ∘ among them, whatever its 𝔜′_(o,t).

   The rule reflects how the evaluator works:
   - it minimises its form of 𝔜 over U_Ω × the two pairs of lem:tl5-hfomega-transport with r = 3;
   - it keeps the result only where it is below ∘ (new_share is 1.0 in every record);
   - with SH_YCON off it puts no condition on 𝔜′.

   Its forms bound the text's 𝔜 and 𝔜′ from above for the option taken, so the figures are this choice's targets or
   stricter. The choice is written as "least evaluated 𝔜_(o,t)", not "least 𝔜_(o,t)". The minimiser of the text's 𝔜
   could have a larger 𝔜′, and its figures were not computed.

**The checks on the theorem's items.**
- thm:tl5-hfomega4 has the item that the rates sentence cites. Its (b) reads "the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are
  admissible for (𝔅_N, E_o^N, E_i^N)", the same as (b) of thm:tl5-hfpi4.
- rem:tl5-hfomega-what carries over (a) and (c) of lem:tl5-hfxi-theta for every choice. It carries (d) at level four
  only for an admissible choice. So the route the author chose, with the constants bounded first, goes through (a) for
  this choice. The Placement now says so.

## 2. Every site changed (old → new)

**S1. sec:appc-norm, the rates sentence, line 1210** (one line, 119 characters):
- old: `… at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfpi4]]),`
- new: `… at level four those of [[def:tl5-hf4-constants]] and (b) of [[thm:tl5-hfomega4]]),`

**S2. The table, lines 1237–1239:**
- old:
  - (1, D_A) 10^(−21.54) 10^(−21.55);
  - (2, D*) 10^(−24.74) 10^(−24.96);
  - (1, D*) 10^(−27.92) 10^(−28.15).
- new:
  - (1, D_A) 10^(−20.79) 10^(−21.17);
  - (2, D*) 10^(−24.88) 10^(−24.92);
  - (1, D*) 10^(−27.87) 10^(−28.04).
- The columns and the pending markers are unchanged.

**S3. The sentence under the table**, old lines 1241–1245, new lines 1241–1249 (+4).

Old:
> The targets are those of the closing conditions of [[thm:tl5-hfpi4]] at level four with the constants evaluated for
> the three cases [[pending:computational-appc-targets]]; for the case (2, D_A) they are ϱ_t = 10^(−20.23) and
> f = 10^(−20.48). The values of f above were formed with … [[pending:computational-appc-targets]].

New:
> The targets are those of the closing conditions of [[thm:tl5-hfomega4]] at level four with the constants evaluated
> for the three cases [[pending:computational-appc-targets]], formed with Θ_Ω = {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98,
> 0.995}, with U_Ω the 97 constant functions 10^(7k/96 − 2), k = 0, …, 96, and with the choice of options of
> [[lem:tl5-hfomega-mixed]] that takes for each t the option of least evaluated 𝔜_(o,t), ∘ among them, whatever its
> 𝔜′_(o,t). The theorem holds for this choice, as for every choice; its comparison with the constants with index Π,
> which needs an admissible choice, is not used. For the case (2, D_A) the targets are ϱ_t = 10^(−20.14) and
> f = 10^(−20.18). The values of f above were formed with … [[pending:computational-appc-targets]].

The sentence on 7^(j′/2) √15 ρ⁻¹ and 𝒢^ϱ_ij is unchanged. The two pending markers stay on separate lines (1242, 1249).

**S4. Placement item 2, the first bullet, line 1299 → 1303:**
- old: "… and (b) of [[thm:tl5-hfpi4]]. [[rem:appc-rhs-origin]] is reduced …"
- new: "… and (b) of [[thm:tl5-hfomega4]]. [[rem:appc-rhs-origin]] is reduced …"

**S5. Placement, the parameters item**, old lines 1305–1307, new lines 1309–1312 (+1).

Old:
> … against ϱ_t = 1.5 × 10⁻²², G0v's slightly stricter target (now 10^(−21.54) = 2.9 × 10⁻²²); its weighted bounds,
formed > at μ = 3 × 10⁻⁶, lie 8.7 decades below G0v's f, and by deduction about eight below the present f at G0w's μ =
10⁻⁵, so > f, though the smaller target, does not bind. These

New:
> … against ϱ_t = 1.5 × 10⁻²², G0v's stricter target (now 10^(−20.79) = 1.6 × 10⁻²¹); its weighted bounds, formed at μ =
> 3 × 10⁻⁶, lie 8.7 decades below G0v's f, and by deduction about eight below G0w's f at its μ = 10⁻⁵, and further below
> the present f, looser by 0.58 decades at that μ, so f, though the smaller target, does not bind. These

- "slightly" goes: G0v's 1.5 × 10⁻²² is now a decade stricter.
- "about eight" is now tied to G0w's f, 10^(−21.75), where the deduction was made. The present f is looser by
  21.75 − 21.17 = 0.58 decades, so the claim "does not bind" only strengthens.

**S6. Placement, the targets item**, old lines 1325–1340, new lines 1330–1360. Rewrapped whole, which also removes the
stray 13-character line "say so; the".

Old (in part):
> … the level-four rule targets of [[thm:tl5-hfpi4]] (chapter 87, sec:tl5-hfpi, Section 57.40), each the bound divided
> by ten and rounded down to two decimals, as SCOPE-H §2.4 reads them from round 24's records at the optimum μ = …, with
> c_* at u* (RIG-S2). f is the smaller in all four cases, by 0.009, 0.211, 0.237 and 0.248 decades. Later sharpenings
> cannot invalidate them: each later level-four theorem of the chapter contains the earlier ones, its hypotheses
> following from theirs, so its targets are no stricter and a residual within these meets its closing conditions too.
> For [[thm:tl5-hfpi4]] against [[thm:tl5-hftheta4]] the theorem states it: each constant with index Π is at most the
> one with index Θ it replaces, and the hypotheses of [[thm:tl5-hftheta4]] imply its own. Which theorem and which figures
> are settled; … (G0w §6; SCOPE-H the same) … By the author's decision of 2026-12-04 the constants are bounded first …

New (in full):
> [[pending:computational-appc-targets]]: the targets of [[sec:appc-outcomes]] are the level-four rule targets of
> [[thm:tl5-hfomega4]] (chapter 87, sec:tl5-hfomega, Section 57.41) at the choice of options that [[sec:appc-outcomes]]
> states, each the bound divided by ten and rounded down to two decimals. They are P-GRD25 §3's targets for the free
> choice: from round 25's records ZSC in D_A and from SCOPE-H's records ZS in D*, which round 25's admissible runs ZSY
> reproduce there to every digit, for f and for ϱ. Each run is at round 24's optimum μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and
> 3 × 10⁻⁵ for (1, D_A), (2, D*), (1, D*) and (2, D_A), the rest of the optimum chosen again, with c_* at u* (RIG-S2):
> 3/8 in D_A and 21/242 in D*, as the runs print. f is the smaller in all four cases, by 0.373, 0.039, 0.169 and 0.033
> decades. The choice is the evaluation's: Θ_Ω and U_Ω are the evaluator's defaults, and on each face of its grid it
> takes the option of least 𝔜_(o,t) in its own forms, ∘ among them, with no condition on 𝔜′_(o,t); for the option taken
> its forms bound the text's 𝔜_(o,t) and 𝔜′_(o,t) from above, so the figures are this choice's targets or stricter
> (R-P-GRD25 §7). At its diagnostic level it takes in D_A the weights 87–121 and 52–87, an order below the 768–1075 and
> 464–649 of the admissible runs. Later sharpenings cannot invalidate these targets: they rest on [[thm:tl5-hfomega4]]
> alone, which holds for every choice of options, so a residual within them meets its closing conditions with this
> choice whatever is proved later. No containment is claimed for them. [[thm:tl5-hfomega4]] states that each constant
> with index Ω is at most the one with index Π it replaces, and that the hypotheses of [[thm:tl5-hfpi4]] imply its own,
> only for an admissible choice. This choice is not admissible where the evaluation measures it, in D_A at its
> diagnostic level: there 𝔜′_(o,t) exceeds 𝔜′_(∘,t) at some face by at least 10^0.19 and 10^0.21 in the text's form (in
> D* it is not measured). Nor is the choice of round 25's admissible runs shown admissible in the text's sense: the
> evaluation certifies its condition on 𝔜′ and not that on 𝔜. Containment compares the theorems at the same data, and
> the data differ as well: the optimum has moved in every case, so these targets are not uniformly looser than round
> 24's, and in (2, D*) ϱ_t is 0.137 decades stricter and f 0.036 looser. A later level-four theorem has targets no
> stricter than these where it contains [[thm:tl5-hfomega4]] at this choice and these data; otherwise its targets are
> formed anew. Which theorem, which choice and which figures are settled; what stays open is the standing of the
> evaluation. As for every earlier set, it takes each constant as its supremum over the grid points of the evaluation
> (G0w §6; SCOPE-H and P-GRD25 the same), which is not a bound over the whole domain, and it makes the choice of options
> on the faces of its grid only; the appendix text does not say so. The coordinator decides whether the targets of a
> certificate may rest on it or the constants are bounded first. By the author's decision of 2026-12-04 the constants
> are bounded first (proved, not sampled; sec:tl5-hfxi). For this choice that route goes through (a) and (c) of
> [[lem:tl5-hfxi-theta]] as [[rem:tl5-hfomega-what]] carries them over, which hold for every choice; its (d), the
> comparison with index ψ, carries at level four only for an admissible choice, and so is not used here. With
> sec:tl5-hfphi (P-RES2) the values of f are re-formed with the numbers 𝒢^Φ_(j′) of [[lem:tl5-hfphi-residual]] (b), and
> the numbers 𝒢^ϱ_ij are entered with the certificates.

The figures in this item come from these sources:
- the margins are ϱ − f from the records: 0.37271, 0.03882, 0.16864, 0.03341;
- 10^0.19 and 10^0.21 are the records' shycon "Yp_text_over_old", +0.194 and +0.215;
- the weights are the shsm "uY" quantiles.

Every one is at the diagnostic level x = XD.

**S7. The crosswalk row for sec:appc-outcomes:**
- old: "(round-24 rule targets / 10, SCOPE-H §2.4, thm:tl5-hfpi4)"
- new: "(round-25 rule targets / 10 at the free choice of options, P-GRD25 §3, thm:tl5-hfomega4; Theta_Omega, U_Omega and
  the choice stated)"

**PENDING numbers.** They were recomputed from the {#label} occurrences before "### Placement". Only sec:appc-spot moves,
1249 → 1253. All 90 rows are checked: each number equals its label's line, every label has a row, and the rows are in
order.

**Unchanged on purpose.**
- Placement item 1's statement of the checks still holds (§4).
- "B-SOLV expects, against G0v's targets …" does not name round 24.
- In the Placement, thm:tl5-hfpi4 now appears only in the containment sentence of S6. The appendix text has no "hfpi".

## 3. The new file

scratchpad/appc3/P-APPC2.new.md:
- md5 9801b41928e0c6616ba6e7c1bcef1c66, after the addendum of §6 (first version 503c45fd);
- 1,505 lines (first version 1,491);
- "### Placement" at 1289 and "### Crosswalk rows" at 1411 (first version 1285 and 1397);
- 64 lines added or changed against HEAD (first version 50).

## 4. Checks

**The scratch tree.** The tree is scratchpad/appc3/tree/, built from `git archive HEAD` (6e80a5e5; P-APPC2 and chapter
87 are unchanged from b5a3b43b). The new text before "### Placement" was written as chapters/97-appc-test.md, 1,283
lines.
- **`python3 lint.py --chapters`:** 63 files, 5,572 labels, **8 hits, all pending markers**:
  - new file at 810, 832, 1237, 1238, 1239, 1242, 1249 and 1274;
  - HEAD's text gives the same 8 at 810, 832, 1237–1239, 1242, 1245 and 1270.
- **`python3 assemble.py --check`:** labels 5,572, 0 problems.

**Lengths.**
- No line outside the crosswalk TSV rows exceeds 121 characters.
- No added or changed line exceeds 120. The longest is line 1354, in the Placement, at 120.
- The changed TSV row is 399 characters and the sec:appc-spot row 153. The rows are exempt, as in every earlier file,
  and the old row was as long.

**Other checks.**
- No added or changed line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|". The bullet lines of the two items are
  unchanged.
- All labels and references are lowercase.
- The pending markers are 14 → 14 and the ⟨to be entered⟩ slots 9 → 9. None is filled.
- The appendix text has no file or program names, no code and no AI language:
  - lint passes;
  - no added appendix line contains evaluator, record, run, round, free, P-GRD, SCOPE, ZSC or ZSY.

## 5. Not settled

1. **(2, D*) loses on ϱ_t.** Under either choice, round 25's optimum in (2, D*) makes ϱ_t 0.137 decades stricter than
   round 24's (−24.877 against −24.740) and f only 0.036 looser.
   - In (1, D_A) it is ϱ that binds the certificate in practice: B₃ against ϱ_t, while f's weighted bounds lie about
     eight decades below.
   - If ϱ binds in (2, D*) as well, round 24's pair, which is thm:tl5-hfpi4 at its own data, is the better target there.
   - Pinning the cases from different theorems would mean citing two theorems. I followed the brief and moved all four
     cases. The coordinator may want to decide this.
2. **(2, D_A) is a trade between the choices.**
   - free: ϱ_t 10^(−20.14), f 10^(−20.18);
   - admissible in the evaluator's forms: 10^(−20.06) and 10^(−20.31).

   I took free so that one rule covers all four cases. Neither optimum was chosen for ϱ.
3. **Non-admissibility is measured only in part.**
   - The free choice is measured non-admissible only in D_A, and only at the evaluator's diagnostic level x ≈ 0.05, not
     at the optimum x (0.14 and 0.06). The choice's weights there are an order below 𝔲_M, so the result is very likely
     the same.
   - In D* it is not measured. SCOPE-H's records carry no shycon diagnostic, though the free weights there, 169–649 and
     102–464, are again an order below the admissible ones.
   - The text says "not admissible where the evaluation measures it" and "in D* it is not measured".
4. **The choice is defined on the evaluation's grid of faces only.** It is the same open point as the grid suprema, and
   the Placement says so. When the constants are bounded first, the choice must be extended to every t, on Borel sets.
   The targets may then move; the pending marker covers that.
5. **The admissible choice's 𝔜 half stays uncertified.** An evaluator that forms the text's two 𝔜₁ at each face would
   settle it. Settling it would make containment available for that choice, but only at round 24's data, which are no
   longer the optimum in D*.
6. **Not re-derived:**
   - The sentence that the values of f were "formed with 7^(j′/2) √15 ρ⁻¹". It is kept as it stood: round 25's evaluator
     changes only Z1 and the S_M levers.
   - Θ_Ω. The evaluator takes only the third way for C_S^(·,Ω) (SH_KEEP is unset), not the minimum of the three ways.
     The text's constant is the minimum, so it is no larger, and the figures stand.

Scratchpad files written (nothing in the repository):
- appc3/mk_appc3.py, readrec.py, form.py, appc3.diff and P-APPC2.new.md;
- 97-appc-test.new.md;
- the scratch tree appc3/tree/;
- this report.

## 6. Addendum: round 24's pair allowed for (2, D*)

At the coordinator's request, and only for (2, D*), the appendix now also allows round 24's targets of thm:tl5-hfpi4.
The table row stays at round 25's pair. The other three cases are unchanged, because round 25's pair is looser there in
both targets: by 0.748 and 0.384 decades in (1, D_A), 0.048 and 0.117 in (1, D*), and 0.089 and 0.304 in (2, D_A) (ϱ_t
and f, record digits).

**One figure differs from the request: ϱ_t = 10^(−24.75), not 10^(−24.74).**
- Round 24's (2, D*) record gives ϱ/10 = −24.74040 and f/10 = −24.95153 (μ = 3 × 10⁻⁶, c_* = 21/242).
- The appendix rounds every target down. Rounded down, ϱ/10 = −24.74040 is −24.75.
- HEAD printed −24.74, which is 0.0004 decades looser than one tenth of the bound. SCOPE-H §2.4 wrote it as "−24.740", to
  three decimals, and the HEAD text seems to have taken that figure as exact.
- Every other target at HEAD and now is rounded down: for example, round 24's (1, D_A) ϱ/10 = −21.53582 was printed as
  −21.54.
- −24.74 would still close, since the target is a tenth of the bound, but it would contradict "one tenth" and "rounded
  down". If the coordinator prefers −24.74, it is one token at line 1248 and one in the Placement.
- f = 10^(−24.96) is as requested.

**Sites changed by the addendum** (scratchpad/appc3/appc3b.diff, against the first version):
- **A1. Appendix text, the paragraph under the table (new lines 1247–1250).** One sentence is inserted after the (2, D_A)
  sentence and before "The values of f above …", so that the latter covers the new f too:
  "For the case (2, D*) the targets of the closing conditions of [[thm:tl5-hfpi4]] at level four, with its own constants
  with index Π evaluated for that case, ϱ_t = 10^(−24.75) and f = 10^(−24.96), may be used instead of those of the
  table; the allocated targets f_ij and ϱ_ij are then formed from these by [[eq:appc-target]] in the same way, and
  certificates within the allocated targets formed from either pair meet the closing conditions of the theorem that
  gives that pair."
  - It adds no pending marker. It sits in the paragraph whose two computational-appc-targets markers already cover the
    targets.
  - The appendix text names thm:tl5-hfpi4 at this one site only. Round 24's evaluation needs no choice or parameter set
    named beyond what HEAD named: thm:tl5-hfpi4 has no Θ_Ω, U_Ω or choice of options. Those enter only with index Ω
    (def:tl5-hfomega-constants). Its data (υ, 𝔲₀, 𝔲₁, the forms, 𝔫, ϑ₁, ϑ₂, 𝔰₁) are the optimum, which the appendix
    text did not name for either round.
- **A2. The Placement's targets item (lines 1334–1375).**
  - *The source of the pair.* After the margins sentence, which still holds for the table's pairs, it now names the
    source: thm:tl5-hfpi4 (sec:tl5-hfpi, Section 57.40) with its own constants, as SCOPE-H §2.4 reads them from round
    24's records at μ = 3 × 10⁻⁶ with c_* = 21/242. It gives the record figures and the rounding, says that f is the
    smaller by 0.211, and notes that the previous revision printed −24.74.
  - *Later sharpenings.* The sentence now adds that round 24's pair rests on thm:tl5-hfpi4 alone, so it too survives
    later sharpenings. "No containment is claimed for the table's targets" names its subject.
  - *Containment.* The sentence now gives the (2, D*) trade, 0.137 stricter in ϱ_t and 0.036 looser in f, as the reason
    the pair is allowed there. It gives the three other cases' margins as the reason no alternative is allowed there.
  - *Later theorems.* The sentence adds that a later theorem has targets no stricter than round 24's pair where it
    contains thm:tl5-hfpi4 at round 24's data.
  - *Which theorems.* "Which theorem" becomes "Which theorems".
  - *Bounding first.* For round 24's pair the route goes through lem:tl5-hfxi-theta as rem:tl5-hfpi-what carries it
    over, with that remark's change to (c).
- **A3. The crosswalk row for sec:appc-outcomes** adds "; for (2, D*) the round-24 rule targets / 10 of thm:tl5-hfpi4,
  SCOPE-H §2.4, allowed instead".
- **PENDING:** only sec:appc-spot moves, 1253 → 1257. All 90 rows equal their label lines.

**Checks, rerun.** The scratch tree is scratchpad/appc3/tree, with the appendix text as chapters/97-appc-test.md, 1,287
lines.
- **`lint.py --chapters`:** 63 files, 5,572 labels, 8 hits. All 8 are pending markers, at 810, 832, 1237, 1238, 1239,
  1242, 1253 and 1278. They are the same 8 as before, shifted.
- **`assemble.py --check`:** 0 problems.
- **Line lengths:** no non-TSV line is over 121 characters, and no added line is over 120.
- **Form:**
  - no forbidden wrapped starts;
  - labels lowercase;
  - pending markers 14 → 14 and ⟨to be entered⟩ slots 9 → 9.
- **Appendix-text words:** the appendix text has "hfpi" once, at A1. No added appendix line has a file, program or
  record word.
- **HEAD:** it moved to 934494d2, which adds only notes/reports/RIG-S3-A.md. P-APPC2 (65a9059d) and chapter 87 (b6e4459e)
  are unchanged.

§5 item 1 is settled by this addendum: a certificate for (2, D*) may now use either pair.
