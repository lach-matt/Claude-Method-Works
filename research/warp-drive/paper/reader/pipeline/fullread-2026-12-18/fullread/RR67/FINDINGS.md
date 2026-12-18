# RR67: the residual tables (coefficients, values at the points of G, numbers of the boxes)

**Unit.** Appendix B, 96-tables.md, lines 4884–12359 (sec:tab-d-coefficients) and 12474–16115 (sec:tab-d-points,
sec:tab-d-boxes).

**Files read, with md5 at the start.**

- chapters/96-tables.md, md5 9aeb0804a5326c45e0c79189df629544. My unit's lines in full. Also read: the preamble
  4869–4883 and the constants 12360–12473, which belong to RR66. I parsed the constants to use them and to compare
  them with my own recomputation.
- chapters/87-ten-l5.md, md5 102eaeba528380ac7603eeddbef2c08b, lines 740–1158 (sec:tl5-residuals, the rules), 1–24,
  3640–3650.
- STYLE.md, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- PAPER.md, md5 c20dcebef59a146fb1bcb7bf357dbc70, grep only.

**Times.** Start 2026-12-18 07:36:59 UTC; end 08:03:22 UTC (the computations ran fast; nothing was left unread).

**What I checked by computation, and with what tools.** The rules of Chapter 57 are implemented from the text alone:

- the derivative map of lem:tl5-chebyshev;
- the vectors 𝟙, the numbers Θ and the constants Λ of lem:tl5-rounding and lem:tl5-centre;
- J^F_γ(c) of lem:tl5-centre;
- the field enclosures of lem:tl5-field-box;
- the jet arithmetic of def:tl5-jets, with the endpoint rules;
- eq:tl5-chain, eq:tl5-derivatives, eq:tl5-frame-derivatives and eq:tl5-components, in the order fixed in
  sec:tl5-formula;
- κ of def:tl5-certificate.

The tools were as follows:

- **Integer and exact work.** Derivative coefficient arrays, Σ|C̃^(F,γ)| and the Λ roundings use Python integers and
  Fractions.
- **Polynomial values.** F̃_γ(c) and r_γ(c) use python-flint arb balls at 200 bits, through three matrix contractions.
- **Interval and jet arithmetic.** Float64 interval endpoints, rounded outward by `nextafter` after every operation;
  exp and pow are widened by 4 ulps.
- **Independent check of meaning.** Ricci from the metric eq:tl5-metric by the coordinate formula, in sympy and mpmath
  at 50 digits.

Scripts are in checks/. Run them from this directory in this order:

1. parse_tables.py
2. lambda_check.py
3. points.py, then points_compare.py
4. boxes.py (regions star, 1, 2, 3, 4), then boxes_summary.py
5. ricci_direct.py, true_range.py, box_vs_points.py, probe_components.py, point_probe.py, variants.py

Coverage: every point of G for both kinds (32,256 entries), every box of both kinds (32,768 + 4,736), all 576 widths,
the five f_ll intervals, and all 1,160 constants Λ.

## Counts

M 0, m 1, n 0.

## Findings

**RR67-m1 (m).** 96-tables.md:13153. This is the second-kind table, row (p, q) = (3, 9); the entry is the last one,
r = 27.

Text as it stands:

    " 3  9:  15  15  15  15  15  16  17  17  18  19  23  26  28  25  24  17  12   4   4   4   4   4   4   4   3   3   3   3"

*What is wrong.* At the point (t_3, t_9, x_27) = (−17/24, −5/24, 1 − (d_0 + d_1)/2), the rules give a second-kind
interval for f_xx that does not lie in [−3 × 10⁻⁷, 3 × 10⁻⁷]. Those rules are def:tl5-jets, in the order of
sec:tl5-formula, with the intervals J^F_γ of lem:tl5-centre, and jets of order 0. The interval is

    [−3.0004426 × 10⁻⁷, −2.9688634 × 10⁻⁷].

So the printed 3 is not a bound for the eight intervals at that point. The smallest integer with the property is 4.
This contradicts two statements:

- the table's object, at lines 12476–12479: "lie in [−v·u, v·u]";
- the preamble, at lines 4874–4877: each printed bound is at least what the rules give, and at the points of G the
  printed integers are the smallest.

*Evidence.*

1. **The recomputation agrees everywhere else.** It reproduces every other one of the 32,256 entries exactly as the
   smallest integer. Elsewhere max|I|/u stays at least 1.6 × 10⁻⁵ (first kind) and 2.9 × 10⁻⁵ (second kind) away from
   an integer. It also reproduces all 576 widths exactly, for both kinds.
2. **The excess is far above rounding.** Here the excess is 4.4 × 10⁻⁴ u = 4.4 × 10⁻¹¹. That is 1.4 % of the width of
   the f_xx interval (3.16 × 10⁻⁹). Float rounding is about 10⁻¹⁶ relative.
3. **f_xx alone forces the entry.** The other seven intervals there lie within 2.99 × 10⁻⁷.
4. **Two other readings give the same.** Squares taken as ranges, and the 1/(2Ω²) terms of N(E,E) collected, both give
   3.000442 (checks/variants.py).

*The residual itself satisfies the bound.* The table's claim fails; the bound on the residual does not.

- f_xx of the printed approximant there, computed directly from the metric, is −2.984654 × 10⁻⁷ (checks/ricci_direct.py).
- Over all approximants of the kind, its first-order range is ±7.3 × 10⁻¹² (checks/true_range.py).
- So |f_xx| ≤ 3 × 10⁻⁷ does hold there for every approximant. What fails is the table's statement about the interval
  the rules give.

*No result is affected.* prop:tl5-points uses only the largest entries (242, 373) and the statement that every other
entry is at most 239 and 364. Since 4 ≤ 364, those still hold. I could not settle why the printed entry is one unit
below the rules.

*Repair (local, in patches.json).* Change the last entry of that line from 3 to 4:

    "…   4   3   3   3   3" -> "…   4   3   3   3   4"

## Hardest steps checked and found right

- **The constants.** All 1,160 printed Λ^F_γ (both kinds, five fields, 2 ≤ |γ| ≤ 7) equal the exact
  (Σ|C̃^(F,γ)| + ε₀Θ_γ)/γ! rounded upward to four significant digits. The Θ values of lem:tl5-rounding are right, and
  T_n^(a)(1) agrees with the derivative map.
- **The points.** All 16,128 points of G were recomputed for both kinds.
  - 32,255 of 32,256 entries are the smallest integers the rules give; the one exception is RR67-m1.
  - The largest entries are 242 at (0, 23, 10) and 373 at (0, 23, 6). The next largest are 239 and 364.
  - All 576 widths w_pq agree. The two kinds give the same integers; the maximum is 128 at (0, 23), from f_ll at r = 23.
  - The five f_ll intervals contain the recomputed ones. Their ends are the outward six-digit roundings of the
    recomputed ends, for example [−2.414239504, −2.414118368] × 10⁻³ at (0, 23, 10).
  - The "other seven" bounds (2.15e−4, 1.56e−4, 1.26e−4, 6.75e−5, 1.39e−6) are the upward three-digit roundings of
    2.14039e−4, 1.55932e−4, 1.25281e−4, 6.74743e−5 and 1.38301e−6.
  - The lower end of J^R_0 is smallest at (23, 0, 0), where it is 1.17213, and at (23, 0, 2), where it is 1.17218.
- **The boxes of the second kind.** All 4,736 boxes were recomputed with the full machinery: jets of order 3,
  lem:tl5-field-box with |γ| ≤ 5, J up to |γ| = 6 and Λ up to |γ| = 7.
  - Every printed integer equals the smallest the rules give. The closest approach of κ × 10⁶ to an integer is
    4.9 × 10⁻⁵.
  - The maxima are 61, 492, 489 and 174, at the places stated.
  - Reading the tables with t and σ exchanged, or with x reversed, does not reproduce them. So the stated orientation
    is confirmed.
- **The boxes of the first kind.** All 32,768 boxes of Π* were recomputed.
  - Printed minus smallest lies in [0, 10] for every box: 2,288 boxes at 0 and 140 at 10.
  - The largest printed entry is 299, at (0, 31, 0). The endpoint rule gives κ = 2.97923 × 10⁻⁴ there, that is 298.
  - With midpoint-radius products, the recomputation is within ±1 of every printed entry (14,560 at +1, 53 at −1, the
    rest equal). This supports the preamble's explanation of the excess.
- **lem:tl5-positive.** The lower ends of the R enclosures on the boxes are 1.80782 (Π*), 4.43218, 4.43195 and 4.43190
  (Π₁ to Π₃) and 2.54906 (Π₄), each above the stated 1.807, 4.431 and 2.549. Every reciprocal and square root formed
  in every evaluation had a positive constant term.
- **What the numbers mean.** At seven points of G (both kinds, near both axes and at the extreme points), f_ab of the
  printed approximant was computed directly from eq:tl5-metric. It lies inside all eight rule intervals. The frame
  products are −1, 1, 1, 1, and the components the text says vanish do vanish. On ten boxes, the rule intervals at 216
  points of each box stay below the printed box number.
- **Numbers quoted elsewhere.** The numbers Chapter 57 quotes from these tables match them: prop:tl5-points,
  prop:tl5-box-first, prop:tl5-boxes-second, lem:tl5-positive and the remark at 87-ten-l5.md:3647. The format counts
  also hold: 12,400 coefficients, 496 per block, table lengths 3,411 and 4,048 lines, and 576 lines per kind.

Not checkable here: that each C̃ is a fitted coefficient rounded to the nearest multiple of 10⁻¹⁸. That would need the
discrete solution, which the rules of independence exclude.

Observation, not a finding: on Π₂ to Π₄ (second kind) the box numbers exceed the rule intervals at points inside the
boxes by factors of about 18 to 27. The bounds are valid, but loose there.
