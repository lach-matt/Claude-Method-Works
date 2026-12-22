### 2.1 Why the per-word maxima are not enclosed directly (Route B), and what Route A costs

ℳ′_m, ℋ′_m, ℱ′_m and ℳ^ℵ are maxima over single words (and, for ℳ′, a sum over single fields). The torus T² acts on
span(K₁₃, K₁₄, K₂₃, K₂₄) by O(α, β) = R(α) ⊗ R(β) (lie5's field tables), and a word at the rotated point has the maps of
the rotated word at the first point. The Euclidean family norms are invariant under that (WP-CPL P1); a single word's norm
is not. FLOAT, at the 16 nodes of §3.2: the supremum over the phase exceeds the phase-0 value by up to 1.45 times (ℳ′_1),
and ℋ′_m changes with the phase as well (0.0817 at phase 0 against 0.0613 at α = β = π/6 at one node). An enclosure of a
per-word maximum must therefore hold over the whole torus. The direct route (B) would enclose every word on the cell with
TMK, rotate over the torus (a trigonometric polynomial of degree m+1 in each angle, period π) and bound its supremum by a
grid with a Bernstein or derivative remainder. It is possible but costs at least WP-CPF's per-word work (12–23 CPU-s per
cell at m ≤ 2) again, plus the phase remainder.

Route A instead bounds each per-word maximum by phase-invariant family norms that are already enclosed and stored. What it
gives away at points, FLOAT, over the 16 nodes (the ratio Route A / true phase supremum):

| quantity | min | median | max |
|---|---|---|---|
| ℳ′_0, ℳ′_1, ℳ′_2 (7^(1/2) ℳ_m) | 1.086, 1.164, 1.131 | 1.23, 1.53, 1.73 | 2.14, 3.22, 3.31 |
| ℋ′_0, ℋ′_1 | 1.000, 1.000 | 1.06, 1.16 | 1.21, 1.86 |
| ℱ′_0, ℱ′_1, ℱ′_2 | 1.000, 1.000, 1.000 | 1.10, 1.15, 1.11 | 1.36, 1.74, 2.33 |
| ℳ^ℵ (ℳ_0) | 1.000 | 1.000 | 1.18 |
| 𝒜^Ξ_10, _20, _21 | 1.000, 1.000, 1.000 | 1.10, 1.16, 1.17 | 1.36, 1.73, 2.05 |
| 𝒜^Ξ_30, _31, _32 | 1.000, 1.000, 1.000 | 1.12, 1.18, 1.21 | 2.21, 1.74, 2.41 |

A factor of at most 2.4 on the off-diagonal 𝒜^Ξ, and 1.18 on ℳ^ℵ, is small beside the cell widths of §3.3 and beside the
gap between the stub and the true value (§3.2). It costs nothing per cell (§6). Route B is therefore not built; §9 says
when it would be worth building.
