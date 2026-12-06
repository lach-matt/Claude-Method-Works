# RIG-S1: Appendix C's targets in floating point with the modelling removed (S-RIG stage S1)

Report of the builder RIG-S1 (2026-12-04). I edited no repository file and committed nothing; one stray note that a backgrounded
`cd … &` wrote into reader/ at 11:29 was mine, untracked, and is removed (its text is in my notes). Everything ran from
`scratchpad/rig/` at autogroup nice 10 and nice 19, one job at a time, every background call under 100 minutes; the reference
solver and `scratchpad/bsolv/` were not touched; I read nothing under method/, drive/, extracted/ or recovered/. Labels:
**computed** (floating point, mine, scripts in `scratchpad/rig/`), **record** (G0w, S-RIG, P-RIG0 as drafted at 09:17, chapter
87), **deduced** (an argument given here). During the work the coordinator asked me to build to P-RIG0 (proofs/P-RIG0.md,
sec:tl5-hfxi, under review); §4 says what of it is built.

## In short

- **Containment holds.** levelS.py is G0w's program with switches; with every switch off it reproduces G0w's headline rows bit
  for bit in all four cases ((1, D_A) −20.7489 / −20.6662, (2, D_A) −19.5655 / −19.4569, (1, D*) −27.8124 / −27.3906, (2, D*)
  −24.6323 / −24.3382), the coupling recursion now running through an isolated module; the interpolants fixed in advance (υ, 𝔫,
  rates) reproduce G0w on G0w's grid; the per-node pipeline for a new node set reproduces G0w's per-letter data bit-exactly.
- **The rotation proxy exceeds the exact Lie derivatives** (computed with a new exact engine, words in Γ to length 3, sup over
  the S³ fibre): by 0.2–0.5 decades in the median and at the suprema, both seeds; at isolated nodes the exact mixing-group value is
  above the proxy by at most 0.37 decades. What the growth model understates is Λ_k, through its stand-in for the Γ′ terms (exact
  D̂Γ′ and D̂ℒ^BΓ′ lead): up to 1–3 decades at single nodes, +0.2 to +1.4 at the suprema. Its effect on the targets is ≤ 0.013 on f
  (exact Λ_k, Λ^R_k, growth ratios and the exact terms of def:tl5-hfxi-terms together).
- **Removing the modelling raises the targets.** 𝔷 from jets (pointwise): +0.18 to +0.41 decades (G0b's sup|∇T| = 1.41 is a D*
  maximum; it is 0.19–0.32 in D_A). D^κ with φ(τ₁, τ₂) and the rates' LP solved on τ: −0.02 to +0.68 (the rectangle's corner, where
  W sits, is outside D^κ; on G0w's nodes this is partly under-sampling of D^κ's corner). Thresholds from bounds: ≤ 0.0001.
- **P-RIG0's residual conversion lowers f by about one decade in every case** (𝒞_f = 2𝒮₀[𝒢] exceeds the program's sigN · 2√15√72
  R⁻⁴ by 1.01–1.14 decades: the k-frame norms of the residual's tensor fields carry 1/(cΩ̂²)-type factors the program's √15 ρ⁻¹
  leaves out), and **ϱ_t needs the factor 2 max 𝒢_J = 10^2.4 in D_A (under-sampled toward u = −2; G2ROW) and 10^4.0–10^4.5 in D***.
- **With everything built switched on** (G0w's grid, δ = 0), f / ϱ move by −0.57 / −0.50 (1, D_A), −0.86 / −0.94 (2, D_A), −0.21 /
  −0.49 (1, D*), −0.49 / −0.75 (2, D*) decades; the corrected ϱ_t falls by 2.9–5.0 decades. Table in §5.
- **Rate margin:** 0.030–0.045 decades per 1 %: δ = 0.1 / 0.5 / 1 % costs ≤ 0.0045 / 0.023 / 0.045.
- **Dense grid:** DENSE-SHORT
- **C1: report.** The float targets fall by more than 0.2 decades in all four cases; the fall comes from the residual conversion
  (and the ϱ_t factor) that P-RIG0 states, not from sampling or the removed models, which raise the targets. Details and what to
  decide in §8.
