
## Numbers recomputed (exact integers and fractions; all assertions pass)

All printed integers are unchanged. Each was recomputed from N_ι, N̄_Λ, R_b, ε_K, Δβ_0, Δτ_0, D_e, C_* and M_c:
- C_lev, k̄_max, I_lev, I_base, D_acc, 21D_acc + 6 and d_Φ ≤ 1,038,326,399,999,940;
- (2 + ε_K)/Δβ_0 = 62,500,000,000,000,513,000,000/511,974,513 = 122,076,389,376,829.22…, so K ≤ K̄;
- the two products 16,383,184,416·K̄ and 16,383,184,416·(K̄ + 1), and 16,383,184,416·61,038,194,688,415 > 10²⁴;
- K̄C_lev, 469R_b + 466(R_b + 1) = 57,070,717,000,000,466, and D_♭ (< 2.6193·10⁴⁹);
- k̄_0 = 28,443,801,200,020,602 = 12 + 20,590 + 466R_b;
- R_base = 1,435,970,471,299,470,597,059, 2R_base, and 2R_base + 16 = 2,871,940,942,598,941,194,134;
- X_12, T_11 < T_12 − 11, T_12, and D_* = 214,558,790,360,104,032,305,147,901,608,827,158 < 2.14559·10³⁵;
- C_lev − 11 + I_lev + R_base + 16 = C_lev + I_lev + R_base + 5 < D_*, and 23,524,832 + 20,541,783,006 < I_lev;
- K̄(C_lev + I_lev − 9) and D′_*. The recursion ρ_1 = T_12 + K̄(C_lev + I_lev − 9) and ρ_1 + 2R_base + 18 = D′_* were
  checked exactly;
- the fine and cumulative sums, 21x + 6 for each, and D_acc minus the cumulative bound
  (104,771,278,167,568,685,051,810,854,410,096,109,273,528,490,168,307).

New checks for this round:
- **m3, the largest use of a convention.** It is T_12 + 3 = D_* − 11. The reviewer's
  max(2R_base + 16, C_lev + I_lev + 3) = C_lev + I_lev + 3 omits the ch:s22 uses.
- **The second seminorms at the base.** R_base + 2 + R_base = 2R_base + 2, and plus 14 this is 2R_base + 16.
- **m6.** 3(1/Δτ_0 + 1) = 20,541,781,267.1… < 2.06·10¹⁰. The slack in (e) is X_12 − R_base − 2 ≈ 4.98·10²². The review
  writes ≈ 5.1·10²², which is X_12 itself; the conclusion is unaffected.

## Headline bounds

They stand: d_NM ≤ D_acc < 1.57157·10⁵⁰, N_NM ≤ 21D_acc + 6 < 3.30029·10⁵¹, and every lower bound. No correction forced
a change.

## Contract

- **Old texts.** Each of the 20 old texts of texts 1–14 was matched in an in-memory copy of chapter 71 (unchanged since
  85bcfe80) and occurs exactly once.
- **Merge.** After applying all 14 texts and inserting the subsection before sec:ec-linear, the edition's own
  numbering gives Lemma 49.107, Lemma 49.108, Remark 49.109 and Proposition 49.110, Section 49.12.7 and equations
  (49.51)–(49.54). Problems: 0.
- **Line lengths.** Every line of the proof file, and of the merged chapter 71, is at most 121 characters in source and
  after resolution. The maximum is 121, reached by text 10's line, which the Placement now states.
- **Wrapped lines.** No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|". I also kept operators and the
  tuples (0, p⃗_b, 0) and (0, 0, 0) off line breaks.
- **Labels and text.** No backslash. Label keys are lowercase. No file, program, code or AI language.
- **Lint.**
  - `python3 lint.py proofs/P-U71-small.md` gives 325 hits, all "undefined label": cross-chapter references, the
    single-file limitation.
  - On a scratch tree with the merged chapter 71 (and the working-tree chapters 36, 38, 40, 41, 45),
    `lint.py --chapters` gives 0 hits over 62 files and 4579 labels, and `assemble.py --check` gives problems 0.
  - On the real tree, `assemble.py --check` gives labels 4570, problems 0.

## Diff (against the reviewed text, 85bcfe80)

```diff
