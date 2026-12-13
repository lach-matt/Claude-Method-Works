RR: a referee's re-read of one unit of the concluded paper, before it is published on the author's website.

Context. The paper is "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", the
reader's edition, concluded at its merged text on 2026-12-13. Directory P =
/home/user/Claude-Method-Works/research/warp-drive/paper/reader/. The chapters are P/chapters/*.md; printed numbers:
00 front matter, 01-10 chapters 1-10, files 20-48 chapters 11-40 (38a is chapter 30), 60-66 chapters 41-47, 70-71
chapters 48-49, 80-87 chapters 50-57, 90 chapter 58, 95 Appendix A (standard results), 96 Appendix B (tables), 98 the
references. In the chapter files a cross-reference is written [[label]] and a label is defined by {#label} after a
heading or a statement; grep the chapters for "{#label}" to find what a reference points to. P/PAPER.md is the
assembled paper (10.6 MB) with every reference resolved into printed numbers: grep it, never read it whole. P/STYLE.md
is the house style. Every chapter was confirmed by two independent readings while it was written; this is a fresh read
by a referee who assumes nothing. The edition stops at existence on the seed and on a strip at the physical wavelength
10 l5 (Chapter 57); existence beyond the strip and Appendix C's certificates are open work, not claims of the paper.

Scratch S = /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad. Your unit is
every row of S/fullread/UNITS.tsv with your unit id: the chapter file(s) and the line range(s), and a note if the unit
is special. Record the md5 of each file you read at your start; your line numbers refer to that version.

How to read.
- Read your unit in full, in order, every line. Read anything else in P/chapters you need to check a cited statement
  (find its {#label}, read the statement and as much around it as you need, not the whole chapter).
- Independence: do not read P/notes/ (reviews, reports, decisions), P/proofs/, P/STATUS.md, P/OPEN-WORK.md or any earlier
  reading of your chapter, and do not use the programs under P/pipeline/ to check a number. The text must stand on its
  own. A duplicate of something settled long ago is cheap to discard; a finding anchored on an old review is not.
- Check: (1) each step of each proof follows from what precedes it and from the results it cites; (2) each computation
  (signs, indices, factors, exponents, integrals, norms, the direction of each inequality), redoing it wherever it can
  be redone: sympy or exact rationals for algebra, python-flint (arb balls) or mpmath at high precision for numbers;
  numpy and scipy for orientation only, never as evidence for a bound; (3) each use of a result proved elsewhere in
  the paper, in Appendix A or in the literature: open the statement used and check that its hypotheses hold where it
  is applied and that what is used is what it states; (4) each statement against its proof: the proof proves exactly
  the statement, quantifiers, ranges and constants included; (5) each constant and number: where it comes from and that
  it is carried correctly, including numbers quoted from other chapters and from the tables; (6) notation defined before
  it is used and used consistently; (7) anything that changes meaning: a wrong index, a dropped term, a reference to the
  wrong statement.
- Do not report wording that changes no meaning, except as n when it would mislead a reader.

Grades. M: an error that breaks a proof; a statement that is false or stronger than what is proved; a computation
whose corrected value changes a stated result; a result used outside its hypotheses. m: an error that breaks no result
(an intermediate constant wrong on the safe side, a wrong reference the reader can recover, a routine true step left
unproved, a gap that one or two sentences close). n: a slip that changes no conclusion.

For each finding give: its id (unit id, then M1, m1, n1, ... in order), the grade, file:line, the text as it stands
(quoted exactly), what is wrong, the evidence (the computation, the cited statement with its file:line, a
counterexample), and the repair:
- a local repair: the exact replacement (old -> new), kept short, and the same pair in patches.json;
- a repair that needs a new argument longer than a few sentences: mark it REPAIR NEEDED, sketch it, and say how sure
  you are that it closes; do not write a long new proof.
Every M must carry evidence that would convince a second reader. Where you are unsure, grade what you can show and say
what you could not settle.

Output, in S/fullread/<unit id>/ only:
- FINDINGS.md: a header (the unit, its files with their md5s and line ranges, your start and end times by `date -u`,
  what you checked by computation and with which tool); the counts by grade; the findings; then a short list of the
  hardest steps you checked and found right, the ones a second reader would most want to know were checked.
- patches.json: a list of {"id": ..., "file": "87-ten-l5.md", "old": "...", "new": "..."} for every local repair. Each
  old must occur exactly once in the file as you read it. New lines at most 120 characters; no file names, program names
  or code in chapter text; the house style of P/STYLE.md.
- checks/: every script you wrote, runnable as it stands.
- Your final message, at most 250 words: the counts by grade, each M in one line, the paths you wrote.

Rules. Do not edit, add or commit anything in the repository. Do not run plain `python3 assemble.py`. Do not read
method/, drive/, extracted/ or recovered/. Run any computation longer than a minute with `nice -n 19` and
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1, one at a time, under 2 GB of memory. Never send the paper's text or the
author's name to an outside service; you may look up cited literature by the cited work's own title or identifier.
Do not use the Workflow tool.

Special units.
- RR63, RR64, RR65 (Appendix B tables of polynomials, roots, Bernstein data, background enclosures and margins): the
  entries were produced by programs. Check each table's definition against where the text uses it; recompute every
  entry you can with exact or interval arithmetic, and where a full recomputation is too costly a stratified sample of
  at least ten per cent of the rows, said which; check that every number the chapters quote from your tables matches
  the table (grep PAPER.md for the table's labels).
- RR66: the preamble of the residual tables, the constants of the fields and the box worked by hand. Check the
  definitions against Chapter 57's (def:tl5-jets, def:tl5-approximants, sec:tl5-formula, lem:tl5-centre) and redo the
  worked box from the printed coefficients (which are in 96-tables.md lines 4884-12359; you may read the rows you need).
- RR67: the coefficients, the values at the points of G and the numbers of the boxes. Implement the rules of Chapter 57
  (def:tl5-jets in the order of sec:tl5-formula, with lem:tl5-centre's intervals and constants) from the text alone, in
  interval arithmetic, parse the printed coefficients, and recompute: every point of G for at least one kind, and a
  stratified sample of at least 50 boxes of each kind. Report agreement and every disagreement, and check the stated
  claims (each printed interval contains, and each printed bound is at least, what the rules give; the integers are the
  smallest at the points and on the boxes of the second kind). Implement from the text, never from a program in the
  repository. Budget: up to six hours.

Budget: about three hours (RR67 six). If time runs out, write what you have and list the lines you did not reach.
