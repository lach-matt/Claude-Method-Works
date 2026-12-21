# Testing audit, round 5, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 4, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `99254d5`, the head of #42 with the round 4
repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Dimensional homogeneity.** Fourier's principle, made a method by Buckingham: only quantities of one dimension
   can be compared. This tests the SI's 22 coherent derived units with special names, the seven base units,
   pairs across dimensions, and base-unit spellings.
2. **The Stefan–Boltzmann law, P = σT⁴, with σ = 1.** A quartic law in two coordinates. The box holds T from 0 to 5
   and P from 0 to 625, which is 3,756 cells with 6 lawful rows. This tests the automatic degree, a declared degree
   the rows cannot determine, and extrapolation.
3. **The Born rule's normalization, Σ pᵢ = 1.** The probabilities run in steps of 0.1, as decimals. Beside it is
   round 2's two-shell law, a² + b² ∈ {0.25, 1.69}, given in decimals, in tenths and as strings. JSON has one
   number type, and 0.1 + 0.2 is not 0.3 in binary floating point.
4. **Fermat's little theorem, a⁵ ≡ a (mod 5).** A congruence, tested over a from 0 to 14. The control is the
   quadratic residues, a² mod 5: a periodic law that is not a congruence of a linear form.
5. **The weak equivalence principle, η = 0.** It is tested against MICROSCOPE's final result through the
   measurement path. The result is η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ (Touboul et al., Phys.
   Rev. Lett. 129, 121102, 2022), with the errors combined in quadrature to 2.7 × 10⁻¹⁵. The claim record is a
   fixture added to a copy of the bibliography in memory.

## Findings

### R5-1 — Critical. Decimal coordinate values break the exact gate

- **The encoding.** A numeric coordinate keeps its declared values in the gate. A JSON decimal arrives as a binary
  float, and the gate reads it with `Fraction(v)`, which is the float's exact binary value. So 0.1 is
  3602879701896397/36028797018963968, and 0.3² + 0.4² ≠ 0.5².
- **The two shells.** In decimals, all 38 unanimous candidates violate the law, and the gate passes all 38: 38 wrong
  `true` answers. Examples are (−1.2, 0.0), (−0.5, 0.5) and (−0.4, 1.2). In tenths the polynomial gate refuses all
  38, and so it does with the values as strings, whose equally spaced ranks are an affine image of the values.
  (`e3_decimals`)
- **The normalization.** Only 24 of the 66 decimal triples sum to exactly 1 in binary. The affine span of the rows
  is then 3-dimensional, so the gate finds no relation at all. In tenths it prints `1*p1 + 1*p2 + 1*p3 = 10`. The
  convex hull still refuses all 95 unanimous candidates here, but only because the law is convex. (`e3_decimals`)
- **Why it is critical.** It reopens R2-1 for any law stated in decimals, which is how measured quantities are
  written. Nothing in the trace tells the reader that the relation was lost.

### R5-2 — Medium. Most named SI units cannot be stated

- **The coverage.** Of the SI's 22 coherent derived units with special names, the comparison accepts 3: Hz, Pa and
  J. A force in N, a power in W, a charge in C, a potential in V and a field in T cannot be stated at all, and
  neither can rad, sr, °C, Bq, Gy or Sv. All seven base units are accepted. (`e1_dimensions`)
- **The base spellings.** `kg m/s^2`, `J/s`, `A s` and `W/A` are refused too. That refusal is right: a base-unit
  spelling with no named unit to compare with has nothing to identify.
- **Compound units.** The cause is a fixed list of unit strings, and it reaches past the named units. Of 28 common
  derived quantities, 5 can be stated: torque, energy density, speed, acceleration and wavenumber. Most of the
  rest are refused:
  - area, volume, density and momentum;
  - Planck's J s, and the electric and magnetic field strengths;
  - molar mass, entropy, viscosity and the gravitational constant's m³/(kg s²). (`e1b_compound`)
- **Why it matters.** The program compares quantities for a physics calculator. Force, power, charge, potential,
  area and density are among the commonest quantities it would be asked to compare.

## What passed

- **Dimensional homogeneity.** Every pair across dimensions is refused with the conflict `unit`, never decided:
  - J against Pa, m against s, kg against m, K against J;
  - Hz against m⁻¹, m/s against m/s², 1 against m, A against mol.

  Pa against J/m³ is the one identity kept, by design. (`e1_dimensions`)
- **Fermat's little theorem.** All 20 unanimous violators are refused by the polynomial gate. Holding out each
  lawful row gives 15 `UNDECIDED`, and no `false`. (`e4_fermat`)
- **Stefan–Boltzmann.** (`e2_stefan`)
  - No candidate is unanimous under the automatic degree, under a declared degree of 2, or under one of 4, so no
    `true` can arise.
  - Every question is refused at the closure budget, and the refusal names `options.closure_pair_budget`. That is
    the round 4 repair at work.
  - With the budget raised as the refusal says, (2, 20) and (5, 600) are `UNDECIDED`, and the row (2, 16) is `true`
    by extensivity.
- **The measurement path.** (`e5_eotvos`)
  - η against 0 is `UNDECIDED`, because the interval [−4.2, 1.2] × 10⁻¹⁵ contains 0.
  - η against 10⁻¹⁴ is `CONDITIONAL BELOW`, and against −10⁻¹⁴ it is `ABOVE`.
  - The attribution reads `CLAIM-QUANTITY-MATCHED; SOURCE-TEXT-NOT-RECHECKED`.
  - Each of these is refused: a coverage factor the claim does not state, the statistical error alone, two error
    components, a different locator, a bound in place of a standard uncertainty, a claim that states no quantity,
    and a source notice on the work.
  - A respelled value, −0.0000000000000015, is read as the same number.

## Not a defect

**Quadratic residues.** All 8 unanimous candidates break the law a² mod 5, and the gate passes all 8: for example
(4, 4) and (5, 1). The law is periodic in a, but not as a congruence of a linear form, and it is not a polynomial
of bounded degree. It lies outside the class the gate checks. Since round 4 the `true` meaning states this: a law
outside that class can still exclude the candidate. (`e4_fermat`)

## Summary

- **Answers checked:**
  - 237 gated candidates;
  - 38 evaluator decisions;
  - 57 quantity comparisons, and 28 unit spellings.
- **Findings:**
  - R5-1, critical: decimal coordinates lose the exact gate's relations, giving 38 wrong `true` answers on a law
    that round 2's repair refuses in integers.
  - R5-2, medium: 19 of the 22 named SI units cannot be stated, and 23 of 28 common compound units.
- **Repairs:** none yet. They follow in the collaboration repo under item 601.
