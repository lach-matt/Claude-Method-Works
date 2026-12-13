## G0b.4 Seed 2 (λ = 10^{−1/2}; computed)

**The provisional approximant.** It is built exactly as for seed 1 (G0 §6.3): the record's dnsolve5.py with the
record's data at λ = 10^{−1/2}, A = 1, on u ∈ [−10, −1.05], v ∈ [0, 3.6], with M = 16 at 132/264/528 rows and M = 24 at
264. It is the Richardson combination, Chebyshev-interpolated at degrees 40 × 48 (`fit_seed2.py`, `appC2_*.npz`).

**How far it can be trusted.**
- *Convergence.* Second order: difference ratios 3.7–4.0 in every field and region, including [−1.3, −1.1] × [2, 3.5].
- *Angular.* M = 24 against M = 16: ≤ 1.6 × 10⁻⁵ in m and ≤ 3 × 10⁻⁶ in s over D\*. This is much better than seed 1
  (5 × 10⁻³ in s). It agrees with rem:tl5-runs: the two coarser angular resolutions agree to v ≈ 3.5 (record).
- *Ricci residual of the fit.* Median 6 × 10⁻⁷, max 8.5 × 10⁻⁵ (at (u\*, ½)). The plain 528 run reaches 1.1 × 10⁻³.

**The geometry.**
- The wave's peak curvature is higher than at seed 1 (|Riem| ≤ 22.1 against 18.3; seed 4.8).
- But it is narrower in v, and the field amplitudes and the shift are much smaller: max |m| 0.12 against 0.47, and
  max |s| 0.76 against 6.07.
- The median curvature excess on the strip u ≥ −1.3 is 1.84 against 3.27 (all computed, `curvcmp.py`).
- The level-0 rates integrate these extended quantities, so seed 2's constants are lower:
  log₁₀F₀²(D\*) = 10.98 against 12.67.
- Same-level level 3: 11.61 against 16.50. This follows from seed 2's smaller deformation of the seed's Killing fields.

**The zeroth-order weights are seed 1's** (like for like, not re-optimised). Re-optimising for seed 2 could only lower
its numbers.

## G0b.5 The sweep with the careful count (computed; both seeds; D\* approximants restricted to u ≤ u\*)

{{TABLE}}

Reading the table:
- **The same-level term.** The careful count lowers it by 0.6–1.4 decades at seed 2 and by 2.0–3.5 at seed 1.
  Removing the orbit–leaf block of π^E entirely would lower it by only 0.02–0.67 more (diagnostic upper bound for
  lever 1).
- **The cross-level part.** Full minus floor is 6.4–7.9 decades at every u\*. Of this, 4.5–6.0 is μ^{−3/2}
  (μ\* = 10⁻³–10⁻⁴) and 0.6–1.9 is exponential.
  - The careful coefficients are an order of magnitude smaller than G0's in the median (test grid: ‖P₁‖ 1.0 and ‖P₀‖ 2.7
    against 13), and comparable at the maxima once the second-commutator terms are added.
  - They move μ\* at D\* from 10⁻⁵ to 10⁻⁴, which saves 1.5 decades of the polynomial factor.
- **M_w sits 4.9–10.7 decades below M₁**, the factor F of G0 §8, as before.

## G0b.7 Caveats, and what would still move seed 1's D\*

1. **Two items are estimates, not computations** (§G0b.3 item 6): the non-adjacent-level terms (a 50 % margin on ‖P₀‖)
   and the sup over φ (two phases). A factor 2 in the cross-level coefficients moves the result by about 0.9 decades
   through the μ-optimum (deduced: cost ≈ 3 log₁₀R_x + O(1)).
2. **The second-commutator term uses the global maxima of |∇Z|** (2.2 and 1.8). A pointwise |∇Z| would lower it. The
   version with |∇Z| ≤ 1 gives seed 1 D\* within 0.1 decade of the stated figure (computed: final2_s1.out against
   final3_s1.out at u\* = −2, −1.5).
3. **G0's caveats stand.** The provisional approximants are scoping objects. G (C_S) is a conservative product. Floating
   point and sampled grids are used throughout. Seed 2's weights are seed 1's.
4. **Next levers for seed 1's D\*, in order** (deduced, untested):
   - (i) bound |∇²h|_∞ by Gagliardo–Nirenberg interpolation between levels 2 and 3 on the cones. This replaces
     μ^{−3/2} by about μ^{−5/4} or less, worth about 1–3 decades;
   - (ii) re-optimise the zeroth-order weights with the level-3 bulk form (they were optimised at level 0);
   - (iii) a pointwise |∇Z|;
   - (iv) level-dependent μ_j.
   - Together, plausibly 2–4 decades. That would bring seed 1's D\* to or below the GO line, but it has not been shown.

## G0b.8 Files (all under `scratchpad/g0/`)

| file | what |
|---|---|
| `lvl3b.py` | careful level-3 data: π^Z, ∇π^Z, ∇²π^Z for T and E₁₃…E₂₄ (φ-derivatives by exact phase shifts); Γ′, ∇Γ′; exact spectral norms of P₁ (15 × 75) and P₀ (15 × 15, with the exact variation D𝓡); direction-resolved same-level coefficient; orbit–leaf diagnostic |
| `t_l3b.py` | controls: everything vanishes on the seed; agreement with lvl3.py on π^T, ∇π^T, Σ\|π^E\|² |
| `piblocks.py` | block structure of π^E and π^T; the shift |
| `comoving.py` | the co-moving-with-L̲ estimate |
| `gradZ.py` | \|∇T\|_k, \|∇E_ab\|_k |
| `final2.py`, `final3.py`, `final2_s*.out`, `final3_s*.out`, `final3_s*.json`, `cdb_s*.npz` | the re-evaluation (final2 with \|∇Z\| ≤ 1; final3 with the measured \|∇Z\|), both seeds, the u\* sweep, the μ-trade, M₁, M_w |
| `runs/d2_*.npz`, `runs/d2_*.log`, `fit_seed2.py`, `appC2_*.npz` | seed 2's provisional approximant |
| `curvcmp.py` | curvature, field and shift magnitudes, seed 1 against seed 2 |
| `b_*.md` | this report's parts |
