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
