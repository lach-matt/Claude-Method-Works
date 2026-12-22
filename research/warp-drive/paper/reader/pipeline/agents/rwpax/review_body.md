## Verdict

**CONFIRMED WITH THE FIXED COPY AND FIXED CODE.**

- **Fixed copy:** R/WP-AX.fixed.md, md5 ⟦FIXMD5⟧, made from the repository's ea7b691c. Every change is marked [R-WP-AX].
- **Fixed code** (R/code_fix/):
  - `axcheck.py`, md5 d551c32c7fd8b585565c04981f3aa7d2: checks every quantity on its own inputs instead of skipping a
    whole cell when any input is +∞ (M1). Use it on p1A in either branch.
  - `axmod.py`, md5 65a3c9afbe92d85800230cae5af4cf8c: adds cpfmod2's md5 fb70b41c to `_accepted()` and drops the term
    ℋ′_m·𝒜^Ξ_00 (exactly 0) from the recursion (n2). Needed only if cpfmod2 replaces cpfmod on p1A; with cpfmod
    58dc59e4 the builder's 995444fe runs as it is.
  - `axmem.py` is the builder's, unchanged (5c565352), beside either.
  Rerun: the selftest's rec and outward on the fixed module, the s1x2 (cpfmod2), tB2 and s2 store tests, and axself's
  six store controls with the fixed checker; all pass, every control caught (§3, items 7 and 9).

The quantities are the text's, and P-AX1 to P-AX7 hold against the code; I rebuilt the recursion for N = 4 and the
scalar-form argument and read every rounding. The float is independent of the enclosure code, and every containment I
reran holds; one of WP-AX's width figures and one of its stub ratios reproduce to every printed digit. The module refuses
at import what it says it refuses, writes atomically, resumes, and is safe on the store under every wpd.py named for p1A
(1477e3e6, c0bb1c5a, and WP-GF's 15288c29 and 042da6c7). It reads cpfmod2's sidecars once fb70b41c is accepted.

One finding is graded M: the checker skips every check of a cell when any of its twelve inputs is +∞. That is every cell
where cplmod or cpfmod failed (both write +∞ there by design), and with cpfmod2 at IMAX = 0 every interior cell; the
module's finite values at those cells reach the leaves through the meet unchecked. A halved ℳ^ℵ planted at an interior
cell and carried into its eight leaves, below their own ℳ_0, passes the builder's checker (M1). The module itself is
right at those cells. The m findings: the §4 precision factors are taken at one or two nodes and are not upper
estimates even for their own cell (measured: the level-0 rise at (1, D_A) is 0.016 with the W cell's own maximum and
0.106 decades with the largest factor across x, against the report's 0.0075–0.027; and level 1 ⟦XSL1SHORT⟧) (m1);
the placement and the command lines are those of before R-WP-CPF's review (m2); every cost uses cpfmod at MMAX = 2,
so a refined cell costs about 3.3 times the report's figure (m3); the per-chunk refusals come after addq has
registered the name (m4); and the input module's status is stale (m5). The n findings are a wrong md5, a claim about
ℋ′_2, two selftest gaps, and a lost line break.

**Where ax goes on p1A, in one line.** Last of the post-passes: after the ℱ addq (cpfmod at MMAX = 3, or cpfmod2) and
its cpfcheck, that is after WP-L4's install and after its L4/CF workers have exited, and before step 7's verify and
finish; alone, one pass of a few CPU-seconds, then the fixed axcheck and verify. The command lines are in §2.

