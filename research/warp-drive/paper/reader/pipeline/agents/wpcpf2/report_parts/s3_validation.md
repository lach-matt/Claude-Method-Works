## 3. The new route against the frozen one

### 3.1 Word by word (provisional seed 1, both charts)

`scripts/symtest.py 1` (log `logs/symtest1.log`, `res/symtest1.json`, 82 CPU-s, VmHWM 395 MB) takes two cells per chart:
- chart A, centred at (t, σ, x) = (−0.0625, −0.3125, −0.5);
- chart B, centred at (−0.0625, −0.3125, 0.5);
- half-widths 2^-8 and 2^-9.

At m ≤ 1 it compares the frozen route, computing each of the 31 words with k ≤ 2, with the new one (10 canonical words
read through `sgather`). Computed:

| comparison | chart A | chart B |
|---|---|---|
| h, D̂h, D̂²h at all 31 words: largest relative midpoint difference | 4.8 × 10⁻¹⁶ | 3.3 × 10⁻¹⁶ |
| the same: radius ratio new/frozen, largest both ways | 1 + 5.9 × 10⁻⁸, 1 + 1.7 × 10⁻⁸ | 1 + 4.5 × 10⁻⁸, 1 + 2.3 × 10⁻⁸ |
| the same at the 10 canonical words | 6.0 × 10⁻²¹; radii 1 + 6.7 × 10⁻¹⁶ | 6.7 × 10⁻²⁰; radii 1 + 6.7 × 10⁻¹⁶ |
| **control:** the sign put on frame index 2 instead of 3 | **0.49 (caught)** | **1.06 (caught)** |
| lanes (`dense012_lanes`) against `cpfp.dense012`, 9 tensors | 2.1 × 10⁻²¹; radii 1 + 2.2 × 10⁻¹⁶ | 1.6 × 10⁻²¹; radii 1 + 2.2 × 10⁻¹⁶ |
| P, a, B, QY of every word (120 arrays): midpoints | 4.1 × 10⁻¹⁵ | 8.4 × 10⁻¹⁵ |
| the same: radius ratio, largest both ways | 1 + 4.7 × 10⁻⁸, 1 + 1.1 × 10⁻⁸ | 1 + 3.1 × 10⁻⁸, 1 + 2.2 × 10⁻⁸ |
| upper ends of all 10 quantities (m ≤ 1), largest relative difference | 2.3 × 10⁻¹⁵ | 2.6 × 10⁻¹⁵ |

None of these is bitwise equal. A non-canonical word's frozen value is computed along a different path through the
engine (with z and z̄ exchanged), so its rounding differs. The radii differ by up to 6 × 10⁻⁸ relative, in both
directions, which moves an upper end by about 10⁻¹⁵. Both routes enclose the same quantity (§2).

CPU at m ≤ 1, two cells: word inputs 6.08 → 1.22 s (chart A) and 5.51 → 1.11 s (chart B); all word values 6.63 → 1.62 s
and 6.56 → 1.61 s. The derivative loops alone go from 0.53 to 0.08 s.

### 3.2 On the production background, m ≤ 3

The two cells of tB2b's chunk L00/c00100, element (2, 1), on the production ĝ through prodbg. Box (t, σ) =
[−0.1803, 0.1791] × [0.4735, 0.6840], x ∈ [−1, −0.875] and [−0.875, −0.75]. They are compared with WP-CPF's stored
frozen values (sidecar `cpf3`, cpfmod 58dc59e4, m ≤ 3, 155.36 CPU-s per cell) (`scripts/prodtime.py`, `res/prod_m3_b1.json`;
computed):

| | cell 200 (x ∈ [−1, −0.875]) | cell 201 |
|---|---|---|
| F_0_0 new / frozen | 55.05983675992071 / …075 (tighter, 7.8 × 10⁻¹⁶) | 42.36755130328027 / …025 (looser, 4.4 × 10⁻¹⁶) |
| F_1_0 | 946.1733332750579 / …574 (looser, 4.4 × 10⁻¹⁶) | 693.1797178430637 / …643 (tighter, 7.8 × 10⁻¹⁶) |
| F_2_0 | 22659.0870874167 / …705 (tighter) | 17118.36920666134 / …135 (tighter) |
| F_3_0 | 668775.1872052507 (equal) | 539779.1026070935 / …939 (tighter) |
| F_3_p | 8566.423971877904 (equal) | 6531.017864451269 (equal) |
| all 20 quantities | 11 tighter, 6 looser, 3 equal | 14 tighter, 2 looser, 4 equal |

Over the 40 upper ends: 25 tighter, 8 looser, 7 equal. The relative differences lie in [−1.9 × 10⁻¹⁵, +1.6 × 10⁻¹⁵].
The largest looser difference is 1.6 × 10⁻¹⁵ relative, which is rounding. So the new upper ends are the frozen ones to
rounding, and they contain whatever the frozen ones contain up to that amount.

### 3.3 Containment of the independent float

PROVED by §2 for every point. Checked by `cpfself2.py`'s `contain` test against `ffloat` (WP-CPF's independent float,
provisional seed 1: a different engine and route):
- chart A at m ≤ 1, at the centre and two corners of a 2^-10 cell;
- chart B at m = 0.

Result (computed against FLOAT, `res/self2.json`): every upper end lies above the float at every point, 30 checks on
chart A (10 quantities × 3 points) and 15 on chart B (5 × 3). The control (R-WP-CPF n7: the TMK's own centre values
used as upper ends) falls below the float at a corner for 10 of the 10 quantities on chart A and 3 of the 5 on chart B,
so the test can fail.

On the production background there is no independent float. There the new upper ends equal the frozen ones to
1.9 × 10⁻¹⁵ relative (3.2), and the frozen ones were checked against the float by WP-CPF on the provisional background.
