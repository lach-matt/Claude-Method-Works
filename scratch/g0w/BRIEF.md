## G0w: evaluate P-GRD22 on top of P-GRD20, at both levels
You are the evaluator G0w. Measure numerically what the twenty-second sharpening of the continuation constants gains on top of the last merged one. The paper is the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ on branch ccr-af9edcf6-9a60sz, HEAD 7400a468.
- P-GRD22 is sec:tl5-hfpsi, Section 57.36 of chapter 87, merged at 87:9166–9468.
- The last merged round before it is P-GRD20, sec:tl5-hfj, Section 57.35.
- P-GRD21 (sec:tl5-hfchi) is held unmerged and is not part of the baseline.

**What is being measured.**
- The text is saved beside this brief in /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0w/:
  - P-GRD22_38d2b36d.md: the reader's fixed copy, with its Placement and Comparison;
  - ch87_7400a468.md: the chapter as merged.
- The writer's report is notes/reports/P-GRD22.md, and the reader's review is notes/reviews/R-P-GRD22.md (CONFIRMED WITH THE FIXED COPY).
- P-GRD22 has two changes:
  1. **lem:tl5-hfpsi-count and lem:tl5-hfpsi-nl.** Every monomial of the nonlinear part gains μ^½ beyond the weights kept, except the exceptional ones from H₁D̂²h and H₂D̂²h.
     - 𝔠^ψ_n := μ^½𝔠^♮_n(μ) + (1 − μ^½)𝔠^(H)_n(μ);
     - k₃^ψ and 𝔵^ψ ≤ 𝔵^z (eq:tl5-hfpsi-x);
     - 𝔵^ψ replaces 𝔵^z in the numerators of the nonlinear parts of 𝔩_D(𝔚), 𝔩_J(𝔚) and 𝔩(𝔙). The denominators 1 − 𝔵^z, the counts (43n)^½ and the part with ϱ are unchanged.
  2. **lem:tl5-hfpsi-point.** The factor (1 − 𝔵^z)⁻¹ in front of the entries of 𝔰_*, C_P and their parts with ϱ and η₀ becomes:
     - (1 − 𝔵^ψ)⁻¹ at N ≥ 6 with option (b);
     - (1 − 𝔵^ψ_q)⁻¹ at N = 4, with ν = μ^θ;
     - no change with option (a).

**Your plan is G0v's.**
- Read scratchpad/g0v/HANDOFF-G0v.md (final) and notes/reports/G0v.md for the program, the switches, the runner and scheduler, the pitfalls, and the form of the report.
- The writer built scratchpad/p22n/levelZ.py with mkZ.py from P-GRD21's p21n/levelY.py, which is G0v's program with P-GRD21's (unmerged) switches added.
  - Build your own copy in scratchpad/g0w/ and leave p22n/, p21n/ and g0v/ untouched.
  - **Make sure every P-GRD21 switch is off in every run.** P-GRD21 is not in the chapter.
  - The reader checked the writer's records against the text. One writer incident: the two level-six D* jobs were re-run after a script edit; the tagged records are valid. Never edit a script while jobs that read it are running.
- **The check first** (computed): with both P-GRD22 changes off (and P-GRD21's off), the program must reproduce G0v's headline exactly in all eight cases:
  - L6 −28.006 / −25.762 / −36.850 / −32.345;
  - L4 −20.963 / −19.744 / −28.164 / −25.009.
  Then check the containment: with 𝔵^z in place of 𝔵^ψ, every constant equals G0v's.

**Report items** (case order s1 D_A / s2 D_A / s1 D* / s2 D*; label every figure computed, deduced or record):
1. **The headline** at both levels, with both changes, as the theorems allow:
   - one family of forms per face for each order of step;
   - L per face from G0v's grid;
   - **the zeroth-order forms on** (L₀ per face from a grid including 0, 0.1, 0.3, 1), which thm:tl5-hfj already allows and which the writer found worth +0.15–0.18 more at level 6 D_A;
   - 𝔫 per point by G0v's rule;
   - 𝔲₁ rebalanced.
   Give the writer's figures beside it.
2. **Each change alone, and with and without the zeroth-order forms.**
3. **What binds afterwards** at both levels: the leader of 𝔰_*'s supremum (the entry, C_P⁰, 𝔨_rec), the closing's distance, and the thresholds. The writer found 𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)) binding 𝔰₁^v in D_A. Give 𝔰₀'s two terms and 𝔰_θ at each optimum.
4. **The writer's figures against the full run**, including its deduced upper figures for the factor change (−log₁₀(1 − 𝔵^z)) and the reader's corrections (notes/reviews/R-P-GRD22.md, findings n6–n8).
5. **Prices for round 23** (hypothetical scalings on the new optimum):
   - the thresholds: 1/(2 sup k₃) × 2, and 𝔰_♭ freed. The writer deduced at most +0.17 at seed 1 D_A, and the reader corrected this to +0.10 at 𝔰_♭ = 10⁻⁴;
   - C_P⁰ ÷ 2, and C_S^(h,·) within it;
   - the entry's C₁^(υ,·)(ΓB) ÷ 2, and the one-word C₁;
   - 𝔨_rec ÷ 2 at level 4;
   - S_F at level 4;
   - the part with ϱ, and anything else that now leads.
6. **f and ϱ at level 4 for the rule**, in G0v §G0v.6's form under thm:tl5-hfpsi4: f/10; ϱ/10 at the optima, the stricter one, what bounds each, and the split trade, with the split refined where ϱ binds. Also give level 6 for comparison.

**Rules.**
- Every run goes under nice -n 19, at most two at a time, launched from the scratchpad.
- Another agent's reference solver (PID 15912, nice 5) and its short test runs under scratchpad/bsolv/ must not be touched. Kill processes only by exact PID.
- **The background time limit is two hours.** No single background command may run past about 100 minutes, including chain shells that only wait. Launch each scheduler yourself when the previous one ends, or keep chains short.
- The container restarts without warning: keep HANDOFF-G0w.md in scratchpad/g0w/ up to date as you go.
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.

**Output.**
- Write the report to /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/G0w.md, with a copy in scratchpad/g0w/, in G0v.md's form. If the harness refuses the write, write it in scratchpad/g0w/ only and say so.
- Hand back with the check, the headline figures, what binds, the prices and item 6.
- If your context runs low, finish HANDOFF-G0w.md so that a successor can continue, and say where it is.
