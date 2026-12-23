# SETTLEs and SETTLEa against the reader's edition (item 603, 2026-12-22)

**Question.** At 549 the register held SETTLEs and SETTLEa theorized at the small end "until M says the work is
finished". At 603 M ruled the work finished and its materials the board's. Does the edition's settling theorem supply
the step these two rows name as theorized?

**Source.** The reader's edition, "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes",
concluded 2026-12-13 and merged to `main` as PR #141 (2e39a90d), here at the merge f8f741e2. Read at source:
- `paper/reader/chapters/03-theorems.md`: thm:settling;
- `chapters/60-settling-proof.md`: thm:settling-precise;
- `chapters/71-explicit-constants.md`: prop:ec-delta-cap;
- `chapters/90-scope.md`: §§58.2-58.3.

The edition records two independent readings of every chapter (STATUS.md, final build 2026-11-20). The board read the
statements and checked their hypotheses against the rows. It did not re-derive the proof. That is the standard the
record uses for Hintz's theorem and for Dafermos, Holzegel, Rodnianski and Taylor's.

## What the rows name as theorized

- **SETTLEs:** "nonlinear settling in the class, the five-dimensional counterpart of Klainerman and Szeftel's
  polarized axisymmetric case, open in the field". The row computes the nonlinear evolution at lam/sqrt(mu0) = 0.1
  (settle_late S3-S4). At the physical wavelength the scheme fails before the shell's peak, so that run is not repeated
  there.
- **SETTLEa:** "the small end's nonlinear settling without symmetry, the five-dimensional counterpart of Hintz's
  theorem, open in the field".

## What the edition proves

1. **The stability theorem itself.** Five-dimensional Schwarzschild-Tangherlini is nonlinearly stable. Inside the class
   (G = O(2) x O(2), the record's T^2 with both reflections) data near it settle to Tangherlini (cor:s27-rate). Without
   symmetry, data near it in Hintz's data class settle to a slowly rotating Myers-Perry hole (thm:iii-k-4-3). The proof
   is Hintz's proof for Kerr carried into spacetime dimension 5 and written out in full. **The step both rows call open
   in the field is proved, for data within delta of Tangherlini.**
2. **Its application to the formed hole.** After the shell the solution g_lambda carries no oscillation and lies within
   C lambda of the Tangherlini metric of the final mass (lem:vii-1-1). So for 0 < lambda <= lambda1:
   - (i) the data glued to exact Tangherlini far out settle to Tangherlini of mass m' with |m' - mu_end| < eps_m, at
     O(t*^(-2-eps));
   - (ii) every perturbation within delta in Hintz's class settles to Myers-Perry (thm:settling-precise).
   The hypotheses match the record's: mu0 >= sqrt(72) l5^2 holds at every seed the record uses (60.9 to 917.2 l5^2,
   against 8.49 l5^2).
3. **How far it reaches.** lambda1 and delta are positive by the proof, and their values are not determined
   (rem:ec-not-evaluated). The proof's own formulas bound them from above:

       lambda1 < delta <= 2^(-(32d+9)),     log10 delta < -(59/196)(32d + 9),

   where d is the Nash-Moser loss (prop:ec-delta-cap).
   - d >= 1, so lambda1 < 2^(-41) = 4.5e-13 whatever else holds.
   - On the proved set with gamma_C >= 10^6, log10 delta < -3.052 gamma_C^2, below -3e12 (cor:ec-lb-delta).
   - At the computational point, log10 delta < -1.351e21.
   - Lengths are measured with mu0 of order 1 (the edition's numerical point has mu0 = 1, l5 = 1/10), so lambda1 is
     to be read against lambda/sqrt(mu0).

   *[Item 629, on M's approval (M-CARRY-628): the reach restated. The N1* session (on main) certifies the bound the
   proof's formulas can deliver: with d >= 7.959e15 (LOSS-D LD16, every admissible weight), log10 delta < -7.666629e16
   and lambda1 < delta (`n1star/checks/deltacap5.py` P2, re-run here at 629; `n1star/CONSTANTS5.md`), and at the
   counted weights d >= 8.4e15 gives log10 delta < -8.098659e16 (`dweights5.py` W3). The record's wavelengths lie
   about 1e17 orders of magnitude above, not "more than 11"; 4.5e-13 stands as a weaker true bound. The settling of
   g_lambda's own data, whose half-order tail (ii)'s class excludes (`n1star/SETTLE-GLAM5.md`), is the edition's
   Theorem 44.1, in a class wider by half-integer orders, with no gluing and no exceptional set
   (paper/reader/PAPER.md:1197-1202). No status moves.]*

## What follows for the register

- **The theorem is no longer open in the field.** The phrase "open in the field" in both rows is stale.
- **It does not reach the record's wavelengths.** The record computes settling at lam/sqrt(mu0) = 0.1, and its
  physical wavelength lam_P = 5.949 l5 lies at lam/sqrt(mu0) = 0.20 to 0.76 on the least seeds (derived_go D1).
  Every lambda1 the proof can deliver is below 4.5e-13, more than 11 orders of magnitude lower, and on the proved set
  below 10^(-3e12). So the edition does not prove that the hole the record forms settles, at the computed wavelength
  or at the physical one.
- **Proposed.** SETTLEs and SETTLEa stay COMPUTED-THEORIZED. Their theorized step narrows from a theorem open in the
  field to a reach: the stability threshold covering the record's wavelengths. That is a quantitative gap of the same
  kind as SOURCE's step at the physical wavelength. The edition's theorem would be cited as the proved part of each
  row. This is M's decision, and no row has been changed.
