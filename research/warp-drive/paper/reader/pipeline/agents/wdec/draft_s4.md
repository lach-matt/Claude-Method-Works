## 4. The cell part: how the upper end falls, and where it settles

Three numbers are measured with the same proved code. The **node floor** is the code at the 12,150 inside nodes taken as
degenerate boxes (each reads its cover cell's tables); the **point floor** is the code at 5³ points in each of the 8
highest query cells, a floor for what any finer query on that cover can give; the **query** is W itself, the proved
upper bound. The floors are values of the same bounds at points: they say where W can settle, and prove nothing.

### 4.1 Finer query cells alone

On WPF's setting the query keeps falling slowly with depth: 4 levels (WPF) 11.9285; 12 levels (2,560 cells) 11.8711,
the last steps −0.001 a level (12.1367, 11.9954, 11.9363, 11.9016, 11.8903, 11.8848, 11.8805, 11.8772, 11.8749,
11.8731, 11.8721, 11.8711). The deep query moves the maximum from WPF's coarse box (t [−0.054, −0.023],
σ [0.875, 0.9375], x [0.8125, 0.875]) to the corner t ≈ −0.037, σ ≈ 0.94, x ≈ 0.99 of D^κ, next to the record's
(outside) maximum node, and it stays in that corner in every later setting except o2/o2s1 (x ≈ −0.9, where 𝔤₁C_S^h
leads). Finer query cells explain −0.057 of WPF's +0.245 query-over-nodes; the rest is in what the query cells read
from the cover.

### 4.2 What the cover's cells carry, and per-cell choices

| setting (each adds to the row above unless said) | W (query) | levels / cells | node floor | point floor | lead at W |
|---|---|---|---|---|---|
| WPF | 11.928498 | 4 / 848 | 11.683421 | | 𝔨_rec 0.00550 (C₁^Γ 0.00528), 𝔤₁C_S^h 0.00383 |
| deep query | 11.871107 | 12 / 2,560 | 11.683421 | | 𝔨_rec 0.00480 |
| + O2 on the 9,817 cover cells near u* | 11.715738 | 15 / 3,164 | | | 𝔤₁C_S^h 0.00367, 𝔨_rec 0.00337 |
| + SEL1 own (58 of 2,374 forms) | 11.715187 | 15 / 3,134 | | | 𝔤₁C_S^h 0.00366, 𝔨_rec 0.00237 |
| + SEL0 pi1 (51 forms) | 11.705178 | 6 / 1,298 | 11.507610 | | 𝔤₁C_S^h 0.00327, 𝔨_rec 0.00298 |
| the same, refined (REF 1–3) | 11.704899 | (36,063 cover cells) | 11.507610 | | as above |
| deep query + ζ₀, 𝔶₀^h = 10⁻⁶μ⁻² (own refined cover, 26,170 cells) | 11.877715 | 12 / 2,476 | | | 𝔨_rec 0.00487; 𝔤₁C_S^h 0.00157 |
| + O2 `cov`, ζ₁, SEL1, SEL0, fine | 11.836176 | 7 / 1,588 | | | 𝔨_rec 0.00442 (O2 reached 10,722 of 26,170 cells) |
| the same with O2 `cov2` | 11.824470 | 7 / 1,656 | 11.629254 | | 𝔨_rec 0.00474 (O2 on 11,022) |
| **the same on the base cover (COVER)**, O2 on all 9,817 | 11.612093 | 12 / 2,476 | 11.538899 | 11.609141 | 𝔨_rec 0.00264 (C₁^Γ 0.00253) |
| — without ζ₁ | 11.634974 | 11 / 2,210 | 11.475047 | 11.633104 | 𝔨_rec 0.00280 |

Read down the table:

- **The coarse table.** WPF's 𝔷′ and 𝔯_♯ come from sup_s1_S_o2.npz, whose 2,240 cells are 0.0625 × 0.125 × 0.125 in
  (t, σ, x), refined only where each quantity peaks. Enclosed on each cover cell by the same theorem (O2), 𝔷′ falls by
  0.225 decades (median), 𝔯_♯ by 1.19, 𝔷₁^u by 0.15 and 𝔷₂^u by 0.72, and W by 0.155 below the deep query. This is
  most of §2's "first-order letter-free parts" (+0.105 at the nodes) plus their share of the cell part: the table cell
  around a query cell is far larger than the query cell.
- **Then the zeroth order leads** (𝔤₁C_S^h at the x ≈ ±1 ends): per-piece forms take 0.010; refinement of the cover
  (PORT-B's refine_ent, which targets the largest weighted piece bound) changes nothing, because its target is not where
  the query's maximum sits.
- **ζ₀ removes the zeroth-order lead**: with 𝔲₀ = ζ₀·rule C and 𝔶₀^h = 10⁻⁶μ⁻², 𝔤₁C_S^h at the W cell falls from
  0.00331 to 0.00157 (−0.32 dec) and C_S^f from 0.00263 to 0.00118 (−0.35). But ζ₀ changes the cover cells' bounds, so
  PORT-B's refinement then builds a different cover (26,170 cells), on whose cells the O2 values (computed on the base
  cover's cells) reach only 41 % (`cov`, a cell inside a source) or 42 % (`cov2`, covered by sources). Building on the base
  cover itself (COVER) puts every O2 value in use: −0.212 at once.
- **ζ₁** raises the first order at the node floor's node (22, 32, 14) by 0.064 (11.4750 → 11.5389) and lowers it at the
  corner where W sits (𝔨_rec 0.00276 → 0.00256 after refinement, −0.033): W follows the corner. ζ₁'s vertex values
  were made from the evaluator's float letter-free parts, not from the O2 enclosures in use; a ζ₁ made from those is
  left (§7).

### 4.3 Refining the cover, and where W settles

On the base cover with every new choice (z0cb), REF steps (one refine_ent round, then a query):

| step | cover cells | W | refine + query CPU-s |
|---|---|---|---|
| query | 24,921 | 11.612093 | — |
| REF 1 | 24,977 | 11.605436 | 12 + 4 |
| REF 2 | 25,311 | 11.599899 | 14 + 4 |
| REF 3 | 26,987 | 11.596595 | 23 + 5 |
| REF 4 | 35,760 | 11.595850 | 81 + 5 |
| REF 5–7 | 35,760 | 11.595850 | 15 each (nothing hot) |
| point floor on the refined cover | | 11.594024 | |
| query with the query cells' own order-2 𝔷₁^u, 𝔷₂^u, 𝔯_♯ (`covq`, 2,832 cells) | 35,760 | **11.591370** | 317 |

Without ζ₁ the same steps give 11.633212, 11.631452, 11.631081, 11.630323, 11.629776 (46,178 cells at step 5), then
nothing; point floor 11.626718; `covq` 11.625240.

So W settles. On a given cover the query stands within 0.002–0.003 of the point floor after 11–12 levels, and the
cover's refinement stops lowering it after four rounds: **with these choices W settles at 11.5959 on the refined cover
(point floor 11.5940), and 11.5914 once the query cells carry their own order-2 parts**, 0.294 decades over the record.
At RC7cr's leaf the same steps give 11.609443, 11.602788, 11.597254, 11.593951, 11.593189 (35,739 cells), point floor
11.591274, `covq` 11.588716. What remains above the node floor (0.057) is the maximum sitting between the
evaluator's nodes, in the corner, not cell width; to go lower one has to lower the corner's 𝔨_rec, whose 96 % is
K_rec^r C₁^Γ — the first-order face constant along the face (a sup over q ≤ b by its definition, which the table
carries per piece).
