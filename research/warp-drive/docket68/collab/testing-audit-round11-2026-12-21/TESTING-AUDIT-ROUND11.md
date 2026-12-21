# Testing audit, round 11, 2026-12-21

**Ruling:** M items 600 and 601. Round 10 found R10-1, so the loop continued. These are five principles not used
in rounds 1 to 10, tested under round 1's instructions. No repair is made until the findings are quantified.

**Revision audited:** `lach-matt/warp-theory-collaboration` at `d38e04c`, the head of the round 10 repairs.

**Reproduction:** the scripts in [`scripts/`](scripts/) take the audited checkout as their first argument. Their
saved outputs are in [`outputs/`](outputs/).

## The five principles

1. **Euclid's formula for Pythagorean triples.** a = m² − n², b = 2mn and c = m² + n², so a² + b² = c². Three
   quadratic laws in five coordinates, with m and n from 1 to 4 in both orders.
2. **Radioactive decay.** N = N₀ 2^(−t/T), with half-life T = 1 and N₀ = 64, 128 and 256. The law is
   exponential in t, outside the class the gate checks.
3. **The parallel-axis theorem.** I = I_cm + m d². A cubic law, since m multiplies d².
4. **The angle sum of a triangle.** A + B + C = 180°, over multiples of 15° from 15° to 150°. An affine law in
   which every angle is positive.
5. **Charles's law.** V = kT at fixed pressure, with T in kelvin as decimals (273.15 K and its doublings). Then
   the quantity path: litres against cubic metres, and kelvin against degrees Celsius.

## Findings

None.

## What passed

- **Euclid.** No cell is demanded from 13 rows in five coordinates, so no binary is issued. Asked directly of
  all 18,720 box cells, the gate shows why the stated degree matters:
  - At the automatic degree, which is 1 here, it lets 4 off-law cells through, such as (2, 3, −5, 8, 17).
  - At degree 2 it lets none through.
  - The trace states the degree used, as it has since round 2. (`n1_euclid`)
- **Radioactive decay.** The gate certified 3 `true` answers, and all 3 break the law. One is
  (N₀, t, N) = (64, 4, 8), where the law gives 4.
  - **The documented limit.** The binary's meaning says that "a law outside that class can still exclude it",
    as it has since round 4.
  - **The remedy holds.** Stated in (log₂ N₀, t, log₂ N), the law is affine, and the gate refused all 9
    unanimous candidates. (`n2_decay`)
- **Parallel axis.** At the automatic degree, 2, the gate certified one `true`, and it is lawful. Asked of every
  box cell, it let 3 through, all lawful. At degree 3, declared, it let none through. (`n3_parallel_axis`)
- **Angle sum.** All 25 unanimous candidates break the sum, and the affine gate refused all 25. The 13 held-out
  triangles are `UNDECIDED`. (`n4_angle_sum`)
- **Charles's law.**
  - **Decimals.** Every value in kelvin was read back exactly. Of the 2 unanimous candidates, the lattice gate
    refused one and the hull refused the other.
  - **Units.** `L` is refused as input. The refusal is the message the closing repairs added, naming the unit
    and the form the grammar reads. 300 K against 26.85 °C is refused, because the SI keeps the two kinds
    apart, and 300 K against 300 K is `EXACT` `EQUAL`. (`n5_charles`)
- **Recall.** As in every round, most held-out lawful cells are `UNDECIDED`.

## Disposition

No repair is needed. Round 11 is the first round since round 9 to find nothing, and the closing regression after
round 9 found C-1 only through its re-run of earlier scripts. So the earlier scripts are re-run once more on the
final tree before the loop is closed.
