# N_Ray: are the rule's 40 Raychaudhuri sweeps on N₁ converged? (2026-11-30)

**Why it was asked.** B-SOLV found that the reference solver's N₁ sweeps stopped at a fixed relative change of 1e-34,
a double-double value, which left G_R on N₁ unconverged in quad-double and floored the coefficient tails (fixed in
9d0b8ae8; notes/reports/B-SOLV.md §12). The rule of Appendix C (proofs/P-APPC2.md, def:appc-rule-data) runs a fixed
N_Ray := 40 sweeps instead. The question is whether 40 is enough at the rule's precision.

**What was run (computed).** The independent implementation rule/ (built outside the repository with `make
BUILD=…`; rhs_gen.h sha256 2223ff5a…4eb4cc1), subcommand `n1handoff`, which computes the data on N₁ for every row and
prints the SHA-256 digest of its canonical string. The configuration was:
- seed 1, then seed 2;
- ξ_e = −3421/500 and v_e = 7171/2000, the domain of the test configuration tK;
- a 30 × 30 grid with the provisional production degrees (p_ξ, p_v) = (26, 39) and p = 56;
- all 30 rows on N₁ (`run_rows 30`).

Only N_Ray and M were varied. Digests (first 16 hex digits):

| N_Ray | 8 | 12 | 16 | 20 | 24 | 30 | 40 | 60 |
|---|---|---|---|---|---|---|---|---|
| seed 1, M = 16 | 32a38263… | 582acfb9… | 85c4353d… | **c8c2d35f…** | c8c2d35f… | c8c2d35f… | c8c2d35f… | c8c2d35f… |
| seed 1, M = 184 | 7934379b… | a382b278… | 8a90f318… | **2a5e6fff…** | 2a5e6fff… | 2a5e6fff… | 2a5e6fff… | – |
| seed 2, M = 16 | – | 196b8fc5… | 017bd267… | **46e33096…** | 46e33096… | – | 46e33096… | – |

**Finding.**
- The N₁ data settle between 16 and 20 sweeps, in both seeds and at both M. Only even counts were run here.
- **Correction (PROD-PREP, 2026-12-04).** On the production grid at M = 184 the floored sweep map is in a 2-cycle from
  sweep 20, not at a fixed point. Every even count gives 2a5e6fff… and every odd count 56515a2e…. The two states differ
  in 3 of the 888,000 integers, all in G_R (rows 4, 7, 10), by at most 16 units of 2⁻³²⁰ = 7.5 × 10⁻⁹⁶, against
  max |G_R| = 2.3 × 10⁻⁴. At M = 16 odd and even counts agree: a fixed point there. Seed 2 at M = 184 is not checked.
- So N_Ray = 40 leaves at least 20 sweeps of margin. The rule's G_R on N₁ carries no iteration error beyond the
  arithmetic's rounding, which settles into the 2-cycle. N_Ray = 40 fixes which of the two states is taken.
  The check on each production grid is the odd/even pair, N_Ray 40 and 41.
- The reference solver's fault does not recur in the rule: the rule fixes the count rather than stopping on a tolerance.

**Not checked.** The D* domains and the production grids (ncol, nrow), which are still pending in sec:appc-parameters,
were not run. Taller rows would converge more slowly. The same two-minute check, run with each production configuration
before its segment 0, settles it, and the spot value "G_R after the N_Ray sweeps" of sec:appc-spot records it.
