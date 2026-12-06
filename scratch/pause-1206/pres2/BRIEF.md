## P-RES2: sharpen the residual conversion (what now costs Appendix C's targets a decade or more)
You are the writer P-RES2 for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 2a368a83. Use absolute paths.

**Why.** The author has decided that Appendix C's targets must be proved. The rigorous evaluation's first stage (notes/reports/RIG-S1.md, §5 and §8) found that the honest conversion from the certified chart derivatives of the eight f̃_ab to the closing's quantities costs a great deal:
- f falls by about one decade. 𝒞_f = 2𝒮₀[𝒢] of lem:tl5-hfxi-residual exceeds the old program's factor by 1.02–1.14 decades.
- The unweighted target ϱ_t falls by 2.8 decades in D_A and 4.0–4.5 in D*, through the factor 2 max_(|J|≤3) 𝒢_J(1).

RIG-S1 names where the decades are:
- the triangle-inequality sum over the eight tensors 𝒲_q of eq:tl5-hf-residual and over (U, α);
- the k-frame norms of the 𝒲_q, which carry 1/(cΩ̂²)-type factors (the frame of def:tl5-hf-frame normalises T, not dv);
- the chart factors 𝒩_α at μ = 1, which grow with the chart's t′(u) = 1/(h|u + 1|) near u*;
- the sup of products in place of the product of sups.
It lists the obvious levers: a Frobenius form of (a), a chart adapted near u*, and the product of sups.

**Read.**
- notes/reports/RIG-S1.md, all of it, especially §5, §8 and the gres.py description.
- chapter 87's lem:tl5-hf-residual (merged; search its label) and eq:tl5-hf-residual, eq:tl5-hf-residual-lie.
- proofs/P-RIG0.md (confirmed, not yet merged): sec:tl5-hfxi, lem:tl5-hfxi-residual and eq:tl5-hfxi-residual.
- Appendix C, proofs/P-APPC2.md: sec:appc-norm, eq:appc-certificate, eq:appc-target, sec:appc-outcomes, and the element charts (t(u), (v − m′)/h′, x).
- notes/reviews/R-P-RIG0.md §4 and §12.
- RIG-S1's engine: scratchpad/rig/gres.py and its records.

**Your task: settle how far the conversion can honestly be sharpened, then draft only what is proved.**
1. **The decomposition.** Is the triangle inequality over the 𝒲_q and (U, α) avoidable? Is there a Frobenius or orthogonal form of the decomposition (b) whose norm is the root sum of squares, or a frame in which the 𝒲_q are orthogonal or nearly so? Use the frame the closing's norms actually use.
2. **The frame factors.** Which factors are artefacts of the frame, and can the residual's components be measured in a frame where they are absent, with the conversion to the closing's frame done once, with its exact factor?
3. **The chart near u*.** Would a chart better adapted where t′(u) is large lower the 𝒩_α? This is a change of the element charts in Appendix C. Say exactly what it would change there, and what it would gain.
4. **The order of sups and products.**
5. **ϱ_t.** The closing needs ϱ, a bound on |ℒ^J(2R̂ic)|. Decide how Appendix C should state its unweighted target so that the certificate meets it directly: as a target on the converted quantity, or on the f̃_ab with the factor. Give the exact text for sec:appc-outcomes and eq:appc-target, as old/new pairs.
6. **Measure each lever** with RIG-S1's engine. Copy it to scratchpad/pres2/ and leave scratchpad/rig/ untouched. Report the gain on 𝒞_f and on ϱ_t's factor per case.

**If a route holds**, write it as a proof file proofs/P-RES2.md in the repository's form (see `git show 38d2b36d:research/warp-drive/paper/reader/proofs/P-GRD22.md`): a lemma or section that sharpens lem:tl5-hfxi-residual, placed where it serves. P-RIG0's section is confirmed and will be merged at the end of chapter 87, after round 23's section; place yours after it, with its pointer line in rem:tl5-hfxi-what. Give Appendix C's edits as exact old/new pairs in your report.

**Form.**
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in chapter text.
- Every proof complete; state only what is proved.
- Section letters taken: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ (P-GRD23), Ξ (P-RIG0); χ is reserved.

**Checks.** On a scratch tree with P-RIG0 (and P-GRD23 if you place after it) and your file merged, run:
- `python3 lint.py --chapters`;
- `python3 assemble.py --check`;
- the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`).
Never run plain assemble.py.

**Rules.**
- Draft in scratchpad/pres2/; copy any finished file to proofs/P-RES2.md once. Edit no other repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations: prefix them with `echo 10 > /proc/self/autogroup;`, run them at nice 19, one at a time, each background command under 100 minutes.
- Never touch scratchpad/bsolv/, scratchpad/prodprep/ or the running solver and rule processes. Kill only by exact PID.
- Keep notes in scratchpad/pres2/NOTES.md. Refer to the author as they/them.

**Hand back** with:
- what each lever became, and its measured gain per case;
- the Appendix C edits;
- the file's md5, line count, labels and checks, if one was written;
- what is left open.
Write the report to scratchpad/reader/reports/P-RES2.md, or into the hand-back if the write is refused.
