# R-PREFLIGHT: independent reading of PREFLIGHT (WP-A of SCOPE-R)

**Reader:** R-PREFLIGHT, 2026-12-06.

**Report read:** notes/reports/PREFLIGHT.md as committed at 04c33b08 (md5 34f3da35, rewrapped). It is unchanged at
4913123c, the HEAD when this was finished. The original S/reader/reports/PREFLIGHT.md is md5 bace7eee.

**Its work:** S/pflt/ (read only). Every md5 of its §10 checks.

**Sources:**
- S/comb27/levelM_dz.py (38c26247) and COMB27's XSC records;
- SCOPE-R (3b66c0ee), COMB27 (54092958), RIG-LIE2 (74090767), P-RES2 (c25011a2) with meas_tables.md (82b3acb8),
  B-SOLV (842bca75), PHI-C (86566a5b), R-PHI-C (967635c4) and SLAB-G (f65b9294);
- chapters/87-ten-l5.md (6a21e38a) and proofs/P-APPC2.md (443c510e);
- S/prodprep/cfg/s1A.cfg (19fcb095) and run_s1A/check_00/ACCEPTED.md (b1a02907), read only.

**Rules kept.**
- No repository file was edited and nothing was committed. Nothing was written in the repository root.
- method/, drive/, extracted/ and recovered/ were not read. S/bsolv/ was not touched, and S/prodprep/ was read only in
  the two files named.
- No process I did not start was touched. No Workflow tool and no subagents were used.
- Every run went through S/rpflt/run/pf.sh and runR.sh, copies of PREFLIGHT's with the paths changed:
  - one at a time, at nice 19, autogroup 10, oom_score_adj 800;
  - BLAS threads 1, PYTHONDONTWRITEBYTECODE=1;
  - an RSS watcher at 2.5 GB, and a start only with more than 4,000 MB available;
  - every background command under a timeout below 100 minutes.
  - One lapse, recorded in runs.done: the full-rule RC7c outlived its chain's outer timeout. The outer timeout ended
    runR.sh, and with it the RSS watcher, at 18:10. The evaluator then ran 1.7 more minutes at about 0.9 GB under its own
    90-minute limit, which ended it with no record.
- Work and notes are in S/rpflt/.

**Chapter 87.** I read 6a21e38a, and its line numbers are cited throughout (`git show
3c31e3f5:research/warp-drive/paper/reader/chapters/87-ten-l5.md`). At 19:00 it became 134adfed (P-SLABTXT merged).
Only text was added, so the cited lines shift:
- 5620 → 5623;
- 9774–9782 → 9817–9825;
- 10121–10175 → 10165–10219;
- 10509–10596 → 10564–10651 (n_α 10513 → 10568);
- 11929 → 11984.

What the merge says about the faces and the per-slab choice is in item 1. It changes no finding.

**Labels used here:**
- **computed**: run or re-computed by me here;
- **read**: taken from a report or record;
- **deduced**: from the text or the code;
- **estimated**: not measured.

## Verdict

@@VERDICT@@

## Findings

Grades:
- **M**: could mislead the re-pin or the production; not the text's; or a label claiming more than was done.
- **m**: a gap or mislabel that changes no conclusion.
- **n**: wording.

Line numbers are the committed report's. "Fixed copy" is S/rpflt/PREFLIGHT.fixed.md, where each fix is marked ⟦R⟧.

@@FINDINGS@@
