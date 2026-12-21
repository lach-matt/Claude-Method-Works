# Testing audit, round 6, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 5, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `9c9e3b5`, the head of #43 with the round 5
repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

Rounds 1 to 5 tested the program through the laws it is asked about. This round tests the mathematics under it:
the five operators and the exact gate, each against an independent implementation written here from the
textbook definition.

1. **Moore's closure axioms.** A closure operator is extensive, monotone and idempotent. The binding's `true`
   rests on extensivity and its `false` on monotonicity. All five operators are tested on random nested sets in
   two boxes, 250 pairs in all.
2. **Birkhoff's representation theorem.** Algebra must be the sublattice closure under coordinatewise meet and
   join. Information must be the join-closure of the join-irreducibles, which by Birkhoff regenerates every
   finite distributive lattice exactly.
3. **Carathéodory's theorem.** A point lies in the convex hull of a set in ℝᵈ exactly when it lies in the hull of
   at most d + 1 of its points. This tests the binding's hull gate and the geometry operator.
4. **The Hermite normal form.** It decides membership in an integer lattice. It is tested against the binding's
   lattice gate, with brute force over bounded integer combinations as a second witness. The affine gate is
   tested against exact rank.
5. **Lorentz invariance of the interval, s² = t² − x².** The interval is symmetric under parity and time reversal.
   The rows are 37 integer events on the hyperbolas s = 0 to 4. The coordinates t and x are tested both fixed and
   orientation-free.

## Finding

### R6-1 — Medium. A `false` hides that a value occurs nowhere else

- **The mechanism.** The engine closes a set over the values observed on each coordinate, not over the declared
  box: `Index.alphabets` is built from the cells. A closure can therefore never reach a value that no input cell
  has.
- **The consequence.** A candidate whose value on some coordinate occurs in no other cell of the population is
  `false` by construction. Saturation cannot reach it, whatever the law.
- **The measurement.** Take the lawful points of b = ka for k = 1, 2, 3, with rows at every other a and the
  population every lawful point. All 9 held-out interpolations, such as (1, 2) on b = 2a, come back
  `CONDITIONAL false`. Each has a value no other population cell has. (`f3_caratheodory`)
- **The reason given.** It is "No language admits the candidate, even from every other admissible position". That
  is true, but it reads as exclusion by the structure. The cause is that the value occurs nowhere else, and the
  trace does not say so.
- **The documentation.** The binding's `closures` docstring says the closures are taken "over the fixed declared
  box". They are taken over the observed values.
- **Why medium and not low.** The decision matches its stated meaning, which says nothing about existence. But the
  most natural question, whether an interpolated lawful state is demanded, gets a `false` whose stated reason
  points away from its cause.

## What passed

- **Moore's axioms.** (`f1_moore`)
  - In 250 nested pairs, no operator is ever non-extensive or non-monotone.
  - Every sampled closure is idempotent: 84 per operator.
- **Birkhoff.** (`f2_birkhoff`)
  - Algebra equals the independent meet-and-join closure in all 250 trials, and information equals the
    independent join-closure of the join-irreducibles in all 250.
  - Information regenerates every sublattice exactly, 250 of 250.
- **Carathéodory.** (`f3_caratheodory`)
  - The hull gate agrees with the brute-force subset test in all 300 trials: 11 inside and 289 outside.
  - The geometry operator agrees with independent 2-D shadow hulls over the observed values in all 150 trials.
  - Over the declared box, 250 cells lie in every shadow's hull but outside the observed values. That is R6-1's
    mechanism, not a disagreement with the operator's definition.
- **Hermite.** (`f4_hermite`)
  - The lattice gate agrees with an independent Hermite basis in all 400 trials, 134 members and 266 not.
  - Brute force confirms 150 of 150.
  - The affine gate agrees with exact rank in all 300.
- **Lorentz.** (`f5_lorentz`)
  - All 8 unanimous violators are refused by the polynomial gate.
  - Holding out each of the 37 lawful events gives 37 `UNDECIDED` with fixed t and x, and 37 with them
    orientation-free, so the symmetry changes no decision.
  - No `false` falls on a lawful event, because every value of t, x and s there occurs in other events.

## Summary

- **Checked:**
  - 1,800 random trials against independent implementations;
  - 74 evaluator decisions on the interval;
  - 9 interpolation decisions.
- **Engine agreement:** the operators and the gate agree with their definitions everywhere they were tested.
- **Finding:** R6-1, medium: a `false` caused by a value that occurs nowhere else is reported as exclusion, and
  the docstring misstates the ambient.
- **Repairs:** none yet. They follow in the collaboration repo under item 601.
