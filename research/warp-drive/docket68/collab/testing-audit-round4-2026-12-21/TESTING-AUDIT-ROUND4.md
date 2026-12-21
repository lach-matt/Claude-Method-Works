# Testing audit, round 4, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 3, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `3e787bd`, the head of #41 with the round 3
repairs. It merged unchanged as `a915c90`, whose tree is the same.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Conservation in an elastic collision.** Momentum and kinetic energy are conserved together. With equal masses
   the two laws allow only the identity and the exchange of velocities, which is a union of two planes. With the
   masses as coordinates, momentum has degree 2 and energy degree 3.
2. **The triangle inequality.** c ≤ a + b for every side, over side lengths 0 to 6. This is a convex law and a test
   of `false` answers: no lawful triple may be answered `false`, and no unlawful one `true`.
3. **The Cauchy–Schwarz inequality.** (u·v)² ≤ |u|²|v|² for integer vectors in ℤ², with rows (u·v, |u|², |v|²).
   This is a convex law that is not polyhedral. In ℤ² the realisable triples also obey Lagrange's identity: the
   difference |u|²|v|² − (u·v)² must be a perfect square.
4. **The Planck–Einstein relation, E = hf = ħω.** A frequency f and an angular frequency ω = 2πf describe the same
   oscillation, but their values differ by a factor of 2π. This is tested through `quantity.compare`.
5. **Carnot's theorem.** The efficiency is bounded by η ≤ 1 − T_c/T_h. This tests the exact bound, intervals
   touching and overlapping it, a bound with no finite decimal, temperature scales and large exponents.

## Findings

### R4-1 — Medium. The unit aliases identify quantities the SI keeps apart

- **Angular frequency.** `s^-1` and `1/s` are aliases of `Hz`, and `rad/s` is refused. So an angular frequency can
  only be entered as hertz. The angular and cycle frequency of one 10 Hz oscillation, ω = 62.8318530718 s⁻¹ and
  f = 10 Hz, come back `CONDITIONAL ABOVE`, with both units reported as `Hz`. (`d4_planck`)
- **Torque.** `N m` is an alias of `J`. A torque of 5 N m and an energy of 5 J come back `EXACT EQUAL`, with both
  units reported as `J`. (`d4_planck`)
- **What the SI says.** The SI Brochure (9th edition, v4.01, 2026, §2.3.4 and Table 4) states:
  - "The hertz shall only be used for periodic phenomena and the becquerel shall only be used for stochastic
    processes in activity referred to a radionuclide."
  - "It is especially important to carefully distinguish frequencies from angular frequencies, because by
    definition their numerical values differ by a factor of 2π... Ignoring this fact may cause an error of 2π."
  - "It is recommended that quantities called 'frequency', 'angular frequency', and 'angular velocity' always be
    given explicit units of Hz or rad/s and not s⁻¹."
  - "Even though torque has the same dimension as energy (SI unit joule), the joule is never used for expressing
    torque."
- **Why it matters.** The module states it applies "exact SI unit identities only". Two of its identities are
  dimensional only, and the SI forbids using them as identities of the quantity. The error is silent: the
  comparison is decided, and the reported units say the two sides agree.
- **The same shape.** The base form `kg m^2/s^2` is an alias of `J`, though torque has that dimension too. The
  `m^-1` unit added in round 3 has the same ambiguity as `s^-1`: a spectroscopic wavenumber 1/λ and an angular
  wavenumber 2π/λ, whose SI unit is rad/m.
- **What already helps.** Since round 3, a caller who declares `frequency_kind` on both sides is refused when the
  kinds differ, and on one side only is refused too. The defect is the default, not the absence of a remedy.

### R4-2 — Low. A budget refusal names a flag the binding does not have

- **The refusal.** With the masses as coordinates and velocities from −2 to 2, the box has 5,625 cells and the law
  297 rows. The algebra closure then exceeds its default work budget. The command line refuses, with exit 2, and
  the library call raises `ValueError`. (`d1_collision`)
- **The message.** It ends "raise --closure-pair-budget". That is the engine's own command-line flag. A binding
  sets the budget as `options.closure_pair_budget`, and the binding's command line has no such flag.
- **The decision.** It is a correct refusal, so no answer is wrong. Raising the budget to 4 × 10⁸ moves the stop
  to the geometry operator's work budget, after 96 s.

### R4-3 — Low. A `true` does not say what it leaves open

- **The census.** With all 90 realisable Cauchy–Schwarz triples as rows, 46 cells are unanimous and all 46 pass
  the gate. None violates Cauchy–Schwarz. All 46 violate Lagrange's identity, so no pair of integer vectors
  produces any of them. An example is (0, 1, 2): |u|² = 1 and |v|² = 2 force u·v = ±1. (`d3_cauchy`)
- **Why the gate passes them.** "|u|²|v|² − (u·v)² is a perfect square" is not a polynomial, a congruence or a
  linear inequality. Round 2 drew this boundary: a `true` is relative to a class of laws, and no finite class can
  hold every law.
- **The gap.** The trace's `binary_meaning` for `false` ends "This says nothing about whether the candidate
  exists." The meaning for `true` names the class it checked, but does not say that a law outside it can still
  exclude the candidate, or that existence is not assessed. That is stated only in the top-level
  `existence: NOT-ASSESSED` field and in the round 2 log. A reader of the meaning alone would take these 46 as
  demanded cells. They are cells no integer vectors can produce.

## What passed

- **Elastic collision, equal masses.** The box has 625 cells and the law 45. All 120 unanimous candidates violate
  the law, and the affine gate refuses all 120. Holding out each lawful collision gives 45 `UNDECIDED`, and no
  `false`. The perfectly inelastic outcome (1, −1) → (0, 0), which conserves momentum and not energy, is
  `UNDECIDED`. (`d1_collision`)
- **Elastic collision, masses as coordinates.** With velocities from −1 to 1, the box has 729 cells and the law 99
  rows. All 216 unanimous candidates violate a conservation law. 180 are refused by the affine gate and 36 by the
  polynomial gate at the automatic degree of 3, which is the degree of the energy law. That includes the 4 that
  conserve momentum only. (`d1_collision`)
- **The triangle inequality, population the whole box.** Asked against all 175 lawful rows, the 168 unlawful
  triples give 168 `UNDECIDED`. Holding out each lawful triple gives 110 `true`, all lawful, and 65 `UNDECIDED`.
  From the 45 rows of perimeter 8 or less, the 190 larger cells give 0 `true`. From the 111 strict triangles, the
  64 degenerate ones give 0 `false`. No answer is wrong. (`d2_triangle`)
- **The triangle inequality, population the lawful set.** From the 45 small rows, the 130 other lawful triples
  give 127 `UNDECIDED` and 3 `false`: (0, 6, 6), (6, 0, 6) and (6, 6, 0), the degenerate corners of the box.
  An independent exact hull test confirms that each has a 2-D shadow outside the hull of the other lawful cells.
  Geometry, which admits a cell only when every shadow lies in that hull, therefore cannot admit them. (`d2b_false`)
- **Cauchy–Schwarz.** No violator of the inequality is certified. 42 violators asked directly give 42
  `UNDECIDED`, and the 46 cells the gate passes all satisfy it. The convex hull is sound here because the law's
  region is a convex cone. Holding out each realisable triple gives 45 `true`, all realisable, and 45
  `UNDECIDED`, with no `false`. (`d3_cauchy`)
- **Carnot's theorem.** (`d5_carnot`)
  - An engine claiming 0.42 ± 0.01 against the bound 2/5 is `CONDITIONAL ABOVE`. 0.35 ± 0.01 is `BELOW`, and the
    reversible engine is `EXACT EQUAL`.
  - An interval touching the bound is `UNDECIDED`, and so is one overlapping it.
  - The bound 1/3, enclosed as 0.3333333 ± 10⁻⁷, is `UNDECIDED` against 0.3333334. Degrees Celsius are refused, not
    converted.
  - A temperature scale declared on one side only, or differently on the two, is refused under the round 3 rule.
  - Exponents of ±999 stay exact.
- **Units already refused.** `rad/s`, `Bq`, `J s`, `degC` and every prefixed unit are input errors, never
  converted. (`d4_planck`, `d5_carnot`)

## Not a defect

- **The three `false` answers on lawful triangles.** A `false` says that no admissible rows other than the
  candidate can demand it, and its meaning adds that it "says nothing about whether the candidate exists". The
  degenerate corners are extreme points of the declared population, so nothing else demands them. That is what
  `false` asserts. (`d2b_false`)
- **No `false` with the whole box as population.** The saturation of the whole box admits every cell, so a
  `false` cannot arise. That is the rule from round 1: a missing row cannot establish `false` without a narrower
  declared population.
- **Recall.** No held-out collision outcome is predicted. These `UNDECIDED` answers withhold, and none of them is
  wrong.
- **A truncated 1/3 given as an exact literal.** 0.3333333 with no error is `EXACT BELOW` 0.3333334. A literal is
  exact by definition, so the input is the caller's error. The bounded form is the remedy, and it is `UNDECIDED`.

## Summary

- **Answers checked:** 905 decisions through the evaluator, 382 unanimous candidates through the gate, and 23
  quantity comparisons.
- **Binary answers:**
  - No `true` breaks the principle under test.
  - 46 `true` answers break Lagrange's identity, a law outside the checked class (R4-3).
  - No `false` contradicts its stated meaning.
- **Quantity answers:** 3 comparisons are decided where the SI forbids the identity they rest on (R4-1).
- **Findings:**
  - R4-1, medium: the unit aliases decide comparisons the SI forbids, with a 2π error and torque equal to energy.
  - R4-2, low: a budget refusal names an engine flag the binding does not have.
  - R4-3, low: a `true` does not say that a law outside its class can still exclude the candidate.
- **Repairs:** none yet. They follow in the collaboration repo under item 601.
