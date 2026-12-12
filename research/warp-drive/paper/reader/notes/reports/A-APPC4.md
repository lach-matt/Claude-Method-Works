# A-APPC4: Appendix C re-pinned to COMB27 (thm:tl5-hfaleph4)

S = the scratchpad. No repository file was edited and nothing was committed. S/bsolv/, S/prodprep/, S/comb27/,
S/pgrd27/, S/dzfix/ and S/rig4l2/ were only read, and no running process was touched. HEAD moved during the work from
1d0964c0 to f484c1d8, which changes STATUS.md only. The source proofs/P-APPC2.md is unchanged: md5
e2abed38b657e34bf458ba9435b9e351, 1,510 lines.

Labels: **(computed)** means read from a run record or a log. **(deduced)** means read from chapter 87 or argued from
it.

## 0. Result

- **New file:** S/appc4/P-APPC2.new.md, md5 **891d2aa060e89ff14caf84370793b81b**, **1,534 lines**.
- **Diff:** S/appc4/appc4.diff (299 lines, 6 hunks).
- **Builder:** S/appc4/mk_appc4.py. It asserts the source md5 and applies only exact, unique replacements. It reflows
  only the changed Placement items and recomputes the PENDING numbers.
- **Checks:** S/appc4/check_appc4.py gives PASS. Lint on the scratch tree gives **8 hits, all pending markers**. The
  assembler check gives 0 problems.
- **The new pins** (case targets ϱ_t / f, each the bound divided by ten and rounded down):

| case | present pin | new pin | record ρ/10 / f/10 | margin ρ − f | looser than the present pin by (ρ / f) |
|---|---|---|---|---|---|
| (1, D_A) | −20.79 / −21.17 | **−20.47 / −20.62** | −20.46780 / −20.61750 | 0.150 | 0.320 / 0.543 |
| (2, D*) | −24.88 / −24.92 | **−24.66 / −24.70** | −24.65616 / −24.69498 (θ = 0.8125 row) | 0.039 | 0.221 / 0.221 |
| (1, D*) | −27.87 / −28.04 | **−27.53 / −27.70** | −27.52847 / −27.69710 | 0.169 | 0.336 / 0.336 |
| (2, D_A), sentence | −20.14 / −20.18 | **−19.41 / −19.53** | −19.40808 / −19.52882 | 0.121 | 0.730 / 0.643 |

The "looser by" figures use the records' digits, new record minus the pins' record. This follows HEAD's convention
(R-A-APPC3 n-1). All figures are from S/comb27/levelV_s{S}_4_{U}_vq_dDK_XSC.json, rule key 1|- (computed).

## 1. Decisions and reasons

**1.1 The theorem.** The targets are those of **thm:tl5-hfaleph4**, at level four, with the constants with index ℵ.
- That is what COMB27's ZSC evaluation forms (computed, §2).
- thm:tl5-hfaleph4 has (a), (b) and (c). Its (b) is the rates item, word for word as in thm:tl5-hflambda4: "the rates
  (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N)" (deduced, 87:11931). So the rates sentence at
  line 1210 and the first bullet of the Placement's item 2 now cite (b) of thm:tl5-hfaleph4.

**1.2 How the choice is defined** (deduced from 87, computed from levelM_dz.py; the text states it in the paper's terms):
- **Θ_Ω** = {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98, 0.995}. This is the default of SH_THS, which is unset.
- **U_Ω** is the 97 constant functions 10^(7k/96 − 2), k = 0, …, 96. This is SH_UGS = exp(linspace(log 0.01, log 10⁵,
  97)), the weights the option loop runs over (levelM_dz.py 351, 1906).
- **The choice of options** of lem:tl5-hfomega-mixed takes, for each t (in the evaluation, each face of the grid), the
  option of least evaluated **𝔜^Λ_(o,t)** of lem:tl5-hflambda-mixed. ∘ is among the options, with 𝔜^Λ_(∘,t) =
  𝔜_(∘,t). There is no condition on 𝔜′_(o,t). The option is taken only if strictly below ∘'s value, so ∘ wins a tie.
  Among the options, the strict "<" keeps the least weight, and form 1 (the first pair) before form 2. This is
  levelM_dz.py 1906–1927, the same rule as levelJ's (R-A-APPC3 n-2).
  - 𝔜^Λ, not 𝔜, because SK_JNT = 1 puts 𝔨_dir^Λ into SD_KDIR (325–346), and with SH_YCOL that enters the evaluated 𝔜₁.
  - In ZSC (SH_YCON off) SK_YP is inert. SK_YT only makes the part with ϱ of the option taken the text's 𝔜′
    (computed, from the code).
- **The options of sec:tl5-hflambda and sec:tl5-hfaleph.** At level four these sections add no option beyond the
  choice: 𝔨_dir^Λ, 𝔛^Λ_(1,t), 𝔯_M^Λ, α_𝔄^(j,ν′,ℵ) and 𝔎^ℵ are each one definition. υ takes the wider range [υ_Λ, 7]
  only for N ≥ 6 (deduced, def:tl5-hflambda-constants, def:tl5-hfaleph-constants).
- **Everything else the constants need.** These data are chosen by the evaluation's rule, except for (2, D*) (1.4).
  The Placement lists them per case, in the order (1, D_A), (2, D*), (1, D*), (2, D_A):
  - μ = 10⁻⁵, 3 × 10⁻⁶, 10⁻⁶ and 3 × 10⁻⁵;
  - θ = 0.6875, 0.8125, 0.75 and 0.75;
  - ϑ₁ = 0.005613, 0.001289, 0.004297 and 0.001871;
  - ϑ₂ = 0.03, 0.03, 0.1 and 0.01;
  - s_b = 3 × 10⁻⁴, 10⁻⁴, 10⁻³ and 10⁻⁴;
  - split 0.99, 0.95, 0.95 and 0.99;
  - 𝔵^z = 0.2, 0.8, 0.65 and 0.25;
  - r = 0.001 and c_r = 1 in all four.

  Here ϑ₁ and ϑ₂ are t1 and t2 (RATES = LP rates/(1 − t)), and 𝔵^z is x. θ, s_b, split, r and c_r are named as the
  evaluation names them.
- **c_\*: 3/8 in D_A and 21/242 in D\*. No D\* run used 3/8.**
  - The evaluator sets c_* := min(grid minimum of c, SH_CSTAR) (levelM_dz.py 444–445, 652).
  - The D_A logs print "c_* 0.375 (grid 0.3778)".
  - The D\* logs print "c_* 0.0867768595 (grid 0.0867768595)" = 21/242 (computed).
  - The Placement's "as the runs print" is now exact for D\* too (cf. R-A-APPC3 n-7).

**1.3 One choice, one record per case.**
- (1, D_A), (1, D\*) and (2, D_A) take the rule's optimum row, rule["1|-"], of their XSC record.
- (2, D\*) takes rule_th["1|-|0.8125|1"] of its XSC record.
- In each case ϱ_t and f come from the same row (computed).

**1.4 (2, D\*): the pair at the present pins' choice, not the optimum's.**
- **The rows** (computed):
  - Optimum, θ = 0.875, split 0.9, 𝔵^z = 0.45: ρ/10 −24.69048, f/10 −24.69334, so −24.70 / −24.70, margin 0.003.
  - Row for θ = 0.8125: ρ/10 −24.65616, f/10 −24.69498, so −24.66 / −24.70, margin 0.039.
- **The θ = 0.8125 row carries the pins' own data exactly.** The pins' record is
  S/scopeh/levelV_s2_4_-1.1_vq_dDK_ZS.json: θ 0.8125, ϑ₁ 0.00128916, ϑ₂ 0.03, s_b 10⁻⁴, μ 3 × 10⁻⁶, split 0.95, 𝔵^z 0.8
  (computed).
- **Chosen: the θ = 0.8125 pair, −24.66 / −24.70.**
  - It prints the same f.
  - Its ϱ_t is 0.034 decades looser.
  - Its margin is 0.039 rather than 0.003.
  - Its data are those already pinned.
  - In the records' digits its f is 0.0016 lower, which the rounding absorbs.

**1.5 Round 24's alternative is no longer needed and is withdrawn.**
- **The new pair is looser than round 24's in both targets.** Round 24's (2, D\*) pair is ρ/10 −24.74040, f/10
  −24.95153. The new pair at θ = 0.8125 is looser by 0.084 in ϱ_t and 0.257 in f. Even the optimum's pair is looser in
  both, by 0.050 and 0.258 (computed).
- **The figures belong to two evaluations.** COMB27 did not re-run round 24's evaluation, and the Placement says so.
- **Why it was allowed, and why it goes.** The alternative was allowed only because neither pair was looser in both
  targets. That reason no longer holds, so thm:tl5-hfpi4 leaves the appendix text.
- **m-4 of R-A-APPC3 is moot.** That was the mixing of pairs.

**1.6 Containment** (deduced, from thm:tl5-hfaleph4, rem:tl5-hfaleph-what, thm:tl5-hflambda4, lem:tl5-hflambda-mixed):
- **The targets rest on thm:tl5-hfaleph4 alone.** That theorem holds for every choice of options.
- **For every choice, its constants are no larger than those it sharpens.** They are at most those of
  thm:tl5-hflambda4 with the same choice and, through them, those of thm:tl5-hfomega4. So at this choice and these data
  neither of those theorems has looser targets.
- **The comparison with index Π holds only for a choice admissible in products.** It is not used, and no containment of
  thm:tl5-hfpi4 is claimed.
- **What the evaluation measures of that admissibility** (computed):
  - **The 𝔜 half holds at every face of the grid, at every one of the 31 levels 𝔵^z ∈ [0, 0.95], in all four cases, in
    ZSC and in ZSY.** This is P10x. min log₁₀(lower bound of 𝔜_(∘,t) / evaluated 𝔜^Λ_(o,t)) ≥ 0.324, so the condition
    holds factor by factor. With the 𝔛 ratio, the margin is ≥ 0.516. The new option is taken at every face.
  - **The 𝔜′ half is not tested in ZSC.** At the diagnostic level 𝔵^z = 0.05 the option taken exceeds ∘ in the text's
    𝔜′ by up to 10^0.2406 (1, D_A), 10^0.2146 (2, D_A), 10^0.2719 (1, D\*) and 10^0.2563 (2, D\*). These are shycon,
    Yp_text_over_old.
  - **ZSY tests the 𝔜′ half in products, on the faces of the grid,** and prints the same targets in all four cases. The
    Placement mentions this and claims nothing from it.
- **A later level-four theorem.** Its targets are no stricter than these where it contains thm:tl5-hfaleph4 at this
  choice and these data. Otherwise its targets are formed anew.
- **The new pins are looser than the present ones in both targets in every case** (§0's table).
  - This compares case targets only.
  - The element targets of eq:appc-target also depend on the rates through φ_ij. The rates have moved with ϑ₁ and ϑ₂ in
    D_A, so no element-by-element containment is claimed.

**1.7 The 𝒢^Φ sentence is kept, unchanged in the appendix text.** COMB27's evaluator still forms f with the
7^(j′/2) √15 ρ⁻¹ form (computed):
- ric = 2√15 √72 / R⁴ (levelM_dz.py 446);
- sigN uses (7/μ)^(jj/2) (1722);
- conv_s = Snorm(sigN · ric) (1723), which is the divisor of the f route (2584).

The Placement now says that COMB27 still forms f this way.

**1.8 The parameters of (1, D_A)** (computed: S/prodprep/run_s1A/check_00/, conv1/, s1A.cfg; all read only).
- **The definitions allow the split.** Line 263 says "each segment has its own angular degree M and iteration counts
  N_o, N_i, and a cell takes those of its segment". def:appc-iteration (717) works "with the counts N_o and N_i of its
  segment". The table now splits the (1, D_A) row into (9, 25) for columns 0–15 and (9, 50) for columns 16–31, and a
  sentence states it. The production configuration s1A.cfg reads the same way.
- **Measured.**
  - Segment 0: 480 cells at M = 184 and (9, 25). The gain per outer step is at least 3.3 decades (median 8.1). The worst
    defect before the last correction is 1.22 × 10⁻⁵⁶, at cell (15,1). The criterion 10⁻⁵⁷ fails at 3 cells of column
    15; the segment was accepted on the deduction that the ninth correction takes them below 6 × 10⁻⁶⁰.
  - Column 16, rows 0–7, from segment 0's hand-off, at (11, 25) and (11, 50).
- **Extrapolated.**
  - The gain falls with the column: median 9.0 decades in column 0, 7.6 in column 15.
  - The rest of columns 16–31 were not measured before the choice.
- **The production of segment 1 at (9, 50) is under way.** Its first eight cells (columns 16–18) give last defects from
  3.6 × 10⁻⁷⁸ to 1.23 × 10⁻⁷² (seg_01.log, 04:10 UTC).
- **One figure differs from the acceptance record**, recomputed here from conv16_T2.txt / conv16_T1.txt:
  - The defect after eight steps at (11, 25) is 1.32 × 10⁻⁶² to 1.71 × 10⁻⁵⁶, not "1e-58 to 1.7e-56".
  - At (11, 50) it is 1.47 × 10⁻⁷⁷ to 9.64 × 10⁻⁷³.
  - The Placement uses the recomputed figures. The decision is unaffected.
- **The decision.** The coordinator decided it on 2026-12-06, and the author may overrule it; the Placement says so.
- **Provisional.** (2, D\*), (1, D\*) and (2, D_A) stay provisional. No configuration digest is in the text.

## 2. The switches of COMB27's ZSC, and the text each implements

| switch (ZSC_X) | what it does in the evaluator | text |
|---|---|---|
| SH_ROT=1 (SH_THS default, SH_KEEP default 1) | the third way of C_S^(f) and C_S^(h), minimum over θ ∈ Θ_Ω, then minimum with the earlier way | the zeroth-order step through the leaves, sec:tl5-hfomega (lem:tl5-hfomega-rot), Θ_Ω |
| SH_SM=1, SH_SMR=1, SH_YCOL=1 | the products with no factor at a point (level four), each part against its own energy, the column of the second derivatives in 𝔜₁; options over SH_UGS | S_M, 𝔯_M and the choice of options of lem:tl5-hfomega-mixed; U_Ω |
| SH_CSTAR=0.375 | c_* = min(grid min of c, 3/8) at u* in the caps | c_* (RIG-S2): 3/8 in D_A, 21/242 in D\* |
| SK_JNT=1 | the joint 𝔨_dir (Gram matrix) in place of 𝔨_dir, everywhere it enters | 𝔨_dir^Λ, eq:tl5-hflambda-kdir (lem:tl5-hflambda-dir) |
| SK_X1=2 | (𝔨₂′ + ϖ₁𝔨₀^j)^(1/2) under one supremum, minimum with the old | 𝔛^Λ_(1,t), eq:tl5-hflambda-factors |
| SK_YT=1 | the text's forms of 𝔜′ (the option taken; the test when SH_YCON is on) | 𝔜′_(o,t), 𝔜′_(∘,t) of lem:tl5-hfomega-mixed |
| SK_YP=1 | the 𝔜′ test in products (inert without SH_YCON) | admissibility in products, lem:tl5-hflambda-mixed |
| P27_S2=1 | the counts by kinds and 𝔎^ℵ | lem:tl5-hfaleph-kinds, eq:tl5-hfaleph-counts, eq:tl5-hfaleph-kd |
| P27_S4=1 | S4′ (the middle term of P-GRD27's lemma (d)); with P27_S2 the whole 𝔎^ℵ | part of eq:tl5-hfaleph-kd |
| SL_SCH=2 | each family norm the smaller of round 26's and the new family form | lem:tl5-hfaleph-level, eq:tl5-hfaleph-family |
| SL_K1L2=1 | the level-of-C part of α_𝔄 as \|C\| times the l² bound of ℳ^ℵ | α_𝔄^(j,ν′,ℵ), eq:tl5-hfaleph-alpha |
| DZ_PATCH=dz1pt,ztpt,dz2,zfr | DZ1, ZT, DZ2 and 𝔷 from proved enclosures at each grid point (pure Gram 𝔷) | inputs to the point functions 𝔷, 𝔷₁′, 𝔷₁^k, 𝔷₁^υ, ϰ₀, 𝔨_(f,θ) of chapter 87; no constant changes |
| (ZSY only) SH_YCON=1 | only options that pass the 𝔜′ condition (in products with SK_YP) | the second inequality of admissibility in products |
| runC.sh fixed settings, variant q_dDK | unchanged from round 27 | not re-derived here |

No switch is in the appendix text.

## 3. Every site, old against new

The full old/new text is in S/appc4/appc4.diff. Line numbers are in the new file.

- **S1. sec:appc-parameters, the table and the sentence after it (814–823).**
  - The (1, D_A) row becomes two lines: "0–15: M = 184;" with (9, 25), and "16–23, 24–27, 28–29, 30, 31: M = 184" with
    (9, 50).
  - "For the case (2, D_A) the parameters of (1, D_A) serve, …" becomes: "In the case (1, D_A) the segment of the
    columns 0–15 has the counts (N_o, N_i) = (9, 25) and the other five segments have (9, 50); in the other two cases
    every segment has the counts of its row. For the case (2, D_A) the parameters of (1, D_A) serve, with M = 168 and
    p = 55."
- **S2. sec:appc-norm, the rates sentence (1213).** "(b) of [[thm:tl5-hfomega4]]" becomes "(b) of
  [[thm:tl5-hfaleph4]]".
- **S3. sec:appc-outcomes, the table rows (1240–1242).** −20.79 / −21.17 → −20.47 / −20.62; −24.88 / −24.92 →
  −24.66 / −24.70; −27.87 / −28.04 → −27.53 / −27.70.
- **S4. The paragraph under the table (1244–1253).**
  - The closing conditions are now those of [[thm:tl5-hfaleph4]] "with the constants with index ℵ".
  - Θ_Ω and U_Ω are as before.
  - The choice is "the option of least evaluated 𝔜^Λ_(o,t) of [[lem:tl5-hflambda-mixed]], ∘ among them, whatever its
    𝔜′_(o,t)".
  - The comparison with index Π "needs a choice admissible in products" and is not used.
  - (2, D_A): ϱ_t = 10^(−19.41), f = 10^(−19.53).
  - The (2, D\*) sentence on [[thm:tl5-hfpi4]] is removed.
  - The 𝒢^Φ sentence is unchanged, its pending marker still on its own line.
- **S5. Placement item 2, first bullet (1307).** "(b) of [[thm:tl5-hfomega4]]" becomes "(b) of
  [[thm:tl5-hfaleph4]]".
- **S6. Placement, the parameters item.**
  - "(now 10^(−20.79) = 1.6 × 10⁻²¹)" becomes "(now 10^(−20.47) = 3.4 × 10⁻²¹)". 10^(−20.47) = 3.39 × 10⁻²¹.
  - "looser by 0.58 decades" becomes "looser by 1.13 decades". The new f/10 is −20.6175, against G0w's (1, D_A) f/10 of
    −21.75 at μ = 10⁻⁵ (G0w.md:220).
  - The N_o/N_i sentence is rewritten as §1.8 says: what was measured and where, what was extrapolated, the production's
    check, the coordinator's decision, and the three provisional cases.
- **S7. Placement, the targets item, rewritten** (1347–1406). It contains:
  - the theorem and its section (sec:tl5-hfaleph is Section 57.43, the 43rd "###" of chapter 87);
  - the sources, COMB27's ZSC records, with what they contain;
  - μ and c_*, the data per case, and which data moved against the pins (m-2: the D_A data moved, the D\* data did not);
  - the (2, D\*) row and why it was taken;
  - the margins, 0.150, 0.039, 0.169 and 0.121;
  - ZSY's identical targets;
  - the choice, with its tie rule and the bound of the text's forms (R-P-GRD25 §7, P-GRD26 §3);
  - containment (§1.6), with the levels of measurement stated (m-1);
  - looser than the present pins in both targets in every case, with figures;
  - round 24's pair withdrawn;
  - the standing of the evaluation: the four inputs proved at grid points only; each constant a maximum over grid points,
    not a proved supremum; the evaluated set a proper superset of D^κ; the approximant's own |D̂T| in ϰ₀ and the
    zeroth-order balance; faces that are u-slices; the choice made on grid faces only;
  - the coordinator's choice and the author's decision of 2026-12-04;
  - the bounded-first route through (a) and (c) of lem:tl5-hfxi-theta via rem:tl5-hfaleph-what and rem:tl5-hflambda-what,
    with (d) only for a choice admissible in products and so not used;
  - the choice fixed at every t ∈ [−10, u\*] on Borel sets (m-3);
  - the re-forming with 𝒢^Φ.

  Removed:
  - the round-24 pair and its rounding note;
  - the round-25 admissibility measurements (10^0.19 / 10^0.21);
  - the weights 87–121 / 52–87;
  - the round-25 looser-by figures.
- **S8. The crosswalk row for sec:appc-outcomes.**
  - Old: "…(round-25 rule targets / 10 at the free choice of options, P-GRD25 §3, thm:tl5-hfomega4; Theta_Omega, U_Omega
    and the choice stated; for (2, D\*) the round-24 rule targets / 10 of thm:tl5-hfpi4, SCOPE-H §2.4, allowed
    instead)…".
  - New: "…(COMB27 rule targets / 10 of thm:tl5-hfaleph4, records ZSC with DZ1, ZT, DZ2 and the Gram z proved at the grid
    points; Theta_Omega, U_Omega and the choice by least Y^Lambda stated; (2, D\*) at the present pins' choice; the
    round-24 alternative of thm:tl5-hfpi4 withdrawn)…".
- **S9. PENDING numbers.** They were recomputed from the {#label} lines before "### Placement" (now line 1289).
  - All 90 rows resolve to their labels.
  - 39 rows move by +3: sec:appc-rule-properties 823 → 826, through sec:appc-outcomes 1226 → 1229.
  - sec:appc-spot moves 1258 → 1257.

## 4. Checks (computed)

- **Scratch tree.** S/appc4/tree/, built with the brief's `git archive HEAD … | tar -x`, at HEAD f484c1d8. The text
  before "### Placement" (1,287 lines) was written as chapters/97-appc-test.md.
  - `python3 lint.py --chapters`: 63 files, 5,601 labels, **8 hits, all "[pending: …]" markers and all in the test
    chapter**: lines 810, 835, 1240, 1241, 1242, 1245, 1253 and 1278.
  - `python3 assemble.py --check`: labels 5,601, problems 0.
- **check_appc4.py.**
  - No line outside the crosswalk TSV rows exceeds 121 characters.
  - No added or changed line exceeds 120. The longest is 120, at line 1389.
  - No wrapped line starts with a forbidden prefix, in the changed lines or anywhere in the Placement's continuation
    lines.
  - All labels are lowercase.
  - The changed appendix lines contain no file, program, switch, code or AI words.
  - Before the Placement there are 8 pending markers and 8 slots, as before. In the whole file there are 14 and 9, as
    before. No line holds two markers.
  - All 90 PENDING rows resolve.
- **Every figure in the text was checked against the records** (S/appc4/fig.py and the reads in NOTES.md):
  - the pins, the margins and the looser-by figures;
  - the data per case and the (2, D\*) rows;
  - P10x's minima, shycon's excesses, c_* and the round-24 pair;
  - the prodprep figures.

## 5. Unsettled

1. **(2, D_A) inherits (1, D_A)'s split counts at M = 168.**
   - The counts were measured only for seed 1 at M = 184.
   - The Placement keeps (2, D_A) provisional, but the appendix's "parameters of (1, D_A) serve" now carries
     (9, 25) / (9, 50) into it.
2. **The 𝔜′ half of admissibility in products is not tested in ZSC.**
   - In (2, D_A) the largest 𝔜′ excess, 0.215, is below the least fall of 𝔛₁ at the diagnostic level, 0.320. If the
     two diagnostics are face-wise comparable, the second inequality would hold there at every face.
   - In the other three cases the least fall (0.188, 0.104, 0.233) is below the largest excess (0.241, 0.272, 0.256).
   - Not claimed in the text. The pairing of the two diagnostics, shsm/X1 against shycon, was not checked face by face.
3. **The standing of the evaluation, as the Placement states it.**
   - The four inputs are proved only at grid points.
   - Each constant is a maximum over grid points.
   - The evaluated set is a proper superset of D^κ.
   - The program's |D̂T| is used in ϰ₀ and in the zeroth-order balance. It lies inside its enclosure but is not the
     enclosure.
   - The faces are u-slices.
   - The choice is made on grid faces only.

   The bounded-first route of 2026-12-04 is what settles these.
4. **The element targets depend on the rates.** The case targets are looser in every case, but eq:appc-target's φ_ij
   moved with ϑ₁ and ϑ₂ in D_A. No element-wise comparison with the present pins was made.
5. **Segment 1's production was still running when this was written.** The figure quoted for it, eight cells to
   1.3 × 10⁻⁷², is dated 04:10 UTC.
6. **The crosswalk row for sec:appc-parameters is unchanged.** It reads "new; parameters provisional (pending)". It
   could mention the per-segment counts. The brief did not list it.
7. **Not re-derived:**
   - runC.sh's fixed settings and variant q_dDK;
   - whether the evaluator's minimum of the third way with "the earlier way" (SH_KEEP default 1) is the text's minimum
     of the three ways. R-A-APPC3 n-3 takes it to be. If it is not, the evaluator's C_S is larger, so the figures are
     stricter, not looser.

## 6. Files (scratchpad)

- S/appc4/P-APPC2.new.md: the amendment (md5 891d2aa060e89ff14caf84370793b81b, 1,534 lines);
- S/appc4/appc4.diff: the unified diff against proofs/P-APPC2.md;
- S/appc4/mk_appc4.py: the builder;
- S/appc4/check_appc4.py: the checks;
- S/appc4/fig.py and S/appc4/rd.py: the record readers;
- S/appc4/lint.out and S/appc4/assemble.out: the outputs of the two tree checks;
- S/appc4/tree/: the scratch tree;
- S/appc4/NOTES.md: the notes.
