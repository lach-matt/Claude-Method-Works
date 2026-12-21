# Testing audit, round 10, 2026-12-21

**Ruling:** M items 600 and 601. The closing regression found C-1, so the loop continued. These are five
principles not used in rounds 1 to 9, tested under round 1's instructions. No repair is made until the findings
are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `e720138`, the head of the C-1 repair (#47).

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **The Landé g-factor.** g = 1 + [J(J+1) + S(S+1) − L(L+1)] / [2J(J+1)], over the 31 terms with L ≤ 3 and
   S ≤ 3/2. Its values are rationals such as 4/3, 26/15 and 6/5. Stated in integers, a = 2L, b = 2S, c = 2J and
   G = 2c(c+2)g, it is a quadratic law. The audit also asks how g itself can be stated.
2. **Compton scattering.** λ′ = λ + λ_C (1 − cos θ), with the CODATA 2018 value λ_C = 2.42631023867 × 10⁻¹² m.
   The wavelengths start at Mo Kα's 71 pm, as decimals near 10⁻¹¹ m. The law is affine at a scale of 10⁻¹².
3. **The conservation of atoms in a balanced equation.** Two cases:
   - methane burning, a CH₄ + b O₂ → c CO₂ + d H₂O, whose solutions are k(1, 2, 1, 2);
   - hydrogen and oxygen to water and hydrogen peroxide, whose solutions form a two-dimensional lattice.
4. **Coulomb's law, F r² = q₁ q₂.** Signed charges, with F in decimals such as 0.25 and −0.5. Like charges repel
   and unlike attract.
5. **The Chinese remainder theorem.** x ≡ y (mod 3) and x ≡ 2y (mod 5) together define one lattice of index 15.
   It is stated over the box 0..29 × 0..29, where every value occurs twice among the 60 lattice points.

## Finding

### R10-1 — Low. The refusal of a long float advises a string, which the binding ranks rather than reads

- **The path.** The binding reads a coordinate as numbers only when every value is an int or a float. A float
  with more than 15 significant digits is refused, and the refusal says to "give it as an integer or a string".
  A Python `Fraction` is refused too. So 4/3 can be stated only as the string `"4/3"`, or by scaling the
  coordinate to integers.
- **The encoding.** A string coordinate is encoded by its rank in the declared order, not read as the number it
  spells. The invariant gate then holds a candidate to the invariants of the ranks.
- **What the trace says.** Its `encoding` field shows `g: rank`. The conditions speak of "every polynomial
  equation of the exact rows … in the declared coordinates", and none of them says that a coordinate was held
  to its ranks.
- **Quantified.** The advice is wrong in what it implies: a string does not keep the value. But no wrong `true`
  in this round is caused by ranks under a correct order.
  - **Landé, g as strings in numeric order.** At the automatic degree, 2 `true` answers, and both give the wrong
    g. For example, (L, S, J) = (2, 3/2, 3/2) is certified with g = 4/3, where the law gives 6/5. The same 2
    appear when g is read exactly, so ranks are not their cause. (`x10_strings`, `m1b_degree`)
  - **The cause is the degree.** The law in (a, b, c, g) is cubic, since g multiplies c(c+2). With 4 coordinates
    and 31 rows, the gate chooses degree 2, the largest whose monomials the rows can fix, and the trace states
    it. Declared at degree 3, the gate refuses both, under ranks and under exact values alike: 0 `true`.
    (`m1b_degree`) A law above the checked degree is the documented limit, recorded since round 2.
  - **Under a text order.** With the strings sorted as text, which misstates the order, ranks give 4 wrong
    `true` answers where exact values give 3.
  - **Fifteen small laws.** z = xy, x² + y, x + y, x² − y² and (x + y)², each over evenly spaced, uneven and
    prime value sets, were stated in integers and again as strings in numeric order. Ranks and values gave the
    same decisions in all 15: no `true` and no violator either way. (`x10b_rank_vs_value`)
  - **Round 2's two shells and Hardy–Weinberg as strings.** The same decisions as the numbers. (`x10_strings`)
  - **The law in scaled integers.** G = 2c(c+2)g: 0 wrong `true` answers. (`m1_lande` part A)
- **Consequence.** A user who follows the advice loses the value without being told, and nothing in the
  conditions names the ranked coordinate. The repair is to the message and the trace, not to the decisions.
- **First reading, corrected.** This audit first rated R10-1 medium, crediting the 4 wrong `true` answers to
  ranks. That was before the gate was asked at the law's own degree. The record above replaces it.

## What passed

- **Landé in integers.** 5 unanimous candidates, all refused by the polynomial gate, so 0 wrong `true` answers.
  The 11 held-out terms are `UNDECIDED` over a population of the terms with every other G. Over the whole box of
  3,456 cells the engine stops at its closure budget, and the refusal names `options.closure_pair_budget`.
  (`m1_lande`)
- **Compton.** Every one of the 25 decimals near 10⁻¹¹ m was read back exactly. All 11 unanimous candidates lie
  off the plane, and the affine gate refused all 11. A wavelength 10⁻²² m off the law was not certified. The 5
  held-out rows are `UNDECIDED`. (`m2_compton`)
- **Conservation of atoms.** No candidate is demanded in either reaction, so nothing is certified. The midpoint
  k = 1 between rows k = 0 and k = 2 is `UNDECIDED`: closures stay within the values their rows have.
  (`m3_stoichiometry`)
- **Coulomb.** 90 unanimous candidates, all refused by the polynomial gate. No `true` breaks the law or has the
  wrong sign. Declaring both charges orientation-free gives `UNDECIDED`, since reversing one charge alone flips
  F and the reversals disagree. (`m4_coulomb`)
- **The Chinese remainder theorem.** The lattice gate refused 329, 126 and 371 off-lattice candidates under three
  hold-outs. Its 7 and 3 `true` answers are all lawful held-out points. When half the points are held out, the
  remaining rows generate a coarser lattice, and every held-out point is refused, which is conservative.
  (`m5_crt`)
- **Recall.** As in every round, recall is poor. Most held-out lawful cells are `UNDECIDED`.

## Disposition

R10-1 is a repair to make, so under item 601 the loop continues: repair, then a round 11 on five principles not
used before. The repair corrects the advice and names ranked coordinates in the trace. Reading a spelled number
such as "4/3" exactly was tried and set aside: it changes the encoding of every numeric string, and on this
round's measurements it changes no decision.
