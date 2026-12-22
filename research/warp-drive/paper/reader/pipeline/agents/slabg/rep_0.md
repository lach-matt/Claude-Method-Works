# SLAB-G: the τ-slab machinery of work package G, built on stub letters

Builder SLAB-G, 2026-12-06, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Scope: work package G of SCOPE-R (`S/reader/reports/SCOPE-R.md`, md5 3b66c0ee), that is, the face
integrals S_F, S_M, 𝔯, ε and ε_M on τ-slabs, with the options fixed per slab and interval arithmetic per cell. It is built
now with stub letters so that it is ready when the proved letters arrive. S is the session scratchpad; everything lives in
`S/slabg/` (§7). No repository file was edited. PREFLIGHT.md did not exist at any check.

Inputs read: `chapters/87-ten-l5.md` (md5 6a21e38a, level four, index ℵ); the evaluator `S/comb27/levelM_dz.py` (md5
38c26247, read only) and its record `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (md5 957e33e6, 78a135c4,
cd280b4c, 69c73bb4 for (1, D_A), (2, D_A), (1, D*), (2, D*)); rig5w's `phi.py` and `ball.py` (copied); PORT-B's boxes
(§6).

## Summary

1. **Transcription (§1).** The five integrals and every factor of S_M and 𝔯_M are written out with their lines and
   classified as letter, coupling, rate or letter-free.
   - **lem:tl5-hfomega-mixed requires** only that each option be assigned on a Borel set. Its bounds hold for every option
     at every t, and admissibility enters only the comparison with Π.
   - **lem:tl5-hflambda-mixed adds** admissibility in products, again only for the comparison. A choice fixed per slab
     satisfies both.
   - 𝔲_M is not an option: the text asks it to be continuous, which a per-slab value is not. It is reached as a limit
     (§6, item 5).
2. **Machinery (§2).** The τ-slab incidence of cells is exact (Fractions). Per-slab maxima are refined by branch and bound,
   and every operation is rounded outward. The weight e^(φ/2) is factored out of the brackets and integrated exactly per
   slab. The options are fixed per slab by the least refined upper bound, with ∘ winning ties. Every letter, coupling and
   rate enters through one provider interface. The FLOAT stub interpolates the evaluator's arrays. A Ball provider (the
   RIG-FAST layer) is taken without any change to the machinery.
3. **Selftests (§3).** 51 checks pass: closed forms at two u*, and negative controls that the code must and does reject
   (κ′ of the wrong sign, e^(−φ/2), an incidence shifted by a slab, halved line heights, a leaf maximised before the
   bracket is formed). The two incidence controls are each set beside their correct twin.
4. **Validation (§4), S_F and S_M in all four cases.**
   - The dump reproduces the record exactly (E′ = E).
   - **Every slab sum lies above the text's τ-integral of the stub**, by 0.0017 to 0.050 decades, against a quadrature
     error of at most 9·10⁻⁵.
   - **Where the text's integral is larger than the record, the slab sum is at or above the record.** That covers S_F
     and S_M at (1, D_A), and S_F at (2, D_A); the bound lies 0.024 to 0.077 above the record there.
   - Elsewhere the text's integral is the smaller and the slab sum may lie below the record, and does: S_M at (2, D_A),
     and 7 of the 8 leaves in D*.
   - The differences, by size and side:
     - (i) The evaluator sums separately maximised terms where the text maximises the sum. The text is smaller, by up to
       0.036 decades on S_M.
     - (ii) The text's face is slanted and stops at τ₂ = v*. With the evaluator's weight the text is smaller, by up to
       0.75 decades on S_F in D*. The strip the evaluator's grid omits in D_A goes the other way, by up to +0.034.
     - (iii) The text's φ(τ₁, τ₂) is larger than the evaluator's φ(u, v), by 0.07 to 0.09 decades in D_A and 0.29 to
       0.73 in D*. On S_F it nearly cancels (ii) in D*.
     - (iv) The slab slack.
   - **In D* the record's leaves overstate the text's integrals of the same stub**, by up to 0.06 decades on S_F and 0.18
     on S_M.
5. **Costs and slack (§5).**
   - S_F costs seconds: K = 800 runs in at most 91 s with a slack at or below 0.005 decades.
   - S_M is the cost: K = 200 takes 14 to 20 minutes for a slack at or below 0.015.
   - Equal-mass slabs are the largest lever. In D* uniform slabs leave 0.14 to 0.19 on Σ₁ even at K = 200.
6. **Found and fixed on the way.** The stub's first cell enclosure took each point function over the whole leaf, which
   cost 3 % on the S_M option brackets. The first quadrature was too coarse for D*'s steep end: it was 0.073 decades high
   and showed a negative slack that was not the bound's. A selection on unrefined bounds missed the best 𝔜₂ option.
7. **Left (§6).**
   - Providers of the proved letters, couplings and rates. PORT-B's |D̂∂_γ| and ϰ₀ boxes are the first source, and
     mapping their coordinates is the remaining work.
   - **𝔯, ε and ε_M are built and selftested** (ε's S-norms against closed forms) **but not validated against the
     evaluator.** The brief put S_F and S_M first, and their validation took the time. The patched evaluator and the
     scripts for it are ready (§6, item 7).
