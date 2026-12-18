## P-GRD23: scope and draft the thresholds (𝔰₀'s 1/(2 sup k₃), and 𝔰_θ)
You are the writer of P-GRD23. It is the twenty-third sharpening of the constants of the continuation theorem, in chapter 87 of the reader's edition of the mathematics paper "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes". The working directory is /home/user/Claude-Method-Works/research/warp-drive/paper/reader/, on branch ccr-af9edcf6-9a60sz, HEAD 53c235fc. Use absolute paths; the shell's working directory can reset.

**The chapter as it stands.** The last merged round is P-GRD22, sec:tl5-hfpsi, Section 57.36: the heading {#sec:tl5-hfpsi} at 87:9166, to the end of the chapter, which has 9,468 lines. The chapter's last line is the end of rem:tl5-hfpsi-what: "established in this paper for no background at 10 l5."

**P-GRD21 is not merged.** proofs/P-GRD21.md (sec:tl5-hfchi) is held unmerged by decision. Do not build on it, and do not use the index χ or the prefix tl5-hfchi. Your section goes after rem:tl5-hfpsi-what.

**The measurement (G0w, notes/reports/G0w.md; cases seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*).**
- **After round 22,** with the zeroth-order forms on:
  - level 6: −27.544 / −25.312 / −36.473 / −31.904;
  - level 4: −20.749 / −19.566 / −27.812 / −24.632.
- **What binds is now the threshold on the parameter 𝔰₁^v,** not an entry. 𝔰₁ := min(𝔰₀/2, c_*κ_m/2, 𝔰_θ), with:
  - 𝔰₀ := min(𝔰_♭, 1/(2 sup k₃)) (87:4451; the graded form at 87:5146);
  - 𝔰_θ := ϑ((√2 + 1/2) sup max((c + κ′)/min(c, κ′), (1 + κc)/(κc)))⁻¹ for a fixed ϑ ∈ (0, 1/4] (87:4451).
- **Which binds where** (G0w §G0w.2, the table of thresholds):
  - 1/(4 sup k₃) binds 𝔰₁^v at level 6 in D_A, and at level 4 in seed 2 D_A and seed 1 D*;
  - 𝔰_θ binds at level 6 in D* and at level 4 in seed 2 D*;
  - 𝔰_♭/2 binds at level 4 in seed 1 D_A;
  - c_*κ_m/2 never binds.
- **Prices** (G0w §G0w.4, hypothetical scalings on the round-22 optimum):
  - 1/(2 sup k₃) × 2: L6 +0.099 / +0.245 / +0.116 / +0.294; L4 0 / 0 / +0.007 / +0.135;
  - the same with 𝔰_♭ freed: L6 +0.171 / +0.250 / +0.122 / +0.298;
  - 𝔰_θ × 2: L6 +0.064 / 0 / +0.215 / +0.068; L4 0 / 0 / +0.133 / +0.106.
  - Elsewhere the threshold figures need the text's 𝔵 ≤ 1/4 (lem:tl5-hfy-abs, 87:6355–6357) dropped. With 𝔵 ≤ 1/4 kept, the price is at most +0.204 where 1/(4 sup k₃) binds (deduced).
  - The entries pay mainly together, and less: C_P⁰ and the entry halved together +0.26–0.29 at L6.

**The levers.**
1. **𝔰₀'s term 1/(2 sup k₃) (primary).** k₃ is the absorption constant: k₃^♮, k₃^♮(μ) or k₃^♮(ν) by the option. The absorptions need k₃𝔰 ≤ 1/2, with 𝔵 := 𝔰₁^v sup k₃ ≤ 1/4.
   - sec:tl5-hfpsi proved that every monomial of the nonlinear part gains μ^½ beyond the weights kept, except the exceptional ones from H₁D̂²h and H₂D̂²h. That gave k₃^ψ and 𝔵^ψ ≤ 𝔵^z, used so far only in the numerators of the 𝔩 and in the factors in front of the entries.
   - P-GRD22's writer (notes/reports/P-GRD22.md §1 (e)) recorded the route: freeing the threshold needs every absorption redone at the orders of its factors, the parts with ϱ and η₀ included.
   - Decide, as mathematics, which absorptions the threshold 1/(2 sup k₃) serves, line by line. Decide whether each holds with a smaller constant (k₃^ψ, or a constant formed the same way), and what condition then replaces 𝔵 ≤ 1/4.
   - Where an absorption cannot be redone, say exactly why.
2. **𝔰_θ (secondary).**
   - Find where ϑ and the factor (√2 + 1/2) sup max(...) come from (the bootstrap, prop:tl5-hf-bootstrap, 87:4455 and its proof; the rates admissible for ((1 − ϑ)⁻¹𝔅_N, …)).
   - Decide whether either can be sharpened: a larger admissible ϑ, a smaller factor, or a pointwise form in place of the supremum. Price what holds.
3. **𝔰_♭ (only if cheap):** its cap 1/8 and its role (87:5047–5048, 5116).

**Your task: settle this honestly, then draft only what is proved.**
- For each lever, find the exact route or the exact obstruction, with line references.
- If a route holds, write it as a new section with full proofs and explicit constants.
- If none holds, write nothing into proofs/. Instead report the obstructions in the form "what would be needed", so the author can decide.

**Read.**
- notes/reports/P-GRD22.md and notes/reviews/R-P-GRD22.md: the last round and its reader.
- notes/reports/G0w.md: the measurement, §G0w.2 and §G0w.4.
- notes/reports/P-GRD15-handoff.md: its "Conventions learned" on index letters, summaries, the Comparison and containment.
  - Section letters taken: none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j, ψ; χ is reserved by P-GRD21.
  - l, h and ♯ are in use as constant indices.
  - Choose your index with care and say why.
- Chapter 87, in parts:
  - def:tl5-hf-constants and prop:tl5-hf-bootstrap (87:4430–4470) with the bootstrap's proof;
  - sec:tl5-hfg (87:5047–5150);
  - lem:tl5-hfy-abs (87:6355) and what it replaces;
  - def:tl5-hfv-constants (87:6213);
  - sec:tl5-hfpsi (87:9166–9468);
  - whatever these cite.

**If you draft, the form is P-GRD22's exactly** (read it with `git show 38d2b36d:research/warp-drive/paper/reader/proofs/P-GRD22.md`):
- the section, placed after rem:tl5-hfpsi-what, with a pointer line appended to that remark;
- "### Placement";
- a Comparison whose deduced gains are upper figures, carry the "every supremum at one point" assumption, and cite report figures exactly; computed figures marked as computed, at the parameters named;
- "### Crosswalk rows": 4-space-indented, tab-separated, label then paper/reader/proofs/P-GRD23.md@PENDING:<line>, where the line holds that label's {#label}.

**Containment.** The new theorems must reduce to thm:tl5-hfpsi4 and thm:tl5-hfpsi at the old choices, and the present closing conditions stay valid. Keep both levels, N = 4 and N ≥ 6.

**Typography and form.**
- Lines ≤ 121 characters, also after labels resolve. Labels lowercase.
- No wrapped line may start with "+ ", "- ", "* ", "> ", "#", "=" or "|".
- No file or program names, no code and no AI language in the chapter text.
- Every proof complete; state only what is proved.

**Checks.** Run them on a scratch tree with the section merged. Earlier tools are copied to /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/reader/pgrd23/tools/; adapt them.
- `python3 lint.py --chapters`: no hits.
- `python3 assemble.py --check`: 0 problems.
- `python3 -c "import sys; sys.path.insert(0,'.'); import assemble as a, lint; n,l,p1=a.number(a.load()); f,c,o,p2=a.resolve(n,l); print(p1+p2, lint.report('PAPER.md', lint.scan_text('PAPER.md','\n'.join(f),assembled=True)))"` prints `[] 0`.
- Never run plain assemble.py, only --check.

**Spot checks.** G0w's program is scratchpad/g0w/levelG.py, with its records in g0w/. Copy it into scratchpad/p23n/ and patch the copy. Leave g0w/, p22n/ and the others untouched.

**Rules.**
- Draft in scratchpad/reader/pgrd23/ and copy the finished file to proofs/P-GRD23.md once.
- Edit no other repository file and commit nothing. Never write in the repository root.
- Do not read method/, drive/, extracted/ or recovered/.
- Numerical spot checks run under nice 19 from the scratchpad, one at a time. All four cores are used by a reference solver run (scratchpad/bsolv/s1C_r, at nice 5), which must not be touched.
- Kill only by exact PID.
- No background command may run past about 100 minutes.
- Never use the Workflow tool, and spawn no subagents.
- Refer to the author as they/them.
- The container restarts without warning. Keep notes as you go in scratchpad/reader/pgrd23/NOTES.md, and write drafts to disk early.
- If the harness refuses a report file write, put the report in your hand-back.

**Hand back** in the form of notes/reports/P-GRD22.md:
- what each lever became: proved, or not, and why;
- the file's md5 and line count, if a file was written;
- the labels, the containment statement, the checks and the crosswalk rows;
- the deduced and computed gains;
- what is left open.
- Put the report itself in scratchpad/reader/reports/P-GRD23.md.
