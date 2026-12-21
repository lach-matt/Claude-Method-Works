# Testing audit of the Cypher program, 2026-12-21

**Ruling:** M item 600. Choose five well-established principles, test the program rigorously and adversarially, and
make no repair until every finding is evaluated and quantified. Nothing has been repaired in either repository.

**Revision audited:** `lach-matt/warp-theory-collaboration` `main` at `b14100a` (tree `41f91d9`). At that revision
the acceptance runner passes 31/31 checks with 1,057 tests, so every finding below sits under a green suite.

**Reproduction:** every number below comes from a script in [`scripts/`](scripts/), with its saved output in
[`outputs/`](outputs/). The scripts name the audit's worktree, `/tmp/claude-0/s/274122499401/scratchpad/waud`,
which was a clean checkout of `b14100a`. Replace that path with your own clean checkout, then run each script from
`scripts/` with `PYTHONDONTWRITEBYTECODE=1`.

## The five principles

Each was chosen because its ground truth is exact and because it exercises a different layer of the program.

1. **Pauli exclusion and the hydrogenic quantum numbers.** Tests the engine and the binding. The law is a set of
   pairwise inequalities.
2. **Conservation of electric charge.** Tests the engine and the binding. The law is one equation across three or
   four coordinates.
3. **Euler's polyhedron formula, with Steinitz's theorem.** Tests the engine and the binding on real data. The law
   is one equation across three coordinates.
4. **The Raychaudhuri equation and null focusing.** Tests the question preflight: its hypotheses and their
   visibility.
5. **The null energy condition and its hierarchy.** Tests `eq.nec`, `quantity.compare` and the NEC index: signs,
   conventions and bounds.

For principle 1, the box is n 1–4, ℓ 0–3, m −3…3 and 2m_s ±1, which is 224 cells. The 60 lawful states reproduce
2n² for each shell.

Principle 2 uses 30 established two-body decays, which give 8 distinct charge triples, plus the four-body form
a + b → c + d.

Principle 3 uses 63 real polyhedra, which give 49 distinct (V, E, F) triples: the Platonic solids, five
Archimedean solids and five Catalan solids, and the prisms, antiprisms, pyramids and bipyramids.

## Severity tally

- **Critical: 1.** Under a three-coordinate law, a five-language "true" is wrong in every case observed.
- **High: 3.** Zero recall under those laws; answers that break exact symmetries; "false" on states that exist.
- **Medium: 3.** Large populations get no decision; the focusing hypotheses are invisible; the semantics of
  `quantity.compare`.
- **Low or information: 2.** The energy-condition index; the units and number format accepted.
- **Passed: 7 batteries.** They are listed at the end.

## TA-1 — Critical. A unanimous "true" asserts law-violating configurations from law-abiding data

When the law ties three or more coordinates together by an equation, every "true" the five languages agreed on
outside the observed rows violated that law.

**Measurements**
- **Charge, three-body.** 30 established decays give 8 distinct lawful triples. The binding returns `CONDITIONAL`
  `true` with basis `DEMANDED_BY_EXACT_ROWS` for 5 configurations, and all 5 violate charge conservation:
  - (−1, 0, 0): a negative parent decaying into two neutrals;
  - (0, 0, 1), (0, 1, 0) and (0, 1, 1);
  - (1, 1, 1).

  The one lawful configuration that was not observed, (−2, −1, −1), is `UNDECIDED`. Precision: 0 of 5.
  (`p2_charge`)
- **Charge, four-body** (a + b → c + d, charges −1, 0 and 1). With all 19 lawful reactions observed, 26 of the 62
  violating reactions are "true" in all five languages. No lawful candidate is left to find. (`p2_charge`)
- **Euler.** From 49 real polyhedra, 11 triples are "true". All 11 violate V − E + F = 2:
  - (6, 9, 6), with χ = 3;
  - (8, 12, 8), with χ = 4;
  - (20, 30, 20), with χ = 10.

  None of the 85 realisable triples that were not observed is "true", or 213 under dense coding. The result is the
  same under rank coding and dense integer coding. All 11 were confirmed through the full evaluator.
  (`p3_euler`, `p3_confirm2.txt`)
- **Every declaration.** All 4,320 legal value-order declarations of the charge index give between 1 and 8
  violating "true" answers. None gives the lawful cell that was not observed. (`x_attacks`)
- **Adding the law as a coordinate** (a fourth axis holding the sum) does not help. Five violating "true" answers
  remain, and every one also contradicts that axis. (`x_attacks`)
- **Raising statistics to order 3** on the four-body form reduces 26 to 8. Geometry still admits all 62 violating
  cells. (`x_order3`)
- **Contrast.** Under Pauli's pairwise rules, 0 of 164 forbidden states reach "true". Statistics and geometry
  reject every one. (`p1_pauli`)
- **The corpus's own instrument**, `tools/cypher.py` at blob `2b0010a5`, gives the same 26 and the same 11 of 11.
  (`x_corpus`)

**Root cause.**
- Statistics tests order-k marginals, and geometry tests two-dimensional shadow hulls. Neither can see an equation
  that couples more coordinates than it projects onto.
- Algebra, order and information build coordinatewise meets, joins and staircases. These break any equation
  whose coefficients have mixed signs: the join of (0, 1, −1) and (0, −1, 1) is (0, 1, 1).
- So for laws of this shape the five languages share one blind spot. They agree because they fail the same way,
  not because they confirm each other.

**What it means.** The working premise, that an answer holds if the data going in is true, fails for conservation
laws and for topological identities. Those are the laws the warp work rests on: energy-momentum conservation, the
constraint equations and Gauss–Bonnet. It is a property of the method's five operators, not of this port.

## TA-2 — High. Zero recall under three-coordinate laws

- Hold each real case out of the rows and ask whether the rest demand it. The answer is:
  - charge: 0 of 8;
  - Euler: 0 of 49;
  - Pauli: 42 of 60.

  (`x_recall`, `p1_pauli`)
- Prediction: with shells 1–3 observed, 0 of the 32 real n = 4 states are demanded, and so are none of the
  forbidden ones. (`p1_pauli`)
- So under TA-1's laws, the "true" channel never recovered a real case and every new "true" it gave was wrong.

## TA-3 — High. Answers break exact physical symmetries

- **Hydrogen, under the law's own population** (`p1_sym`):
  - 18 of 60 states are decided differently from their mirror image under (m, s) → (−m, −s);
  - 22 differ under a spin flip, and 14 under m → −m.
- **Hydrogen, with the declared order of m and s reversed.** This is an equally valid declaration of the same
  axes. It changes 18 of 60 decisions. For example, (2, 0, 0, −1) moves from `UNDECIDED` to `true`, and
  (2, 0, 0, +1) moves the other way.
- **Charge conjugation, Q → −Q.** The set of "true" cells is not closed under it: 10 cells are in the symmetric
  difference. Reversing every order changes 8 cells. (`p2_charge`)
- **Relabelling the coordinates is safe.** All 24 permutations leave all 60 decisions unchanged.
- **Root cause.** Order and information are directional: a staircase from below, and joins without meets.
  Recommendation 24 asks that no answer depend on a value order the question did not declare. That holds
  formally. But an answer does depend on which of two physically equivalent orders is declared.

## TA-4 — High. "false" on states that exist

- **Under the law's own population:**
  - hydrogen: 3 of 60 real states are `false`, namely (1, 0, 0, +1), (4, 3, −3, +1) and (4, 3, 3, −1). Their
    mirror images are not, which ties this to TA-3.
  - charge: 4 of 9 lawful configurations are `false`, among them the observed Δ⁺⁺ → p π⁺ when it is held out.

  (`p1_pauli`, `p2_charge`)
- **Under-declared population.** Declaring the rows plus the candidate turns all 32 real n = 4 hydrogen states
  into `false` with basis `SATURATED_EXCLUSION`. The validator cannot detect a population that is too small. The
  law's own population gives 30 `UNDECIDED` and 2 `false`. (`x_attacks`)
- The binding's documentation says that `false` does not mean absent, and the rule is sound for what it states.
  But the binary reads `false` on things that exist, which is the misreading the calculator most needs to prevent.

## TA-5 — Medium. Large populations get no decision

- **The ceiling.** At the default budgets, saturation is refused at a population of 4,096 cells, a 16³ cube.
  Euler's 11,025-cell box is refused too.
- **Even when "true" is already settled.** The evaluator computes the saturation before it decides, so a large
  population blocks the answer even when the exact rows already determine "true".
- **Run times** below the ceiling: 2,744 cells take 11.5 s and 1,728 take 3.5 s. Physical boxes are usually
  larger. (`x_attacks`, `p3_confirm.txt`)

## TA-6 — Medium. The focusing theorem's decisive hypotheses are invisible

- **What is registered.** The preflight registers the Raychaudhuri identity, the scalar reduction, the corpus's
  own *proposed* threshold T_kk ≥ πc⁴/(4Gl²), and Natário. It does not register the established focusing theorem.
- **Missing hypotheses.** The null convergence condition R_kk ≥ 0 and initial convergence θ₀ < 0 are not
  checkable facts: the facts `nec` and `theta0_negative` are rejected as unsupported. They are also not listed as
  unchecked anywhere in the trace, which contains "null energy" and "convergence condition" zero times
  (`p4_sturm.json`, from `q_sturm.json`).
- **Against recommendation 20.** It asks that every hypothesis the calculator did not check be visible in the
  answer. That fails for the hypotheses that make focusing true. No binary is ever issued, so no answer is wrong.
  (`p4_sweep`)

## TA-7 — Medium. What `quantity.compare` does not check

All of these come from `p5_nec`, using the established Casimir violation T_kk = −π²ħc/(180a⁴) at a = 1 µm, which
is −0.0017335 Pa.

- **Attribution.** The value was attributed, as a measurement, to "Computing the Maslov index for large systems",
  equation 1. It was accepted and decided `CONDITIONAL BELOW`. Any of the 8 pinned editions can be cited for any
  quantity, and none of the 8 is a measurement source.
- **Error as a hard bound.** The error is read as a hard bound with no coverage factor. A value 1.5σ below zero,
  given with its 1σ error, is decided `CONDITIONAL`.
- **No uncertainty on literals.** A literal cannot carry an uncertainty, so a value computed from rounded
  constants is reported `EXACT`.
- **Optional conventions.** Conventions are optional on literals. Omitted on both sides, the sign-sensitive NEC
  comparison is decided `EXACT BELOW` with no convention check. Declared on both sides and differing in stress
  sign, it is correctly refused.
- **Different editions.** Two measurements from different editions are always refused, so a prediction can never
  be compared with an experiment.

## TA-8 — Low or information

- **The energy-condition index** (`p5_index`):
  - From the 18 seated cells, the five-language "true" set is empty, so it neither predicts nor errs.
  - Held out, 1 of 18 conditions is demanded, semiclassical-WEC.
  - The coordinate order does not encode logical strength. Of 10 established implications, the stronger condition
    sits above the weaker in 4, below it in 5, and is incomparable in 1.
  - Reversing the orientation of M, V, T or B changes individual closures by 125 to 254 cells, but not the
    unanimous set.
- **Units and number format** (`p5_nec`):
  - Pa is accepted and J/m³ is refused, although the two are the same unit.
  - Scientific notation and a Unicode minus sign are refused.
  - A literal is capped at 96 digits per part.
- **Replay digest** (`x_attacks`). An equivalent binding with its rows reordered gives the same decision but a
  different `binding_sha256`. So a replay does not match a declaration that is equivalent but reordered.

## What passed

- **Preflight hypothesis enforcement**, every fact assignment of the four chains: 39,852 assignments, 0
  mismatches, and no binary issued.
- **Strict types and contradictions in the preflight:** `4.0`, `True`, `"4"` and `1` are refused, and so is affine
  without geodesic.
- **Replay tampering** on the binding, `--periodic-cell` and the preflight: 25 of 25 real changes are refused, and
  6 of 6 unchanged or reordered traces are accepted.
- **Coordinate relabelling:** 24 of 24 permutations change no decision.
- **Determinism:** identical input gives identical output.
- **Pauli forbidden states:** 0 of 164 reach "true".
- **Baseline acceptance:** 31/31 checks, 1,057 tests.

Two tamper cases at first read as failures, and are not counted above. For `--periodic-cell 1 3 2`, the trace
already reads `CONDITIONAL` with binary `false`, so those two mutations left the document unchanged. With real
changes, binary set to null and decision set to `UNDECIDED`, replay refused both.

## Where this leaves the program

- **What is reliable.** The safety layers hold: hypothesis enforcement, refusals, replay, types and determinism.
- **What is not.** The decision layer is reliable only for laws of pairwise shape. For laws that are equations
  across three or more coordinates, which are the conservation laws and identities of physics, a unanimous
  "true" is not evidence and was wrong in every case observed.
- **Next step.** Repair is M's decision, and none has been made. The question it would have to answer is TA-1's:
  how a finite-cell answer can respect a law that no two-coordinate projection and no coordinatewise join can see.
  TA-2 to TA-7 follow from the same layer or are independent and smaller.
