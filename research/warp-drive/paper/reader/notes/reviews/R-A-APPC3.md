# R-A-APPC3: independent reading of the amendment A-APPC3 to proofs/P-APPC2.md (Appendix C, the targets at the free choice of options)

**File read:** scratchpad/appc3/P-APPC2.new.md, md5 9801b41928e0c6616ba6e7c1bcef1c66, 1,505 lines. It replaces
proofs/P-APPC2.md at HEAD 4760fa9c (branch ccr-af9edcf6-9a60sz; md5 65a9059d…, 1,470 lines). I also read the diffs
scratchpad/appc3/appc3.diff and appc3b.diff and the build script mk_appc3.py. The amendment has six hunks:

- the rates sentence (1210);
- the table and the outcomes paragraph of sec:appc-outcomes (1237–1252);
- in Placement item 2 ("Pending items"):
  - the rates bullet, changed at 1307;
  - the parameters bullet, changed at 1313–1316;
  - the targets bullet, 1335–1375;
- the crosswalk rows of sec:appc-outcomes and sec:appc-spot (1504–1505).

Nothing outside these ranges changed.

**Also read:**
- notes/reports/A-APPC3.md (the writer's report);
- chapter 87 (md5 b6e4459e…):
  - sec:tl5-hfomega, 87:11022–11410: lem:tl5-hfomega-mixed, def:tl5-hfomega-constants, thm:tl5-hfomega4 and
    rem:tl5-hfomega-what;
  - sec:tl5-hfpi, 87:10617–11019: thm:tl5-hfpi4 (10929) and rem:tl5-hfpi-what (10987);
  - lem:tl5-hfxi-theta (87:10281–10442);
  - def:tl5-hf-norm (4592), def:tl5-hf4-constants (4981), prop:tl5-hf-linear (3917), and the 𝔲_M of
    def:tl5-hfe-constants;
- P-GRD25 §3, R-P-GRD25 and SCOPE-H §2.4;
- G0w §G0w.6, the table row behind the 0.58;
- the records, read only:
  - scratchpad/pgrd25/levelV_s{1,2}_4_-2.0_vq_dDK_ZSC.json (free choice, D_A);
  - scratchpad/pgrd25/levelV_*_ZSY.json (admissible runs);
  - scratchpad/scopeh/levelV_s{1,2}_4_-1.1_vq_dDK_ZS.json (free choice, D*);
  - the round-24 base scratchpad/pgrd25/base/*_w5s.json, which has the same md5 as scratchpad/scopeh/base;
- the evaluator scratchpad/pgrd25/levelJ.py, read only:
  - 262–273: SH_KEEP, SH_THS and SH_UGS;
  - 342 and 548–554: SH_CSTAR;
  - 880–884: XD;
  - 1720–1776: the option loop, shycon and shsm;
  - 1888–1896: the options of Y₂;
- notes/reviews/R-A-APPC2.md, for the form of this review.

I edited no repository file and committed nothing. scratchpad/pgrd25/ and scratchpad/scopeh/ were only read. Scratch
work is under scratchpad/rappc3/: rec.py, form_r.py, fix_appc3.py, the scratch trees tree/ and treefix/, and fix.diff.

## Verdict in brief

**The decision is right.** The targets of the table rest on thm:tl5-hfomega4 alone. That theorem holds for every choice
of options. Its containment of thm:tl5-hfpi4 is stated only for an admissible choice, and the amendment never uses it.

**The figures are right.**
- Every printed target is the record's bound divided by ten and rounded down to two decimals, and so are round 24's
  other three printed pairs.
- The correction of the round-24 (2, D*) ϱ_t from 10^(−24.74) to 10^(−24.75) is right: the record gives 10^(−24.7404).
- Every margin and every "looser by" figure reproduces from the record's digits.

**The choice is defined correctly.**
- Θ_Ω, U_Ω and "least evaluated 𝔜, ∘ among them, whatever its 𝔜′" are exactly what levelJ.py does.
- The choice can be reproduced from that description.
- It is a legitimate choice for lem:tl5-hfomega-mixed.

**The (2, D*) alternative is right in substance.**
- The allocation by eq:appc-target is the same for either pair.
- No unnamed constant of thm:tl5-hfpi4 enters.
- Refusing the alternative in the other three cases is right, because there the table's pair is looser in both
  targets.

**The rates sentence and the rates bullet of Placement item 2** now cite (b) of thm:tl5-hfomega4. That (b) is word for
word the (b) of thm:tl5-hfpi4.

**The bounded-first route is correct.** It uses (a) and (c) of lem:tl5-hfxi-theta through rem:tl5-hfomega-what, not
(d), for the free choice, and rem:tl5-hfpi-what for round 24's pair.

**There is no major finding.** There are four minor findings and seven nits:
- three minor findings are in the Placement's account of what the evaluation measured, and of what the bounded-first
  route requires of the choice;
- one minor finding is in the appendix text's wording of the (2, D*) alternative, which can be read as allowing the
  two pairs to be mixed.

**Verdict: CONFIRMED WITH THE FIXED COPY** (scratchpad/rappc3/P-APPC2.fixed.md, md5
**e2abed38b657e34bf458ba9435b9e351**).

## Checks

**1. The figures against the records.** I read every record with rec.py. In the table below, f/10 and ϱ/10 are the
record's figure − 1, in the program's convention. Each target is that figure rounded down to two decimals.

| case | set (record md5) | ϱ/10 | f/10 | ϱ_t, f | ϱ − f | x |
|---|---|---|---|---|---|---|
| (1, D_A) | ZSC, free (836b88df) | −20.78804 | −21.16075 | −20.79, −21.17 | 0.37271 | 0.14 |
| (2, D*) | ZS, free (0f695796) | −24.87698 | −24.91580 | −24.88, −24.92 | 0.03882 | 0.80 |
| (1, D*) | ZS, free (40273ceb) | −27.86434 | −28.03298 | −27.87, −28.04 | 0.16864 | 0.65 |
| (2, D_A) | ZSC, free (1988a686) | −20.13792 | −20.17133 | −20.14, −20.18 | 0.03341 | 0.06 |
| (2, D*) | ZSY, admissible (d7cc33fe) | −24.87698 | −24.91580 | the same | 0.03882 | 0.80 |
| (1, D*) | ZSY, admissible (46ff8504) | −27.86434 | −28.03298 | the same | 0.16864 | 0.65 |
| (1, D_A) | round 24 (2d1a9789) | −21.53582 | −21.54440 | −21.54, −21.55 | 0.00859 | 0.08 |
| (2, D*) | round 24 (ac7f5659) | −24.74040 | −24.95153 | **−24.75**, −24.96 | 0.21113 | 0.85 |
| (1, D*) | round 24 (81f65382) | −27.91227 | −28.14960 | −27.92, −28.15 | 0.23733 | 0.60 |
| (2, D_A) | round 24 (51497e66) | −20.22671 | −20.47517 | −20.23, −20.48 | 0.24846 | 0.12 |

**The targets.**
- The table's three rows (1237–1239) and the (2, D_A) sentence (1246) match.
- In D*, ZSY reproduces ZS to every digit in both f and ϱ, as the bullet says. The md5s differ only because the
  diagnostics differ.
- HEAD printed −24.74 for round 24's (2, D*) ϱ_t, which is not rounded down. The amendment's −24.75 is right.
- Round 24's other three pairs were already right at HEAD.

**The differences.**
- The margins "0.373, 0.039, 0.169 and 0.033" and "0.211" are the record's ϱ − f.
- The "looser by" figures (1359–1362) are differences of the record bounds:
  - (2, D*): 0.13658 and 0.03573;
  - (1, D_A): 0.74778 and 0.38365;
  - (1, D*): 0.04793 and 0.11662;
  - (2, D_A): 0.08879 and 0.30384.

**The optimum and c_*.**
- μ is round 24's in every run.
- c_*: the runs print c_*κ/2, which is 0.001875 = (3/8)(1/200) in D_A and 4.3388 × 10⁻⁴ = (21/242)(1/200) in D*.
- levelJ.py takes c_* as min(grid, SH_CSTAR) (548–554).

**The parameters bullet of Placement item 2 (1313–1316).**
- 10^(−20.79) = 1.62 × 10⁻²¹.
- 0.58 = 21.75 − 21.17, against G0w's printed f (G0w §G0w.6, the (1, D_A) row).
- "G0v's stricter target" is right: 1.5 × 10⁻²² is stricter than 1.6 × 10⁻²¹.

**The weights at the diagnostic level** are the shsm uY quantiles:
- the free D_A runs give 86.6–121.2 and 52.3–86.6, printed as 87–121 and 52–87;
- the admissible runs give 768.1–1074.6 and 464.2–649.4, printed as 768–1075 and 464–649.

**The non-admissibility measurement** is shycon's Yp_text_over_old: 10^0.194 and 10^0.215, printed as "at least
10^0.19 and 10^0.21". This is right, but see m-1 for the level at which it was measured.

**2. The decision and every containment sentence.** thm:tl5-hfomega4 holds for every choice of options that
lem:tl5-hfomega-mixed admits. The two containment statements are:
- each constant with index Ω is at most the one with index Π that it replaces;
- the hypotheses of thm:tl5-hfpi4 imply its own.

Both are stated only for an admissible choice, that is, 𝔜_(o,t) ≤ 𝔜_(∘,t) and 𝔜′_(o,t) ≤ 𝔜′_(∘,t) for every t.

The amendment respects this. Specifically:
- The outcomes paragraph (1241–1246) says the comparison "is not used".
- The bullet says "No containment is claimed for the table's targets".
- Its sentence on later theorems (1362–1365) is conditional on containment at this choice and these data.
- Nothing elsewhere in the appendix relies on containment. I searched for every citation of thm:tl5-hfomega4 and
  thm:tl5-hfpi4 in the file: 1210, 1241 and 1247 in the appendix text, and 1307 and 1335–1364 in the Placement.
- The claim that later sharpenings cannot invalidate these targets is right. A residual within targets that rest on
  thm:tl5-hfomega4 alone meets that theorem's closing conditions whatever is proved later.

Two sentences need repair:
- the bullet's sentence that the data differ "as well" (m-2);
- its claim about where the choice was measured to be not admissible (m-1).

**3. The definition of the choice.** I checked the definition against levelJ.py:
- Θ_Ω = {0.3, …, 0.995} is SH_THS's default (265).
- U_Ω, "the 97 constant functions 10^(7k/96 − 2)", is SH_UGS = exp(linspace(log 0.01, log 10⁵, 97)) (272).
- The option loop (1748–1765) runs over U_Ω and the two pairs (c₀, c₁) of def:tl5-hfomega-constants. It keeps the
  least evaluated 𝔜, strictly less only, and replaces the old 𝔜^l with 𝔲_M only if the new value is strictly smaller
  (tk_).
- Under ZSC, SH_YCON is off, so no condition on 𝔜′ is imposed.

So "least evaluated 𝔜_(o,t), ∘ among them, whatever its 𝔜′_(o,t)" is exactly the evaluator's rule.

**It can be reproduced.** The ordering is total, and the tie rule is fixed by the loop:
- ∘ on a tie;
- otherwise the least weight;
- at equal weight, the first pair before the second.

The appendix does not state the tie rule (n-2).

**It is legitimate.** Any measurable assignment of options to t is a choice for lem:tl5-hfomega-mixed. "Least evaluated
𝔜" is a pointwise minimum over a finite set and so is Borel. The theorem needs nothing more.

**One gap.** The evaluator makes the choice only on the faces of its grid. The bullet says so (1367), and so does the
appendix's standing open matter. But on the route the author decided (constants bounded first), the targets have to be
formed with a choice fixed at every t ∈ [−10, u*], each option on a Borel set, and fixed with the other choices, as
rem:tl5-hfomega-what carries lem:tl5-hfxi-theta. The bullet does not say this (m-3).

**4. The (2, D*) disjunction.**
- **Why it is allowed.** In (2, D*) the table's ϱ_t is stricter than round 24's (by 0.137) and its f is looser (by
  0.036). Neither pair is looser in both targets, so allowing round 24's pair is a real choice, not a weakening.
- **No hidden constants.** The alternative rests on thm:tl5-hfpi4 alone, with its own constants with index Π. These
  are named (def:tl5-hf4-constants, with Θ, U and 𝔲_M as at round 24), and the bullet points at SCOPE-H §2.4 for their
  values.
- **The allocation is the same.** eq:appc-target forms f_ij and ϱ_ij from ϱ_t, f and a split φ that depends only on
  a_o, a_i. By (b) those are the same in both theorems, and ϑ₁, ϑ₂ are unchanged. So "formed from these by
  eq:appc-target in the same way" is right.
- **The other three cases.** There the table's pair is looser in both targets (1360–1362 and the table above), so an
  alternative would only be stricter. Refusing it is right.
- **The weakness.** "Certificates within the allocated targets formed from either pair meet the closing conditions of
  the theorem that gives that pair" can be read as allowing the pairs to be mixed: f from one pair and ϱ from the
  other, or one element against one pair and another element against the other. The looser of each, ϱ_t = 10^(−24.75)
  with f = 10^(−24.92), meets the closing conditions of neither theorem. The text also does not require the outcome to
  say which pair a case is held against (m-4).

**5. The rates sentence (1210) and the rates bullet of Placement item 2 (1306–1307).**
- I compared (b) of thm:tl5-hfomega4 with (b) of thm:tl5-hfpi4 word for word. They are identical: the rates a_o and
  a_i, and the same conditions.
- Both sites now cite (b) of thm:tl5-hfomega4. Repointing the citation is therefore right, and nothing that depends on
  the rates changes.
- The parameters bullet of item 2 (1313–1316) only restates G0v's target against the new (1, D_A) ϱ_t and adds the
  0.58 decades. Both figures are checked under 1.

**6. The bounded-first route (1369–1375).**
- **The free choice.** The bullet routes it through (a) and (c) of lem:tl5-hfxi-theta, as rem:tl5-hfomega-what carries
  them over, and not through (d). That is right:
  - rem:tl5-hfomega-what carries (c) with s_Π replaced as in rem:tl5-hfpi-what;
  - it carries (d), the comparison with index ψ, at level four only for an admissible choice;
  - the remark carries the lemma "with Θ_Ω, U_Ω and the choice of options being fixed with the other choices". The
    bullet's "which hold for every choice" leaves out that condition (m-3).
- **Round 24's pair.** Routing it through rem:tl5-hfpi-what, with the change to (c), is right.
- **The other parts.** Naming only (a) and (c) is narrower than what carries over, since (b) and (e)–(g) carry as well
  (n-5).

**7. Form.** I checked with form_r.py, lint and assemble. The results are for the amendment, with the fixed copy's
results after the arrow where they differ.
- Pending markers 14 of 14, slots 9 of 9, 8 of the markers before the Placement.
- 90 PENDING rows, each pointing at its label's line, in order. No label lacks a row and no row lacks a label.
  sec:appc-spot is at 1257 → 1258 in the fixed copy.
- No non-TSV line longer than 121 characters. No added line longer than 120.
- No added line starts with a forbidden token (`+ `, `- `, `* `, `> `, `#`, `=`, `|`) where it would be read as markup.
- Labels are lowercase.
- The appendix text (1–1288 → 1–1289) contains no file name, no code, no run name and no AI language. I grepped for
  extensions, backticks, record and script names, report names and "round 24/25".
- Lint: the appendix text was put in a scratch tree built by `rm -rf DIR && mkdir -p DIR && git -C
  /home/user/Claude-Method-Works archive HEAD research/warp-drive/paper/reader | tar -x -C DIR`, as
  chapters/97-appc-test.md. With DIR = scratchpad/rappc3/tree, `python3 lint.py --chapters` gave 63 files, 5,572 labels
  and 8 hits, all pending markers (810, 832, 1237, 1238, 1239, 1242, 1253, 1278).
- `python3 assemble.py --check` gave labels 5,572, problems 0.
- I never ran plain assemble.py.

## m-1 — the measurement of non-admissibility is at the diagnostic level, not at the optimum (bullet, 1354–1356)

**What is wrong.** The bullet says the choice "is not admissible where the evaluation measures it, in D_A at its
diagnostic level: there 𝔜′_(o,t) exceeds 𝔜′_(∘,t) at some face by at least 10^0.19 and 10^0.21".

The shycon and shsm diagnostics are recorded only at x == XD, the level nearest 0.05 (levelJ.py 882, 1720 and
1767–1774). The targets are formed at the optimum's level:
- 𝔵^z = 0.14 in (1, D_A);
- 𝔵^z = 0.06 in (2, D_A).

The option taken at a face depends on 𝔵^z. Both parts of the option's 𝔜 depend on it, through sig_x and the column
LP2_, and so does the old 𝔜 it is compared with. So the measurement shows the choice is not admissible at 𝔵^z = 0.05.
It does not show that at the targets' own level.

The sentence is true as written, since "its diagnostic level" is where the evaluation measures. But a reader takes it as
a statement about the choice behind the targets, and the bullet does not say that the level differs.

The decision does not depend on this. The targets rest on thm:tl5-hfomega4, which holds whether or not the choice is
admissible. The issue is only the accuracy of the account.

**Fix (in the fixed copy).** "…in D_A at its diagnostic level 𝔵^z = 0.05, which is not the optimum's 0.14 and 0.06, the
option taken depending on 𝔵^z: there 𝔜′_(o,t) exceeds 𝔜′_(∘,t) at some face by at least 10^0.19 and 10^0.21 in the
text's form (at the optimum and in D* it is not measured)."

## m-2 — whose optimum moved (bullet, 1357–1358)

**What is wrong.** The sentence before this one is about round 25's admissible runs. The bullet goes on: "Containment
compares the theorems at the same data, and the data differ as well: the optimum has moved in every case."

That is true of the table's data. The free optimum's 𝔵^z is:
- 0.14 against round 24's 0.08 in (1, D_A);
- 0.06 against 0.12 in (2, D_A);
- 0.80 against 0.85 in (2, D*);
- 0.65 against 0.60 in (1, D*).

It is false of the admissible runs, which the sentence follows. In D_A the admissible runs ZSY are at round 24's 𝔵^z,
0.08 and 0.12, and their ϱ − f is round 24's to every digit (0.00859 and 0.24847). Their figures differ from round 24's
only through c_*.

The writer's report repeats the claim as Reason 2 (n-4).

**Fix (in the fixed copy).** "…and the data of these targets differ from round 24's as well: their optimum has moved in
every case, while that of the admissible runs has moved in D* only."

## m-3 — on the bounded-first route the choice must be fixed at every t (bullet, 1369–1375)

**What is wrong.** By the author's decision of 2026-12-04 the constants are bounded first. The bullet routes the free
choice through (a) and (c) of lem:tl5-hfxi-theta "as rem:tl5-hfomega-what carries them over, which hold for every
choice".

rem:tl5-hfomega-what carries the lemma with "Θ_Ω, U_Ω and the choice of options being fixed with the other choices".
lem:tl5-hfomega-mixed takes a choice to be an assignment at every t ∈ [−10, u*], each option on a Borel set.

The evaluation makes its choice only on the faces of its grid. The bullet says so two sentences earlier, as part of the
evaluation's standing. But it does not say what the decided route requires:
- that a choice be fixed at every t before the constants are bounded;
- that the targets be formed with that choice, not with the grid-face choice.

Without this, the route could be read as bounding the constants for a choice that is defined only at sampled points.
That is the very thing the decision was taken to avoid.

**Fix (in the fixed copy).** The fixed copy makes two changes.
- "…which hold for every choice fixed with the other choices; …"
- After "…and so is not used here.", it adds: "On that route the choice is first fixed at every t ∈ [−10, u*], each
  option on a Borel set as [[lem:tl5-hfomega-mixed]] requires, not only on the faces of the grid, and the targets are
  formed with it."

The pointwise least-evaluated rule extends in that way, as a minimum over a finite set, so the definition in the
appendix text already serves. Only the Placement needed the sentence.

## m-4 — the (2, D*) alternative should not let the pairs be mixed, and the outcome should say which pair (1247–1250)

**What is wrong.** "Certificates within the allocated targets formed from either pair meet the closing conditions of the
theorem that gives that pair" is right if "either pair" means one pair, used for both targets and every element. Read
loosely, it allows ϱ_ij from one pair and f_ij from the other, or different elements held against different pairs. The
closing conditions are sums over the elements of each target, and a mixture meets neither theorem's conditions. For
example, ϱ_t = 10^(−24.75) with f = 10^(−24.92) does not meet them.

The text also does not require the outcome of the case to record which theorem it is held against. Without that record,
a reader of the outcomes cannot tell which closing conditions were met.

**Fix (in the fixed copy, appendix text).** "…and certificates within the allocated targets formed from one of the two
pairs meet the closing conditions of the theorem that gives that pair; the outcome of the case states which pair it is
held against."

## Nits

**n-1 (no change).** The "looser by" and "stricter by" figures (1359–1362) are differences of the bounds at the
record's digits, not of the printed targets. For example, 0.137 against the printed 0.13. This is HEAD's convention,
and the bullet's "decades" reads naturally either way.

**n-2 (fixed in the Placement).** The tie rule of the evaluation's choice is unstated. The choice is reproducible only
with it: ∘ on a tie, otherwise the least weight, at equal weight the first pair before the second (levelJ.py
1748–1765). The fixed copy adds it as a parenthesis after "with no condition on 𝔜′_(o,t)".

**n-3 (report only).** Report §5.6 reads SH_KEEP as if it were unset in the runs. It is unset, and unset means True
(levelJ.py 264, default '1'), so the minimum of the three ways is taken. The conclusion the report draws is unaffected.

**n-4 (report only).** Report §1 Reason 2 says the optimum has moved in every case for the runs being compared. For the
admissible D_A runs it has not (m-2). The decision stands on the other reason, that the table's pair is looser in both
targets in three cases.

**n-5 (no change).** "(a) and (c)" is narrower than what rem:tl5-hfomega-what carries over for every choice: (b) and
(e)–(g) carry as well. The brief asked for (a) and (c), not (d), and naming those two is not wrong. The bounded-first
route needs only them.

**n-6 (no change).** SCOPE-H §2.4 prints the round-24 (2, D*) ϱ/10 as −24.740. The bullet's −24.7404 is the record's
own digit, which is the better source, and it fixes the rounding beyond doubt.

**n-7 (no change).** "with c_* at u* (RIG-S2): 3/8 in D_A and 21/242 in D*, as the runs print". The D* ZS logs print
only c_*κ/2 = 4.34 × 10⁻⁴, from which 21/242 follows. "As the runs print" is therefore approximate for D*, but
harmless.

## The fixed copy

**File:** scratchpad/rappc3/P-APPC2.fixed.md, md5 **e2abed38b657e34bf458ba9435b9e351**, 1,510 lines. The diff is
scratchpad/rappc3/fix.diff. It is built from the amendment by scratchpad/rappc3/fix_appc3.py:
- the script asserts the source md5 9801b419…;
- it applies the edits as exact, unique string replacements;
- it reflows only the targets bullet, and only from line 1346 of the amendment, the line before its first change, with
  the spaces in "3 × 10⁻⁶", "x = y", "t ∈ […]" and "(1, D_A)" held together;
- it recomputes the 90 PENDING numbers from the label lines before the Placement.

**What it changes:**
- the appendix text at 1250–1253, for m-4: one line longer, the rest of the appendix text untouched;
- the targets bullet of the Placement, now 1335–1380, for m-1, m-2, m-3 and n-2;
- the sec:appc-spot crosswalk row, 1257 → 1258. The other 89 rows are unchanged.

**Tested:**
- form_r.py:
  - Placement at 1290, Crosswalk at 1416;
  - 90 of 90 rows correct and in order;
  - pending markers 14, slots 9, 8 of the markers before the Placement;
  - no non-TSV line over 121 characters, no added or changed line over 120;
  - no forbidden starts;
  - labels lowercase.
- A fresh scratch tree, DIR = scratchpad/rappc3/treefix, built by the brief's command, with lines 1–1289 as
  chapters/97-appc-test.md:
  - `python3 lint.py --chapters`: 63 files, 5,572 labels, 8 hits, all pending markers (810, 832, 1237, 1238, 1239,
    1242, 1254, 1279);
  - `python3 assemble.py --check`: labels 5,572, computations cited 0, problems 0.
- The appendix text contains no file names, code or AI language.

**Verdict: CONFIRMED WITH THE FIXED COPY.**
