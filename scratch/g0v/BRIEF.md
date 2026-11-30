## G0v: evaluate P-GRD20 on top of P-GRD19, at both levels
You are the evaluator G0v. Measure numerically what the twentieth sharpening of the continuation constants gains on top of the nineteenth. P-GRD20 is sec:tl5-hfj, Section 57.35 of chapter 87; P-GRD19 is sec:tl5-hfa, Section 57.34. The paper is the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", at /home/user/Claude-Method-Works/research/warp-drive/paper/reader/ on branch ccr-af9edcf6-9a60sz, HEAD 59758337, where sec:tl5-hfj is merged (87:8906–9163).

**What is being measured.**
- The text is saved beside this brief in /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0v/:
  - P-GRD20_ff24220a.md (md5 dba0dcfa): the reader's fixed copy, with its Placement and Comparison;
  - ch87_59758337.md: the chapter as merged.
- The writer's report is notes/reports/P-GRD20.md, and the reader's review is notes/reviews/R-P-GRD20.md (CONFIRMED WITH THE FIXED COPY).
- P-GRD20 has three changes:
  1. **lem:tl5-hfj-forms.** The leaf forms may vary along the curves (C¹ in v). The cost is 2rℓ_γ in the |B|² coefficient, so the weights become 𝔲₁^a + 6ℓ_γ and 𝔲₀^a + 4ℓ_γ. 𝔴₀(p) is taken from p's leaf and 𝔳₀ from each point's own leaf. One family of forms per face for each order of step.
  2. **lem:tl5-hfj-face.** κ′z is kept in the face density: 𝔨₀^j = 1/(2Ω̂²(z̲ + κ′z)) and 𝔨₂^j = max(𝔨₀^j, 𝔨₂′).
  3. **lem:tl5-hfj-conv.** The bulk conversion takes |Ψ|² from both densities with a share 𝔫 ∈ [0, 1]. The new factors 𝔣^o, 𝔣^i are used where both are at most the old ones. This changes S_F and 𝔯.

**Your plan is G0u's**, which reproduced G0t exactly and measured P-GRD19.
- Read scratchpad/g0u/HANDOFF-G0u.md (final) and notes/reports/G0u.md for the program, the switches, the runner and scheduler, the pitfalls, and the form of the report.
- The writer patched G0u's program as scratchpad/p20n/levelW.py, with run lists made by mk.py, and its records are in p20n/. Start from that patch if it is sound; the reader read it (R-P-GRD20 says it does exactly what the lemmas allow). Build your own copy in scratchpad/g0v/ and leave p20n/ untouched.
- **The check first** (computed): with all three changes off, the program must reproduce G0u exactly in all eight cases:
  - L6 −28.203 / −26.186 / −36.972 / −32.735;
  - L4 −21.372 / −20.339 / −28.293 / −25.457.
  Then, at L = 0 (constant forms), every new constant must be at most G0u's (the containment).

**Report items** (case order s1 D_A / s2 D_A / s1 D* / s2 D*; label every figure computed, deduced or record):
1. **The headline** at both levels, with all three changes, measured as the theorems allow.
   - **One family of forms per face for each order of step** (the reader's m1): the writer's runs chose forms per constant, with separate searches for C_(1,ϱ) and the S_a terms, and the theorems do not allow that. Measure with one family, and give the writer's per-constant figures beside it for comparison.
   - L chosen per face (from a grid), 𝔫 per point, and 𝔲₁ rebalanced for the cost 6ℓ_γ.
2. **Each change alone, and the pairs.** In particular, the writer's level-4 finding that the forms and the conversion together gain more than their sum (+0.405 / +0.571 at D_A). Include the zeroth-order forms, which the writer kept constant: say whether varying them pays at all.
3. **What binds afterwards** at both levels: the leader of 𝔰_*'s supremum, the closing's distance, and where C_P⁰ (𝔤₁C_S^(h,a)) and the part with ϱ now stand. The writer says C_P⁰ is next to the entry, or leads it, everywhere, and that at level four seed 2 D* the bound on ϱ now sets the target.
4. **The writer's figures against the full run.** These include the upper figure for the forms (+0.197 / +0.185 at seed 1 D_A, holding only to the resolution of the form search) and their table of gains.
5. **Prices for round 21** (hypothetical ÷ 2 scalings on the new optimum): C_P⁰ (and C_S^(h,a) within it), C₁^(υ,·)(ΓB), the one-word C₁, S_F, 𝔨_B, the part with ϱ, and anything else that now leads. Also price any open route you can price from the records:
   - the per-point condition factor, which needs forms varying over S³;
   - 𝔫 ≠ 0;
   - zeroth-order forms;
   - the 𝔨_B split of 𝔎^D.
6. **f and ϱ at level 4 for the rule**, in G0u §G0u.6's form under thm:tl5-hfj4: f/10; ϱ/10 at the optima, the stricter one, what bounds each, and the split trade. Also give level 6 for comparison.

**Rules.**
- Every run goes under nice -n 19, at most two at a time, launched from the scratchpad.
- Another agent's reference solver (PID 15912, nice 5, two threads) is running in scratchpad/bsolv/s1B_r and must not be touched. Kill processes only by exact PID.
- **The background time limit is two hours.** Split the queues or chain schedulers, so that no single background command runs past about 100 minutes.
- The container restarts without warning: keep HANDOFF-G0v.md in scratchpad/g0v/ up to date as you go, as G0u did.
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.

**Output.** Write the report to /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/reports/G0v.md, with a copy in scratchpad/g0v/, in G0u.md's form. Hand back with the check, the headline figures, what binds, the prices and item 6. If your context runs low, finish HANDOFF-G0v.md so that a successor can continue, and say where it is.
