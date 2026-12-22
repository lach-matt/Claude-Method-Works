## 4. Validation

**The report's table is the builder's data.** I recomputed every ratio in §3 from `out/val_s1.json`, `val_s2.json` and
`val_s1b.json`; each row matches.

**Re-run, one cell per seed and one on chart B**, from a fresh copy with the builder's `fl/run_*` removed so that gres ran
again (`S/rphic/plan_r1.json`, `plan_r2.json`; `out/vcell_r1.log`, `vcell_r2.log`, `val_r1.json`, `val_r2.json`):

| cell (half-widths t/σ/x) | μ | 𝒢^Φ max, k1–k(max), enclosure | gres v5 (v4 at k4) | 𝒢^Φ_(k) at the top k, enclosure / v5w | time |
|---|---|---|---|---|---|
| seed 1 S1(2,1) u*, 2⁻⁵/2⁻⁵/2⁻⁵ | 1 | 76.809 / 480.215 / 7,490.84 | 49.289 / 149.708 / 623.432 | 16,894.2 / 1,981.7 | gres 202 s, phic 74 s |
| seed 2 S2(1,0) u*, 2⁻⁵/2⁻⁵/2⁻⁵ | 1 | 136.803 / 371.906 / 1,603.97 | 130.145 / 341.003 / 1,412.36 | 4,288.30 / 3,201.53 | gres 184 s, phic 66 s |
| | 3e-6 | 133.773 / 267.691 / 545.974 / 1,093.53 | 127.801 / 250.486 / 491.278 / 1,014.93 | 5,163.05 / 3,908.50 (v4w) | phic 455 s |
| seed 2 S2(0,1), chart B, 2⁻⁵/2⁻⁴/2⁻⁴ | 1 | 0.35049 / 0.97845 / 4.33505 | 0.31802 / 0.80584 / 2.99136 | 15.4094 / 6.25384 | gres 183 s, phic 64 s |

Every figure reproduces to the last printed digit, the gres floats (v4 and v5, both μ) included.

**The float side is gres5 at the cell's own nodes.** `val.run_gres` writes a `grid.npz` of the cell's 3 × 3 × 3 nodes
and runs gres5 on it (9 (t, σ)-nodes in the element, 3 x-nodes each); the comparison takes gres's maximum over those
27 nodes. So the floats' p^(i) is a maximum over the cell's three x-nodes, which span 1/16 of the x-range: D2 in its
shortest form. That is why the seed-1 u* cell is ×12 at μ = 1 and every other cell is within ×1.9 at k3 with t at 2⁻⁵:
at S1(2,1) the supremum of p over x lies far from x ∈ [−0.25, −0.1875] (§5, F2).

## 5. The four findings

**F2 (gres understates the text at μ = 1): true as measured; stated too broadly** (m3).

⟦F2⟧

⟦F1F4⟧

**Which repository figures rest on gres's floats, and how far each would move.**

⟦REPO⟧
