# Hand-offs of the production of (1, D_A) by the rule (P-APPC2, rule/)

One set per Zeno segment S (columns 0-15, 16-23, 24-27, 28-29, 30, 31; M = 184; (N_o, N_i) = (9, 25) in segment 0 and
(9, 50) in segments 1-5, see accepted_00.md; p = 52; layout B):
- `handoff_SS.bin`, `.sha256`: the hand-off state of def:appc-handoff (the right edge of the segment's last column,
  every row, field R, m, n, W, v-node and x-node) in the rule's compact binary, with the digest of its canonical string in
  the header. `rule run s1A.cfg S+1 out=DIR` starts the next segment from it (copy both files into DIR).
- `s1A.cfg`, `params.txt`: the configuration and its canonical parameters (parameter digest e725aa99...; segment 0 relabelled from a26fc2a7..., accepted_00.md).
- `elem_SS.bin.sha256`: the checksum of the segment's element file, which stays on local disk (about 1 GB for segment 0).
- `hocheck_SS.out`: the independent check (checksum, header, canonical digest rebuilt, x-tails); `segcheck_SS.out`: every
  cell's max|r| per outer step against the criterion; `seg_SS.log`, `seg_SS_cells.log`: the run's log.
