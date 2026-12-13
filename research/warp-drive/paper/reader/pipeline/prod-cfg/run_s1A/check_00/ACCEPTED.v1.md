# Segment 0 of (1, D_A): the cell criterion, the counts of segments 1-5, and the relabelling (2026-12-06)

Coordinator's decision, recorded with the evidence; the author may overrule it.

## What failed
segcheck.py (every cell's last stored max|r| <= 1e-57, two decades below the accuracy 1e-55 that p = 52 needs) fails at
3 of 480 cells, all in column 15: (15,1) 1.22e-56, (15,4) 1.78e-57, (15,6) 2.70e-57. The last stored entry is the defect
after 8 steps, before the ninth and last correction (entry k = defect after k steps; N_o = 9 stores k = 0..8). Every
cell's history is in rmax_00.tsv. The hand-off check (checksum, header, canonical digest rebuilt, top-eight
x-coefficients below 1e-56) and the element file's checksum pass; the hand-off agrees with the quad-double reference
line to 7.2e-42 absolute (the reference's own accuracy).

## Why segment 0 is accepted (deduced)
The smallest gain of any outer step in the segment is 3.3 decades (median 8.1). Applied to the worst cell, the defect
after the ninth correction is below 1.22e-56 x 10^-3.3 = 6e-60; with the cell's own last gain (6.7 decades) it is about
2e-63. So every cell of segment 0 meets the target 1e-55 with more than two decades to spare after its last correction.
The rule's accuracy plays no part in the text (rem:appc-rule): the certificate is a theorem about the exact output, and
the certification of the assembled approximant is what decides.

## Why the counts of segments 1-5 change (computed)
The gain per outer step at N_i = 25 falls with the column: median 9.0 decades in column 0, 7.6 in column 15; the worst
defect before the last correction rises from 1e-69 (column 0) to 1e-56 (column 15). Extrapolated, columns 16-31 at
(N_o, N_i) = (9, 25) would miss 1e-55. Measured on column 16, rows 0-7, from segment 0's hand-off (conv1/T1, T2):
- (11, 25): defect after 8 steps 1e-58 to 1.7e-56, after 10 steps 4e-75 to 3.8e-71 (gains about 7 decades per step);
  2,470-2,700 us per node;
- (11, 50): defect after 6 steps 1.3e-58 to 3.2e-54, after 8 steps 1.5e-77 to 1.0e-72 (gains about 9.5 decades per
  step: the outer step is limited by the inner solve, which N_i restores); 3,160-3,280 us per node.
Chosen for segments 1-5: (N_o, N_i) = (9, 50): about 2,640 us per node (28 % above segment 0's 2,060) and, at column
16, a defect after 8 steps near 1e-72, fifteen decades inside the criterion; segment 0 stays at (9, 25). Appendix C
fixes N_o and N_i per segment once the convergence is measured at the production M, which this is.

## The relabelling
The parameter digest covers every segment's counts, so the new configuration (s1A.cfg; the old one is s1A_v1.cfg) has
digest e725aa99f65f83b3... in place of a26fc2a7efe595c9.... A segment's integers depend only on its own counts and M
(run_segment and cell_setup take sg.No, sg.Ni of their own segment; the elements take only M), so segment 0's integers
are the same under both. Its hand-off, element file and the cells (0,0), (0,1) that the assembly reads are relabelled
to the new digest: only the case digest in each header changes, every data byte is kept, the checksums are recomputed
(relabel.txt lists both checksums of each file). Checked by computation: cells (0,0) and (0,1) recomputed under the new
configuration are byte-identical to the production's cells relabelled.
