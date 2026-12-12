# R-A-APPC4: independent reading of the amendment A-APPC4 to proofs/P-APPC2.md (Appendix C, the targets of thm:tl5-hfaleph4)

**File read:** scratchpad/appc4/P-APPC2.new.md, md5 891d2aa060e89ff14caf84370793b81b, 1,534 lines. It replaces
proofs/P-APPC2.md at HEAD 37ef31b3 (branch ccr-af9edcf6-9a60sz; md5 e2abed38…, 1,510 lines). I also read the diff
scratchpad/appc4/appc4.diff, the builder mk_appc4.py, the checks check_appc4.py and the writer's NOTES.md. The amendment
changes:

- the parameters table, the (1, D_A) row split in two (816), and the sentence after the table (822–824);
- the rates sentence (1213);
- the outcomes table and the paragraph after it (1240–1252);
- in the Placement:
  - the rates bullet (1307);
  - the parameters bullet (1314–1315 and 1331–1345);
  - the targets bullet (1347–1404);
- 40 crosswalk rows: 39 renumbered by +3 (among them sec:appc-outcomes, also rewritten), and sec:appc-spot 1258 → 1257.

Nothing outside these ranges changed.

**Also read:**
- notes/reports/A-APPC4.md (the writer's report), in full;
- chapter 87 (md5 6a21e38a…):
  - sec:tl5-hfaleph, 87:11716–12022: thm:tl5-hfaleph4 (11929) and rem:tl5-hfaleph-what (11994);
  - sec:tl5-hflambda, 87:11413–11715: lem:tl5-hflambda-mixed (11512), thm:tl5-hflambda4 (11609) and
    rem:tl5-hflambda-what (11674);
  - lem:tl5-hfomega-mixed (11221) and thm:tl5-hfomega4 (11314);
  - lem:tl5-hfxi-theta (10281) and def:tl5-hfq-constants (6258), for θ and ν = μ^θ;
- notes/reports/COMB27.md in full, P-GRD26 (its 𝔜′ sentence and §3), P-GRD27 (305–340, the evaluator's forms with index
  ℵ) and DZ-FIX2 (§5 and the paragraph on PT's figures);
- G0w §6, the (1, D_A) row behind the 1.13;
- the records, read only:
  - scratchpad/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_{XSC,XSY}.json (XSC: 957e33e6, 69c73bb4, cd280b4c, 78a135c4
    for (1, D_A), (2, D*), (1, D*), (2, D_A));
  - the present pins: pgrd25 ZSC (836b88df, 1988a686) and scopeh ZS (0f695796, 40273ceb);
  - round 24's (2, D*) pair, pgrd25/base (ac7f5659);
  - runC.sh and envs.txt;
- the evaluator levelM_dz.py, read only: 444–446 and 652 (c_*, ric), 1714–1723 (RATES, sigN, conv_s), 1906–1927 (the
  option loop and the tie rule), 2584 (lf_), and the shycon, shsm, yt and p10x diagnostics;
- the production evidence for (1, D_A), read only:
  - prodprep/run_s1A/check_00/: ACCEPTED.md, rmax_00.tsv, conv16_T1.txt, conv16_T2.txt, segcheck.out, relabel_00.txt,
    hocheck.out, vs_ref.out;
  - prodprep/conv1/: T1.log, T2.log, T1.cfg, run.sh, V2.log, verify.sh, verify.log;
  - prodprep/run_s1A/: s1A.cfg, s1A_v1.cfg, seg_01.log (as it stood at 04:38 and after), launch.log;
  - prodprep/meas/mA_r8.err (column 0, rows 0–3, at (11, 25)) and prodprep/NOTES.md;
- notes/reviews/R-A-APPC3.md, for the form of this review.

I edited no repository file and committed nothing. scratchpad/comb27/, appc4/, prodprep/, pgrd25/, scopeh/ and dzfix/
were only read. Scratch work is under scratchpad/rappc4/: rec.py, pins.py, p10.py, rmax.py, form.py, chg.py,
fix_appc4.py, the scratch trees tree/ and treefix/, and fix.diff.

## Verdict in brief

**The decision is right.** The targets rest on thm:tl5-hfaleph4 alone. It holds for every choice of options. Its
constants are at most those of thm:tl5-hflambda4 at the same choice, and through them those of thm:tl5-hfomega4. Its
comparison with index Π holds only for a choice admissible in products, and the amendment never uses it.

**The figures are right.** Every printed target is the record's bound divided by ten and rounded down to two decimals.
Every margin, every "looser by" figure, every datum and the 1.13 reproduce from the records' digits.

**The (2, D*) row is right and honestly described.** It is the record's row for θ = 0.8125: the best over everything
but θ, carrying the pins' own data, with both targets from that one row. The reason given for taking it is the true
one.

**The choice is defined correctly.** It is what the evaluator does: Θ_Ω and U_Ω its defaults, the least evaluated
𝔜^Λ_(o,t), ∘ on a tie, no 𝔜′ test in ZSC, and the stated tie rule.

**The withdrawal of round 24's pair is right.** The new (2, D*) pair is looser in both targets than round 24's, by 0.084
and 0.257. No remnant of the alternative is left in the appendix text.

**The standing paragraph, the bounded-first route, the 𝒢^Φ sentence and the rates citation are right.**

**The (1, D_A) counts match the production configuration.** Every measured figure reproduces from the files. The
writer is right that ACCEPTED.md misstates the low end of the (11, 25) range: the files give 1.32 × 10⁻⁶², and the
appendix uses that.

**There is no major finding.** There are two minor findings and seven nits:
- m-1: the measurement of the excess in 𝔜′ is a lower bound, and the amendment calls it a maximum ("by up to"). HEAD's
  "at least" was right.
- m-2: in the (1, D_A) counts sentence, an inferred figure stands under "Measured", and the evidence shows it is not
  exact. A second label, "deduced", is stronger than the reasoning behind it.

**Verdict: CONFIRMED WITH THE FIXED COPY** (scratchpad/rappc4/P-APPC2.fixed.md, md5
**443c510e601394b97e349f5f1655723a**).

## Checks

**1. The figures against the records.** I read every record with rec.py and pins.py. f/10 and ϱ/10 are the record's
figure − 1, in the program's convention. Each target is that figure rounded down to two decimals.

| case | record | ϱ/10 | f/10 | ϱ_t, f | ϱ − f | θ | 𝔵^z |
|---|---|---|---|---|---|---|---|
| (1, D_A) | XSC (957e33e6) | −20.46780 | −20.61750 | −20.47, −20.62 | 0.14970 | 0.6875 | 0.2 |
| (2, D*) | XSC, θ = 0.8125 row (69c73bb4) | −24.65616 | −24.69498 | −24.66, −24.70 | 0.03882 | 0.8125 | 0.8 |
| (2, D*) | XSC, optimum | −24.69048 | −24.69334 | −24.70, −24.70 | 0.00286 | 0.875 | 0.45 |
| (1, D*) | XSC (cd280b4c) | −27.52847 | −27.69710 | −27.53, −27.70 | 0.16864 | 0.75 | 0.65 |
| (2, D_A) | XSC (78a135c4) | −19.40808 | −19.52882 | −19.41, −19.53 | 0.12074 | 0.75 | 0.25 |

**The targets.**
- The table (1240–1242) and the (2, D_A) sentence (1249–1250) match.
- ZSY: identical in (2, D*), (1, D*) and (2, D_A). In (1, D_A) it gives −20.46795 and −20.61765, which differ by
  1.5 × 10⁻⁴ and round to the same targets (n-2).
- All four rows are c_r = 1, route s, s_ = 1 (G0M_YS = 1 in runC.sh).

**The differences.**
- The margins 0.150, 0.039, 0.169 and 0.121 are the record's ϱ − f.
- Looser than the present pins, as differences of the bounds:
  - (1, D_A) 0.32024 and 0.54325;
  - (2, D*) 0.22082 and 0.22082;
  - (1, D*) 0.33587 and 0.33588;
  - (2, D_A) 0.72984 and 0.64251.
- Against round 24's (2, D*) pair (−24.74040, −24.95153): 0.08424 and 0.25655.
- The (2, D*) comparison of the two rows: ϱ 0.03432 looser, f 0.00164 stricter.

**The data.**
- μ, θ, ϑ₁, ϑ₂, s_b, split, 𝔵^z, r = 0.001 and c_r = 1 are the records'. ϑ₁ is printed to four figures (0.005613 for
  0.005612576), which is fine.
- c_*: the D_A logs print "c_* 0.375 (grid 0.3778…)" and the D* logs "c_* 0.0867768595" = 21/242. levelM_dz takes the
  grid minimum and then the minimum with SH_CSTAR (444–445, 652).
- "Moved": (1, D_A) in ϑ₁, ϑ₂, s_b and 𝔵^z; (2, D_A) in θ, ϑ₁, ϑ₂ and 𝔵^z; D* not at all. The scopeh records carry
  exactly the (2, D*) row's data and the (1, D*) row's data.
- "In three cases these are the rule's optimum" is right. The (2, D*) row is the best rule_th row at θ = 0.8125 over
  every other parameter, and the optimum differs from it only in θ, split and 𝔵^z.

**The parameters bullet.**
- 10^(−20.47) = 3.39 × 10⁻²¹.
- 1.13 = 21.75 − 20.6175, against G0w's f/10 at μ = 10⁻⁵ (G0w §6, the (1, D_A) row).

**2. One choice and one record per case.** Each case takes its targets from one record and one row. The choice of
options is the same in all four, and is stated once in the appendix text (1244–1248). In (2, D*) both targets come from
the θ = 0.8125 row, which the bullet says.

**3. The theorem and the choice.**
- thm:tl5-hfaleph4 holds for every choice of options of lem:tl5-hfomega-mixed. Its (b) is the rates item word for word,
  so the rates sentence (1213) and the rates bullet are right to cite it.
- The choice matches levelM_dz:
  - Θ_Ω = {0.3, …, 0.995} and U_Ω = the 97 constant functions 10^(7k/96 − 2) are the defaults (neither SH_THS nor SH_UGS
    is set in runC.sh or envs.txt);
  - the option loop keeps the least evaluated 𝔜^Λ with a strict "<": least weight first, form 1 before 2;
  - tk_ = Y1n < Y1u, so ∘ wins a tie;
  - SH_YCON is off in ZSC, so there is no 𝔜′ test and SK_YP is inert;
  - SK_YT only makes the 𝔜′ of the option taken the text's form;
  - SK_JNT puts 𝔨_dir^Λ into 𝔜, so the option minimised is the one of least 𝔜^Λ_(o,t).
- The stated tie rule is the loop's.
- sec:tl5-hflambda and sec:tl5-hfaleph add no other option at level four:
  - ℳ^ℵ "or any number at least as large" and the family bounds are upper bounds of definite quantities, not options;
  - υ widens only for N ≥ 6.
  So the parenthesis is right.

**4. Containment.**
- "For every choice the theorem's constants are at most those of thm:tl5-hflambda4 formed with the same choice and,
  through them, those of thm:tl5-hfomega4" is what thm:tl5-hfaleph4 and thm:tl5-hflambda4 state.
- "Its comparison with the constants with index Π holds only for a choice admissible in products" matches
  lem:tl5-hflambda-mixed and rem:tl5-hfaleph-what. It is not used, and no containment of thm:tl5-hfpi4 is claimed.
- The sentence on later theorems is conditional on containment at this choice and these data.
- "Neither of those theorems has targets looser than these" follows from the containment of constants at the same
  choice and data.

**5. The withdrawal of round 24's pair.**
- The new (2, D*) pair is looser in both targets than round 24's, so the alternative can only be stricter.
- The pair also rested on thm:tl5-hfpi4, whose containment needs a choice admissible in products.
- The appendix text no longer names thm:tl5-hfpi4 or round 24. The only mentions left are in the Placement (1375 and
  1385–1387), where they belong.
- "A comparison across two evaluations" is a fair caution.

**6. The standing of the evaluation.** The paragraph (1387–1404) agrees with DZ-FIX2 and COMB27:
- the four inputs are proved at the grid points, on thin boxes;
- nothing is proved between grid points;
- the evaluation's set contains D^κ properly;
- |D̂T| is the approximant's value, not the enclosure;
- the faces are u-slices;
- the choice is made on the faces of the grid only.

"A sampled supremum of proved point values" is DZ-FIX2's phrase. DZ-FIX2 uses it of the inputs, and here it is applied
to the constants, whose point values are not proved (n-1). The bounded-first route goes through (a) and (c) of
lem:tl5-hfxi-theta as rem:tl5-hfaleph-what carries them, for a choice fixed with the other choices. (d) is not used. The
choice is fixed at every t on Borel sets. All of this is right.

**The 𝔜 half of admissibility in products** (p10x, all 31 levels 𝔵^z ∈ [0, 0.95], XSC and XSY):
- the least cx is 0.3811, 0.3943, 0.4441 (XSY 0.4113) and 0.3238 for (1, D_A), (2, D*), (1, D*), (2, D_A);
- the new option is taken at every face.

So "at least 0.32 decades below a lower bound of 𝔜_(∘,t)" is right. For the 𝔜′ half see m-1.

**7. The 𝒢^Φ sentence and the rates.** COMB27 still forms f with 7^(j′/2) √15 ρ⁻¹: ric = 2√15√72/R⁴ (446), sigN with
(7/μ)^(jj/2) (1722), conv_s = Snorm(sigN·ric) (1723), and lf_ uses conv_s (2584). So the sentence kept at 1250–1252,
and its Placement counterpart, are right. The rates citation is right (3).

**8. (1, D_A)'s parameters against the production evidence.**
- s1A.cfg:
  - segments 0–15, 16–23, 24–27, 28–29, 30, 31;
  - M = 184 in all;
  - (9, 25) in segment 0 and (9, 50) in segments 1–5;
  - p = 52.
  This is the split table row and the sentence after the table. s1A_v1.cfg had (9, 25) everywhere.
- Segment 0 (rmax_00.tsv, recomputed with rmax.py): 480 cells (columns 0–15, 30 rows).
  - The gains per outer step: least 3.322 (at the first step of cell (15, 18)), median 8.050, largest 11.39.
  - The defect after eight steps is at most 1.216 × 10⁻⁵⁶, at (15, 1).
  - It exceeds 10⁻⁵⁷ at three cells, all in column 15: (15, 1), (15, 4), (15, 6).
  - The median gain is 8.97 in column 0 and 7.58 in column 15.
  - 1.22 × 10⁻⁵⁶ × 10⁻³·³ = 6 × 10⁻⁶⁰ < 10⁻⁵⁹.
  All as printed.
- Column 16, rows 0–7, from segment 0's hand-off (conv1, run_cols 17, run_rows 8). The defect after eight steps:
  - at (11, 25), 1.32 × 10⁻⁶² (16, 0) to 1.71 × 10⁻⁵⁶ (16, 3);
  - at (11, 50), 1.47 × 10⁻⁷⁷ (16, 0) to 9.64 × 10⁻⁷³ (16, 2).
  The appendix's 1.3 × 10⁻⁶², 1.7 × 10⁻⁵⁶, 1.5 × 10⁻⁷⁷ and 9.6 × 10⁻⁷³ are right. ACCEPTED.md's "1e-58" low end is
  (16, 7)'s 1.03 × 10⁻⁵⁸, the second smallest.
- Rows 8–29 of column 16 and columns 17–31 were not measured before the choice. The choice is in ACCEPTED.md at 02:53;
  segment 1 started at 03:17.
- Segment 1 at (9, 50). The first eight cells it finished were (16, 0), (16, 1), (17, 0), (16, 2), (17, 1), (18, 0),
  (16, 3) and (17, 2). Their last defect is 3.6 × 10⁻⁷⁸ to 1.23 × 10⁻⁷². By the logged wall times the eighth finished
  at about 04:06. "At most 1.3 × 10⁻⁷², 04:10 UTC" is right.
- The decision is the coordinator's, recorded in ACCEPTED.md with "the author may overrule it", dated 2026-12-06. The
  10⁻⁵⁷ criterion and "the accuracy 10⁻⁵⁵ that p = 52 needs" are ACCEPTED.md's.
- Line 263 (def:appc-grid: "each segment has its own angular degree M and iteration counts N_o, N_i") and
  def:appc-iteration ("with the counts N_o and N_i of its segment") already allow counts per segment.
- The hand-off check (hocheck.out: all checks pass) and the relabelling (production relabelled = recomputed, byte for
  byte, cells (0, 0) and (0, 1)) are as ACCEPTED.md says.
- The parameters bullet does not overclaim, except as in m-2.

**9. Form.** I checked with form.py, chg.py and the writer's check_appc4.py. The results are for the amendment, with
the fixed copy's after the arrow where they differ.
- Pending markers: 14 in the file and 8 before the Placement. Slots: 9 and 8.
- 90 PENDING rows, each pointing at its label's line. No label lacks a row and no row lacks a label.
- The only lines over 121 characters are the 31 tab-separated crosswalk rows, the same rows as at HEAD. No added or
  changed non-TSV line is over 120. The longest is 120, at 1389 → 1401.
- No added line starts with a forbidden token where it would be read as markup.
- Labels are lowercase. The one repeated {#app:approximant} is the Placement's quotation of the heading, as at HEAD.
- The appendix text (1–1288) contains no file, program or switch name, no code and no AI language. The changed lines
  816, 822–824, 1213 and 1240–1252 are clean, and a grep of the whole appendix text adds nothing to HEAD's (the one new
  hit, "products" at 1249, is a false positive).
- Lint: the appendix text was put in a scratch tree built by `rm -rf DIR && mkdir -p DIR && git -C
  /home/user/Claude-Method-Works archive HEAD research/warp-drive/paper/reader | tar -x -C DIR`, as
  chapters/97-appc-test.md. With DIR = scratchpad/rappc4/tree, `python3 lint.py --chapters` gave 63 files, 5,601 labels
  and 8 hits, all pending markers (810, 835, 1240, 1241, 1242, 1245, 1253, 1278).
- `python3 assemble.py --check` gave labels 5,601, computations cited 0, problems 0.
- I never ran plain assemble.py.

## m-1 — the excess in 𝔜′ is a lower bound, printed as a maximum (targets bullet, 1378–1380)

**What is wrong.** The bullet says that at 𝔵^z = 0.05 "the option taken exceeds ∘ in 𝔜′_(o,t), in the text's form, by
up to 10^0.24, 10^0.26, 10^0.27 and 10^0.21 at some face … which the condition asks 𝔛^Λ_(1,t) to make up".

The figures are shycon's Yp_text_over_old, the largest over faces of log₁₀ of the text's 𝔜′ of the option taken over the
**evaluation's** 𝔜′ of ∘ (P-GRD26 names that denominator explicitly). The yt diagnostic at the same level gives log₁₀
of the text's 𝔜′ of ∘ over the evaluation's. Over all faces, as [min, median, max]:

| case | Yp_text_over_old | text ∘ / evaluated ∘ | largest text-to-text excess over the faces |
|---|---|---|---|
| (1, D_A) | 0.2406 | [−0.0112, −0.0088, −0.0086] | in [0.249, 0.252] |
| (2, D*) | 0.2563 | [−0.0445, −0.0115, −0.0086] | in [0.265, 0.301] |
| (1, D*) | 0.2719 | [−0.0446, −0.0115, −0.0086] | in [0.281, 0.317] |
| (2, D_A) | 0.2146 | [−0.0112, −0.0088, −0.0086] | in [0.223, 0.226] |

The text's 𝔜′ of ∘ lies below the evaluation's at every face. So the largest excess of the option over ∘, both in the
text's form, is larger than the printed figures in every case. That excess is what the condition asks 𝔛^Λ_(1,t) to
make up. The interval is bounded below by the face that attains Yp_text_over_old plus 0.0086, and above by
Yp_text_over_old plus the largest |ratio|.

So the printed figures are lower bounds of the demand. "Up to" calls them its maximum and understates it. HEAD's
sentence had "by at least 10^0.19 and 10^0.21 in the text's form", which was right. The writer's report (§1.6) makes
the same misreading.

The decision does not depend on this, since the condition is not used. The issue is only the accuracy of the account.

**Fix (in the fixed copy).** "…exceeds ∘ in 𝔜′_(o,t), in the text's form, by at least 10^0.24, 10^0.26, 10^0.27 and
10^0.21 at some face, in the same order of the cases (measured against the evaluation's 𝔜′ of ∘, which lies above the
text's at every face there), which the condition asks…"

## m-2 — two status labels in the (1, D_A) counts sentence are stronger than the evidence (parameters bullet, 1337–1339)

The sentence sorts its claims as measured, "deduced, not measured" and extrapolated. Two labels are wrong.

**(i) "so that (9, 50) leaves it below 10⁻⁷² there" stands in the measured part, and is neither measured nor exact.** At
the time of the choice it was inferred from the (11, 50) run. It would be exact only if a cell's first eight steps were
the same under both counts. The project's own logs show they are not, once the cell's predecessors were run with other
counts. A first cell repeats exactly: (0, 0) at (11, 25) against segment 0, and (16, 0) at (11, 50) against segment 1.
The defects after zero to six steps agree to every printed digit everywhere. But the defects after seven and eight steps
move:
- column 0, (11, 25) (meas/mA_r8.err) against segment 0's (9, 25), cells (0, 1)–(0, 3): by up to 0.55, 0.54 and
  **1.38** decades after eight steps ((0, 3): 1.34 × 10⁻⁷⁰ against 5.56 × 10⁻⁷²);
- column 16, (11, 50) (conv1/T1) against segment 1's production at (9, 50), cells (16, 1)–(16, 5): by up to 0.73
  decades after seven steps and 0.50 after eight. For example, (16, 2) after eight steps is 9.64 × 10⁻⁷³ against
  3.87 × 10⁻⁷³.

The conclusion holds at the six column-16 cells production has finished so far (rows 0–5, at most 3.9 × 10⁻⁷³). Rows
6 and 7 are not yet run. A shift of the size seen in column 0 would carry (16, 6)'s 5.42 × 10⁻⁷³ past 10⁻⁷². So the
figure belongs with the inferred, and "near 10⁻⁷²", ACCEPTED.md's own word, is what the evidence supports. Nothing
turns on it: the criterion is 10⁻⁵⁷, fifteen decades away.

**(ii) "(deduced, not measured)".** The three column-15 cells were accepted on the assumption that the ninth step gains
at least the least gain of any measured step: 3.3 decades, at a first step, of cell (15, 18). The steps measured gain
3.3 to 11.4 decades, so the assumption is reasonable. But it is an inference of the same kind as the sentence's
extrapolation, not a deduction. "(inferred, not measured)" says what it is.

**Fix (in the fixed copy).** The fixed copy makes two changes.
- "…after that correction (inferred, not measured); …"
- "…and 1.5 × 10⁻⁷⁷ to 9.6 × 10⁻⁷³. Inferred: (9, 50) leaves it near 10⁻⁷² there, not exactly where (11, 50) does,
  since a cell's defects after seven and eight steps move with its predecessors' counts (in column 0 by up to 1.4
  decades between (9, 25) and (11, 25)). Extrapolated: …" (with n-3).

## Nits

**n-1 (fixed in the Placement).** "A sampled supremum of proved point values" (1390–1391). DZ-FIX2 uses the phrase of
the inputs. The constants' point values are formed from those inputs together with values that are not proved, such as
the approximant's |D̂T|, which the paragraph itself names two sentences later. The fixed copy reads "a sampled supremum
of values formed from those proved inputs, not a bound over the whole domain", and reflows the paragraph to the end of
the bullet.

**n-2 (fixed in the Placement).** "The runs ZSY … print the same targets in all four cases" (1364). In (1, D_A) they
print bounds 1.5 × 10⁻⁴ decades away, which round to the same targets. The fixed copy reads "give the same targets".

**n-3 (fixed in the Placement).** "So (9, 25) would miss 10⁻⁵⁵ in columns 16–31" (1340–1341). In column 16 the (11, 25)
run's defect after eight steps is at most 1.7 × 10⁻⁵⁶, inside 10⁻⁵⁵. The extrapolated miss is in the later columns.
The fixed copy reads "in the later of the columns 16–31".

**n-4 (no change).** θ in the data (0.6875, 0.8125, 0.75, 0.75) is the text's θ of ν = μ^θ (def:tl5-hfq-constants). It
is not an element of Θ_Ω, which the same bullet and the appendix text also use, and whose elements chapter 87 also
writes θ. A "(ν = μ^θ)" after the first θ would prevent a misreading.

**n-5 (no change).** 𝔰₁ is not among the data printed. The records give 1.164 × 10⁻⁴, 4.92 × 10⁻⁵, 1.736 × 10⁻⁴ and
4.872 × 10⁻⁵ in the bullet's order, moved in D_A from the pins' 7.5 × 10⁻⁵ and 1.785 × 10⁻⁵. It is the number of (a)
of lem:tl5-hfxi-theta that a bounded-first rerun has to reproduce, so printing it would help the reader. Nothing printed
is wrong without it.

**n-6 (no change).** "Its forms bound the text's 𝔛^Λ_(1,t), and the text's 𝔜^Λ_(o,t) and 𝔜′_(o,t) of the option taken,
from above (R-P-GRD25 §7, P-GRD26 §3), so the figures are this choice's targets or stricter." The conclusion also needs
the forms with index ℵ that COMB27 adds: 𝔎^ℵ, the l² bound of ℳ^ℵ in α_𝔄^ℵ, and the minimum of the two family
norms. P-GRD27's account of the evaluator documents these. Citing it beside the other two would close the chain.

**n-7 (no change).** The sec:appc-outcomes crosswalk row says "(2, D*) at the present pins' choice". "Choice" is the
word the appendix keeps for the choice of options, which is the same in all four cases. What (2, D*) takes from the
pins is θ = 0.8125. "At the present pins' theta" would be exact.

## Report-only

**r-1.** ACCEPTED.md misstates more than the one range the writer found. None of these figures is in the appendix.
- "(11, 25): … after 10 steps 4e-75 to 3.8e-71": the files give 1.52 × 10⁻⁷⁹ at (16, 0) to 3.77 × 10⁻⁷¹.
- Per-node cost "2,470-2,700 us" at (11, 25): conv16_T2 gives 2,427–2,695.
- "3,160-3,280 us" at (11, 50): conv16_T1 gives 3,126–3,558.

**r-2.** Segment 1 has gone on since 04:10. At the last reading 17 cells had finished, and the largest last defect was
9.87 × 10⁻⁷² at (19, 1): nearly eight times the appendix's dated 1.3 × 10⁻⁷², and still fifteen decades inside the
criterion. If the figure is refreshed, it should not be read as a bound for columns 16–31.

**r-3.** The size of the dependence in m-2(i) is worth a look before the counts of (2, D_A) and D* are fixed from
(11, ·) runs.
- The predecessors' outputs under N_o = 9 and N_o = 11 differ by about the predecessor's defect after nine steps, of the
  order of 10⁻⁸⁰ to 10⁻⁸⁵ here. Yet the defect after seven steps, near 10⁻⁶³, moves by up to a factor of about five.
  That is more than a perturbation of that size explains for a smooth iteration, unless a cell reads more of its
  predecessor than its final values.
- The rule is reproducible: verify.log recomputes cells (0, 0) and (0, 1) byte for byte, with (0, 1) computed alone,
  where production computed it beside (1, 0).
- I did not trace the cause. The rule's source is outside what I was given, and the appendix's rem:appc-rule does not
  depend on it.
- Until it is understood, an (11, ·) measurement predicts (9, ·)'s last two entries only to within about a decade and a
  half.

**r-4.** The writer's report §1.6 repeats m-1's "up to".

## The fixed copy

**File:** scratchpad/rappc4/P-APPC2.fixed.md, md5 **443c510e601394b97e349f5f1655723a**, 1,537 lines. The diff is
scratchpad/rappc4/fix.diff. It is built from the amendment by scratchpad/rappc4/fix_appc4.py:
- the script asserts the source md5 891d2aa0…;
- it applies five exact, unique string replacements;
- it reflows only two stretches of the Placement, with the spaces in short parenthesised pairs such as "(1, D_A)" held
  together:
  - the parameters bullet from "between (9, 25) and (11, 25))" to its end;
  - the targets bullet from the n-1 change to its end.

**What it changes:** the Placement only, at 1337, 1339–1347, 1366, 1381–1383 and 1394–1401. Lines 1–1288 are
byte-identical to the amendment, so no label moves and the 90 PENDING rows are unchanged.

**Tested:**
- form.py:
  - Placement at 1289;
  - 90 of 90 rows correct;
  - pending markers 14, 8 before the Placement; slots 9 and 8;
  - labels lowercase.
- chg.py and check_appc4.py (against HEAD): RESULT PASS:
  - no non-TSV line over 121, no added or changed non-TSV line over 120 (the longest is 120);
  - no forbidden starts;
  - no file, program, code or AI words in the changed appendix lines.
- A fresh scratch tree, DIR = scratchpad/rappc4/treefix, built by the brief's command, with lines 1–1288 as
  chapters/97-appc-test.md:
  - `python3 lint.py --chapters`: 63 files, 5,601 labels, 8 hits, all pending markers;
  - `python3 assemble.py --check`: labels 5,601, computations cited 0, problems 0.

**Verdict: CONFIRMED WITH THE FIXED COPY.**
