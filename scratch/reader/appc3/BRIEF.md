## A-APPC2: amend Appendix C (the approximant by rule) with the settled targets, parameters, layout and one sentence
You are the writer of a small amendment to proofs/P-APPC2.md, the confirmed and still unmerged Appendix C of the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, on branch ccr-af9edcf6-9a60sz, HEAD 23e2e729. Use absolute paths; the shell's working directory can reset.

The file has 1,422 lines and was confirmed by its readers (notes/reviews/R-P-APPC2.md, C-P-APPC2.md). **Change only what the four items below need, and leave every other byte as it is.** An independent reader will read your diff.

**1. The targets** (sec:appc-outcomes, about lines 1211–1225, and the note on [[pending:computational-appc-targets]], about line 1285).
- The table still shows the stale targets 10^(−32.3) etc. and cites thm:tl5-hfv.
- The current ones are the level-four rule targets under thm:tl5-hfpsi4 (chapter 87, sec:tl5-hfpsi, Section 57.36), from notes/reports/G0w.md §6 (item 6). Each is the bound divided by ten, ϱ_t then f:
  - (1, D_A): ϱ_t = 10^(−21.67), f = 10^(−21.75);
  - (2, D*): 10^(−25.34), 10^(−25.63);
  - (1, D*): 10^(−28.39), 10^(−28.81).
  (G0w also gives (2, D_A): 10^(−20.46), 10^(−20.57), if the text has a place for it.)
- Replace the table's values and the theorem cited (thm:tl5-hfv → thm:tl5-hfpsi4).
- Resolve the pending note on the targets, stating:
  - where they come from;
  - that f is the stricter in all four cases;
  - why later sharpenings cannot invalidate them: every later theorem contains the earlier ones, its hypotheses following from theirs, so its targets are no stricter. Check that this holds for thm:tl5-hfpsi4 against thm:tl5-hfj4 by its containment statement before you write it.
  Keep [[pending:computational-appc-targets]] only if something is really still open; say which.

**2. The parameters** (sec:appc-parameters, about lines 802–816, and the note on [[pending:computational-appc-parameters]], about line 1281).
- For (1, D_A), p becomes 52 (notes/reports/B-SOLV.md §12):
  - the interior overlap Λ₃ is 1.16e-25 at p = 52;
  - element (2,2)'s certified B₃ is 1.13e-23 against ϱ_t = 1.5e-22 (at G0v's slightly stricter targets);
  - f does not bind.
  Keep (26, 39), M = 184 and the rest of the row.
- The other two cases stay provisional. B-SOLV expects p ≈ 55–56 for (2, D*) and 58–59 for (1, D*), to be sized on short pilots with the corrected reference solver. Do not put those numbers in the table; you may say in the note how they will be fixed.
- Record in the note that N_Ray = 40 was checked (notes/reports/NRAY.md): the rule's N₁ data reach the exact fixed point by sweep 20 on a 30 × 30 grid at (26, 39), in both seeds and at M = 16 and 184. Also record that it is to be rechecked on each production grid before segment 0.
- Keep [[pending:computational-appc-parameters]], since the D* rows and N_o, N_i are still open, but update its note.

**3. The layout** (def:appc-layouts, line 47). Adopt layout B in place of the current boxes at the two edges, in B-SOLV §12's wording (notes/reports/B-SOLV.md, the paragraph proposing def:appc-layouts' wording):
> the box of each first element in ξ starts at ξ̂₀ rounded down to 1/1000, and that of each first element in v at 1/2; every other end is the use interval's end moved outward by one ninth of the use interval's half-width, rounded outward.
- Fit it into the definition as written, so that the rest of the definition still reads true. B-SOLV §12 and §7.1 explain why: the side-quadrant boxes below v = ½ (and left of u = −10) carried the solution's continuation, whose growth floored the overlap next to element (2,1) at 1.65e-19.
- Check every other place in the file that depends on the box ends (the element boxes, the spot values, any example numbers) and change what follows from the new ends.
- In the pending notes, state that layout B's certificate on the (2,1)/(2,2) strip is pending on the reference run now finishing (B-SOLV §12), and that layout B removes the side-quadrant x-content (B-SOLV, from the column-17 checkpoint).

**4. One sentence on h_ξ ⊙ h_v in I_𝔻** (def:appc-iteration (iv), about lines 723–741; the products appear in 𝔽 at lines 295 and 668). The implementation (rule/README.md, "Where the text leaves a choice"; notes/reports/I-RULE.md) found the text silent on how h_ξ ⊙ h_v and h_v ⊙ h_v are formed in I_𝔻, and took (rd h_ξ) ⊗ (rd h_v) and (rd h_v) ⊗ (rd h_v): the rd of each listed number, not the rd of the product. Add one sentence at the right place in (iv) that says exactly this, in the appendix's own notation. Check against rule/cell.h that this is what the implementation does; if it is not, report it and do not write the sentence.

**Read.**
- proofs/P-APPC2.md: the parts named above, and whatever they cite.
- notes/reports/G0w.md §6, notes/reports/B-SOLV.md §12 (and §7.1 for layout B), notes/reports/NRAY.md.
- rule/README.md and rule/cell.h for item 4; notes/reports/I-RULE.md.
- chapter 87 sec:tl5-hfpsi (87:9166–9468) for thm:tl5-hfpsi4 and its containment statement.

**Form.**
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in the appendix text (the notes section after the text is for the editors and may name reports).
- State only what is established; mark what is pending as pending.

**Rules.**
- Draft in /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/appc3/ and copy the finished file over proofs/P-APPC2.md once.
- Edit no other repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Never use the Workflow tool, and spawn no subagents.
- Refer to the author as they/them.
- Do not touch the running processes (PIDs 334 and 337, under scratchpad/bsolv/).
- Keep notes in scratchpad/reader/appc3/NOTES.md as you go; the container restarts without warning.
- The usage budget is short: work directly and economically, reading only the parts you need.

**Hand back** with:
- the new file's md5 and line count;
- a list of every changed line range, each with a one-line reason;
- the unified diff saved at scratchpad/reader/appc3/A-APPC2.diff;
- anything you found that the four items did not foresee.
If the harness refuses a file write outside proofs/, put the text in your hand-back instead.
