## 8. What is left

1. **The enclosures (WP-D).** These are the 43 upper and 6 lower enclosures per cell and leaf piece of §6, over a cover that
   reaches u*. Until they exist, every λ in this report is a stub reading, and none of them is a bound.
2. **R1 on WP-D's cells, then R2 on the same cells.** Both are built: `m/r1c.py` takes any provider, and the proved run is
   r1c with WP-D's provider in place of `stub.py`. R2's pass is by construction; what has to be measured is the φ the cell
   enclosures cost, run through the evaluator as in §5.6.
3. **The rates as Fractions for the proved run.** r1c writes the fitted rates as binary64 node values in the npz. R2 reads
   them as the exact Fractions of those floats, so what passes is exactly those rates. The proved run should keep them in
   that exact form, as `r1/rates_<case>.json` does for R1, and hand the same Fractions to φ (`phi.PLRate`). Nothing in the test depends on the LP's own accuracy: the certificate is computed afresh from the
   rates as given.
4. **The margin the LP asks for.** r1c asks for a factor of 1 + 10⁻⁶ above the ray points. This allowance absorbs:
   - the certificate's over-read (up to 3 × 10⁻⁷ measured);
   - the rounding of κ;
   - the LP's tolerance.

   It is not a margin against the enclosures, because the enclosures are already inside the LP's data. If WP-D's
   enclosures come per cell with a known float slack, the LP should carry that factor instead.
5. **Not done here:**
   - covers with adaptive refinement of the R1c cells; r1c refines uniformly, while `ratetest.cover` refines adaptively but
     only tests;
   - the R1m points checked off their lattice (`pipe3.sh` is written and was not run; R1c makes it unnecessary);
   - an R1c cover finer than depth 2. Depth 3 does not fit one job's 2.5 GB as a single LP (§7), and an adaptive R1c is not
     written;
   - the evaluator runs with R1c at depth 1 (only the φ effect is measured there) and with R1m;
   - ℱ_(0,ϰ) from jets, which is WP-D's (§2).
6. **Questions for the text, none blocking:**
   - lem:tl5-hfxi-rates states no margin (87:10518 says so), so a pass with λ ≤ 1 exactly suffices and R1c uses that;
   - the remark at 87:3888–3892 cannot shorten the test, because a_i is not monotone;
   - the evaluator's u-grid stops short of u* in D_A, which the text's D^κ does not, so the strip is WP-D's to enclose.
