# RR43 — referee report, Chapter 50 (two crossing null dusts)

## Header

- Unit: RR43, Ch 50, chapters/80-two-dusts.md, lines 1–1377 of the unit row (the file has 1376 lines; all read).
- Paper directory: /home/user/Claude-Method-Works/research/warp-drive/paper/reader/
- Files read, md5 at start (line numbers below refer to these versions):
  - chapters/80-two-dusts.md  e5151c0c2863857cf900e2a2768a0e59  lines 1–1376 (the unit, read in full)
  - STYLE.md  991a0b238a9ae05b937fe81a2a2d67a4  (house style, for the patches)
  - chapters/02-setting.md  4329a7b16263b6ee023f64bba4456002  lines 80–130, 165–560 (background, Vaidya, domain,
    lem:eigen, gauge, profiles, lem:lorentz-margin, waves, lem:waves, lem:mean-leading, prop:limit)
  - chapters/03-theorems.md  96b8f1503762381ac56b273b9ce5a9e6  lines 1–175 (thm:main, prop:one-zero,
    eq:hawking-mass, prop:mean-mass, lem:gauge-propagation, proof of thm:main)
  - chapters/04-approximant.md  1550d9450c161b300ca0799a790f5547  lines 21–499 (def:two-scale … thm:approximant)
  - chapters/05-inequalities.md  62263e62b4a501ec3c15a33babd9bf6d  lines 1–174 (lem:sobolev, eq:mollifier,
    lem:mollifier, lem:energy, lem:transport)
  - chapters/06-uniform-existence.md  0a71c51e583ddcac225bdc83ea5cc7a3  lines 29–51, 176–215 (statement, Steps 1–4)
  - chapters/07-data.md  9180c9f3274c3a6318e9e69419f3b391  lines 1–60, 97–345 (thm:data, gauge hierarchy,
    lem:stage-data, lem:constraints-evolution)
  - chapters/08-horizon-mass.md  9699c1e5e14efa85b371c64f30630474  lines 3–52, 119–412 (notation,
    eq:remainder-pointwise, lem:round-spheres, lem:sphere-two-scale, proof of prop:one-zero, lem:quarter-turn,
    proof of prop:mean-mass)
  - chapters/95-standard-results.md  8060f7c5ec3f4d858cfd4281fd01d3e2  thm:std-sy-extension only
  - Cited literature: [Tou24], read by its arXiv identifier 2402.17530 (v2), pp. 1, 4, 7–15, for (1.18) on p. 9.
- Start: Fri Dec 18 06:58:11 UTC 2026. End: Fri Dec 18 07:19:02 UTC 2026 (date -u; the session was interrupted
  once and resumed, so the wall time between the two stamps is not the time spent).
- All 127 distinct cross-reference labels of the chapter resolve to a definition.

### What was checked by computation, and with which tool

sympy 1.14.0 under Python 3.13.18, exact symbolic algebra; scripts in checks/, each runnable on its own.

- checks/c1_ricci_kretschmann.py — full Riemann, Ricci and Kretschmann scalar of the five-dimensional round
  double-null metric −2e^(2σ) du dv + R² dΩ₃² (Hopf angles): every Ricci component of the chapter's lemma on the
  two-dust equations, the field equations Ric = (𝒜/R³) dv⊗dv + (ℬ/R³) du⊗du, and identity (vi),
  𝒦 = 72μ²/R⁸ + (8/3) e^(−4σ) 𝒜ℬ/R⁶. Two "False" lines are trigonometric non-simplification; the script shows the
  residual sin 2ϑ tan ϑ/2 + cos 2ϑ/2 − 1/2 is identically 0 (rewrite and numerics). PASS.
- checks/c2_identities.py — the constraint propagation ∂_v(R² C_u) = 0, ∂_u(R² C_v) = 0 modulo the evolution
  equations, ∂_v Y = 0, identities (i)–(v) of the identities lemma (μ_u, μ_v, R_uv, σ_uv, (R³)_uv, μ_uv, the two
  (e^(−2σ)R_u)_u, (e^(−2σ)R_v)_v, both chart forms with ψ_u = ℬ/(3R²R_u), ψ̃_v = 𝒜/(3R²R_v)), R_v = e^ψ f/2, and the
  derivative in the remark on the division constant. PASS.
- checks/c3_commutator_cpw.py — the commutator identity [[eq:two-dust-commutator]]: [□, L_in] − a_in □ − M_in L_in is
  of first order (no second-order coefficient survives); the formula [[eq:two-dust-cpw]] for Ric_AB of a 2+2 block
  metric independent of y, and its trace γ^(AB)Ric_AB = −α⁻¹□_h α, on random polynomial jets (exact zero). PASS.
- checks/c4_mixed_trace_N1.py — evidence for RR43-M1: ⟨W_TT^in, W_TT^out⟩_(γ0) for the Hopf form of both waves is a
  pure mixed harmonic in (θ1, θ2), and F1F2 of it is not identically zero (0.7038 at a sample point). PASS.
- checks/c5_slice_eigenvalue.py — evidence for RR43-m1: on ker dτ the background is G dR² + R² dΩ₃² with
  G = e^ψ(2 − e^ψ f) = 1 − (1 − e^ψ)² + e^(2ψ) μ/R², below 1 wherever e^ψ √μ < (1 − e^ψ) R. PASS.

Everything else (Christoffel symbols, the background proposition's Volterra system and its bounds, the domain lemma's
contractions, the transports and their boundary signs, the stage-zero lemma, the nonresonance symbol, the stages and
facts (L1)–(L7), the phase-shift lemma, Steps 1–8, the slice lemma, the stage data, the sphere and mass propositions,
the quarter turn) was checked by hand against the cited statements, opened in the files listed.

## Counts by grade

- M: 1
- m: 1
- n: 0

## Findings

### RR43-M1 (M) — the two-phase approximant theorem is false at N = 1

- Place: 80-two-dusts.md:747 (statement of [[thm:two-dust-approximant]]).
- Text: "For every N ≥ 1 and every smooth choice of stage data there are two-phase profiles g1, …, g_N, independent of
  λ, such that g_app = g0 + λ [g1] + Σ_(j=2)^N λ^j [g_j] is a two-phase approximant with N stages of order K = N − 1"
- What is wrong. A two-phase approximant must satisfy (E2₂) (line 552): the coefficient R^(0) of λ⁰ in the two-scale
  expansion of Ric^H(g_app) vanishes. By [[lem:two-dust-stage-zero]] (b) (lines 559–561), R^(0) = R^(0)_in + R^(0)_out
  − Ric(g0) + R^(0)_× + e^(−2σ) F1F2 q, where q is the λ²-profile's mixed part and R^(0)_× is bilinear in
  (W_in, W_out). With two phases a λ²-term enters R^(0) through −½ g^(ab)∂_a∂_b at the symbol −e^(−2σ) n1 n2
  ([[lem:two-dust-nonresonance]]), so R^(0) depends on g2, unlike the one-phase case, where g0⁻¹(dv, dv) = 0 makes
  R^(0) depend on g1 alone (proof of [[thm:approximant]]). At N = 1, g_app = g0 + λ [g1] carries no g2, so q = 0 and
  R^(0) keeps R^(0)_×. The proof itself shows this: the truncation "changes Ric^H by O(λ^(N−1))" (line 762), which is
  O(1) at N = 1, i.e. at the order of R^(0).
- Evidence that R^(0)_× ≠ 0. The chapter states it: "With χ_in = χ_out = 0 the mixed harmonics of R^(0) do not
  vanish: the two families interact at stage 0, and the interaction is removed by q" (line 614). Quantitatively,
  [[eq:two-dust-trace-mixed]] with ĝ_2 = 0 gives the angular trace of the mixed part of R^(0) as
  −2 g0^(uv) F1F2(−¼ · 2⟨W_TT^in, W_TT^out⟩_(γ0)) = g0^(uv) F1F2 ⟨W_TT^in, W_TT^out⟩_(γ0); checks/c4 computes
  ⟨W_TT^in, W_TT^out⟩_(γ0) = (4 a1 a2/(3R³))(sin⁴ϑ sin(θ1+θ2) + 2 sin⁴ϑ cos(θ1−θ2) − sin²ϑ sin(θ1+θ2)
  − 4 sin²ϑ cos θ1 cos θ2 + 2 cos θ1 cos θ2), a1 = A env(v) h(ζ), a2 = A₂ env₂(u) h(ζ), and F1F2 of it is
  nonzero (0.7038 at a1 = a2 = R = 1, ϑ = π/5, θ1 = 0.3, θ2 = 0.7). The families cross inside Ω₂ (the packet lies
  between the seed's horizon and the shell on Σ_τ0, and moves out while the shell moves in; [[rem:two-dust-scope]]),
  so the set where env(v) env₂(u) ≠ 0 meets Ω₂, and (E2₂) fails there.
- Impact. None downstream: every use takes N = K + 3 ≥ 9 (item 2 of [[thm:two-dusts]], [[thm:two-dust-data]],
  [[sec:two-dust-proof]]), and for N ≥ 2 the theorem and its proof are right (g2's mixed harmonics are kept, and the
  dropped terms change Ric^H only at O(λ^(N−1)) ⊂ O(λ)). Graded M because the statement as printed is false for one
  value of its parameter; no other result is affected.
- Repair (local, in patches.json): "For every N ≥ 1 and every smooth" -> "For every N ≥ 2 and every smooth".
  Optionally, the proof can add that for N ≥ 2 the profile g2, whose mixed harmonics are the q of
  [[lem:two-dust-stage-zero]], is kept, which is what (E2₂) needs. Confidence: high.

### RR43-m1 (m) — the large-λ step of the mean mass cites an argument whose spacelikeness step does not carry over

- Place: 80-two-dusts.md:1344–1345 (end of the proof of [[prop:two-dust-mean-mass]]).
- Text: "For λ beyond the λ* of [[lem:sphere-two-scale]] the bounds hold with a larger C, as in the proof of
  [[prop:mean-mass]]."
- What is wrong. The cited argument (08-horizon-mass.md, "Larger λ") obtains that the spheres are spacelike for g_λ
  from [[lem:eigen]] — g0 restricted to ker dτ has least eigenvalue 1 relative to the Euclidean product — together
  with ε1 < 3/5. Neither holds as stated on Ω₂. There, on ker dτ (dv = dR in the chart [[eq:two-dust-chart]]),
  g0 = G dR² + R² dΩ₃² with G = e^ψ(2 − e^ψ f) = 1 − (1 − e^ψ)² + e^(2ψ) μ/R² (checks/c5), and ψ < 0 behind the
  outgoing packet (ψ_u = ℬ/(3R²R_u) < 0 where ℬ > 0), so the least eigenvalue min(1, G) is below 1 wherever
  e^ψ √μ < (1 − e^ψ) R; the chapter itself only establishes G ≥ e^ψ (line 1073). And the chapter's ε1 is the number
  of [[lem:two-dust-domain]] (e), not one tied to 3/5.
- Why no result breaks. [[lem:two-dust-domain]] (e) states that Σ_τ stays spacelike for every Lorentzian g with
  |g − g0| ≤ ε1 on Ω₂; each S_(v,R) lies in a slice Σ_τ, so it is spacelike for g_λ, and the rest of the cited
  compactness argument (continuity of the area element and of Θ in (X, g, ∂g), −g(n⁺, n⁻) > 0, bounded radii,
  μ ≤ max_(Ω₂) μ) goes through unchanged.
- Repair (local, in patches.json): replace the last line of the proof by
  "the λ* of [[lem:sphere-two-scale]] the bounds hold with a larger C, as in the proof of [[prop:mean-mass]], with
  [[lem:two-dust-domain]] (e) in place of [[lem:eigen]]: Σ_τ, and so each sphere in it, is spacelike for g_λ. ∎"
  Confidence: high.

### Points examined and not reported

- Line 797, "In particular |w| ≤ M λ^(K−3) and |∂w| ≤ M λ^(K−4)": Step 1 gives C M rather than M; the statement is
  existential in M and the same convention is used in [[thm:uniform-existence]], so enlarging M makes it exact.
- The letter G names the background's set G, the profile G of [[eq:two-dust-ansatz]], G(R) of [[lem:two-dust-slice]],
  G1^𝔨, the local G_j := (g_j)_AB and, at line 1359, the group O(2) × O(2); each is defined where used.
- Lines 1370–1372: the L² limit uses the Euclidean square of the array while the stated means are g0-norms; positivity
  of the one gives nonvanishing of F_𝔨 W_TT^𝔨, hence of the other, as in the proof of [[thm:main]].
- [Tou24, (1.18), p. 9] is the strong coherence assumption min over the mixed phases v of |g0⁻¹(dv, dv)| ≥ c, on p. 9
  of arXiv 2402.17530v2, as cited; for two radial phases it holds for all mixed combinations, as the chapter says.

## Hardest steps checked and found right

1. Lemma on the two-dust equations and identities (i)–(vi), including the Kretschmann scalar with the 𝒜ℬ term and the
   decomposition 𝒦 = 4K_h² + 12|∇∇R|²/R² + 12(1 − |dR|²)²/R⁴ (by hand and c1, c2).
2. [[prop:two-dust-background]]: propagation of R_u < 0, the bound μ ≥ μ0 from μ_uv ≥ 0 and the data, trapping of
   {R = a}, the Volterra system with its a priori bounds and contraction, closedness of G with ∂G ⊂ {R = a}.
3. [[lem:two-dust-domain]] (a)–(f) and the outgoing speed c_out = y/(1 − y) ∈ (−1, 1]; the boundary signs
   b′ − c_out(b) < −1 and c_out(a) < 0 in [[lem:two-dust-transport]], and its constant.
4. [[lem:two-dust-commutator]] and the commutator transport for Ψ_𝔨 (c3).
5. Stage 0: R^(−1) = 0, the means equal the two-null-dust equations with the Isaacson fluxes (mean (4/3)A²env²R⁻³
   quartered to 𝒜/R³), the pure harmonics, the transport ∇_(ℓ_in) F1W_TT + ½(□v) F1W_TT = 0 with W ∝ R^(1/2) and
   □v = −3e^(−2σ)R_u/R, and D = O(λ).
6. [[lem:two-dust-nonresonance]]: symbol −e^(−2σ) n1 n2 + λ𝔮, no small divisors; strong coherence.
7. The stages' weight count including the cross contractions, and facts (L1)–(L7) (in particular (L3), (L4) with
   ω_in = e^(−4σ)[F2χ_out], and the ℓℓ signs −qω_inΨ_out and +qλ⁻¹(1 − 𝒫)s_out G2^out(ℓ_in, ℓ_in)).
8. Steps 1–8 of [[thm:two-dust-uniform]]: |∂w∂w|_k ≤ Cλ⁻³|∂w|_k², 2K − 5 ≥ K + 1 iff K ≥ 6, the closing choice
   M := C3(C_D + 1 + C_R) + 1, and the Stein extension in Step 8.
9. [[lem:two-dust-slice]]: G = e^ψ(2 − e^ψ f) ≥ e^ψ, H = 3/(R√G), det(A^ϑ − cA0) = −12c²/G + 8/R², c² = 2G/(3R²),
   consistent with [[lem:constraints-evolution]] at G = 1 + μ/r².
10. [[lem:two-dust-stage-data]]: the gauge hierarchy (α), (β) and the induction, the supports, Q× ∩ Σ_τ0 = ∅.
11. [[prop:two-dust-one-zero]]: θ⁺(g0) = 3e^ψ f/(R(2 − e^ψ f)), ∂_R R_v = e^ψ μ/R³, ∂_Rθ⁺ = 3e^ψ/μ at the zero;
    the independence of Th1⁺ from θ2 via [[eq:two-dust-theta]], the a1/a2 expansion and the colliding-plane-wave
    trace [[eq:two-dust-cpw]] (c3); the remainder C M λ^(K−5) ≤ Cλ; the margin μ(μ − √72 l5²) ≥ μ0(μ0 − √72 l5²);
    the reduction to (v) of the proof of [[prop:one-zero]], whose band uses only continuity of ∂_Rθ⁺(g0).
12. [[lem:two-dust-quarter-turn]]: D^λ(f∘ρ) = (D^(−λ)f)∘ρ with two phases, S-invariance of both waves and of χ_in,
    χ_out, S-invariance of the division, J* m1 = −m1; and Θ = 18e^(−2σ)R_uR_v/R² giving M[S](g0) = μ(S).
13. The convergence of item 4: Z(Φ_n) = n1 g0^(uv) or −n2 e^(−2σ), the cross term of zero mean, non-strong limit.

## Lines not reached

None: lines 1–1376 were all read.
