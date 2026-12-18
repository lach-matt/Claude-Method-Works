## R-P-GRD23: independent line-by-line reading of sec:tl5-hftheta (the thresholds of the smallness and the least factors of the quasilinear term)
You are the independent reader of P-GRD23, a new section drafted for chapter 87 of the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". You did not write it. Check it line by line, and try to break it.

**Be especially sceptical.** It claims the largest gains of any recent round: about +0.6 to +0.8 decades at level 6, and up to +0.56 at level 4. It also claims to correct the record, saying that freeing the threshold needs no absorption redone at the orders of its factors.

The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 2a368a83. Use absolute paths.

**Read.**
- proofs/P-GRD23.md (md5 78ac78bb, 510 lines): chapter text 1–250 (15 labels), Placement from 252, Comparison from 281, crosswalk rows from 494.
- notes/reports/P-GRD23.md: the writer's report.
- notes/reports/G0w.md §2 and §4: the measurement it builds on.
- Chapter 87 (9,641 lines), in parts; the writer cites lines at this HEAD:
  - def:tl5-hf-constants and prop:tl5-hf-bootstrap with its proof (Step 1 at 87:4641–4647, Step 2 at 87:4649–4663);
  - lem:tl5-hf-quasilinear (87:4546–4566);
  - the absorptions at 87:4512–4532, 5331–5366, 5736–5762, 6052–6062, 6207–6230, 6384;
  - lem:tl5-hfv-close (87:6328–6349);
  - lem:tl5-hfy-abs and Step 1 of thm:tl5-hfy (87:6541–6558);
  - lem:tl5-hfz-abs and P(4) (87:5064–5067);
  - sec:tl5-hfpsi (lem:tl5-hfpsi-nl) and its theorems.
- notes/reviews/R-P-GRD22.md: the form of your review.

**Check every step, in particular:**
1. **lem:tl5-hftheta-small.** After thm:tl5-hfy, 1/(2 sup k₃) is needed only through 𝔵^z < 1, and 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6 were used only in the comparisons "each constant ≤ the one it replaces", never in a bound.
   - Check every absorption and every use of 𝔰 ≤ 𝔰₀ in the chain, including level four's persistence P(4) through lem:tl5-hfz-abs.
   - Check that Step 1 of thm:tl5-hfy and its successors really form Σ_* with 𝔰₁^v itself.
2. **lem:tl5-hftheta-rec.** The absorption at the orders of its factors, by induction on the length of the word with lem:tl5-hfpsi-nl as the step. Every second derivative in the nonlinear terms of a word belongs to a shorter word (87:5338–5341, 5743).
   - The claim that 𝔵^ψ replaces 𝔵^z in the parts with 𝒟_g and 𝒥_g, denominators included (𝔨_A, λ_t^μ, λ_t^(μ,2), the 𝔩 in all forms), while the parts with ϱ keep 𝔵^z.
3. **lem:tl5-hftheta-quasi.** The least factors θ̂₁ = (c² + κ′²)/(2cκ′) on Σ₁ and θ̂₂ = (1 + κ²c²)/(2κc) on Σ₂, in place of (√2 + 1/2) max(…).
   - Check the reduction to rank one by Minkowski's inequality over an orthonormal basis.
   - Check the exact polynomial identity eq:tl5-hftheta-identity yourself, symbolically, and that both binary forms are positive semidefinite.
   - Check that the factors are attained.
   - Check the claim that ϑ cannot be made larger.
4. **The cap 𝔰_♭ in place of 𝔰_♭/2.** Nothing after thm:tl5-hfy uses 𝔰₁^v ≤ 𝔰_♭/2; check the counts (87:5289, 7545; 𝔤₁ at 87:5620, 7725–7728).
5. **def:tl5-hftheta-constants, eq:tl5-hftheta-s1, thm:tl5-hftheta4, thm:tl5-hftheta, the closings and rem:tl5-hftheta-what.**
   - 𝔰₁ is free with 0 < 𝔰₁ ≤ min(𝔰_♭, c_*κ_m/2, 𝔰_(θ,Θ)) and 𝔵^z < 1.
   - Containment at 𝔰₁ = 𝔰₁^v.
   - Every site and hypothesis.
   - The Remark states exactly what is proved.
6. **The Comparison.** Every figure from the writer's records (scratchpad/p23n/, read only); computed against deduced; the "every supremum at one point" assumption.
7. **Form.**
   - The index Θ and the proof-local names.
   - Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
   - No wrapped line starts with "+ ", "- ", "* ", "> ", "#", "=" or "|".
   - No file or program names, no code and no AI language in the chapter text.
   - Placement after rem:tl5-hfpsi-what with its pointer line.
   - The crosswalk rows.
   - On a scratch tree from HEAD with the section merged, run `python3 lint.py --chapters`, `python3 assemble.py --check` and the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`). Never run plain assemble.py.

**Output.**
- The review goes to scratchpad/reader/reviews/R-P-GRD23.md, or into your hand-back if the write is refused. Grade findings M, m or n.
- If fixes are needed, give a tested fixed copy at scratchpad/rpgrd23/P-GRD23.fixed.md with its md5.
- The verdict: CONFIRMED, CONFIRMED WITH THE FIXED COPY, or NOT CONFIRMED.

**Rules.**
- Edit no repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations: prefix them with `echo 10 > /proc/self/autogroup;`, run them at nice 19, one at a time.
- Never touch scratchpad/bsolv/, scratchpad/prodprep/ or the running solver and rule processes. Kill only by exact PID.
- Refer to the author as they/them.

Hand back with the verdict, the counts, a one-line summary of each finding, and the fixed copy's md5 if there is one.
