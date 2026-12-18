# RR50 — referee re-read findings

**Unit.** RR50: Ch 53, `chapters/83-localised-data.md`, lines 4954–6113 (106660 bytes): sec:loc-shells (setting,
def:loc-shell-solution, lem:loc-shell-ricci, lem:loc-shell-identities, prop:loc-shell-junction, rem:loc-shell-poisson,
def:loc-shell-data, prop:loc-shell-cones, lem:loc-shell-corner-large, lem:loc-shell-corner-small, thm:loc-shells,
prop:loc-shell-crossing, rem:loc-shell-scope) and sec:loc-kid (lem:loc-kid, lem:loc-kid-space, def:loc-charge,
lem:loc-continuity, prop:loc-projection). Every line of the unit was read in order.

**Files read** (P = research/warp-drive/paper/reader/):

| file | md5 | lines |
|---|---|---|
| P/chapters/83-localised-data.md | 68354adc351ffbe441295f0a5c702c6d | **4954–6113 (the unit)**; for cited statements 1–135, 545–700, 771–983, 1186–1225, 1598–1760, 2231–2440, and 647, 796 |
| P/chapters/47-s28-gluing.md | ff27c9de2bd6cbd8c60186085f543b21 | 39–80 (P*), 297–580 (sec:s28-solvability, lem:s28-setting, lem:v-3-2, C₆) |
| P/chapters/80-two-dusts.md | e5151c0c2863857cf900e2a2768a0e59 | 100–340 (lem:two-dust-equations, eq:two-dust-mass, prop:two-dust-background, eq:two-dust-volterra) |
| P/chapters/95-standard-results.md | 8060f7c5ec3f4d858cfd4281fd01d3e2 | 330–345 (thm:std-cd-constraints), 630–652 (thm:std-bh-embedding, thm:std-bh17-embedding) |
| P/chapters/98-references.md | 41ba2c4769ed902240c1cd372849abb1 | entries [Poi02], [LR20] (grep) |
| P/STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | whole |

**Times.** Start Fri Dec 18 07:04:00 UTC 2026; end Fri Dec 18 07:21:20 UTC 2026 (`date -u`). (The reading itself
ran across a context compaction; the timestamps are those printed by `date -u` at the start and at the end.)

**Checked by computation** (Python 3.13.18, sympy 1.14.0; exact symbolic or exact rational arithmetic throughout;
all scripts in `checks/`, each runs in a few seconds):

- `checks/c1_shell_identities.py` — full Ricci tensor of eq:loc-double-null with Ω = e^w, γ_ϑ = e^(2ϰ₁), e^(2ϰ₂),
  e^(2ϰ₃), b arbitrary functions of (u, v, ϑ): the first identity of lem:loc-shell-identities (Ric(L̲, ∂_ϑ), the
  coefficient L̲ ln(γ_ϑ^(3/2) e^(A_c+A_s) Ω⁻²) + 2∂_ϑ b), the angular-trace identity eq:loc-shell-trace including 𝔞
  (difference 0); its round case (6e^(−2σ)/R²)(RR_uv + 2R_uR_v + e^(2σ)) (difference 0); the singular coefficients of
  lem:loc-shell-ricci (b): 𝔖_k on an ingoing leaf from the jump rule [Γ^v_bd] − δ^v_d[Γ^a_ab] (difference 0),
  𝔖′_j = −[∂_u ln 𝒱] du ⊗ du (difference 0), and tr 𝔖_k = 0.
- `checks/c2_conventions_kid.py` — (A) the constraint signs of lem:loc-kid (a), ℋ = 2 Ein(n, n) and
  ℳ_i = Ein(n, e_i) with K = g(∇n, ·) (difference 0); (B) the pair 𝔨 = (−Y_s, N_s) of eq:racz-kid satisfies the first
  KID equation on a vacuum round slice, with G, κ, Y₀ of lem:racz-split-formulas and eq:racz-vacuum: both components
  residual 0, N_s² − G(Y_s^R)² − f = 0 and N_s √G = 1 (exact, e^ψ > 0); (C) the Lie-derivative components used in
  lem:loc-kid (c) and lem:loc-kid-space (b), round slice and Tangherlini chart.
- `checks/c3_index_chain.py` — the index chain of thm:loc-shells (d) (k_(N−1) = 6, k_(i−1) = 6k_i + 23,
  m_* = 6k_0 + 21) against the requirements m = 6k + 21 of thm:loc-cone-development and m_0 = 6k + 18 of
  def:loc-cone-data: m_* − 3 = 6k_0 + 18 ≥ 6k_k + 18, k_(k−1) − 5 = 6k_k + 18 ≥ k_k − 4, k_(j−1) − 4 ≥ 6k_j + 18,
  k_i − 4 ≥ 2, for N = 1..12; and the band bounds ϑ_a^(N) ≥ 2^(−N)ϑ_a, π/2 − ϑ_b^(N) ≥ 2^(−N)(π/2 − ϑ_b) of
  eq:loc-shell-bands on 2000 random rational bands.
- Literature: the three quotations of rem:loc-shell-poisson were checked against the text of Poisson, *A reformulation
  of the Barrabès–Israel null-shell formalism*, arXiv gr-qc/0207101 (retrieved by its identifier): abstract p. 1
  ("a simple characterization in terms of a mass density, a mass current, and an isotropic pressure"), p. 1 ("an
  independent impulsive tidal wave"), and (2.15) p. 4 — all verbatim.

**Counts by grade.** M: 0. m: 0. n: 1.

## Findings

### RR50-n1 (n) — a proof step cites the equation the proposition characterises instead of its hypothesis

- **Where.** P/chapters/83-localised-data.md:5172, proof of prop:loc-shell-junction (b).
- **Text.** "(b) By [[eq:loc-shell-einstein]] off the leaves, Ric(∂_ϑ, ∂_ϑ) = Ric(K_i, K_i) = 0 on each closed cell, so
  the left side"
- **What is wrong.** The hypothesis of prop:loc-shell-junction is only that each closed cell carries a class solution in
  double-null form; eq:loc-shell-einstein (with its δ-terms) is what part (d) characterises, and it is not assumed in
  (b). Off the leaves the two coincide (line 5021), so the step is right, but citing the shell equation makes (b)
  appear to presuppose the junction it is used to establish in (d). Part (a) argues the same fact from the hypothesis
  ("Off the leaves Ric(g) = q_in dv ⊗ dv + q_out du ⊗ du, and dv and du vanish on ∂_ϑ").
- **Evidence.** Statement of the proposition, lines 5125–5128; proof of (a), lines 5159–5160; line 5021.
- **Repair** (in patches.json): "(b) By [[eq:loc-shell-einstein]] off the leaves, Ric(∂_ϑ, ∂_ϑ) = Ric(K_i, K_i) = 0 on
  each closed cell, so the left side" → "(b) As in (a), dv and du vanish on ∂_ϑ and K_i, so Ric(∂_ϑ, ∂_ϑ) =
  Ric(K_i, K_i) = 0 on each closed cell; the left side".

## Hardest steps checked and found right

- lem:loc-shell-ricci (a)–(b): the distributional Ricci tensor of a continuous cellwise smooth metric, the
  δ-coefficient [Γ^v_bd] − δ^v_d[Γ^a_ab], the form of 𝔖_k and 𝔖′_j, and [∂_u ln 𝒱] = [tr χ̲] (c1 and by hand).
- lem:loc-shell-identities: both identities, including 𝔞 and the round case (c1).
- prop:loc-shell-junction (a)–(d): the jump of the torsion identity, the linear ODE along integral curves of L̲, the
  conservation law [[eq:loc-shell-conservation]] from the trace identity ([(∂_v b)²] = 0 given (J1)), (c) from the
  rearranged trace identity, and in (d) the divergence of X^a q_in^♯ with X = −𝒱∂_u − b𝒱∂_ϑ, X′ = −𝒱∂_v.
- prop:loc-shell-cones: the Raychaudhuri reduction to y″ − 2(ln Ω)′y′ + (1/3)(Σ(ℓ_i′)² + q_in)y = 0 with
  y = e^ϕ, the jump [∂_vϕ] = −m_k/3, [y′] = −m_k y/3, [tr χ] = −m_k, and the δ-part (γ_ϑ/(4Ω²))[∂_v b] of the second line.
- thm:loc-shells: band recursion and bounds (c3), the change of angle Φ_k (L̲ unchanged, b ↦ ∂_uΦ + b∂_ϑΦ, b on N_o
  shifted by −b(0, c_k, ·)), the covering of 𝒮_δ and the past-set property, the induction of (b)–(c), the
  derivative bookkeeping of (d) (c3), the widths λ_1, λ_(k+1)^out, δ_1 ≤ λ_k^out/3 ≤ δ_e and 𝒮_c ⊂ 𝒪, and
  "changing the angle back loses no derivative".
- lem:loc-shell-corner-small against sec:loc-cone-reduced case (I) (C_* = √2Ω/R, δ_* = √c_+/2 ≤ η/(8C_*), the corner
  inequality (u + δ_c)(v + δ_c) ≤ uv + δ_c(l_u + l_v + 1)); lem:loc-shell-corner-large against Steps 1–6 of the proof
  of thm:civp-large.
- prop:loc-shell-crossing: continuity of tr χ across {u = d_j} and tr χ̲ across {v = c_k}, f = −(R²/(9Ω²)) tr χ tr χ̲
  with Ω² = e^(2σ)/2, [μ] = 2e^(−2σ)R²R_u[R_v]; the contraction thresholds of (b); in (c) the hypotheses of
  prop:loc-cone-local (η ≤ π/8, data off [2η, π/2 − 2η]) and η0′ = η/2 for the band (3η/2, π/2 − 3η/2).
- lem:loc-kid (a)–(c) (constraint signs and the Killing pair, c2; the linearised Bianchi/divergence argument in
  Gaussian normal coordinates); lem:loc-kid-space (a) (trace identities, eq:loc-kid-second, eq:loc-kid-third, rank 15,
  ODE uniqueness and extension) and (b) (adjoint pairing, invariant pairs one-dimensional, c2).
- def:loc-charge (gauge seeds), lem:loc-continuity (application of sec:s28-solvability with weight parameter 1, the
  Sobolev claim (C) via thm:std-bh-embedding with sp = 6 > 4 and thm:std-bh17-embedding with (s, p, t, q) = (2, 2, 0, 4),
  ball radii, the contraction 2C₁C₆Cε², regularity at ∂𝒱, the residual eq:loc-continuity-res and
  eq:loc-continuity-m, continuity in s), and prop:loc-projection (a), (b) (intermediate value argument).

All lines of the unit were reached.
