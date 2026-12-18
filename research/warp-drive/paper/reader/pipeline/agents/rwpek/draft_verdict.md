**CONFIRMED WITH THE FIXED COPY.** Every figure I re-derived reproduces: the 197 md5s of §12; R2 on V0's own covers at
(1, D_A) and (1, D*), re-run from the stored boxes with interval Cholesky, with records identical to WPE-K's (26,713
and 50,239 cells, 0 failing, 0 disagreements, depths 6 and 9), and the other two covers from their files; the sign
facts on all four grids; the evaluator run of V0 at (1, D_A), re-run and byte-identical to WPE-K's record (+0.0571
against B0, +0.2518 / +0.3768 against R1c depth 2, the pair and x B0's); the selftests (26 of 26, 4 of 4, 5 of 5);
K2's Φ and the Kelley rounds; the κ sweep; the four-model sups; the cost total; and V0 at (1, D_A) itself, rebuilt
from WPE-K's inputs into candidate and φ files byte-identical to the stored ones. The lemmas prove what they say about
the stub: a pass of R2 on a cell implies the text's condition at every point of the cell, with every rounding in the
safe direction and no node value standing in for a cell value in (u, v), and a pass survives refinement, which I also
measured in float. The floors are proved as implications, and their values are float LP optima, labelled so everywhere
but one sentence (m3).

One claim is false, by a small amount: V0c at (2, D*), scaled by 1.0272 from a five-digit print, misses the cubic-in-v
model by 4.6 × 10⁻⁶ at one lattice point (M1). 1.02721 passes, and the evaluator figures move by about 5 × 10⁻⁵ decades.
Two corrections change how results read, though not their numbers: the D_A deltas against B0 are net of the strip
[u_N, u*], which V0's φ carries and B0's does not, so V0's gain over B0 like for like is larger (m2); and §2's split
charges to the polygons a loss that R1 pays too, so R1c's excess over R1 is the uniform cover's (m5). Lemma 3 is proved
for nested enclosures such as the stub's, which matters for how WP-D's cells may be refined (m4), and the uniform 0.199 %
budget rests on a sign fact the report does not state, which holds (m7). The rest are labels and wording.

As the report itself says, nothing here proves admissibility for the text's 𝔅_N: every number is FLOAT until WP-D's
enclosures exist. On the stub, the result the brief cares most about stands: at (1, D_A) V0 passes R2 on its own cover,
has no excursion under any of the four data models, and through the evaluator gains on B0 with or without the 1 %
margin, where R1c depth 2 lost.
