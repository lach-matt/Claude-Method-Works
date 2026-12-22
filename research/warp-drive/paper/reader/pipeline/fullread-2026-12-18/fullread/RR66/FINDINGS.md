# RR66: findings

**Unit.** RR66, Appendix B. These are the residual tables: their preamble, the constants of the fields, and the box
worked by hand.

**Files read**
- `chapters/96-tables.md`, md5 9aeb0804a5326c45e0c79189df629544.
  - Unit lines 4869-4883, 12360-12473 and 16116-16584, read in full.
  - Outside the unit, read only as the checks needed:
    - the coefficient tables, lines 4884-12359, parsed in full;
    - the headers and rows of sec:tab-d-points (12474-13688) and sec:tab-d-boxes (13689-16115) used for comparison.
- `chapters/87-ten-l5.md`, md5 102eaeba528380ac7603eeddbef2c08b, lines 740-1160. These hold sec:tl5-residuals to
  rem:tl5-how-checked, including def:tl5-approximants, lem:tl5-centre, lem:tl5-field-box, def:tl5-jets,
  lem:tl5-jet-enclosure, sec:tl5-formula, eq:tl5-certificate and the three propositions.
- `STYLE.md`, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- `PAPER.md`, md5 c20dcebef59a146fb1bcb7bf357dbc70. Searched with grep only, to resolve the references.

**Times.** Start 07:35:41 UTC. End 08:08:24 UTC (Fri 18 Dec 2026, `date -u`).

**Tools.** Python 3.13.18:
- `fractions` for exact rational work;
- numpy 2.5.3 object arrays of Python integers for the exact Chebyshev derivative arrays;
- mpmath 1.3.0 `iv` at 200 bits for outward-rounded endpoint interval arithmetic, which is "the rules";
- sympy 1.14.0 for an independent Christoffel/Ricci computation.

No program of the paper's pipeline was used. Every script is in `checks/`.

**What was checked by computation.** Everything below was rebuilt from the printed coefficients (lines 4884-12359).

- **parse.py**
  - parses all ten coefficient tables;
  - reproduces the line counts the preamble prints (3,411 and 4,048);
  - parses the constants at 12360-12473.
- **check_lambda.py**
  - all Θ_n^(a) by the definition and by the closed form;
  - all 1,160 constants Λ^F_γ (two kinds, five fields, 116 each, 2 ≤ |γ| ≤ 7) as (Σ|C̃| + ε₀Θ_γ)/γ!, exactly, then
    rounded upward to four digits. The result is **1,160 of 1,160 equal to the print**.
  - Part (b) of the worked box (16237-16292) is identical to the first-kind block of sec:tab-d-constants.
- **check_centre.py**
  - Part (a): all 420 J^F_γ(c), |γ| ≤ 6, at c = (−63/128, −1/128, 1/256), as exact centre values ± r_γ(c). **All 420 lie
    inside the printed v ± r.**
  - Part (c): all 280 enlargements of lem:tl5-field-box (|γ| ≤ 5) computed exactly and rounded upward to two digits.
    **280 of 280 equal the print.**
- **box.py**
  - The whole formula of sec:tl5-formula in its stated order of evaluation (chart, fields, ℓ, S, P, Q, ζ, A, B, b, the
    frame quantities, Ric[g3], M_ψ, N, the eight f_ab), as jets of order 3 with the rules of def:tl5-jets, at c and
    on 𝔟.
  - The two readings of e^a (outer and inner factor) agree to 1e−10 relative.
  - κ_ab(𝔟) by the rules: ll 2.9792e−4, ln 5.79e−5, nn 2.160e−4, lx 8.38e−5, nx 4.21e−5, xx 5.90e−5, 11 5.65e−5,
    22 6.04e−5.
- **compare.py**
  - Part (d): 33 quantities and 990 entries. **Every printed interval contains the rules' interval**, and the printed
    order is a valid order of evaluation.
  - Part (e): no printed number is below the rules. The printed/rules ratio is at most 1.061, within the 7 % stated.
    κ(𝔟) is attained by f_ll.
- **ricci_direct.py** and **closed_form_point.py**
  - A direct Christoffel/Ricci computation of the metric agrees with the closed form of the components to 1e−55
    relative at c, at (−23/24, 23/24, −21/32) and at (1/3, −2/5, 27/32).
  - The off-frame components vanish.
  - At c the direct values lie inside the rules' intervals.
- **box_kappa.py**
  - The rules' κ against the printed integers of sec:tab-d-boxes for 28 boxes of the first kind:
    - the worked box (0,31,0): 297.92 by the rules, 299 printed;
    - its neighbours: 293/293, 291/291 and 290/290;
    - boxes where f_nn dominates: excess 4-9, within "up to ten units".
  - The least R on a box is 1.8078, above 1.807.
- **spot.py** and **spot_boxes.py**
  - 15 points of G of both kinds: each printed v is the smallest admissible, including 242 and 373.
  - Second-kind boxes in Π₁ and Π₄, including the table maxima 61 and 174: each printed integer is the smallest.
- **check_e_sums.py**
  - The sums of part (e), formed exactly from the printed four-digit maxima (finding n2).
- **n1_rounding.py**
  - The share of the width of the printed intervals at c that is the rounding of the midpoint (finding n1).

**Counts by grade.** M 0, m 0, n 2.

## Findings

### RR66-n1 (n)

**Where.** 96-tables.md:4880-4882.

**Text.**
> the printed intervals can be wider, and the printed numbers larger by up to 7 %, than those the rules give, because
> these are formed with the product rule for intervals written as midpoint and radius,

**What is wrong.** The sentence gives the midpoint-radius product as the reason the printed intervals of part (d) are
wider than the rules'. At c, most of the extra width is something else: the midpoint is printed to eight digits, so the
radius has to cover the rounding.

**Evidence** (`checks/n1_rounding.py`):
- 320 entries at c have r > 0. In 130 of them the printed radius is more than 1.07 times the rules' radius.
- In 105 of those 130, the rounding of the midpoint alone accounts for the excess. Once it is included, no printed
  radius at c exceeds 1.09 times the smallest radius that contains the rules' interval.
- The extreme case is "R at c: 2.7130865 ± 4.1e−8" (line 16330). The rules' radius is 1.2e−15. The printed midpoint is
  4.02e−8 from the rules' midpoint, so 4.1e−8 is almost entirely rounding.

The statement is true as far as it goes (every interval contains the rules' interval), but it misleads a reader who
compares widths.

**Repair** (local, in patches.json):
- old: `these are formed with the product rule for intervals written as midpoint and radius,`
- new: `these are rounded and are formed with the product rule for intervals written as midpoint and radius,`

### RR66-n2 (n)

**Where.** 96-tables.md:16566, 16572 and 16581, under the claim at 16555-16556.

**Text.** The claim at 16555-16556:
> *(e) The eight components.* For each ab: upper bounds, to four significant digits, for max|J^ab_α(c)| (|α| ≤ 2) and
> for max|I^ab_α| (|α| = 3); then upper bounds for the two sums of [[eq:tl5-certificate]] and for κ_ab(𝔟).

and the three lines
> sums 2.51e−5 + 2.01e−4; κ_nn(𝔟) ≤ 2.26e−4
> sums 9.96e−6 + 3.39e−5; κ_nx(𝔟) ≤ 4.38e−5
> sums 2.27e−5 + 3.91e−5; κ_22(𝔟) ≤ 6.18e−5

**What is wrong.** Elsewhere in part (e), the printed sums and κ_ab are upward roundings of the values formed from the
printed maxima. At three places, the value formed exactly from the printed maxima (times h^α) exceeds the printed bound:
- f_nn, first sum: 2.510373e−5 > 2.51e−5.
- f_nx, total: 4.380552e−5 > 4.38e−5.
- f_22, second sum: 3.910035e−5 > 3.91e−5.

A reader who redoes the box by hand from the printed maxima cannot reach these three bounds.

The printed numbers are still true bounds. The rules give 2.5094e−5, 4.2145e−5 and 3.775e−5, so κ(𝔟) ≤ 2.99e−4 and
every conclusion stand. The other five components close (`checks/check_e_sums.py`).

**Repair** (local, in patches.json as RR66-n2a/b/c). Raise the last digit so that each bound holds against the printed
maxima:
- `sums 2.51e−5 + 2.01e−4; κ_nn(𝔟) ≤ 2.26e−4` → `sums 2.52e−5 + 2.01e−4; κ_nn(𝔟) ≤ 2.26e−4`
- `sums 9.96e−6 + 3.39e−5; κ_nx(𝔟) ≤ 4.38e−5` → `sums 9.96e−6 + 3.39e−5; κ_nx(𝔟) ≤ 4.39e−5`
- `sums 2.27e−5 + 3.91e−5; κ_22(𝔟) ≤ 6.18e−5` → `sums 2.27e−5 + 3.92e−5; κ_22(𝔟) ≤ 6.18e−5`

After this repair the totals 2.2558e−4 ≤ 2.26e−4 and 6.1765e−5 ≤ 6.18e−5 still hold against the printed maxima.

## Hardest steps checked and found right

1. **The constants of the fields** (12360-12473): all 1,160 Λ^F_γ, recomputed exactly from the coefficients with
   Θ_γ = Θ₂₄^(γ1) Θ₃₀^(γ2) Θ₁₅^(γ3) and the 1/γ! of lem:tl5-centre. All are rounded upward to four digits, as stated.
   The definitions in the preamble and the table header agree with def:tl5-approximants and lem:tl5-centre (the
   chart, C̃ = z × 10⁻¹⁸, ε₀ = 5 × 10⁻¹⁹, the vectors 𝟙^(a)_n, the radius r_γ(c)).
2. **Part (a)**: 420 centre intervals contain the exact centre values ± r_γ(c), with the smallest slack 1.2e−4 of
   the radius.
3. **Part (c)**: all 280 enlargements of lem:tl5-field-box are equal to the exact value rounded upward to two digits.
4. **Parts (d) and (e)**: the full jet evaluation of sec:tl5-formula in the order fixed there, with the jet functions
   1/a, √a and e^a of def:tl5-jets, reproduces every printed interval by containment. κ_ll = 2.979e−4 by the rules is
   below the printed 2.99e−4 and is the largest of the eight.
5. **The closed form** of the components is confirmed by an independent symbolic Christoffel/Ricci computation of the
   metric at three points, to 1e−55.
6. **The box 𝔟 = [−1/2, −31/64] × [−1/64, 0] × [0, 1/128]** is box (0,31,0) of the 32,768, and its centre and
   half-widths are right. It is the box of largest κ: 297.92 by the rules, against at most 293 for every other
   printed entry. The printed 299 is within the "up to ten units" the preamble allows on the first kind.
7. The preamble's claims about the companion tables hold on every sample checked:
   - "smallest" on the points and on the second-kind boxes;
   - "up to ten units" on the first-kind boxes, with excess 0-9 seen;
   - "up to 7 %" in part (e), at most 6.07 % seen;
   - R > 1.807 on boxes.
8. Every cross-reference in the unit resolves to the intended object (B.10, B.10.2, B.10.5, Def 57.25, Def 57.35,
   Lemmas 57.33, 57.34 and 57.36, Props 57.39-57.41, eqs 57.15 and 57.23-57.25, eq 57.29).

Lines of the unit not reached: none.
