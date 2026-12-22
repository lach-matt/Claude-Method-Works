<!-- Saved by the coordinator from the referee's hand-back; the referee's own write of this file was refused. -->

Unit RR55, Ch 57.
- 87-ten-l5.md (102eaeba528380ac7603eeddbef2c08b), lines 1–2000.
- 96-tables.md (9aeb0804a5326c45e0c79189df629544), lines 4209–4230, 4430–4440 and 4760–4868, read only to check the quoted numbers.
- 95-standard-results.md (8060f7c5ec3f4d858cfd4281fd01d3e2), the cited statements only.

Start Sun Dec 13 08:03:48 UTC 2026; end 08:23:40 UTC.

All checks pass.
- **python-flint arb:** 101 constant checks.
- **sympy with mpmath at 40 digits:**
  - The closed form of the residual, lem:tl5-connection and lem:tl5-ricci3 agree with the directly computed Ricci tensor to about 1e-40.
  - eq:tl5-cip-ricci and eq:tl5-cip-connection hold for a general double-null metric; the Raychaudhuri, shift and θ_leaf identities hold.
  - Every cone node was recomputed from the printed C_ij: all ε_k, margins, maxima, checkpoints, R̄ and jump sums agree.

RR55-n1 (n), 87-ten-l5.md:355. Text: "that is, with G₁ and F to about fourteen significant digits". e is an absolute error, and max|G₁| = 0.0300 (cone_nodes.py), so this is about 13 significant digits at most and fewer at small values. The stated requirement e = 3e-15 is right and is met. Repair: "…fourteen significant digits" → "…fourteen decimals".

Hardest steps found right:
- lem:cone-raychaudhuri with the shift term
- lem:cone-nodes precision
- the use of (I1)/(I2) within thm:std-chebyshev
- lem:tl5-seed
- lem:tl5-section
- the certificate counts
- sec:tl5-cip: uniqueness via CBCM/BGP with smooth coefficients, and existence via CTG23/Rendall on smooth stages
- the C³ staged gluing

Lines not reached: none.
