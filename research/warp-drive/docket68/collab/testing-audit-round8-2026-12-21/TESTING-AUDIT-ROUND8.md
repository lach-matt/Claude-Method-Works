# Testing audit, round 8, 2026-12-21

**Ruling:** M items 600 and 601. These are five principles not used in rounds 1 to 7, tested under round 1's
instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `df983ee`, the head of the round 7 repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **The LS terms of two equivalent electrons, the ground of Hund's rules.** l² allows exactly the terms with
   L + S even, S in {0, 1} and L ≤ 2l: ¹S ³P ¹D for p², and so on up to ¹I for f². Every cell is held out, and
   f² is then predicted from p² and d².
2. **The Clebsch–Gordan series.** The dimensions of the coupled states add up: the sum of (2J + 1) is
   (2j₁ + 1)(2j₂ + 1), a polynomial law in (2j₁, 2j₂, D).
3. **Moseley's law.** The Kα frequency grows as (Z − 1)². This asks about Z beyond the rows.
4. **Snell's law, n₁ sin θ₁ = n₂ sin θ₂.** Indices and sines are given as decimals: 84 exact rows over four
   coordinates.
5. **Hardy–Weinberg equilibrium.** The genotype frequencies are p², 2pq and q², in decimals. They sum to 1, and
   (2pq)² = 4p²q².

## Finding

### R8-1 — Low. The command line names a decimal only by its JSON spelling

- **The parser.** `--candidate` matches each token against the declared values' JSON spelling.
- **The effect.** A coordinate declared `0.1` is named by `0.1` alone. Each of these is refused with "does not name
  exactly one declared value", though each is the same decimal, and since round 5 the binding reads a decimal as
  it was written:
  - `0.10`;
  - `1e-1`;
  - `.1`;
  - `0.20` for a declared `0.2`.
- **Why low.** The refusal is safe and clearly worded, and the library takes the value itself. (`h6_cli`)

## What passed

- **The LS terms.** (`h1_hund`)
  - No candidate is unanimous from all 15 terms.
  - Holding out each of the 42 cells gives 42 `UNDECIDED`: no `true` on a forbidden term, and no `false`.
  - From p² and d² alone, the 14 f² cells are `UNDECIDED`, with no wrong answer.
- **Clebsch–Gordan.** The series identity holds for every j₁ and j₂ up to 3. All 31 unanimous violators of the
  dimension law are refused by the polynomial gate. (`h2_clebsch`)
- **Moseley.** No candidate is unanimous. The three held-out points beyond the rows, Z = 9 to 11, are `false`, and
  each reason names Z and f as values that occur in no other admissible position. That is the round 6 repair at
  work. (`h3_moseley`)
- **Snell in decimals.** All 268 unanimous violators are refused by the polynomial gate. These values keep their
  relation even read as binary floats, and the tree before round 5 refuses them too. (`h4_snell`)
- **Hardy–Weinberg.** The 11 rows are lawful read as decimals, and no candidate is unanimous. (`h5_hardy`)

## Summary

- **Checked:**
  - 299 gated candidates;
  - 56 held-out decisions;
  - 3 extrapolations;
  - 5 command-line spellings.
- **Binary answers:** none is wrong.
- **Finding:** R8-1, low: a decimal candidate on the command line must be spelled as JSON prints it.
- **Repairs:** none yet. They follow in the collaboration repo under item 601.
