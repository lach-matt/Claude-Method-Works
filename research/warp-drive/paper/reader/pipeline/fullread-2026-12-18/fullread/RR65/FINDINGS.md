# RR65: Appendix B, Section B.9 (tables for the approximant on the data cone at 10 l5)

## Header

- Unit: RR65, printed Appendix B, file `96-tables.md` lines 4209-4868 (Section B.9, all six subsections: the
  twenty-decimal constants, B.9.1 and B.9.2 the coefficients C_(ij), B.9.3 the jumps, B.9.4 and B.9.5 the node values,
  B.9.6 the ellipse constants).
- Files and md5s (read at start, unchanged at end):
  - `chapters/96-tables.md` 9aeb0804a5326c45e0c79189df629544, lines 4180-4879 read (unit 4209-4868 in full, in order).
  - `chapters/87-ten-l5.md` 102eaeba528380ac7603eeddbef2c08b, lines 60-560 read (Section 57.2: eq:cone-v,
    eq:cone-data, eq:cone-w, def:cone-approximant, prop:cone-residual, eq:cone-g, lem:cone-structure,
    lem:cone-ellipse, lem:cone-nodes, (I1)-(I2), lem:cone-residual-bound, cor:cone-compare), for the definitions and
    every use of the tables.
  - `PAPER.md` c20dcebef59a146fb1bcb7bf357dbc70, grepped only (for "B.9" and the quoted numbers).
- Start 2026-12-18 07:34:26 UTC; end 2026-12-18 07:41 UTC.
- Computation (all scripts in `checks/`, run with python3 = 3.13, python-flint 0.9.0 arb balls at 200-300 bits, exact
  `fractions.Fraction` for the coefficients; nothing from the repository's programs used):
  - `parse_tables.py`: parses B.9.1/B.9.2 into exact rationals; checks row labels, entry counts and that every entry
    has ten significant digits.
  - `preamble.py`: encloses r_s, r_e (roots of v = 1/2, 7/2 of eq:cone-v) by sign changes of v in arb; checks the
    twenty-decimal r_s, r_e, c, ℓ and the ten-decimal nodes of B.9.4/B.9.5.
  - `jumps_constants.py`: recomputes all 116 δ^s_j, δ^e_j of B.9.3 and their sums, and the B.9.6 sums
    Σ|C_ij|ϱ^i, Σ|a_j|, Σ|b_j|, and R̄ of lem:cone-ellipse (iv).
  - `nodes.py`: recomputes G = G₁ + F of eq:cone-g at all 41 × 31 and 65 × 31 nodes from the printed coefficients
    and the definitions of eq:cone-v, eq:cone-data, eq:cone-w and def:cone-approximant, with T_i″ by the three-term
    recurrence (not the closed form of lem:cone-nodes) and R_app = S + a + b(r − r_s) directly (not through D_k);
    checks each ε_k, ε_*, the checkpoints, the maxima and margins that lem:cone-nodes quotes.
  - `uses.py`: the arithmetic of every Chapter 57 statement that quotes a number of B.9 (R̄, (I1), ℰ̄, K, (b), (c),
    the precision paragraph of lem:cone-nodes, the Φ′ bound, cor:cone-compare).
  - `offgrid.py`: orientation only (not evidence): G at 400 random points per seed, and R_app(r_s) = r_s,
    ∂_rR_app(r_s) = 1.

## Counts

M: 0. m: 0. n: 0.

## Findings

None. Every entry of the unit that can be recomputed was recomputed (100 per cent, no sampling), and every number the
chapters quote from B.9 matches the table and is used within what it states.

What was checked, entry by entry:

1. Preamble (4216-4220). The four twenty-decimal numbers are the correct roundings of r_s, r_e, c = (r_s + r_e)/2 and
   ℓ = (r_e − r_s)/2; their errors are 3.03 × 10⁻²¹, 2.91 × 10⁻²¹, 2.03 × 10⁻²¹ and 4.94 × 10⁻²¹, so the claim of
   87-ten-l5.md:334 (ℓ to within 5 × 10⁻²¹, r_k to within 10⁻²⁰) holds. 87-ten-l5.md:132 (r_s = 10.2475603901…,
   r_e = 11.7350863591…) agrees.
2. B.9.1 and B.9.2 (4222-4764). 205 and 325 rows with exactly the labels (i, 0), (i, 6), …, (i, 24), i = 0..40 and
   0..64; six entries per row and five in row (i, 24); 1,189 = 41 × 29 and 1,885 = 65 × 29 entries
   (87-ten-l5.md:231-232), each with exactly ten significant digits, none zero. As the tables define S, their content
   is checked through the derived tables: items 3-5 reproduce every derived entry from them.
3. B.9.3 (4766-4795). All 4 × 29 numbers δ^s_j, δ^e_j are the correct four-significant-digit roundings of the
   definitions (which agree with prop:cone-residual (c), 87-ten-l5.md:419). The sums are
   Σ|δ^s| = 2.5496 × 10⁻⁸, Σ|δ^e| = 2.7181 × 10⁻⁸ (first seed), 6.8394 × 10⁻⁸ and 7.2883 × 10⁻⁸ (second), below the
   printed 2.56, 2.72, 6.85, 7.29 × 10⁻⁸; and the printed moduli plus 29 half-units of the fourth digit give
   2.5501, 2.7186, 6.8412 and 7.28983 × 10⁻⁸, so the sentence at 4770-4771 holds for all four (the tightest by
   1.7 × 10⁻¹²). These bounds are at most the 3.6 × 10⁻⁸ and 8.5 × 10⁻⁸ of prop:cone-residual (c).
4. B.9.4 and B.9.5 (4797-4859). Every node r_k is correctly rounded to ten decimals. Every ε_k (41 + 65 rows) is
   exactly max_l |G(r_k, x_l)| rounded up to two significant digits, decided rigorously (ball radii below 10⁻¹⁹).
   ε_* = 1.5e−08 and 7.4e−08. All four checkpoints agree to every printed digit: (0, 3) G = 1.44380269772e−08;
   (17, 30) G₁ = −3.00017527872e−02, F = 3.00017527718e−02, G = −1.54109e−11; (64, 30) G = −7.36113438699e−08;
   (32, 30) G₁ = −1.49032780907e−02, F = 1.49032780366e−02, G = −5.40687e−11. (17, 30) and (32, 30) are where |G₁|
   and |F| are largest over the nodes, as 87-ten-l5.md:356 says, and those maxima are below the 3.1 × 10⁻² and
   1.5 × 10⁻² of 87-ten-l5.md:328-329.
5. B.9.6 (4861-4867). Σ|C_ij|ϱ^i = 13.0877704 and 12.1209483, Σ|a_j| = 1.8275 × 10⁻⁹ and 4.0259 × 10⁻⁹,
   Σ|b_j| = 9.4644 × 10⁻¹¹ and 3.4139 × 10⁻¹¹; each printed value is its rounding up. With these, the formula of
   lem:cone-ellipse (iv) gives 13.08777 and 12.12095, below R̄ = 13.089 and 12.122 (87-ten-l5.md:299), and even the
   printed rounded-up sums give 13.088000002 and 12.121000004.

## The hardest steps checked and found right

- The two smallest margins ε_k − max_l |G(r_k, x_l)| on which lem:cone-nodes rests (87-ten-l5.md:353-354): 1.3185 ×
  10⁻¹⁴ at k = 19 (first seed) and 1.6555 × 10⁻¹⁴ at k = 32 (second), each the smallest of its seed, so "exceeds
  1.3 × 10⁻¹⁴" and "exceeds 1.6 × 10⁻¹⁴" hold and the next margins (1.08 × 10⁻¹³, 2.40 × 10⁻¹⁴) are larger.
- The largest node values (87-ten-l5.md:349-351): 1.4438027 × 10⁻⁸ at (0, 3) and 7.3611344 × 10⁻⁸ at (64, 30), both
  at end nodes; interior maxima 4.285 × 10⁻⁹ (k = 1) and 2.655 × 10⁻⁸ (k = 63), below the quoted 4.3 × 10⁻⁹ and
  2.7 × 10⁻⁸; margins 5.61 × 10⁻¹⁰ and 3.88 × 10⁻¹⁰.
- The interpolation terms of lem:cone-residual-bound that use ε_*: 4(192.3)2^(−40) = 6.9958 × 10⁻¹⁰ ≤ 7.0 × 10⁻¹⁰
  and 8(7.878)(2/3)^64 = 3.3858 × 10⁻¹⁰ ≤ 3.4 × 10⁻¹⁰ (both tight); ℰ̄ = 1.6349 × 10⁻⁷ and 8.6506 × 10⁻⁷ from the
  printed ε_*; then K, 0.0722ℰ̄, Δ and 2ℓ(ℰ̄ + W̄Δ) of prop:cone-residual and cor:cone-compare, all as stated.
- The identification of the tables with the definitions: the jump formulas use T_i″(±1) = (±1)^i i²(i² − 1)/3 and
  a_j, b_j use T_i(−1) = (−1)^i, T_i′(−1) = (−1)^(i−1) i², all verified; the λ of each seed (1 and 1/√10) and the
  orientation i ↔ t, j ↔ x are confirmed by the node values reproducing to twelve digits, which they would not under
  any other reading.
- Orientation only: at 400 random off-grid points per seed the sampled |G| is at most 8.0 × 10⁻⁹ and 2.4 × 10⁻⁹,
  well under ℰ̄, and R_app(r_s, x) = r_s, ∂_rR_app(r_s, x) = 1 to 10⁻³⁴.

Lines not reached: none.
