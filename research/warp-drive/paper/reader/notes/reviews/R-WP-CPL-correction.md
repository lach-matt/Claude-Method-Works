# R-WP-CPL: a correction recorded beside the review (2026-12-12)

Recorded by the coordinator from WP-Z's report (notes/reports/WP-Z.md) and its reader's review
(notes/reviews/R-WP-Z.md, CONFIRMED WITH THE FIXED COPY). R-WP-CPL's review and WP-CPL's report are records and stay as
they are; this note says which of their sentences are wrong and what holds instead.

## The sentences

- notes/reviews/R-WP-CPL.md 128–129: "The evaluator's z̲ is read from ref/final3_s<seed>.json (cpl.py 558–569: z̲ =
  exp(−e_o log R − l_u u − 10 l_u + k_o)). It depends on x through R."
- notes/reviews/R-WP-CPL.md 143 (finding M4, "Wider effect"): "The same weights are WPE's, so the ruling reaches WPE's
  own rates."
- notes/reports/WP-CPL.md 187: "The evaluator's weights depend on x through R, so they lie outside that definition".
- notes/reports/WP-CPL.md 548 (finding 2): "The evaluator's z̲ depends on x through R".

## What holds

- The float evaluation builds z and z̲ on the seed radius R_s(u, v) of lem:tl5-seed: G0's LP, which chose the six
  parameters (its objective and its search both on R_s), COMB27's evaluator, and every copy of it that WPE, WPE-K, WPF,
  WPP, WPH, W-DEC and W-L2 ran. WPE's dumps are independent of x to 3.9·10⁻¹⁶ and equal the seed weights to 8.9·10⁻¹⁶
  (measured by R-WP-Z).
- The x-dependent weights were the proved coupling module's own: cpl.py (39db23ad, and 6ed29f61 before it), its float
  check bfloat.py and lfcmp.py, PORT-B's four weight lines and their copies, and W-L2's wdzeta.py and wdingr.py. They
  differed from the evaluator's by up to 8.3 % in z and 34 % in z̲ at (1, D*).
- So "the evaluator's weights" in the four sentences should read "the coupling module's weights", and the author's
  ruling of 2026-12-12 does not reach WPE's rates: the rates, WPE-K's κ = κ′ = 1/100, V0, V0x, the records and WPH's
  pins stand.
- M4's measurement stands as a measurement of the module: the extra term b̂ ∂_x z̲ in the module's div 𝒵, at the sizes
  R-WP-CPL printed. With the weights on R_s the module's div 𝒵 equals the remark's formula (PROVED on cells down to
  2⁻²⁰).
- The coupling module for the jets pass is the fixed one: cplmod.py 2d86d7ddae457d524ffc2a8708bc6b09 (cpl.py a0a5a88b,
  seedr.py b97e2e71), not 2367c21d or 9b03fb52, and cplcheck is always given that md5.
