## RIG-S1.8 The C1 verdict (deduced from §3–§7)

**C1 is reached: report before the rigorous layer is built.** Against G0w, the float targets of S1 with everything built
switched on fall by 0.21–0.86 decades in f, by 0.49–0.95 in ϱ, and the corrected ϱ_t by 2.9–5.0 decades (§5); all four exceed the
checkpoint's 0.2.

The decomposition says where the fall comes from, and it is not where S-RIG expected:
- **Sampling and the removed models do not lower the targets; they raise them.** The rotation proxy and the growth model were
  conservative (§2), the exact Λ_k and terms move f by ≤ 0.013, and 𝔷 from jets and D^κ raise the targets by up to 1 decade
  together. The dense grid (§7) DENSE-C1.
- **The residual conversion does.** P-RIG0's lem:tl5-hfxi-residual bounds μ^(k/2)|ℒ^J R̂ic| by 𝒢_J B^Ξ with B^Ξ the bound of the
  f̃_ab's μ-weighted chart derivatives; the program used |2R̂ic| ≤ 2√15 √72 R⁻⁴ f with 7^(j′/2) per order. The two differ by
  ≈ 1.0–1.1 decades, nearly uniformly over the domain, because the eight tensor fields 𝒲_q of eq:tl5-hf-residual have k-frame norms
  with 1/(cΩ̂²)-type factors (the frame of def:tl5-hf-frame normalises T, not dv), and because the lemma sums the terms (triangle
  inequality over q, U, α) where the program took a Frobenius-type √15. So f falls by ≈ 1 decade at fixed everything else, and the
  split moves ϱ with it.
- **ϱ_t is a different quantity from ϱ** (P-RIG0's correction 3): with the factor 2 max_(|J|≤3) 𝒢_J(1), which grows with the chart's
  t′(u) = 1/(h|u + 1|), ϱ_t falls by 2.4–2.6 decades in D_A and 4.0–4.5 in D* below ϱ/10.

**What I recommend deciding before S2–S4.** (1) Whether Appendix C's targets are re-pinned to the S1 numbers of §5 (f/10 and the
corrected ϱ_t), which are what P-RIG0's statements give on the provisional background; the certificates B_ij must then meet
targets one decade lower in f and 2.4–5 decades lower in ϱ_t. (2) Whether the residual lemma's constant can be sharpened before
that: the product of sups in place of the sup of products (gres.py) costs little, but the triangle-inequality sum over the eight
𝒲_q and over (U, α), and the chart factors 𝒩_α at μ = 1 for ϱ, are where the decades are; a Frobenius form of (a) and a chart
adapted near u* (where t′ is large) are the obvious levers. (3) The remaining S1 items below, which do not move the verdict.

**What S1 has not done** (each with its script):
- the terms ℱ_(m,ϰ), ℱ′_m of def:tl5-hfxi-terms (they need 𝔭¹_K, 𝔭⁰_K through the 𝔏-recursion and the recovery's ℛ^D, ℛ^Y; they
  stay in the program's product form with exact factors);
- the past faces of the face constants on τ₁ = const (still u-columns, a shift ≤ 0.03 in u);
- the dense grid for the other three cases (§7) and the local ascent from the largest values of each aggregate (not built: the
  aggregates W, S_F, S_M are face-dependent, so an ascent needs the face tables evaluated off the nodes; the dense node sets and
  the admissibility factor stand in for it here);
- υ, 𝔫 off G0w's nodes are exercised only on the dense node set of (1, D_A).
