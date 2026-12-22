## APPC-PEND: close Appendix C's six non-computational pending markers
You are the writer APPC-PEND for the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, branch ccr-af9edcf6-9a60sz, HEAD 28489450. Use absolute paths.

**The appendix.** proofs/P-APPC2.md (1,455 lines, md5 b9a9c802) is Appendix C, the approximant by rule. It is confirmed (notes/reviews/R-P-APPC2.md, C-P-APPC2.md, R-A-APPC2.md) and held unmerged until its pending markers close. The computational markers wait on runs and are not yours. Yours are these six (lines approximate; the notes about them are at 1283–1335):
1. [[pending:lem-tl5-cip-axis]] (line 137): a lemma on the chart and the axis that the text cites ("its form is the double-null form, and the invariances hold for every metric of the …").
2. [[pending:lem-tl5-f3-residual]] (line 1209): the statement that f_ab and its derivatives are combinations of the fields' derivatives and jets, as the residual's definition needs.
3. [[pending:lem-tl5-l7-rates]] (line 1210): the rates of the weighted norm's weight φ.
4. [[pending:appc-evolution-identity]] (line 696, in rem:appc-rhs-origin): the identity that the sequence of (c) divides by 1 ± x as polynomials (exact divisions by 1 ± x and a 4 × 4 system of determinant −1/(Ω⁸R)). The note offers the alternative of reducing the remark to its last two sentences.
5. [[pending:ref-ieee-754]] and 6. [[pending:ref-fips-180-4]]: bibliography entries for the IEEE 754 standard and the Secure Hash Standard.

**Your task.**
- For markers 1–3, find whether the paper already proves what is cited. Search the chapters for the content, not just the label: chapter 87 (ch:ten-l5) is the likeliest, then the chapters it cites.
  - If it does, give the exact label, and check that its statement covers the use in the appendix line by line.
  - If it does not, write the lemma with a complete proof, in the chapter where it belongs, as a proof file in the repository's usual form (see proofs/P-GRD20 in git history, `git show ff24220a:research/warp-drive/paper/reader/proofs/P-GRD20.md`, for "### Placement" and "### Crosswalk rows"), with placement.
  - State only what is proved.
- For marker 4, decide whether the identity can be proved in full; the solver's generated right-hand side and rule/tests/rhs_vs_text.py may help you check it. If it can, write the proof; if it cannot, take the alternative the note offers and say why.
- For markers 5 and 6, find the paper's bibliography (chapter 95, Appendix A, or wherever the references are kept) and its citation format, and draft the two entries with exact bibliographic data. Verify them against the standards bodies' own catalogue pages; web search is available. The documents are IEEE Std 754-2019 and FIPS PUB 180-4 (2015).
- Then draft the edits that replace each marker in proofs/P-APPC2.md by its citation, as a list of exact old/new line pairs. Do not edit P-APPC2.md itself.

**Output.**
- New proof files go to proofs/ (one per lemma or one combined, as fits), drafted in scratchpad/appcpend/ and copied once. Bibliography entries and the P-APPC2 edits go in your report.
- Report: scratchpad/reader/reports/APPC-PEND.md (or the hand-back if the write is refused). For each marker give what you found or wrote, with labels and line references; then the exact edits; then each new file's md5 and line count, and the checks.

**Form and checks.**
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in chapter text.
- For any new section, run `python3 lint.py --chapters`, `python3 assemble.py --check` and the in-memory check (`python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"`) on a scratch tree with it merged. Never run plain assemble.py.

**Rules.**
- Edit no repository file other than the new proof files and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Computations at nice 19 only. Do not touch scratchpad/bsolv/ or the running solver; kill only by exact PID.
- Keep notes in scratchpad/appcpend/NOTES.md. Refer to the author as they/them.
