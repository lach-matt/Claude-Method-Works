# Testing audit, round 2, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in round 1, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` `main` at `b7b9dde`, after the round 1 repairs (#39,
tree `ac7dccd`).

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **The Pythagorean theorem, a² + b² = c².** This tests a nonlinear law against the gate. There are two tests:
   - 18 integer right triangles with c ≤ 75;
   - the 24 lattice points on the two shells a² + b² = 25 and a² + b² = 169. In physics this is the momentum
     shell of a free particle at two energies.
2. **Kepler's third law, T² = a³,** for the eight planets in AU and years. The law is nonlinear and the values
   are non-integer measurements. It is tested in raw and in logarithmic coordinates.
3. **The electric-dipole selection rules,** Δℓ = ±1 and |Δm| ≤ 1, with Laporte parity. These are a disjunctive,
   parity-type law and a mirror symmetry: 54 E1 transitions over ℓ ≤ 3 in a box of 784 cells.
4. **The semiclassical Einstein equation, G_ab = 8πG⟨T_ab⟩_ren,** with the NEC and the three primordial-field
   routes. These are the declaration routes the primordial work will use.
5. **The Bell–CHSH bound |S| ≤ 2, and Tsirelson's 2√2,** compared with Aspect, Grangier and Roger's measurement,
   S = 2.697 ± 0.015, through `quantity.compare`.

## Findings

### R2-1 — High. A non-convex nonlinear law passes the linear gate

- **The shells.** 24 lawful lattice points on the two shells give 38 unanimous five-language candidates, and all
  38 break the law. The lattice check refuses 26 of them. The other 12 pass every linear invariant, for example
  (3, 0), (0, 3), (4, 5) and (12, 3).
- **The full evaluator** with the box population returns `CONDITIONAL true` for all 12. With both axes declared
  orientation-free it still returns `true` for 4: (±3, 0) and (0, ±3). (`a1b_shell`)
- **Squared coordinates** (a², b²) make the law linear, and then 0 candidates pass the gate. The gate does work
  when the law is linear in the declared coordinates, as round 1's conditions say. But by default the binding
  cannot see a nonlinear law, and a true printed under such a law is wrong.
- **Where the protection held.** The single-shell and triangle-of-integers tests produced no unanimous
  candidates. In a functional law, any two of a, b and c determine the third, so statistics refuses every
  unobserved triple. Kepler's law is a monotone chain, which algebra preserves. Those laws were protected by the
  operators, not by the gate.

### R2-2 — Medium. Claim attribution checks the record, not what the record states

- **What is checked.** Round 1 made a measurement cite a reviewed claim record at the same edition and locator.
  That is all it checks.
- **What passes.** The Bell value S = 2.697 is accepted with three of the four claim records in the
  bibliography. One of them is "Section 2 chooses a divergence-free shift so the timelike Eulerian volume
  expansion vanishes". The fourth is refused only because its edition is an unpinned preprint. (`a5_bell`)
- **What it means.** No claim record states a quantity. So attribution confirms that a passage was reviewed, not
  that the passage contains this value.

### R2-3 — Medium. The semiclassical equation omits two established hypotheses

- **What is registered.** `eq.semiclassical.einstein` lists three assumptions: a specified quantum state; the
  renormalization prescription and counterterms; and self-consistency.
- **What is missing.** It does not list the two hypotheses the equation needs to be well posed:
  - the Hadamard condition on the state, which is what gives a finite, locally covariant renormalized ⟨T_ab⟩;
  - covariant conservation, ∇^a⟨T_ab⟩_ren = 0. This is Wald's conservation axiom, which consistency with the
    contracted Bianchi identity demands.
- **Neither is visible.** Neither can be declared: the fact `hadamard_state` is rejected as unknown. Neither is
  mentioned in the trace, which contains "Hadamard" 0 times, and "Bianchi" and "Wald" 0 times each. (`a4_semiclassical`)

## What passed

- **Declaration routes.** Every fact assignment of `eq.nec`, the semiclassical equation and the three primordial
  routes was tried: 27, 81, 9, 27 and 729 assignments, 873 in all. There were 0 mismatches and no binary. Each
  primordial route exposes its open obligations: 5, 4 and 5 related tasks. Wrong types are refused.
- **Bell–CHSH arithmetic.**
  - Coverage factors scale correctly. Aspect's S sits below Tsirelson's bound for k ≤ 8, and is `UNDECIDED` at
    k = 9 and 10, as its 8.76σ separation requires. It sits above the classical bound for every k up to 10.
  - A bounded Tsirelson literal against its own truncation is `UNDECIDED`, as it should be.
  - Exponent forms compare equal, and a measurement without conventions against the bound is refused.
- **Selection rules.** No unanimous candidate arose, so nothing was mis-certified. A held-out sample of 9 E1
  transitions with m free gave 0 mirror differences. (`a3_dipole`)
- **Kepler and the integer triangles.** No unanimous candidate arose, in raw or in logarithmic coordinates. An
  exact float encoding was confirmed. (`a2_kepler`, `a1_pythagoras`)
- **Robustness.**
  - The gate over Λ's 976 rows runs in 1.8 s.
  - Integers of size 10³⁰ are handled exactly.
  - Binary fractions such as 0.30000000000000004 stay distinct from 0.3.
  - Categorical ranks produced no candidate. (`x2_robust`)

## Information, not repaired

- **Recall.** As in TA-2, held-out recall stays low: the dipole sample gave 0 of 9, and a held-out Λ cell lies
  outside the hull of the others. This is conservatism, not error.
- **Conventions on dimensionless measurements.** A dimensionless measurement still has to declare the full
  convention profile, though no metric or sign convention bears on S. This is conservative and harmless.

## The boundary this round exposes

Every finite set of points is the zero set of some polynomial. So a gate that checked every polynomial law
could never certify an unobserved cell. Any "true" for an unobserved cell is therefore relative to a declared
class of laws. Round 1's class was the linear laws. The repair has to make that class explicit, choose a
default that covers the laws physics most often obeys, and state the class in every true. A law outside the
class can still be violated. The repair is to say so exactly, not to claim otherwise.
