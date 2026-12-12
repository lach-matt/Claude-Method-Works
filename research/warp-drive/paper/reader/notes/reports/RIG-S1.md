# RIG-S1: Appendix C's targets in floating point with the modelling removed (S-RIG stage S1)

Report of the builder RIG-S1 (2026-12-04). I edited no repository file and committed nothing; one stray note that a
backgrounded `cd … &` wrote into reader/ at 11:29 was mine, untracked, and is removed (its text is in my notes).
Everything ran from `scratchpad/rig/` at autogroup nice 10 and nice 19, one job at a time, every background call under
100 minutes; the reference solver and `scratchpad/bsolv/` were not touched; I read nothing under method/, drive/,
extracted/ or recovered/. Labels: **computed** (floating point, mine, scripts in `scratchpad/rig/`), **record** (G0w,
S-RIG, P-RIG0 as drafted at 09:17, chapter 87), **deduced** (an argument given here). During the work the coordinator
asked me to build to P-RIG0 (proofs/P-RIG0.md, sec:tl5-hfxi, under review); §4 says what of it is built.

## In short

- **Containment holds.** levelS.py is G0w's program with switches; with every switch off it reproduces G0w's headline
  rows bit for bit in all four cases ((1, D_A) −20.7489 / −20.6662, (2, D_A) −19.5655 / −19.4569, (1, D*) −27.8124 /
  −27.3906, (2, D*) −24.6323 / −24.3382), the coupling recursion now running through an isolated module; the
  interpolants fixed in advance (υ, 𝔫, rates) reproduce G0w on G0w's grid; the per-node pipeline for a new node set
  reproduces G0w's per-letter data bit-exactly.
- **The rotation proxy exceeds the exact Lie derivatives** (computed with a new exact engine, words in Γ to length 3,
  sup over the S³ fibre): by 0.2–0.5 decades in the median and at the suprema, both seeds; at isolated nodes the exact
  mixing-group value is above the proxy by at most 0.37 decades. What the growth model understates is Λ_k, through its
  stand-in for the Γ′ terms (exact D̂Γ′ and D̂ℒ^BΓ′ lead): up to 1–3 decades at single nodes, +0.2 to +1.4 at the
  suprema. Its effect on the targets is ≤ 0.013 on f (exact Λ_k, Λ^R_k, growth ratios and the exact terms of
  def:tl5-hfxi-terms together).
- **Removing the modelling raises the targets.** 𝔷 from jets (pointwise): +0.18 to +0.41 decades (G0b's sup|∇T| = 1.41
  is a D* maximum; it is 0.19–0.32 in D_A). D^κ with φ(τ₁, τ₂) and the rates' LP solved on τ: −0.02 to +0.68 (the
  rectangle's corner, where W sits, is outside D^κ; on G0w's nodes this is partly under-sampling of D^κ's corner).
  Thresholds from bounds: ≤ 0.0001.
- **P-RIG0's residual conversion lowers f by about one decade in every case** (𝒞_f = 2𝒮₀[𝒢] exceeds the program's sigN ·
  2√15√72 R⁻⁴ by 1.02–1.14 decades: the k-frame norms of the residual's tensor fields carry 1/(cΩ̂²)-type factors the
  program's √15 ρ⁻¹ leaves out), and **ϱ_t needs the factor 2 max 𝒢_J = 10^2.8 in D_A and 10^4.0–10^4.5 in D***.
- **With everything built switched on** (G0w's grid, δ = 0), f / ϱ move by −0.58 / −0.50 (1, D_A), −0.86 / −0.94 (2,
  D_A), −0.21 / −0.49 (1, D*), −0.49 / −0.75 (2, D*) decades; the corrected ϱ_t falls by 3.3–5.0 decades. Table in §5.
- **Rate margin:** 0.030–0.045 decades per 1 %: δ = 0.1 / 0.5 / 1 % costs ≤ 0.0045 / 0.023 / 0.045.
- **Dense grid:** the node set of (1, D_A) is built (59,568 nodes, 2× in u and v, the axes and u = −2 included; per-node
  data and fields done). Measured so far: the fields' aggregates are under-sampled on G0w's grid by ≤ 0.004 decades (max |D̂T|
  0.33 against 0.32, max |D̂Z| 2.14 against 2.12, 𝔷 12.066 against 12.064), and ϱ_t's factor by 0.375 decades
  (10^2.80 at u = −2 against 10^2.42 at the lattice's last D_A node; carried in §5). The two levelS runs on the dense
  nodes (W, S_F, S_M, S_tot, 𝒞_f and the admissibility factor per aggregate) were queued and had not finished at
  hand-back; §7 and §9 say how to read them.
- **C1: report.** The float targets fall by more than 0.2 decades in all four cases; the fall comes from the residual
  conversion (and the ϱ_t factor) that P-RIG0 states, not from sampling or the removed models, which raise the targets.
  Details and what to decide in §8.

## RIG-S1.1 What was built (computed; every switch off reproduces G0w)

| file | what |
|---|---|
| `lie5.py`, `test_lie5.py` | exact Lie derivatives along words in Γ: tensors as truncated jets in (u, v, x) times trigonometric polynomials in (φ1, φ2), held exactly on a half grid with parity; covariant derivative, Γ′[h], the curvature, k-norms. Tests: D̂ĝ = 0 (1e-15), the curvature = geom.riemann (5e-15), π^T and π^E = lvl3b.pi_jets (1e-10), π^Z = 0 for the seed (1e-13), \|ℒ_T^a π^T\| = the growth file's exact gT_T (2e-16), the quadrature over all words phase-invariant (4e-13). |
| `lie5c.py`, `test_lie5c.py` | the same with the mixing rotations through four complex fields of definite T²-weight, Z_s = e^{i s·φ}(−2√(1−x²)∂_x − i s₁√((1−x)/(1+x))∂_φ1 + i s₂√((1+x)/(1−x))∂_φ2), K13 = (Z₊₊+Z₊₋+Z₋₊+Z₋₋)/4, K14 = (Z₊₊−Z₊₋+Z₋₊−Z₋₋)/(4i), K23 = (Z₊₊+Z₊₋−Z₋₊−Z₋₋)/(4i), K24 = (−Z₊₊+Z₊₋+Z₋₊−Z₋₋)/4: every word is single-mode, so the phase axis disappears; real words are reconstructed from the complex ones (K12, K34 as factors i m). All 285 real words of length ≤ 2 on π^Z and on Γ′[π^Z] agree with lie5 to 4e-12. The sup over the S³ fibre is taken on [0, π/4]², a fundamental domain of the isometries z₁ ↦ iz₁, z₂ ↦ iz₂ and the conjugations, which act on the mixing letters, up to sign, by K13↔K23, K14↔K24 and K13↔K14, K23↔K24. |
| `lamexc.py`, `compare_lam.py` | the graded quantities of def:tl5-hfg-graded per node: Λ_k from ℒ^Bπ^Z, ℒ^BΓ′[π^Z], ℒ^BD̂Γ′[π^Z], D̂ℒ^BΓ′[π^Z] (\|B\| ≤ k − 1), Λ^R_k, the couplings' growth sequences, the rotation-only words; against the growth model at the same nodes. |
| `coupling_rec.py` | levelG's couplings() isolated: per_order_inputs() (the inputs) and recursion() (= eq:tl5-hfxi-recursion as P-RIG0 drafts it). Exact terms can be passed in. |
| `mexact.py` | the terms of def:tl5-hfxi-terms built from the leading coefficients, exactly: ℳ_(m,ϰ), ℳ_m, ℳ′_m, ℋ_m, ℋ′_m for m ≤ 3, from the (2,0) Lie derivatives of π^Z and the recovery map's V- and L-parts (as exactm.py builds them), over the torus. m = 0 reproduces exactm to 1e-5. |
| `gres.py` | 𝒢_J of lem:tl5-hfxi-residual (eq:tl5-hfxi-residual): the eight tensors 𝒲_q, their Lie derivatives, the coefficients a^U_α (the engine on rank-0 jets), 𝒩_α, 𝒫^(i)_γ; 𝒢_(j′)(μ) for 𝒞_f = 2𝒮₀[𝒢] and 2 max_(\|J\|≤3) 𝒢_J(1) for ϱ_t. One simplification, an upper bound: sup\|a^U_α ℒ^(J∖U)𝒲_q\| as sup\|a^U_α\| · sup\|ℒ^(J∖U)𝒲_q\|. Check: \|𝒲_Δ\| equals its closed form ρ⁻¹(1 ± x)e^(−2P) to 2e-16. |
| `zfields.py` | \|D̂Z\|, \|D̂²Z\| and 𝔷 = max_Z(\|Z\|² + 4\|D̂Z\|²)^(1/2) for the seven fields from jets (it reproduces G0b's sup\|∇T\| = 1.41). |
| `rigio.py` | lattice interpolation; the tilted domain (D^κ, φ = Φ_o(τ₁) + Φ_i(τ₂) as exact integrals of the piecewise-linear rates, the faces τ₁ = t and τ₂ = t interpolated along the faces); the rates' LP with the rates as functions of (τ₁, τ₂); the admissibility factor max λ(D^(−1/2) 𝔅 D^(−1/2)). |
| `mkS.py` → `levelS.py` | G0w's levelG.py (md5 ee03a96b) with switches, all off by default: RIG_LAM (exact Λ_k, Λ^R_k, growth ratios), RIG_MEX (exact terms), RIG_Z / RIG_ZPT (𝔷 from jets, domain sups / pointwise), RIG_TILT (1: D^κ with the LP on τ; 2: G0w's node rates evaluated at τ), RIG_THR (thresholds from bounds), RIG_GRES (𝒞_f, ϱ_t), RIG_DW (δ_w budget), RIG_DELTA (rate margin), RIG_ADM (admissibility factor), RIG_SAVE / RIG_LOAD (the choices fixed in advance and their interpolants), RIG_GRID (another node set). |
| `prep_nodes.py`, `mkgrid2.py`, `dense.sh`, `xeps.py` | per-node data on another node set (reproduces G0w's cdb_s1 and exactm_s1 bit-exactly on G0w's grid); the dense node sets; their runner; the axis-stability test. |
| `runL.sh`, `runcase.sh`, `qchain.sh`, `qchain2.sh`, `qchain3.sh`, `q2.sh`–`q5.sh`, `runlam.sh`, `plan.txt` | runners (autogroup nice 10, nice 19, sequential, resumable). |
| `mktables.py`, `rowfactor.py`, `densesum.py`, `fill.py` | the tables of this report from the run records; the residual factors at the row u = −2; the dense node set against G0w's grid per aggregate; the report's assembly (`RIG-S1.*.tmpl`). |

## RIG-S1.2 The rotation proxy against the exact Lie derivatives (interim note, computed)

Measured first, as S-RIG asked, at the nodes of the growth grid itself (every other node in t, σ and x, and the t-row u =
−1.1: 13 × 10 × 5 = 650 nodes per seed, 300 in D_A), so that exact and model meet at the same points; words in Γ up to
length 3; the sup over the S³ fibre; `lamexc/`, `compare_lam.py`, `cmp_s1_sub2f.json`, `cmp_s2_sub2f.json`.

**The rotation proxy exceeds the exact derivatives.** On the words of mixing letters only (the proxy's own domain:
\|∂_θ^b π^Z_frame\| with its (∂_θ + 2)^b frame factor), log₁₀ exact/proxy, seed 1, b = 1, 2, 3:

| group | median | 90 % | max | sup ratio, all | sup ratio, D_A |
|---|---|---|---|---|---|
| T | −0.24 / −0.40 / −0.55 | −0.11 / −0.23 / −0.29 | −0.07 / −0.04 / −0.03 | −0.19 / −0.23 / −0.20 | −0.21 / −0.39 / −0.41 |
| mixing (the program's quadrature over the four) | −0.29 / −0.48 / −0.49 | −0.05 / −0.14 / −0.12 | +0.37 / +0.03 / +0.21 | −0.12 / −0.15 / −0.04 | −0.23 / −0.38 / −0.22 |
| mixing, each field separately | −0.37 / −0.52 / −0.52 | | +0.36 / +0.03 / +0.21 | −0.13 / −0.16 / −0.04 | |

Seed 2 (its lattice with the Γ′-family words exact to s ≤ 1 and the curvature words to k ≤ 2, bounds above): T −0.24 /
−0.38 / −0.53 median, max −0.06 / −0.07 / −0.11; mixing −0.26 / −0.43 / −0.42 median, max +0.37 / +0.03 / +0.21; sup
ratios (all) −0.19 / −0.35 / −0.69 (T) and −0.08 / −0.39 / −0.29 (mixing).

So the proxy is conservative by 0.2–0.5 decades at most nodes and at the level of the suprema; at isolated nodes the
exact mixing-group value exceeds it, by at most 0.37 decades (b = 1) and 0.21 (b = 3). The model's sequences as the
couplings use them are over-estimates too: the sup over words (the program's grouping) is ≤ the model at every node (sup
ratios −0.12 / −0.15 / −0.04 for s = 1, 2, 3), the quadrature over words far below it (medians −0.27 / −0.57 / −0.84,
sup ratios −0.26 / −0.51 / −0.68).

**What the model understates is Λ_k, through its Γ′ terms, not through the rotations.** levelG forms Λ_k from the sup
sequence with 1.5 rD X_k and 1.5 rD² X_(k+1) standing for the Γ′ and D̂Γ′ terms; the exact Λ_k (π, Γ′, D̂Γ′ and D̂ℒ^BΓ′,
\|B\| ≤ k − 1) is led by D̂Γ′ and D̂ℒ^BΓ′ at every node with s ≥ 1 and at 97 % of nodes with s = 0. log₁₀ exact/model, k =
1 … 4: median +0.18 / +0.22 / +0.14 / −0.03, 90 % +0.67 / +0.62 / +0.88 / +1.61, max +1.1 / +1.1 / +2.2 / +3.1; sup
ratio +0.19 / −0.23 / +0.61 / +1.43 (D_A: +0.20 / −0.21 / +0.23 / +0.92). Λ_4's s = 3 part is the complex-expansion
bound, which exceeds the exact sups by ≤ 0.3 decades (median 0) where both were computed. Λ^R_k: sup ratio −0.26 / −0.47
/ +0.36 / +1.16. Seed 2: Λ_k median +0.14 / +0.19 / +0.19 / −0.08, max +1.1 / +1.2 / +2.1 / +2.6, sup ratio +0.08 /
+0.18 / +0.65 / +1.38 (D_A −0.05 / −0.41 / −0.40 / +0.17).

**Its effect on the targets is small** (levelS with RIG_LAM: exact Λ_k, Λ^R_k and the couplings' growth ratios,
lattice-interpolated): (1, D_A) f +0.011, ϱ +0.082; (1, D*) f −0.013, ϱ +0.130 (k₃ moves by +17 % and −24 %; Λ_k enters
k₃ weighted ν^(k/2)). Adding the exact terms of def:tl5-hfxi-terms (RIG_MEX) changes f by < 0.002 more.

## RIG-S1.3 The containment check on G0w's grid (computed)

**Where nothing changes, G0w is reproduced exactly.** levelS with every switch off, the coupling recursion now running
through coupling_rec.py, gives every rule row of G0w's runs bit for bit: (1, D_A) −20.7489 / −20.6662 (= srig's E0), (1,
D*) −27.8124 / −27.3906 (= g0w/levelV_s1_4_-1.1_vH_w5.json), (2, D_A) −19.5655 / −19.4569 (=
g0w/levelV_s2_4_-2.0_vH_w5.json) and (2, D*) −24.6323 / −24.3382 (G0w's headline rows; the record's cr = 0.1 rows of
that case come from G0w's multi-μ file and are not compared). The interpolants fixed in advance (RIG_LOAD: υ, 𝔫 and the
rates read back from the saved node choices as continuous multilinear / piecewise-linear functions) reproduce G0w
exactly on G0w's grid ((1, D_A), every rule row), as they must, since they equal the choices at the nodes. The per-node
pipeline that a new node set needs (prep_nodes.py) reproduces G0w's cdb_s1.npz and exactm_s1.npz bit-exactly on G0w's
nodes; mexact's m = 0 terms equal exactm's to 1e-5; zfields reproduces G0b's sup\|∇T\| = 1.41.

**Each change separately** (log₁₀ f / ϱ and their differences to G0w; G0w's grid; δ = 0 unless stated):

| change | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| G0w (base, reproduced) | −20.7489 / −20.6662 | −19.5655 / −19.4569 | −27.8124 / −27.3906 | −24.6323 / −24.3382 |
| exact Λ_k, Λ^R_k, growth ratios (lam) | +0.011 / +0.082 | −0.004 / −0.001 | −0.013 / +0.130 | −0.000 / −0.206 |
| + exact terms of def:tl5-hfxi-terms (mex) | +0.011 / +0.063 | −0.004 / +0.015 | −0.011 / +0.117 | — |
| 𝔷 from jets, pointwise (zpt) | +0.407 / +0.407 | +0.182 / +0.182 | +0.298 / +0.298 | +0.185 / +0.185 |
| D^κ, φ(τ₁, τ₂), LP on τ (tilt1) | +0.146 / +0.146 | −0.017 / −0.017 | +0.675 / +0.675 | +0.316 / +0.316 |
| thresholds from bounds (thr) | +0.000 / +0.000 | +0.000 / +0.000 | +0.000 / +0.000 | — |
| residual conversion 𝒞_f = 2𝒮₀[𝒢] (gres) | −1.021 / −1.000 | −1.016 / −1.121 | −1.131 / −1.475 | −0.928 / −1.204 |
| all of these (allP) | −0.576 / −0.503 | −0.863 / −0.935 | −0.209 / −0.486 | −0.486 / −0.752 |

(f / ϱ: log₁₀ of the rule's f and ϱ before the division by 10; "—": not run in that case. The D_A rows of gres and allP
are runs with 𝒢 interpolated as a ratio to the program's G_j.)

Reading the table:
- **Exact Λ_k and growth ratios (lam), exact terms (mex):** ≤ 0.013 on f, +0.06 to +0.13 on ϱ (the model's couplings'
  growth was an over-estimate; its Λ_k an under-estimate that enters k₃ weighted ν^(k/2)).
- **𝔷 from jets:** G0b's constants were maxima over the whole grid of the mixing fields at one phase; from jets, DZ1
  (max over the six rotations) is 2.12 in D_A and 2.55 in D* (program 2.19), sup\|∇T\| is 0.32 in D_A and 1.41 in D*
  (program 1.41), and \|D̂²Z\| is up to 1.52 times the Killing estimate in D* (≤ 0.99 in D_A). Domain sups (z): +0.29 at
  (1, D_A); pointwise (zpt, which the recovery lemma allows, 𝔷_Z being pointwise): +0.41 at (1, D_A), +0.30 at (1, D*).
  S-RIG expected ≤ 0.003: sup\|∇T\| enters 𝔨_rec through ZT/\|T\|, and \|T\| is small near the horizon.
- **D^κ with φ(τ₁, τ₂) (tilt1):** +0.15 at (1, D_A), +0.68 at (1, D*). W falls: the rectangle's corner (u*, v*), where W
  sits, is not in D^κ, and at the τ-corner (u* − 0.03, v* − 0.08 to −0.09) the pointwise factor is smaller. The past
  faces of the face constants are still u-columns (a shift ≤ 0.03 in u from the τ-faces); the closing's faces follow τ₁ =
  t and τ₂ = t. The rates must then be functions of (τ₁, τ₂): G0w's node rates evaluated at τ need an admissibility
  margin of 11.7 % at (1, D_A) (λ_max 1.117), a cost of ≈ 0.5 decades; re-solving the LP with the rates as
  piecewise-linear functions of (τ₁, τ₂) (rigio.lp_rates_tilt) gives rates admissible at every node of D^κ (λ_max 0.9995
  at (1, D_A), 0.998 at (1, D*)).
- **Thresholds from bounds (thr):** +0.0001 at (1, D_A) (c(−2) = 0.375 in place of the node's 0.3778 in 𝔰_θ), 0 at (1,
  D*).
- **The residual conversion (gres):** −1.02 / −1.00 at (1, D_A), −1.02 / −1.12 at (2, D_A), −1.13 / −1.47 at (1, D*),
  −0.93 / −1.20 at (2, D*) (log₁₀ 𝒞_f in §4).

## RIG-S1.4 Building to P-RIG0 (sec:tl5-hfxi as drafted; computed)

1. **The coupling recursion (lem:tl5-hfxi-couplings).** recursion() in coupling_rec.py is levelG's couplings()
   unchanged, and it is eq:tl5-hfxi-recursion: mv ↔ ℳ_(m,ϰ), (P2 + P1)w and P3 + P0 ↔ ℱ_(m,ϰ), Q11 ↔ ℋ_m, X11 ↔ ℋ′_m, √7
   cs_x + P2_x + … ↔ ℳ′_m + ℱ′_m. The inputs, against the four items P-RIG0 lists:
   - *m ≥ 1 from the growth model:* replaced. ℳ_(m,ϰ), ℳ_m, ℳ′_m, ℋ_m, ℋ′_m (m = 1, 2, 3) are computed exactly by
     mexact.py as the norms def:tl5-hfxi-terms defines, over the words K of length m + 1, from the leading coefficients
     𝔭²_K = −ℒ^(Z₁…Z_m)(π^(Z_(m+1)))^♯♯ (𝔏_W acts on 𝔭² as ℒ_W, def:tl5-hf-triples) and the recovery map's V- and
     L-parts. Against the program's inputs they are lower in the median (−0.08 to −0.18), with sup ratios from −0.7 to
     +0.35. **Not built:** ℱ_(m,ϰ), ℱ′_m, which need 𝔭¹_K and 𝔭⁰_K through the 𝔏-recursion with its Γ′ terms and the
     parts ℛ^D, ℛ^Y; they stay in the program's product form (P1, P0 × the exact growth ratios of lamexc, P2, P3 with 𝔷
     from jets). They enter only the cross-level couplings (weighted μ^(1/2) at least) and 𝒜.
   - *DZ1 hard-coded, 𝔷₂ by the Killing estimate:* replaced by jets (zfields.py), pointwise.
   - *m = 0 over three phases:* checked over the torus: mexact's m = 0 terms (16 phases on [0, π/4]², a fundamental
     domain) equal G0c's three-phase exactm to 1e-5, so the m = 0 inputs stand; the pipeline keeps the node values at m =
     0 (the lattice interpolation of mexact would add up to 0.86 decades of interpolation error there).
   - *√7 cs_x:* replaced by the exact ℳ′_m (all m), which is 0.11–0.23 decades below √7 cs_x at the suprema.
2. **The residual conversion (lem:tl5-hfxi-residual).** gres.py computes 𝒢_J(V) at the nodes of a lattice (13 × 10 (u,
   v) nodes, the sup over S³ by 9 x-nodes and the phases), 𝒢_(j′)(μ) = (Σ_(\|J\|=j′) 𝒢_J²)^(1/2), and levelS forms 𝒞_f =
   2𝒮₀[𝒢^q] with the program's 𝔮_(jj′), in place of sigN · 2√15 √72 R⁻⁴. 2𝒢_(j′) exceeds the program's 7^(j′/2) ·
   2√15√72 R⁻⁴ by +0.63 … +0.87 (j′ = 0), +0.94 … +1.17 (1), +1.05 … +1.35 (2–4) decades, nearly uniformly over the
   domain; the k-frame norms of the eight 𝒲_q carry 1/(cΩ̂²)-type factors (dv² has \|dv\|² ∼ 1/\|T\|²) that the
   program's √15 ρ⁻¹ leaves out. log₁₀ 𝒞_f rises: (1, D_A) 3.747 → 4.772 (+1.03), (2, D_A) 3.740 → 4.761 (+1.02), (1,
   D*) 4.277 → 5.417 (+1.14), (2, D*) 4.239 → 5.313 (+1.07).
3. **ϱ_t with the factor (part (d)).** 2 max_ℓ max_(\|J\|≤3) 𝒢_J(1) over each domain: 10^2.80 (1, D_A), 10^2.80 (2,
   D_A), 10^4.47 (1, D*), 10^4.05 (2, D*) (D_A with the row u = −2, where the maximum sits; the lattice alone gives
   10^2.42). The program's ϱ_t = ϱ/10 and the corrected ϱ_t = ϱ/(10 · 2 max 𝒢_J) are both in the table of §5. The factor
   grows with t′(u) = 1/(h\|u + 1\|) (the chart's u-derivatives), from 10^0.1 at u = −10 to 10^3.7 at u = −1.26.
4. **Thresholds (lem:tl5-hfxi-thresholds (b)).** 𝔰₁^Ξ := min(min(𝔰_♭, 1/(2k₃^Ξ))/2, c_*κ_m/2, 𝔰_θ^Ξ) with k₃^Ξ the sup
   of k₃ over the grid (floating point: S2 replaces it by an enclosure) and 𝔰_θ^Ξ from the closed form c(u) = (1 −
   u⁻²)/2 at u* and at −10 (a lower bound of 𝔰_(θ,v); the program took c at the last node). One 𝔰₁^Ξ per parameter row,
   fixed first; the constants use HMAX ≥ 𝔰₁^Ξ, which (c) allows (each nondecreasing in 𝔰₁). 𝔵^(z,Ξ) = (5/8)(1 − 𝔰₁^Ξ)⁻¹
   𝔰₁^Ξ k₃^Ξ, taken at the grid level above it as before.
5. **δ_w as a budget of its own (lem:tl5-hfxi-data).** RIG_DW = β sets δ^Ξ := β ε̄ in A_ψ = η_ψ^(−1/2) δ^Ξ + η_ψ⁻¹(ε^ψ +
   ε_M^ψ) (so K_a = β η^(−1/2) + η⁻¹ and K_c = 4K_a/η). **The budget used is δ^Ξ := ε̄ (β = 1)**, which leaves the
   numbers as they are and turns the program's assumption δ_w ≤ ε into a stated condition on the data on N: δ_w ≤ δ^Ξ =
   ε̄, with ε̄ per case in §5 (e.g. 10^(−16.55) at (1, D_A) with everything on), which part (b) reduces to bounds of
   Ψ_I, D̂Ψ_I and H on N.

## RIG-S1.5 The float targets of the four cases (computed; G0w's grid)

With everything built switched on (allP: exact Λ_k, Λ^R_k and growth ratios; the exact terms of def:tl5-hfxi-terms; 𝔷
from jets, pointwise; D^κ with the LP on τ; thresholds from bounds; 𝒞_f = 2𝒮₀[𝒢]; δ_w budget β = 1), δ = 0, against G0w
(a rate margin δ costs 0.030–0.045 decades per 1 %, §6). "f / ϱ" are log₁₀ of the rule's two quantities; Appendix C's
targets are f/10 and ϱ_t. The program set ϱ_t = ϱ/10; P-RIG0's correction 3 divides by 2 max_(|J|≤3) 𝒢_J(1) as well, and
both are given.

| case | G0w f / ϱ | G0w targets f/10, ϱ_t = ϱ/10 | S1 everything on, δ = 0: f / ϱ | S1 f/10 | S1 ϱ/10 (no factor) | 2 max 𝒢_J | S1 ϱ_t = ϱ/(10 · 2 max 𝒢_J) | ε̄ = δ^Ξ |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | −20.749 / −20.666 | −21.749 / −21.666 | −21.325 / −21.170 | −22.325 | −22.170 | 10^2.80 (lattice 10^2.42; the row u = −2 sets it) | −24.969 | 10^(−16.55) |
| (2, D_A) | −19.566 / −19.457 | −20.566 / −20.457 | −20.428 / −20.392 | −21.428 | −21.392 | 10^2.80 (lattice 10^2.42; the row u = −2 sets it) | −24.191 | 10^(−15.67) |
| (1, D*) | −27.812 / −27.391 | −28.812 / −28.391 | −28.022 / −27.876 | −29.022 | −28.876 | 10^4.47 | −33.346 | 10^(−22.60) |
| (2, D*) | −24.632 / −24.338 | −25.632 / −25.338 | −25.118 / −25.090 | −26.118 | −26.090 | 10^4.05 | −30.136 | 10^(−19.71) |

- **f/10 falls** by 0.58 (1, D_A), 0.86 (2, D_A), 0.21 (1, D*), 0.49 (2, D*) decades; ϱ/10 by 0.50, 0.94, 0.49, 0.75.
  The residual conversion alone lowers f by 0.93–1.13 decades; the removed modelling gives back the rest (the table of
  §3).
- **The corrected ϱ_t falls** by 3.3–5.0 decades below G0w's ϱ/10. The factor is attained at the domain's largest u (the
  chart's t′(u) = 1/(h|u + 1|) enters 𝒩_α through the u-derivatives). The lattice's last D_A node is u = −2.4995; a row
  at u = −2 itself (g2row.npz: 10 v-nodes × 9 x-nodes, both seeds; gres2row/) gives 10^2.80 for both seeds against the
  lattice's 10^2.42, so D_A's factor is under-sampled by 0.37 decades on the lattice, and the table uses the row. At the
  row, 𝒢_j's ratio to the program's G_j differs from the lattice's interpolation by at most 0.002 decades at the μ of
  𝒞_f (and by −0.03 to +0.08 at μ = 1), so 𝒞_f's interpolation stands.
- **ε̄ = δ^Ξ** is the budget for δ_w (lem:tl5-hfxi-data) that leaves these numbers as they are; it is the closing's ε at
  the binding rule row, not an assumption that δ_w ≤ ε.
- S2 replaces k₃^Ξ, the face sups and every sup over the grid by enclosures; S1's numbers are floating point on G0w's
  grid (and, for (1, D_A), on the dense node set of §7).

## RIG-S1.6 The rate margin δ (computed)

Every rate times (1 + δ) after the LP (on G0w's grid, where the rates are the piecewise-linear interpolants of the LP's
node values, φ their exact integral, as in G0w):

| case | δ = 0.1 % | 0.5 % | 1 % | per 1 % |
|---|---|---|---|---|
| (1, D_A), the program (G0w) | −0.0045 | −0.0225 | −0.0451 | 0.045 (S-RIG E5: 0.045) |
| (1, D_A), everything on (allP) | −0.0037 | −0.0183 | −0.0366 | 0.037 (the closing binds there) |
| (2, D_A), everything on (allP) | −0.0030 | −0.0147 | −0.0295 | 0.030 |

The cost is linear in δ and small for δ ≤ 1 %. (The δ runs with everything on predate the ratio interpolation of 𝒢 (§4),
which moved those rows by ≤ 0.007 in f; the costs are differences at fixed everything else and stand.) What δ the
fixed-in-advance rates need between G0w's nodes is the dense grid's measurement (§7): the admissibility factor at the
dense nodes of the rates interpolated from G0w's LP.

## RIG-S1.7 The dense node set, (1, D_A) (computed)

**The node set** (`mkgrid2.py`, `dA2/grid.npz`): t on 95 Lobatto nodes (G0w's 48 among them) restricted to u ≤ −2 with u =
−2 added as a node: 48 t-nodes in D_A against G0w's 24, whose last is u = −2.0228, so G0w's grid never reaches u* =
−2; σ on 73 Lobatto nodes (G0w's 37 among them); x on G0w's 15 Gauss nodes plus the axes x = ±(1 − 10⁻⁵) (`xeps.py`:
every per-node quantity is stable to 10⁻⁶ as the axis is approached, and one, P₀, breaks at 10⁻⁷ in floating point). 2×
in u and v, the axes and u = −2 included: 48 × 73 × 17 = 59,568 nodes against G0w's 24 × 37 × 15. The per-node data come
from the same pipeline as G0w's (`prep_nodes.py`, which reproduces G0w's cdb and exactm bit-exactly on G0w's nodes) and
the fields from jets (`zfields.py`).

**The choices are fixed in advance** on G0w's grid and carried to the dense nodes as the continuous interpolants of item
5: 𝔫 multilinear, υ in its split variable, the rates piecewise linear (in u and v for the program; in τ₁, τ₂ with
everything on). No choice is re-optimised on the dense nodes, so every difference below is sampling. Two pairs, each
dense run against the run on G0w's grid that made its choices: the program as G0w ran it (G0w's choices,
`save_s1_-2.0_1e-5.npz`, against w5base, which the loaded choices reproduce bit for bit) and everything on (allP's own
choices, `save_s1_-2.0_1e-5_allP.npz`, against w5allPsv).

| aggregate | G0w's grid (D_A) | dense nodes | Δ (decades) |
|---|---|---|---|
| max \|D̂T\| (sup\|∇T\|) | 0.32 | 0.33 | +0.004 |
| max \|D̂Z\| over the six rotations (DZ1) | 2.12 | 2.14 | +0.004 |
| max 𝔷 | 12.064 | 12.066 | +0.0001 |
| 2 max_(\|J\|≤3) 𝒢_J(1) (ϱ_t's factor) | 10^2.42 (u = −2.4995) | 10^2.80 (u = −2) | +0.375 |
| W, S_F, S_M, S_tot, 𝒞_f, f, ϱ; admissibility factor of the fixed rates | — | queued | — |

**Status at hand-back.** The per-node data (38 min) and the fields (3 min) on the dense nodes are done and the fields'
row is above. The levelS runs were queued and still running when the hand-back was required: chain l (PID 14605,
`qchain3.sh`: `q5.sh allPsv1` — allP on G0w's grid with its choices saved — then `q5.sh dnode1` — the dense nodes with
G0w's choices and formulas) and chain m (PID 15674, after l: `q5.sh dallP1` — the dense nodes with everything on and
allPsv1's choices — then (1, D*) gres and allP again with the ratio interpolation of 𝒢, which (1, D*)'s rows in §3 and
§5 predate). Each is under `timeout 5900`, autogroup nice 10 and nice 19, one job at a time; kill by those PIDs if
unwanted. When they finish, `python3 densesum.py` prints the per-aggregate table (dense against the G0w-grid run that
made the choices, rows 1 and 0.1; the admissibility factor λ_max of the fixed-in-advance rates at the dense nodes, whose
excess over 1 is the rate margin δ they need) into `dense_table.md`, and `python3 mktables.py > tables.md; python3
fill.py` rebuilds this report. On G0w's grid the program's node rates have λ_max 0.995 and the τ-rates 0.9994 in D^κ.

**Not run** (scripts ready, `RIG-S1.9`): the dense node sets of (2, D_A) (dA2, seed 2) and of D* (`dS15`: 71 × 55 × 17 =
66,385 nodes, 1.5× in u and v, u* = −1.1 a node), each ≈ 40 minutes of per-node data and two levelS runs; and the local
ascent from the largest values of each aggregate.

## RIG-S1.8 The C1 verdict (deduced from §3–§7)

**C1 is reached: report before the rigorous layer is built.** Against G0w, the float targets of S1 with everything built
switched on fall by 0.21–0.86 decades in f, by 0.49–0.94 in ϱ, and the corrected ϱ_t by 3.3–5.0 decades (§5); all four
exceed the checkpoint's 0.2.

The decomposition says where the fall comes from, and it is not where S-RIG expected:
- **Sampling and the removed models do not lower the targets; they raise them.** The rotation proxy and the growth model
  were conservative (§2), the exact Λ_k and terms move f by ≤ 0.013, and 𝔷 from jets and D^κ raise the targets by up to
  1 decade together. The dense grid (§7) raises nothing measured so far (the fields by ≤ 0.004 decades); the only
  under-sampling found, ϱ_t's factor at u = −2, lowers ϱ_t by a further 0.375 decades in D_A and is already in §5.
- **The residual conversion does.** P-RIG0's lem:tl5-hfxi-residual bounds μ^(k/2)|ℒ^J R̂ic| by 𝒢_J B^Ξ with B^Ξ the
  bound of the f̃_ab's μ-weighted chart derivatives; the program used |2R̂ic| ≤ 2√15 √72 R⁻⁴ f with 7^(j′/2) per order.
  The two differ by ≈ 1.0–1.1 decades, nearly uniformly over the domain, because the eight tensor fields 𝒲_q of
  eq:tl5-hf-residual have k-frame norms with 1/(cΩ̂²)-type factors (the frame of def:tl5-hf-frame normalises T, not dv),
  and because the lemma sums the terms (triangle inequality over q, U, α) where the program took a Frobenius-type √15.
  So f falls by ≈ 1 decade at fixed everything else, and the split moves ϱ with it.
- **ϱ_t is a different quantity from ϱ** (P-RIG0's correction 3): with the factor 2 max_(|J|≤3) 𝒢_J(1), which grows with
  the chart's t′(u) = 1/(h|u + 1|), ϱ_t falls by 2.8 decades in D_A and 4.0–4.5 in D* below ϱ/10.

**What I recommend deciding before S2–S4.** (1) Whether Appendix C's targets are re-pinned to the S1 numbers of §5 (f/10
and the corrected ϱ_t), which are what P-RIG0's statements give on the provisional background; the certificates B_ij
must then meet targets one decade lower in f and 2.4–5 decades lower in ϱ_t. (2) Whether the residual lemma's constant
can be sharpened before that: the product of sups in place of the sup of products (gres.py) costs little, but the
triangle-inequality sum over the eight 𝒲_q and over (U, α), and the chart factors 𝒩_α at μ = 1 for ϱ, are where the
decades are; a Frobenius form of (a) and a chart adapted near u* (where t′ is large) are the obvious levers. (3) The
remaining S1 items below, which do not move the verdict.

**What S1 has not done** (each with its script):
- the terms ℱ_(m,ϰ), ℱ′_m of def:tl5-hfxi-terms (they need 𝔭¹_K, 𝔭⁰_K through the 𝔏-recursion and the recovery's ℛ^D,
  ℛ^Y; they stay in the program's product form with exact factors);
- the past faces of the face constants on τ₁ = const (still u-columns, a shift ≤ 0.03 in u);
- the dense grid for the other three cases (§7) and the local ascent from the largest values of each aggregate (not
  built: the aggregates W, S_F, S_M are face-dependent, so an ascent needs the face tables evaluated off the nodes; the
  dense node sets and the admissibility factor stand in for it here);
- υ, 𝔫 off G0w's nodes are exercised only on the dense node set of (1, D_A).

## RIG-S1.9 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig/`)

- Report: `RIG-S1.md` (this; copy at `scratchpad/reader/reports/RIG-S1.md`); notes as I went: `NOTES.md` (the interim
  note on the rotation proxy is its section "INTERIM NOTE").
- Engine and measurements: `lie5.py`, `lie5c.py`, `test_lie5.py`, `test_lie5c.py`, `lamexc.py`, `compare_lam.py` (→
  `cmp_s1_sub2f.json`, `cmp_s2_sub2f.json`), `mexact.py`, `gres.py`, `zfields.py`, `xeps.py` (→ `xeps.out`),
  `chk_mex.py`, `chk_prep.py`.
- Lattices (resumable chunk files): `lamexc/`, `mexact/`, `gres/`, `gres2row/`; lattice grids `sub2f.npz`, `sub2x.npz`,
  `g2row.npz`; fields on G0w's grid `zf_s1_g0w.npz`, `zf_s2_g0w.npz`.
- The program: `mkS.py` (builds `levelS.py` from `levelG.py`, md5 ee03a96b, a byte copy of G0w's), `coupling_rec.py`
  (the recursion, isolated), `rigio.py`. Runners: `runL.sh` (G0w's runG.sh pointed at levelS), `runcase.sh` (variants
  per case), `qchain.sh`, `qchain2.sh`, `q2.sh`, `q3.sh`, `q4.sh`, `runlam.sh`, `plan.txt`. Records:
  `levelV_s{1,2}_4_{-2.0,-1.1}_vH_w5<variant>.json`, logs `g_*.log`, `runs.done`; tables `mktables.py` → `tables.md`,
  `table.py`, `sumS.py`; the saved choices `save_s*_*.npz` (and `_tilt`).
- Dense node sets: `mkgrid2.py` (→ `dA2/grid.npz`, `dS15/grid.npz`), `prep_nodes.py`, `dense.sh`; `dA2/` holds seed 1's
  per-node data.

To run what remains (each part under 100 minutes, resumable, one at a time; see `plan.txt`):

    ./dense.sh prep 2 ; ./dense.sh zf 2                      # dA2 for seed 2 (and RIG_DENSE=dS15 for D*, both seeds)
    ./dense.sh run S U MU node RIG_Z= RIG_ADM=1               # G0w's choices interpolated, the program's formulas
    ./dense.sh run S U MU allP RIG_LOAD=save_sS_U_MU_tilt.npz RIG_TILT=1 RIG_LAM='lamexc/sS_sub2*_c*.npz|sub2f.npz' \
        RIG_MEX='mexact/sS_sub2f_c*.npz|sub2f.npz' RIG_ZPT=1 RIG_THR=1 RIG_GRES='gres/sS_sub2x_c*.npz|sub2x.npz'
        RIG_ADM=1
