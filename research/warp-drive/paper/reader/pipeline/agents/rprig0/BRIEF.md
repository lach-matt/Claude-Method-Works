## R-P-RIG0: independent line-by-line reading of sec:tl5-hfxi (the constants evaluated from bounds)
You are the independent reader of P-RIG0 for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". You did not write it. Check it line by line, and try to break it. The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 6d6250ef. Use absolute paths.

**Why it matters.** The author has decided that Appendix C's targets must be proved by a rigorous evaluation of the continuation theorem's constants (notes/DECISIONS.md, 2026-12-04; notes/reports/S-RIG.md). This section states what that evaluation may use: thresholds from upper bounds, a coupling recursion, a residual conversion, rates verified on cells, δ_w as a budget, and continuity of the free functions. If a statement here is wrong, a "proved" target built on it is not proved.

**Read.**
- proofs/P-RIG0.md (md5 8ce33c5e, 481 lines): the text under review, with Placement and crosswalk rows.
- notes/reports/P-RIG0.md: the writer's report, including three points it leaves to the coordinator.
- notes/reports/S-RIG.md §1.3 and §3.6.
- Chapter 87 (9,641 lines at HEAD), in parts:
  - def:tl5-hf-constants and prop:tl5-hf-bootstrap;
  - def:tl5-hf-rates, def:tl5-hf-norm and lem:tl5-hf-allocation;
  - eq:tl5-hf-system and lem:tl5-hf-recovery;
  - lem:tl5-hf-residual (just merged);
  - lem:tl5-hfy-abs;
  - def:tl5-hfv-constants;
  - the theorems from thm:tl5-hfv to thm:tl5-hfpsi4 and thm:tl5-hfpsi, with their definitions of constants.
- scratchpad/g0w/levelG.py lines 82–130 (`couplings()`), only to compare with the recursion.

**Check every step, in particular:**
1. **lem:tl5-hfxi-thresholds.**
   - The writer classified all 192 uses of 𝔰₁^v in the chain from thm:tl5-hfv to thm:tl5-hfpsi into four kinds. Sample enough of them, including every kind and the hardest cases (the recovery lemmas with 𝔥 = 𝔰₁^Ξ, 𝔨_♯, the factors (1 − 𝔰₁^Ξ)⁻¹, and the factor of ϱ in the errors), to be confident that none is missed.
   - Check that each survives replacing 𝔰₁^v by any 𝔰₁^Ξ ∈ (0, 𝔰₁^v], and the 𝔵's by upper bounds below 1.
   - Check the recipe of (b), and the claimed bound 𝔵 ≤ 1/6.
   - Check the monotonicity of (c).
2. **def:tl5-hfxi-terms and lem:tl5-hfxi-couplings.** The recursion ℭ^Ξ_(jj′ϰ) = Σ_m C(j, m+1)(δℳ + δℱ + ℋ_m ℭ^Ξ_(j−1−m,j′,ϰ)), and likewise for 𝔮^Ξ, 𝒜^Ξ and 𝒬^Ξ.
   - Derive it yourself from eq:tl5-hf-system and lem:tl5-hf-recovery.
   - Check the counts C(j, m+1), and that every quantity it claims to bound is bounded: ℭ, 𝔮, 𝔅_N, s_N, α_𝔄, q₁, the sums inside every k₃, 𝔞_𝔄, and the new 𝔞_𝔄^υ ≤ K_♯^υ𝔞_𝔄.
   - Check the writer's claim that the program's recursion is this one, and the list of differences in its inputs.
3. **lem:tl5-hfxi-residual.**
   - μ^(k/2)|ℒ^J R̂ic| ≤ 𝒢_J(V)B^Ξ in a chart (t(u), (v − m′)/h′, x), with 𝒢_J explicit.
   - The counts 𝒢_(j′) ≤ 7^(j′/2) max_J 𝒢_J.
   - The bound of s_N[2R̂ic], and 𝒞_f = 2𝒮₀[𝒢].
   - Check it against lem:tl5-hf-residual (e) as merged.
4. **lem:tl5-hfxi-rates.** Admissibility as a pointwise, monotone condition, verified on cells through entrywise upper bounds of 𝔐, lower bounds of ℰ_o and ℰ_i, and the infima of the rates over the cell. Check that positive semidefiniteness of the constant matrix, or the allocation of lem:tl5-hf-allocation on the cell, does imply admissibility as def:tl5-hf-rates defines it.
5. **lem:tl5-hfxi-data.** δ_w as a budget δ^Ξ ≥ δ_w that enters only A_ψ. Check every place δ_w enters, and the bound of δ_w² in (b).
6. **lem:tl5-hfxi-choices.** That continuity and ranges alone suffice for υ, 𝔲₀, 𝔲₁, 𝔲_M and 𝔫. Check that no proof uses a derivative or a modulus of continuity of them. Also consider the measurability point the writer raises about forms changing from face to face.
7. **The writer's three open points.** For each, say whether it is right and what should be done:
   - ϱ_t in Appendix C states a target on the f̃_ab's unweighted derivatives, while the closing needs ϱ on |ℒ^J(2R̂ic)|, a factor 2 max 𝒢_J apart;
   - Appendix C's "weighted certificates" B_ij should be read as B^Ξ;
   - the measurability of the forms.
8. **Form, placement and checks.**
   - Placement after rem:tl5-hfpsi-what, with the pointer line. Its order relative to P-GRD23's section, which is drafted after the same remark and is not yet merged, must work either way.
   - The index Ξ and the prefix tl5-hfxi.
   - Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
   - No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
   - No file or program names, no code and no AI language in the chapter text.
   - The crosswalk rows.
   - On a scratch tree from HEAD with the section merged, run `python3 lint.py --chapters`, `python3 assemble.py --check` and the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`). Never run plain assemble.py.

**Output.**
- The review goes to scratchpad/reader/reviews/R-P-RIG0.md, in the form of notes/reviews/R-P-GRD22.md, with findings graded M, m or n. If the harness refuses the write, put it in your hand-back.
- If fixes are needed, give a tested fixed copy at scratchpad/rprig0/P-RIG0.fixed.md with its md5.
- The verdict: CONFIRMED, CONFIRMED WITH THE FIXED COPY, or NOT CONFIRMED.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Any computation: prefix it with `echo 10 > /proc/self/autogroup;`, run it at nice 19, one at a time. Never touch scratchpad/bsolv/ or the running solver; kill only by exact PID.
- Refer to the author as they/them.

Hand back with the verdict, the counts, a one-line summary of each finding, your view on the three open points, and the fixed copy's md5 if there is one.
