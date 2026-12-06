## 0. Summary

**Provisional targets (computed: full-rule runs of COMB27's evaluator with all four changes; log₁₀ f/10 / log₁₀ ϱ_t,
rounded down to two decimals).** The rule row comes first; the same-floor row, the largest ϱ_t at the same rounded f, is
in brackets where it differs.

| case | present pins | all changes (C7; C7r in (2, ·)) | slack: K₃ = 1.08 L, per cell ×1.02 to ×1.08 | seed 1, chart g |
|---|---|---|---|---|
| (1, D_A) | −20.62 / −20.47 | **−21.13 / −21.09** (−21.13 / −20.37) | −21.14 to −21.16 / −21.06 to −21.09 (−20.35 to −20.56) | −20.87 / −20.52; slack 1.08: −20.91 / −20.58 |
| (2, D_A) | −19.53 / −19.41 | **−19.98 / −19.98** (−19.98 / −18.88); C7 −19.98 / −19.41 | −19.98 to −20.01 / −19.95 to −19.98 (−18.93 at 1.08) | — |
| (1, D*) | −27.70 / −27.53 | **−28.31 / −28.05** (−28.31 / −28.04) | −28.32 to −28.35 / −28.11 to −28.13 | −27.96 / −27.69; slack 1.08: −28.00 / −27.84 |
| (2, D*) | −24.70 / −24.66 | **−24.98 / −25.00**; C7 −25.13 / −25.01 | −25.03 to −25.05 / −25.01 to −25.03 | — |

- **Every present f pin must move down** (computed). The f pins fall by 0.43–0.61 decades in the element charts (0.28 in
  (2, D*) with K₃ = L), and by 0.25 and 0.26 in seed 1's chart g. Almost all of it is 𝒢^Φ in place of the program's conversion.
  ϱ_t at the rule row falls by up to 0.62. The same-floor rows recover it in the D_A cases, but not in D*.
- **What each change costs, in f/10 / ϱ/10 at the rule row** (computed; each against its own baseline):

| change | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| K₃ floored at L (§2) | −0.002 / −0.095 | 0 / 0 | −0.005 / −0.146 | 0 / 0 |
| K₃ replaced by L, with all changes (§7, C7r − C7) | ≡ floor | +0.004 / −0.568 (ϱ binds) | ≡ floor | **+0.148** / +0.015 |
| 𝒢^Φ, chart e (§4) | −0.508 / 0 | −0.428 / 0 | −0.617 / 0 | −0.457 / −0.042 (x re-chosen) |
| 𝒢^Φ, chart g (§4) | −0.254 / 0 | — | −0.258 / 0 | — |
| (d) faces on τ-slabs, with the strip (§5) | +0.005 / +0.005 | −0.018 / −0.018 | 0 / 0 | 0 / 0 |
| (b) one option per slab, on top of (d) (§5) | −0.00002 / −0.00002 | −0.00003 / −0.00003 | 0 (deduced; not run) | 0 (deduced; not run) |
| finer x grid, over K₃ ≥ L (§6) | +0.000 / +0.043 | 0 / 0 | +0.002 / −0.006 | 0 / 0 |
| slack ×1.02 / ×1.08, f only (§7) | −0.009 / −0.033 | −0.009 / −0.033 | −0.010 / −0.035 | −0.042 / −0.067 |

- **The offset (item 3; computed and deduced).** levelM_dz.py forms four constants as maxima over the *lists* of
  choices before the loop: HMAX (𝔥), R22 and R22Q (𝔵^ψ, 𝔵^ψ_q) and G1X (𝔤₁ = 1 + 2 max s_b). The text forms each with
  the row's own 𝔰₁, s_b and θ. Restricting the lists to one row lowers them, which raises the figure. Setting the four
  back to their list values reproduces the XSC records exactly in all four cases. **The per-row baseline is the text's.**
  The records are conservative by 0.008–0.016 decades at their own rows. That is not an error, but it gives targets away.
- **The production's margin (computed against read and estimated figures; §8).** In (1, D_A) the running production
  (p = 52, M = 184) has about seven decades on f. On ϱ the worst element, (2,1), has 1.26 decades at the present pin
  against an expected B₃ ≈ 1.2·10⁻²⁴, and 0.64 at C7's rule row. That is 0.06 if B-SOLV's chart factor ×3.8 applies in
  full. It is 1.2–2.5 decades at the same-floor row (1.36), in chart g (1.21), or with f pinned 0.05–0.10 lower on the front (2.3–2.5). The floor that
  p = 52 sets is 1.7 decades or more below every target, so p need not change; the own part at M = 184 is what is at
  stake. **In D\*** the present pins with P-RES2's worst-element factors need p ≈ 57–58 in (2, D\*) and 60–61 in
  (1, D\*), with one more in (1, D\*) at C7. That is two more than B-SOLV's sizing, which used older, looser targets.
  The (1, D\*) interior floor, ≈ 10⁻³³ once converged, then sits only 1.0 decade below the worst element (deduced).
- **What could not be settled** (§9): K₃ over D^κ (L is a proved lower bound, and 1.08 L an assumption); the strip
  extrapolation; which row is pinned once f binds; the production's certificates (none yet); B^Ξ under chart g; the
  per-element factors on layout B; the per-row constants inside the rule; and everything in D\*, which has no solve.
