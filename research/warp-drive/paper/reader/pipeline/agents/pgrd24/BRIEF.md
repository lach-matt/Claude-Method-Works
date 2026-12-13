## P-GRD24: draft the direction-resolved first-order step and the Sobolev constant 𝔨_γ (round 24)
You are the writer of P-GRD24, the twenty-fourth sharpening of the continuation theorem's constants, in chapter 87 of the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 2a368a83. Use absolute paths.

**The scope is done:** notes/reports/SCOPE-D.md. Read it in full. It found:
- (d), the direction-resolved first-order step, holds, and in a stronger form than recorded. Column 1 does not keep 𝔨₂′, because its entries (1, 0) and (0, 0) combine into one derivative along ∂̃_γ := ê₄ + κ′ê₃.
- The new constant 𝔨_dir lowers the root of the bracket by 0.30–0.80 decades.
- On the way: 𝔨₁ of lem:tl5-hf-sobolev carries the 3 of (x + y + z)² ≤ 3(x² + y² + z²), and the Cauchy–Schwarz inequality with the density's own weights gives 𝔨_γ = 1 + κ′/c + κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²). That is 0.34–0.37 of 𝔨₁, and attained.
- **Price**, together (DK): level 6 +0.084 / +0.078 / +0.142 / +0.143; level 4 +0.085 / +0.069 / +0.121 / +0.135. C_P⁰ leads afterwards.
- The scope's §3 sets out the drafting: five lemmas, a definition, two theorems and a remark. Its evaluator is scratchpad/scoped/levelD.py.

**The chapter and the order of merges.**
- At HEAD, chapter 87 ends with sec:tl5-hfpsi (Section 57.36, rem:tl5-hfpsi-what).
- Two confirmed or drafted sections will be merged after it, in this order:
  1. round 23, P-GRD23 (proofs/P-GRD23.md, sec:tl5-hftheta, under review now);
  2. P-RIG0 (proofs/P-RIG0.md, sec:tl5-hfxi, confirmed).
- Your section comes after them. Build your theorems on round 23's theorems, thm:tl5-hftheta4 and thm:tl5-hftheta, as drafted. If its reader changes them, you will be told; re-base then.
- Your new theorems must reduce to round 23's at the old choices, with both levels kept.
- The pointer line goes in the last remark before your section.

**Your task.** Draft the section with complete proofs and explicit constants, in the repository's form: `git show 38d2b36d:research/warp-drive/paper/reader/proofs/P-GRD22.md` for the Placement, a Comparison whose deduced gains are upper figures with the "every supremum at one point" assumption, and "### Crosswalk rows".
- Use scratchpad/scoped/levelD.py, copied to scratchpad/p24n/, to confirm the gains on top of round 23. Round 23's own evaluator patch is scratchpad/p23n/levelH.py.

**Form.**
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in chapter text.
- Section letters taken: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ, Θ, Ξ; χ is reserved. P-RES2 may also take one; choose a distinctive index and say why.

**Checks.** On a scratch tree with P-GRD23 and P-RIG0 merged as their Placements say, then your file, run:
- `python3 lint.py --chapters`;
- `python3 assemble.py --check`;
- the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`).
Never run plain assemble.py.

**Rules.**
- Draft in scratchpad/pgrd24/; copy the finished file to proofs/P-GRD24.md once. Edit no other repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations: prefix them with `echo 10 > /proc/self/autogroup;`, run them at nice 19, one at a time, each background command under 100 minutes.
- Never touch scratchpad/bsolv/, scratchpad/prodprep/ or the running solver and rule processes. Kill only by exact PID.
- Keep notes in scratchpad/pgrd24/NOTES.md. Refer to the author as they/them.

**Hand back** in the form of notes/reports/P-GRD22.md: what each part became, the file's md5, line count and labels, the containment statement, the checks, the crosswalk rows, the gains, and what is left open. Write the report to scratchpad/reader/reports/P-GRD24.md, or into the hand-back if the write is refused.
