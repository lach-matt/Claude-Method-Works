# Testing audit, round 9, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 8, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `16ea657`, the head of the round 8 repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Heisenberg's uncertainty principle, σ_x σ_p ≥ ħ/2.** ħ/2 = 5.272859 × 10⁻³⁵ J s is compared with products
   written in J s and in five other spellings.
2. **The structure factor of the face-centred cubic lattice.** A reflection (h, k, l) is allowed exactly when the
   indices are unmixed: all even or all odd. This is a congruence law, tested from all 54 allowed reflections and
   from the 16 with indices up to 3.
3. **The Dulong–Petit law, C_m = 3R.** It is compared with copper's molar heat capacity, with the unit spelled
   six ways.
4. **The invariance of the speed of light.** c = 299 792 458 m/s exactly. A synthetic measured value is attributed
   through a fixture claim stated in m/s, with the measurement given in four spellings.
5. **Faraday's law of electrolysis, Q = znF.** A product law in integers, with every lawful row held out.

## Findings

None.

## What passed

- **Heisenberg.** (`k1_heisenberg`)
  - Products in J s, s J and W s² compare with ħ/2. W s² is one unit with J s by the round 7 definitions.
  - A product of 1.0 × 10⁻³⁴ is `CONDITIONAL ABOVE`, and 4.0 × 10⁻³⁵ is `BELOW`.
  - The minimum-uncertainty state, bounded at ħ/2 itself, is `UNDECIDED`.
- **fcc.** No candidate is unanimous from either row set, so no extinct reflection can be certified. (`k2_fcc`)
- **Dulong–Petit.** Copper's 24.44 ± 0.01 is `CONDITIONAL BELOW` 3R. That holds in J/(mol K), J mol⁻¹ K⁻¹,
  J K⁻¹ mol⁻¹ and W s/(mol K). (`k3_dulong`)
- **The speed of light.** (`k4_lightspeed`)
  - The fixture claim in m/s attributes the measurement given as m/s, m s⁻¹, s⁻¹ m and m/s¹. Each time the value
    is `CONDITIONAL BELOW` the exact c, with the attribution `CLAIM-QUANTITY-MATCHED`.
  - A coverage factor the claim does not state is refused.
- **Faraday.** All 4 unanimous violators are refused by the polynomial gate. Holding out each of the 15 lawful
  rows gives 15 `UNDECIDED`, with no `false`. (`k5_faraday`)

## Not a defect

- **A product written as kg m²/s, or N m s, against ħ/2 in J s.** It is refused with the conflict `unit`, and the
  same goes for copper's heat capacity in kg m²/(s² mol K) against 3R in J/(mol K).
  - **Why it is refused.** J is never expanded into base units, so the SI's separation of the joule from torque
    holds (SI Brochure, 9th edition, §2.3.4).
  - **Recorded as the cost.** The round 5 repair log states this cost, naming kg m²/s against J s: "Write a
    quantity in the form the other side uses."
  - **Safe.** The refusal names `unit`, and no decision is wrong.
- **J/mol/K.** It is refused as an input error. The SI's rules for writing units forbid a second solidus without
  parentheses, and J/(mol K) is accepted.

## Summary

- **Checked:**
  - 20 comparisons;
  - 4 attributed measurements;
  - 4 gated candidates;
  - 15 held-out decisions.
- **Binary and comparison answers:** none is wrong.
- **Findings:** none.
- **Status:** this is the first round to identify no repair. Under item 601 the loop ends here, once rounds 6 to 8
  are merged.
