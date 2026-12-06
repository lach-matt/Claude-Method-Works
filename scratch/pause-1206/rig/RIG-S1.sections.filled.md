## RIG-S1.2 The rotation proxy against the exact Lie derivatives (interim note, computed)

Measured first, as S-RIG asked, at the nodes of the growth grid itself (every other node in t, σ and x, and the t-row u = −1.1:
13 × 10 × 5 = 650 nodes per seed, 300 in D_A), so that exact and model meet at the same points; words in Γ up to length 3; the
sup over the S³ fibre; `lamexc/`, `compare_lam.py`, `cmp_s1_sub2f.json`, `cmp_s2_sub2f.json`.

**The rotation proxy exceeds the exact derivatives.** On the words of mixing letters only (the proxy's own domain:
\|∂_θ^b π^Z_frame\| with its (∂_θ + 2)^b frame factor), log₁₀ exact/proxy, seed 1, b = 1, 2, 3:

| group | median | 90 % | max | sup ratio, all | sup ratio, D_A |
|---|---|---|---|---|---|
| T | −0.24 / −0.40 / −0.55 | −0.11 / −0.23 / −0.29 | −0.07 / −0.04 / −0.03 | −0.19 / −0.23 / −0.20 | −0.21 / −0.39 / −0.41 |
| mixing (the program's quadrature over the four) | −0.29 / −0.48 / −0.49 | −0.05 / −0.14 / −0.12 | +0.37 / +0.03 / +0.21 | −0.12 / −0.15 / −0.04 | −0.23 / −0.38 / −0.22 |
| mixing, each field separately | −0.37 / −0.52 / −0.52 | | +0.36 / +0.03 / +0.21 | −0.13 / −0.16 / −0.04 | |

Seed 2 (its lattice with the Γ′-family words exact to s ≤ 1 and the curvature words to k ≤ 2, bounds above): T −0.24 / −0.38 /
−0.53 median, max −0.06 / −0.07 / −0.11; mixing −0.26 / −0.43 / −0.42 median, max +0.37 / +0.03 / +0.21; sup ratios (all) −0.19 /
−0.35 / −0.69 (T) and −0.08 / −0.39 / −0.29 (mixing).

So the proxy is conservative by 0.2–0.5 decades at most nodes and at the level of the suprema; at isolated nodes the exact
mixing-group value exceeds it, by at most 0.37 decades (b = 1) and 0.21 (b = 3). The model's sequences as the couplings use
them are over-estimates too: the sup over words (the program's grouping) is ≤ the model at every node (sup ratios −0.12 /
−0.15 / −0.04 for s = 1, 2, 3), the quadrature over words far below it (medians −0.27 / −0.57 / −0.84, sup ratios −0.26 / −0.51
/ −0.68).

**What the model understates is Λ_k, through its Γ′ terms, not through the rotations.** levelG forms Λ_k from the sup sequence
with 1.5 rD X_k and 1.5 rD² X_(k+1) standing for the Γ′ and D̂Γ′ terms; the exact Λ_k (π, Γ′, D̂Γ′ and D̂ℒ^BΓ′, \|B\| ≤ k − 1) is
led by D̂Γ′ and D̂ℒ^BΓ′ at every node with s ≥ 1 and at 97 % of nodes with s = 0. log₁₀ exact/model, k = 1 … 4: median +0.18 /
+0.22 / +0.14 / −0.03, 90 % +0.67 / +0.62 / +0.88 / +1.61, max +1.1 / +1.1 / +2.2 / +3.1; sup ratio +0.19 / −0.23 / +0.61 / +1.43
(D_A: +0.20 / −0.21 / +0.23 / +0.92). Λ_4's s = 3 part is the complex-expansion bound, which exceeds the exact sups by ≤ 0.3
decades (median 0) where both were computed. Λ^R_k: sup ratio −0.26 / −0.47 / +0.36 / +1.16. Seed 2: Λ_k median +0.14 / +0.19 / +0.19 / −0.08, max +1.1 / +1.2 / +2.1 / +2.6, sup ratio +0.08 / +0.18 / +0.65 / +1.38 (D_A −0.05 / −0.41 / −0.40 / +0.17).

**Its effect on the targets is small** (levelS with RIG_LAM: exact Λ_k, Λ^R_k and the couplings' growth ratios,
lattice-interpolated): (1, D_A) f +0.011, ϱ +0.082; (1, D*) f −0.013, ϱ +0.130 (k₃ moves by +17 % and −24 %; Λ_k enters k₃
weighted ν^(k/2)). Adding the exact terms of def:tl5-hfxi-terms (RIG_MEX) changes f by < 0.002 more.

## RIG-S1.3 The containment check on G0w's grid (computed)

**Where nothing changes, G0w is reproduced exactly.** levelS with every switch off, the coupling recursion now running through
coupling_rec.py, gives every rule row of G0w's runs bit for bit: (1, D_A) −20.7489 / −20.6662 (= srig's E0), (1, D*) −27.8124 /
−27.3906 (= g0w/levelV_s1_4_-1.1_vH_w5.json), (2, D_A) −19.5655 / −19.4569 (= g0w/levelV_s2_4_-2.0_vH_w5.json) and (2, D*) −24.6323 / −24.3382 (G0w's headline rows; the
record's cr = 0.1 rows of that case come from G0w's multi-μ file and are not compared). The interpolants fixed in advance (RIG_LOAD: υ, 𝔫 and the rates
read back from the saved node choices as continuous multilinear / piecewise-linear functions) reproduce G0w exactly on G0w's
grid ((1, D_A), every rule row), as they must, since they equal the choices at the nodes. The per-node pipeline that a new node
set needs (prep_nodes.py) reproduces G0w's cdb_s1.npz and exactm_s1.npz bit-exactly on G0w's nodes; mexact's m = 0 terms equal
exactm's to 1e-5; zfields reproduces G0b's sup\|∇T\| = 1.41.

**Each change separately** (log₁₀ f / ϱ and their differences to G0w; G0w's grid; δ = 0 unless stated):

| change | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| G0w (base, reproduced) | -20.7489 / -20.6662 | -19.5655 / -19.4569 | -27.8124 / -27.3906 | -24.6323 / -24.3382 |
| exact Λ_k, Λ^R_k, growth ratios (lam) | +0.011 / +0.082 | -0.004 / -0.001 | -0.013 / +0.130 | -0.000 / -0.206 |
| + exact terms of def:tl5-hfxi-terms (mex) | +0.011 / +0.063 | -0.004 / +0.015 | -0.011 / +0.117 | — |
| 𝔷 from jets, pointwise (zpt) | +0.407 / +0.407 | +0.182 / +0.182 | +0.298 / +0.298 | +0.185 / +0.185 |
| D^κ, φ(τ₁, τ₂), LP on τ (tilt1) | +0.146 / +0.146 | -0.017 / -0.017 | +0.675 / +0.675 | +0.316 / +0.316 |
| thresholds from bounds (thr) | +0.000 / +0.000 | +0.000 / +0.000 | +0.000 / +0.000 | — |
| residual conversion 𝒞_f = 2𝒮₀[𝒢] (gres) | -1.016 / -1.000 | -1.011 / -0.526 | -1.131 / -1.475 | -0.928 / -1.204 |
| all of these (allP) | -0.571 / -0.503 | -0.855 / -0.935 | -0.209 / -0.486 | -0.486 / -0.752 |
| all, δ = 0.5 % | -0.590 / -0.522 | -0.870 / -0.950 | — | — |

(f / ϱ: log₁₀ of the two rule targets' f and ϱ before the division by 10; "—": not run in that case. The D_A rows of gres and
allP are runs with 𝒢 interpolated as a ratio to the program's G_j; §5 has the row at u = −2.)

Reading the table:
- **Exact Λ_k and growth ratios (lam), exact terms (mex):** ≤ 0.013 on f, +0.06 to +0.13 on ϱ (the model's couplings' growth was an
  over-estimate; its Λ_k an under-estimate that enters k₃ weighted ν^(k/2)).
- **𝔷 from jets:** G0b's constants were maxima over the whole grid of the mixing fields at one phase; from jets, DZ1 (max over the six
  rotations) is 2.12 in D_A and 2.55 in D* (program 2.19), sup\|∇T\| is 0.32 in D_A and 1.41 in D* (program 1.41), and \|D̂²Z\| is up to
  1.52 times the Killing estimate in D* (≤ 0.99 in D_A). Domain sups (z): +0.29 at (1, D_A); pointwise (zpt, which the recovery
  lemma allows, 𝔷_Z being pointwise): +0.41 at (1, D_A), +0.30 at (1, D*). S-RIG expected ≤ 0.003: sup\|∇T\| enters 𝔨_rec through
  ZT/\|T\|, and \|T\| is small near the horizon.
- **D^κ with φ(τ₁, τ₂) (tilt1):** +0.15 at (1, D_A), +0.68 at (1, D*). W falls: the rectangle's corner (u*, v*), where W sits, is not
  in D^κ, and at the τ-corner (u* − 0.03, v* − 0.08 to −0.09) the pointwise factor is smaller. The past faces of the face constants are
  still u-columns (a shift ≤ 0.03 in u from the τ-faces); the closing's faces follow τ₁ = t and τ₂ = t. The rates must then be functions
  of (τ₁, τ₂): G0w's node rates evaluated at τ need an admissibility margin of 11.7 % at (1, D_A) (λ_max 1.117), a cost of ≈ 0.5
  decades; re-solving the LP with the rates as piecewise-linear functions of (τ₁, τ₂) (rigio.lp_rates_tilt) gives rates admissible at
  every node of D^κ (λ_max 0.9995 at (1, D_A), 0.998 at (1, D*)).
- **Thresholds from bounds (thr):** +0.0001 at (1, D_A) (c(−2) = 0.375 in place of the node's 0.3778 in 𝔰_θ), 0 at (1, D*).
- **The residual conversion (gres):** −1.02 / −1.00 at (1, D_A), −1.13 / −1.48 at (1, D*): log₁₀ 𝒞_f 3.747 → 4.767 and 4.277 → 5.417.

## RIG-S1.4 Building to P-RIG0 (sec:tl5-hfxi as drafted; computed)

1. **The coupling recursion (lem:tl5-hfxi-couplings).** recursion() in coupling_rec.py is levelG's couplings() unchanged, and it is
   eq:tl5-hfxi-recursion: mv ↔ ℳ_(m,ϰ), (P2 + P1)w and P3 + P0 ↔ ℱ_(m,ϰ), Q11 ↔ ℋ_m, X11 ↔ ℋ′_m, √7 cs_x + P2_x + … ↔ ℳ′_m + ℱ′_m.
   The inputs, against the four items P-RIG0 lists:
   - *m ≥ 1 from the growth model:* replaced. ℳ_(m,ϰ), ℳ_m, ℳ′_m, ℋ_m, ℋ′_m (m = 1, 2, 3) are computed exactly by mexact.py as the
     norms def:tl5-hfxi-terms defines, over the words K of length m + 1, from the leading coefficients 𝔭²_K = −ℒ^(Z₁…Z_m)(π^(Z_(m+1)))^♯♯
     (𝔏_W acts on 𝔭² as ℒ_W, def:tl5-hf-triples) and the recovery map's V- and L-parts. Against the program's inputs they are lower in
     the median (−0.08 to −0.18), with sup ratios from −0.7 to +0.35. **Not built:** ℱ_(m,ϰ), ℱ′_m, which need 𝔭¹_K and 𝔭⁰_K through the
     𝔏-recursion with its Γ′ terms and the parts ℛ^D, ℛ^Y; they stay in the program's product form (P1, P0 × the exact growth ratios of
     lamexc, P2, P3 with 𝔷 from jets). They enter only the cross-level couplings (weighted μ^(1/2) at least) and 𝒜.
   - *DZ1 hard-coded, 𝔷₂ by the Killing estimate:* replaced by jets (zfields.py), pointwise.
   - *m = 0 over three phases:* checked over the torus: mexact's m = 0 terms (16 phases on [0, π/4]², a fundamental domain) equal
     G0c's three-phase exactm to 1e-5, so the m = 0 inputs stand; the pipeline keeps the node values at m = 0 (the lattice
     interpolation of mexact would add up to 0.86 decades of interpolation error there).
   - *√7 cs_x:* replaced by the exact ℳ′_m (all m), which is 0.11–0.23 decades below √7 cs_x at the suprema.
2. **The residual conversion (lem:tl5-hfxi-residual).** gres.py computes 𝒢_J(V) at the nodes of a lattice (13 × 10 (u, v) nodes, the
   sup over S³ by 9 x-nodes and the phases), 𝒢_(j′)(μ) = (Σ_(\|J\|=j′) 𝒢_J²)^(1/2), and levelS forms 𝒞_f = 2𝒮₀[𝒢^q] with the program's
   𝔮_(jj′), in place of sigN · 2√15 √72 R⁻⁴. 2𝒢_(j′) exceeds the program's 7^(j′/2) · 2√15√72 R⁻⁴ by +0.63 … +0.87 (j′ = 0), +0.94 …
   +1.17 (1), +1.05 … +1.35 (2–4) decades, nearly uniformly over the domain; the k-frame norms of the eight 𝒲_q carry
   1/(cΩ̂²)-type factors (dv² has \|dv\|² ∼ 1/\|T\|²) that the program's √15 ρ⁻¹ leaves out. 𝒞_f rises by 1.02 (D_A, seed 1) and 1.14
   (D*, seed 1) decades: (2, D_A) 3.740 → 4.753 (+1.01), (2, D*) 4.239 → 5.313 (+1.07).
3. **ϱ_t with the factor (part (d)).** 2 max_ℓ max_(\|J\|≤3) 𝒢_J(1) over the lattice nodes of each domain: 10^2.42 (D_A, seed 1),
   10^4.47 (D*, seed 1), 10^4.05 (D*, seed 2); in D_A the lattice gives 10^2.42 for both seeds at its last D_A node (u = −2.4995, v = ½), under-sampled
toward u* = −2: G2ROW. The program's ϱ_t = ϱ/10 and the corrected ϱ_t = ϱ/(10 · 2 max 𝒢_J) are both in the table of
   §5. The factor grows with t′(u) = 1/(h\|u + 1\|) (the chart's u-derivatives), from 10^0.1 at u = −10 to 10^3.7 at u = −1.26.
4. **Thresholds (lem:tl5-hfxi-thresholds (b)).** 𝔰₁^Ξ := min(min(𝔰_♭, 1/(2k₃^Ξ))/2, c_*κ_m/2, 𝔰_θ^Ξ) with k₃^Ξ the sup of k₃ over the
   grid (floating point: S2 replaces it by an enclosure) and 𝔰_θ^Ξ from the closed form c(u) = (1 − u⁻²)/2 at u* and at −10 (a lower
   bound of 𝔰_(θ,v); the program took c at the last node). One 𝔰₁^Ξ per parameter row, fixed first; the constants use HMAX ≥ 𝔰₁^Ξ,
   which (c) allows (each nondecreasing in 𝔰₁). 𝔵^(z,Ξ) = (5/8)(1 − 𝔰₁^Ξ)⁻¹ 𝔰₁^Ξ k₃^Ξ, taken at the grid level above it as before.
5. **δ_w as a budget of its own (lem:tl5-hfxi-data).** RIG_DW = β sets δ^Ξ := β ε̄ in A_ψ = η_ψ^(−1/2) δ^Ξ + η_ψ⁻¹(ε^ψ + ε_M^ψ) (so K_a =
   β η^(−1/2) + η⁻¹ and K_c = 4K_a/η). **The budget used is δ^Ξ := ε̄ (β = 1)**, which leaves the numbers as they are and turns the
   program's assumption δ_w ≤ ε into a stated condition on the data on N: δ_w ≤ δ^Ξ = ε̄, with ε̄ per case in §5 (e.g. 10^(−16.56) at
   (1, D_A) with everything on), which part (b) reduces to bounds of Ψ_I, D̂Ψ_I and H on N.

## RIG-S1.6 The rate margin δ (computed)

Every rate times (1 + δ) after the LP (on G0w's grid, where the rates are the piecewise-linear interpolants of the LP's node values,
φ their exact integral, as in G0w):

| case | δ = 0.1 % | 0.5 % | 1 % | per 1 % |
|---|---|---|---|---|
| (1, D_A), the program (G0w) | −0.0045 | −0.0225 | −0.0451 | 0.045 (S-RIG E5: 0.045) |
| (1, D_A), everything on (allP) | −0.0037 | −0.0183 | −0.0366 | 0.037 (the closing binds there) |
| (2, D_A), everything on (allP) | −0.0030 | −0.0147 | −0.0295 | 0.030 |

The cost is linear in δ and small for δ ≤ 1 %. What δ the fixed-in-advance rates need between G0w's nodes is the dense grid's
measurement (§7): the admissibility factor at the dense nodes of the rates interpolated from G0w's LP.
