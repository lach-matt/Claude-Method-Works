# P-RIG0 notes (writer P-RIG0)

Started 2026-12-04. Base: branch ccr-af9edcf6-9a60sz, HEAD a52b9935; chapters/87-ten-l5.md 9468 lines, md5 77b847b8.
Read: BRIEF, S-RIG §1.3, §3.6 (whole report), DECISIONS 2026-12-04, P-GRD22 form (38d2b36d).

CPU policy (coordinator, mid-task): every compute job starts with `echo 10 > /proc/self/autogroup;` and nice 19, one job
at a time. So far only grep/sed/read (no compute job). The checks (lint, assemble --check) will be run with the prefix.

Rebase: HEAD 56924576 merged lem:tl5-hf-residual (87:4027) and lem:tl5-cip-fields; chapter 9,641 lines, md5 0061f4d3.
P-APPC2 md5 9986b695. Draft by text; checks on a scratch tree from this HEAD.

Done: proofs/P-RIG0.md md5 8ce33c5e, 481 lines; checks 0 / 0 / [] 0 on scratch tree (prig0/tree) at HEAD 56924576.
Report: scratchpad/reader/reports/P-RIG0.md.
