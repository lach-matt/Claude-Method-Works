# SITE-2 notes

2026-12-13 08:16 UTC  start. HEAD 59e0040d, branch ccr-af9edcf6-9a60sz, clean except untracked P/pipeline/agents/ (not mine).
.git/shallow lists 5 commits: 0d4c4839, 1dfd704b, 73c552ed, 8d51f674, d47dbd03 (brief said only 8d51f674).
08:40 UTC findings
- Baselines: docfigures 141 hold; --verify OK (20 plain files). Selftest baseline running -> site2/selftest.before.txt.
- Whole-paper pandoc under ulimit -v 2.5 GB exits 251 (heap), also with GHCRTS=-c. => render per chunk
  (front + each chapter with its Part), each chunk through build_html.py as a subprocess. Every step of
  build_html.py except pandoc's heading-id dedup is local; chunks cut at col-0 headings; no fences in PAPER.md.
- SITE-1's "two existing bugs" are ALREADY FIXED on main (60c8ce38) and pinned by selftest: three-body html has
  no &lt;div, occupation-law subtitle is its byline. Nothing to do; report.
- Guard on PAPER.md: 3,408 hits of \b[Ss]ections?\s+\d (all capital "Section(s) N"; one is "[BGP, Section\n1.5]"),
  1 hit of §\s?\d ("§3.7" in the Hintz Remark 4.9 quotation, line 103351; a second "§A.1.1" [Shu92] is not caught),
  181 \bbundles?\b. Nothing else.
- Full build impossible here: shallow clone (history, commit stamps) + warp-root 27dd39c. => add --paper SLUG mode:
  rebuild the edition record only, splice into papers.js and index.js (papers block, downloads, meta stamps).
- sitecheck.mjs has no --trace option (unknown argument -> exit 2). Run without.
- .git/shallow lists 5 commits, not just 8d51f674.
