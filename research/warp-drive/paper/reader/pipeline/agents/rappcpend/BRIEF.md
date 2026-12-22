## R-APPCPEND: independent reading of the closure of Appendix C's six non-computational markers
You are the independent reader of APPC-PEND for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". You did not write it. Check it line by line, and try to break it. The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 6aa2658e. Use absolute paths.

**What to read.**
- proofs/P-APPCPEND.md (md5 39b8b421, 221 lines): two new lemmas for chapter 87, with Placement and crosswalk rows.
- notes/reports/APPC-PEND.md: the writer's report. It contains the exact old/new pairs E1–E5 for proofs/P-APPC2.md, the optional P1–P3, the two bibliography entries, and the crosswalk shifts.
- proofs/P-APPC2.md (Appendix C, md5 b9a9c802): the six markers' sites (lines 137, 696, 716, 871, 1209–1210) and their notes (1283–1335).
- Chapter 87 where the lemmas go and what they cite: lem:tl5-cip-axis (87:1221–1266), sec:tl5-hf-commutation and lem:tl5-hf-fields, lem:tl5-hf-linfty, eq:tl5-hf-sn, prop:tl5-hf-linear, def:tl5-hf-rates, def:tl5-hf-norm, def:tl5-hf4-constants, thm:tl5-hfpsi4 (b), lem:tl5-hf-allocation. Also lem:appc-regular in the appendix, and chapters/98-references.md.

**Check every step, in particular:**
1. **lem:tl5-cip-fields** (P:6–57).
   - The fields are smooth on an open set containing 𝒪 × [−1, 1], with P + 2Q = 0 at x = 1 and 2P + Q = 0 at x = −1. Prove or refute that the metric then extends to a smooth, G-invariant, Lorentzian metric in double-null form on 𝒪 × S³.
   - Check that every clause of the appendix's sentence at line 137 is covered, including the chart change (ξ, v) to (u, v), and that lem:tl5-cip-axis really does not cover it.
2. **lem:tl5-hf-residual** (P:64–181), with eq:tl5-hf-residual and eq:tl5-hf-residual-lie.
   - (a) Δ₁ = 0 at x = −1 and Δ₂ = 0 at x = 1, with Δ₁ = e^(2P)f̃_11 − e^(−2S)f̃_xx.
   - (b) The exact decomposition R̂ic = Σ r_q 𝒲_q. Check it symbolically or numerically yourself; the writer reports an error ≤ 7e-15.
   - (c) The Leibniz expansion of ℒ^J R̂ic.
   - (d) The two segment inequalities for the quotients Δ₁/(1 + x) and Δ₂/(1 − x).
   - (e) The bound of sup |ℒ^J R̂ic| by suprema of derivatives of order ≤ |J| of the eight f̃_ab. Check the weight |K₁₂^♭|² ∝ (1 + x) argument, and that the certificate's order K suffices.
   - Check that its hypothesis holds in the appendix by lem:appc-regular.
   - The writer says the appendix's printed sentence reads as a pointwise identity that does not hold in the sense needed. Judge this, and judge whether edit E5's replacement wording is exact.
3. **Marker 3:** closed by citing φ = Φ_o(τ₁) + Φ_i(τ₂) of prop:tl5-hf-linear, with def:tl5-hf-norm, def:tl5-hf4-constants and (b) of thm:tl5-hfpsi4.
   - Check that these do define what the appendix uses.
   - The writer observes that φ is defined only where τ₁ ≤ u*, so the min in eq:appc-target should run over U_ij ∩ D^κ. Decide whether this is a real defect. If it is, give the exact fix as an edit.
4. **Marker 4:** the remark reduced to its last two sentences, with an antecedent clause taken from text already in the appendix. Check that what remains is true and self-contained, and that nothing elsewhere relies on the removed part.
5. **Markers 5 and 6:** check [IEEE19] and [NIST15] against the standards bodies' pages and their DOIs (web search is available), and against chapter 98's format and alphabetical order.
6. **The edits E1–E5:** each old text must occur exactly once in P-APPC2.md, and the new text must read correctly in place. Check the crosswalk shifts, and that the lemmas' Placement in chapter 87 is right. Results after them renumber; check that no cross-reference in the paper relies on a fixed printed number.

**Run the checks.** Build a scratch tree with both lemmas merged into chapter 87 and the two references added to chapter 98, then run:
- `python3 lint.py --chapters`;
- `python3 assemble.py --check`;
- the in-memory check `python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`.
Never run plain assemble.py.

**Output.**
- The review goes to scratchpad/reader/reviews/R-APPCPEND.md, in the form of notes/reviews/R-P-GRD22.md, with findings graded M, m or n. If the harness refuses the write, put it in your hand-back.
- If fixes are needed, give a tested fixed copy of P-APPCPEND.md at scratchpad/rappcpend/P-APPCPEND.fixed.md (with md5), and the corrected edits list at scratchpad/rappcpend/EDITS.md.
- The verdict: CONFIRMED, CONFIRMED WITH THE FIXED COPY, or NOT CONFIRMED.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations at nice 19; never touch scratchpad/bsolv/ or the running solver; kill only by exact PID.
- Refer to the author as they/them.

Hand back with the verdict, the counts, a one-line summary of each finding, and the md5s of any fixed files.
