## 6. What WP-D must hand over for R2

Through SLAB-G's provider interface (§2.4; `provider.cell(name, C, ids)` → `slabg.IV` of shape (n cells, m leaf pieces),
`prov.labels[name]`), for every cell of a cover of D^κ (`slabg.Cells`: exact Fraction rectangles [u₀, u₁] × [v₀, v₁]
clipped to D^κ) and every leaf piece, an outward enclosure of the point function over the cell times the piece. The rate
test reads the **upper ends** of the first group and the **lower ends** of the second:

| name | count | what it is (text) | used as |
|---|---|---|---|
| `B_k_l`, 0 ≤ k ≤ l ≤ 3 | 10 | the entries of 𝔅 = 2Ω̂²(𝔟_ϰλ): 2Ω̂² × the largest eigenvalue of ℬ_ϰϰ (either sign) on the diagonal, 2Ω̂² × ‖ℬ_ϰλ‖ ≥ 0 off it (def:tl5-hf-blocks, 87:3837) | upper |
| `sqcO3` | 1 | √c Ω̂³ (eq:tl5-hf-bn, 87:4268) | upper |
| `M_m_k`, m = 0..3, k ∈ {+, −, ∥} | 12 | ℳ_(m,ϰ) (def:tl5-hfxi-terms, 87:10052); or `M_m` (4) with lem:tl5-hfxi-couplings (c)'s 2^(−1/2) on ± | upper |
| `F_m_k`, m = 0..3, k ∈ {+, −, ∥, 0} | 16 | ℱ_(m,ϰ); or `FD_m`, `FY_m` (8) with (c)'s ℱ^D_m, ℱ^Y_m | upper |
| `H_m`, m = 0..3 | 4 | ℋ_m | upper |
| `Eo_k`, `Ei_k`, k = 0..3 | 8 | the diagonals of E_o = diag(cΩ̂², 0, cΩ̂², 2Ω̂²z̲), E_i = diag(0, Ω̂², Ω̂², 2Ω̂²z) (two are 0 by definition) | lower |

That is 43 upper enclosures per cell and piece in the per-component form (27 in the reduced form ℳ_m, ℱ^D_m, ℱ^Y_m)
and 6 lower ones. ℳ′_m, ℱ′_m, ℋ′_m, 𝒜^Ξ, 𝒬^Ξ and 𝔮^Ξ are **not** needed by the rate test. Everything else is exact and
not WP-D's: μ (`stub.MU_EXACT`), ϑ₁, ϑ₂ (the case's pair, as the Fractions of the floats the evaluator uses), κ = κ′ = 1/100,
u*, v* = 7/2, and the rates (R1's `PLRate`s, `r1/rates_<case>.json`).

Three conditions on what is handed over:

1. **Coverage to u*.** The cover is of D^κ, and the evaluator's u-grid stops short of u*: at (1, D_A) the last node is
   −2.0228 and u* = −2, so a strip of width 0.023 in u (25 of the 846 grid cells at (1, D_A)) has no evaluator data at
   all; the stub continues the last node constantly there, which is not even a reading. WP-D's enclosures must reach u*
   (the other cases in §5).
2. **Cell enclosures, not node values.** The stub's 'nodes' leaf reading is a reading at the evaluator's x nodes; a proved
   provider must enclose the supremum over each leaf piece (the 'intervals' or 'whole' form). §5 shows what each reading
   costs on the stub.
3. **Where precision matters.** The rates feel the m = 0 couplings and 𝔅; they do not feel the m ≥ 1 inputs (scaling all of
   them by 3 moves the node λ_max by less than 0.001 at (1, D_A), §5.3). So loose enclosures of ℳ_m, ℱ_m, ℋ_m for
   m = 1..3 cost nothing here, and tight ones of ℱ_(0,ϰ), ℳ_(0,ϰ), ℋ_0 are what decides the test. ℱ_(0,ϰ) is the
   input with no jets-based float at all today (§2).
