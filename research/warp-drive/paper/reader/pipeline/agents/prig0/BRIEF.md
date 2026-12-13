## P-RIG0: state in chapter 87 what a proved evaluation of the targets needs (S-RIG stage S0)
You are the writer P-RIG0 for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD a52b9935. Use absolute paths.

**Why.** The author has decided (notes/DECISIONS.md, 2026-12-04) that Appendix C's targets must be proved: every constant they use must be bounded rigorously by an evaluation that encloses quantities over cells and fixes its free functions in advance. S-RIG (notes/reports/S-RIG.md, §1.3) found six points where the text of chapter 87 must state something before such an evaluation's numbers can be used. Read §1.3 and §3.6 of that report first.

**Your task: draft, with complete proofs, what each point needs.**
1. **Thresholds from bounds.** Every supremum in a threshold (𝔰₀ = min(𝔰_♭, 1/(2 sup k₃)), 𝔰_θ, and 𝔵 and its relatives) may be replaced by any upper bound, and 𝔰₁^v by any s₁ ∈ (0, 𝔰₁^v] used consistently in every constant and condition, and thm:tl5-hfpsi4 and thm:tl5-hfpsi still hold. Check every use of 𝔰₁^v and of these suprema in the proofs, since the proofs use only inequalities (lem:tl5-hfy-abs, 87:6355–6371). Where 𝔰₁^v enters a constant in the other direction, say how the statement handles it.
2. **The couplings.** The evaluator bounds the operator norms ℭ_(jj′ϰ), 𝔮_(jj′), ‖𝔔_CJ‖, ‖𝔄_CJ‖ and 𝔞_𝔄 by a recursion over the levels from per-letter quantities: `couplings()`, scratchpad/g0w/levelG.py lines 82–130, labelled "deduced from eq:tl5-hf-system and lem:tl5-hf-recovery". No lemma of the paper states it. Write that lemma: the norms at level j bounded by explicit sums of products of per-letter norms, with a complete proof from eq:tl5-hf-system, lem:tl5-hf-recovery and whatever else it rests on. State the per-letter quantities as its inputs. If the program's recursion is not provable as it stands, write the version that is, and say exactly how it differs.
3. **The conversion of f.** 𝒞_f rests on the residual lemma. APPC-PEND has just drafted it as lem:tl5-hf-residual (proofs/P-APPCPEND.md, under review). State, citing that lemma, the bound of the weighted Lie derivatives of R̂ic along Γ by the certified derivatives in the element charts that the evaluation uses: the constant, the counts, and the weights μ^(|I|/2). If lem:tl5-hf-residual's statement is not enough for that, say what more it needs; do not change P-APPCPEND yourself.
4. **The rates.** The rates must be fixed continuous functions of (τ₁, τ₂), verified admissible on every cell of a covering. Show that admissibility is a condition that such a cell-by-cell verification establishes. If it is not pointwise in the form stated (def:tl5-hf-rates and its uses), state the form that is, with margin.
5. **δ_w.** The closing is evaluated with δ_w ≤ ε (an assumption of the program). Either give δ_w's own bound from the data on N as the text defines it, or restate the closing with δ_w as a separate budget, so that no proved target depends on that assumption.
6. **Continuity.** thm:tl5-hfpsi4 takes υ, 𝔲₀, 𝔲₁ and 𝔫 continuous on D̄ (87:9373–9376). The evaluation will use continuous interpolants fixed in advance. Check that nothing more is needed, for example a Lipschitz or piecewise-smooth condition, and state what the theorem requires if more is.

**Form.** Draft one proof file, proofs/P-RIG0.md, in the repository's usual form (see `git show 38d2b36d:research/warp-drive/paper/reader/proofs/P-GRD22.md`): the chapter text, then "### Placement", then "### Crosswalk rows".
- Where a statement belongs inside an existing section, give the Placement as an exact insertion; otherwise use a new section placed after rem:tl5-hfpsi-what.
- Another writer is drafting round 23 (P-GRD23, the thresholds' values) after the same remark. Your text is about how the thresholds may be evaluated, not their values. Avoid overlap, and say in your Placement how the two files order.
- Section letters taken: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ; χ is reserved. Pick an index free in both senses.
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in chapter text.
- Every proof complete; state only what is proved.

**Checks** on a scratch tree with the file merged:
- `python3 lint.py --chapters`;
- `python3 assemble.py --check`;
- the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`).
Never run plain assemble.py.

**Rules.**
- Draft in scratchpad/prig0/ and copy the finished file to proofs/P-RIG0.md once. Edit no other repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations at nice 19 only. Never touch scratchpad/bsolv/ or the running solver. Kill only by exact PID.
- Keep notes in scratchpad/prig0/NOTES.md. Refer to the author as they/them.

**Hand back** with what each point became (proved, restated, or what would be needed), the file's md5, line count and labels, the checks, and the crosswalk rows. Also write the report to scratchpad/reader/reports/P-RIG0.md (or in the hand-back if the write is refused).
