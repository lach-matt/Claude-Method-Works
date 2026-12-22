### 3.3 The cell enclosures against the float, per level

`S/wpax/code/axval.py` (md5 732d9c92532be1c151ab74128b8216ca). `enc` computes the input enclosures on chosen cells with
the long run's own functions (cplmod 2d86d7dd's `cpl.cell_quantities`, `want=('M',)`, and cpfmod 58dc59e4's
`cpfp.cell_F`, TMK order 3, provisional ĝ, as on the pilots); `pts` forms Route A's upper ends from them with `axmod.outputs`
(the module's own function) and holds every one against `axfloat.py` at points inside the cell, phase supremum on an
8 × 8 grid with two refinements. The cells (`val/wcells_s1.json` 63ed607c, `val/wcells_s2.json` 96c1e280) are dyadic store
cells, 28 in all:
- a chain at levels 0 to 5 around WPF's (1, D_A) W cell (it holds WP-Z's query cell where W is attained), and a chain at
  levels 0 to 5 at v = ½ (σ = −1, the edge where the stub fails, §3.2);
- level-0 cells across x at the W cell's (t, σ): x = −0.9375, −0.6875, −0.4375, +0.9375 (and 0.8125 in the chain);
- the two axis cells x ∈ [−1, −63/64] and [63/64, 1] at level 3;
- W-L2's two (1, D_A) W cells (WL2wpf, WL2rc7) and WPF's W cells of (1, D*), (2, D_A), (2, D*), each at levels 0 and 3.
Points: one at the W node or chain point, shared along each chain, and one corner 2⁻¹⁶ inside on the chains; 40 rows, 25
distinct points (`val/pts_s1.jsonl` 32e559cc, `val/pts_s2.jsonl` 4aa1aba0).

**Containment: every one of 31 quantities at all 40 rows** (computed enclosure ≥ FLOAT value). The closest are the
inputs at the finest levels, as they should be: ℱ^Y_1 at 1.0012 (W1A level 4), ℋ_0 1.004, ℳ_0 and ℳ^ℵ 1.006 (W1A
level 4). Among the outputs the closest are 𝒜^Ξ_10 to _32 at 1.020 and ℳ^ℵ at 1.006; the primes ℳ′_m never come
within 1.21 of the true value (the √7 of P-AX2).

**Widths** (enclosure over the true value at the cell's first point; FLOAT denominator):

| cell | level | ℳ^ℵ | off-diagonal 𝒜^Ξ: largest (entry) | smallest | ℱ^Y_2 (the widest input) |
|---|---|---|---|---|---|
| (1, D_A) W | 0 | 1.40 | 387 (_30) | 14.9 | 233 |
| | 1 | 1.14 | 12.6 (_30) | 1.89 | 7.45 |
| | 2 | 1.02 | 2.32 (_30) | 1.13 | 1.27 |
| | 3 | 1.02 | 1.91 (_30) | 1.11 | 1.02 |
| | 4 | 1.02 | 1.90 (_30) | 1.11 | 1.01 |
| | 5 | 1.01 | 1.89 (_30) | 1.10 | 1.01 |
| v = ½ | 0 | 13,000 | 146 (_30) | 31.7 | 108 |
| | 1 | 287 | 44.3 (_30) | 4.33 | 32.7 |
| | 2 | 14.8 | 15.7 (_30) | 2.09 | 11.6 |
| | 3 | 1.28 | 9.02 (_30) | 1.13 | 6.65 |
| | 4 | 1.05 | 1.95 (_30) | 1.03 | 1.43 |
| | 5 | 1.04 | 1.41 (_30) | 1.02 | 1.03 |
| x = −0.9375, −0.6875, −0.4375, +0.9375 | 0 | 2.55, 1.65, 1.49, 2.13 | 3,880, 732, 550, 1,590 (_30) | 36–130 | 395–2,830 |
| axis x = −1, +1 | 3 | 1.09, 1.09 | 5.07, 2.53 (_30) | 1.72, 1.18 | 3.92, 1.43 |
| W-L2's wpf, rc7 | 0 | 1.36, 2.14 | 357, 448 (_30) | 15.1, 17.9 | 243, 387 |
| | 3 | 1.03, 1.03 | 1.66 (_30), 2.37 (_20) | 1.12, 1.15 | 1.03, 1.03 |
| (2, D_A) W | 0 | 5.62 | 404 (_30) | 20.5 | 291 |
| | 3 | 1.02 | 1.43 (_30) | 1.10 | 1.02 |
| (1, D*) W | 0 | 2.14 | 291,000 (_30) | 781 | 232,000 |
| | 3 | 1.11 | 2.51 (_30) | 1.25 | 1.69 |
| (2, D*) W | 0 | 2.16 | 2,240 (_30) | 282 | 2,040 |
| | 3 | 1.21 | 1.99 (_20) | 1.17 | 1.05 |

How to read it:
- **From level 3 on, at the W cells, the width is Route A's and not the cell's**: the (1, D_A) chain settles at 1.9 for
  𝒜^Ξ_30 and 1.1–1.2 for the rest, which is what Route A gives at the point itself (§2.1), and the inputs are within 5 % at level 3 and 2 % at
  levels 4–5.
- **Level 0 is wide, and ℱ^Y_2 makes it so.** 𝒜^Ξ_30 carries ℱ′_2 directly, and the m = 2 family's enclosure at
  half-width 2⁻⁴ is 233 times the value at the W cell, up to 232,000 times at (1, D*)'s. At the W cell level 1 divides it
  by about 30 and level 2 by about 6; after that the cell width stops mattering.
- **v = ½ converges two levels later** (9.0 at level 3, 1.4 at level 5; ℱ^Y_2 108, 32.7, 11.6, 6.65, 1.43, 1.03), and
  ℳ^ℵ there is a small number (about 2·10⁻⁶) whose enclosure is 13,000 times too wide at level 0. W does not read v = ½ (§4).
- **Near the axis level 0 is worse** (3,880 at x = −0.9375 against 387 at the W cell's x) and level 3 is fine (5.1 and 2.5).
- Every figure is on the provisional background (seed 1, 2); production ĝ was not compared against a float, as for WP-D
  and WP-CPF (no package float exists on prodbg).

Costs of this validation (computed): `enc` 70.9 (cpl) and 458.3 (cpf) CPU-s for the 24 seed-1 cells, 18.8 and 98.4 for
the 4 seed-2 cells (VmHWM 0.20, 0.85, 0.17, 0.53 GB); `pts` 711 and 58 CPU-s (VmHWM 0.50, 0.27 GB), about 30 CPU-s a point.
