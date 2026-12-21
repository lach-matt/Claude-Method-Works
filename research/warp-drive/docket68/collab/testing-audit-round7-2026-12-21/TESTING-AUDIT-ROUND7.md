# Testing audit, round 7, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 6, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `e76c540`, the head of the round 6 repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Curie's principle.** The symmetries of the causes are found in the effects. Relabelling the coordinates, or
   relabelling a coordinate's values by an order-preserving affine map, changes nothing about the question. So
   every decision must carry over unchanged. Tested on the angular-momentum and triangle laws over every cell of
   the box.
2. **Ohm's law, V = IR, with measured rows.** A third of the lawful rows are declared uncertain, in three random
   draws. The binding's rule is that uncertain rows never support a `true` and cannot change a `false`.
3. **The superposition principle.** The solutions of the linear homogeneous system x + y = z, y = w form a
   lattice cone, so sums of solutions are solutions.
4. **Wien's displacement law, λ_max T = b.** A product law, with λ in micrometres given as decimals and
   b = 2898 µm K.
5. **The Wiedemann–Franz law.** The law is κ/(σT) = L. The Lorenz number L is quoted both in W Ω/K² and in
   V²/K², which the SI's own definitions make one unit. The SI's defining identities of the named units are then
   tested in turn.

## Finding

### R7-1 — Low. The SI's defining identities of the named units are refused

- **The measurement.** Of 17 identities from the SI Brochure's Table 4, 1 holds: Pa = N/m², which is listed
  explicitly. The other 16 are refused as unit conflicts. They are:
  - W = J/s and W = V A;
  - C = A s and V = W/A;
  - Ω = V/A, S = A/V and F = C/V;
  - Wb = V s, T = Wb/m² and H = Wb/A;
  - lx = lm/m² and kat = mol/s;
  - J = W s and J = C V;
  - W Ω = V², and the Lorenz number's W Ω/K² = V²/K². (`g5b_identities`)
- **The cause.** Round 5 never expands a named unit, so that units the SI keeps apart by kind stay apart.
- **What is over-strict.** That is right for J against N m, Hz against s⁻¹, Bq, rad, sr, Gy against Sv, and °C.
  But the SI separates none of the 16 above by kind. Refusing them is stricter than the SI.
- **Why low.** Every refusal is safe, and no decision is wrong. A caller can state both sides in one spelling.
  But a physics calculator that cannot compare a power in W with one in J/s, or the Lorenz number in its two
  standard spellings, falls short of the SI it cites.
- **The separations hold.** All 8 kind separations remain apart:
  - J | N m, Hz | s⁻¹, Bq | s⁻¹, rad/s | Hz;
  - Gy | Sv, J | kg m²/s², °C | K, rad | 1.

## What passed

- **Curie's principle.** All five non-trivial permutations of the three coordinates, and the relabelling
  v → 3v + 7, leave every decision unchanged. That is 0 changes in 1,500 decisions, over 125 cells per law and
  six transformations. (`g1_curie`)
- **Uncertain rows.** In 360 decisions across three draws, no `true` rests on an uncertain row, no `false`
  changes when the uncertain rows are added, and no `true` falls on a violator. The 24 `true` answers are the
  exact rows themselves. (`g2_ohm`)
- **Superposition.** The one unanimous violator is refused by the affine gate. All 9 superpositions of two rows are
  lawful and come back `UNDECIDED`, with no wrong answer. (`g3_superposition`)
- **Wien's law in decimals.** No candidate is unanimous. Asked of the violator (2.898, 2000) directly, the gate
  finds the law and prints `1*lam*T = 2898`, with the encoding reported as `decimal`. That is the round 5 repair at
  work on a new law. (`g4_wien`)
- **The Lorenz number in one spelling.** Copper's κ/(σT) = 2.296 × 10⁻⁸ against L = 2.443 × 10⁻⁸ W Ω/K² is
  `CONDITIONAL BELOW`, as it should be. (`g5_wiedemann`)

## Summary

- **Checked:**
  - 1,500 relabelled decisions;
  - 360 decisions with uncertain rows;
  - 10 superposition decisions;
  - 7 comparisons;
  - 25 unit pairs.
- **Binary answers:** none is wrong under the principles tested.
- **Finding:** R7-1, low: 16 of 17 SI defining identities are refused, though the SI separates none of them by
  kind.
- **Repairs:** none yet. They follow in the collaboration repo under item 601.
