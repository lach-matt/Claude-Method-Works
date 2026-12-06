# RIG-S1: Appendix C's targets in floating point with the modelling removed (S-RIG stage S1)

Report of the builder RIG-S1. I edited no repository file and committed nothing (one stray note that a backgrounded `cd … &`
wrote into reader/ at 11:29 was mine, untracked, and is removed; its text is in my notes). Everything ran from
`scratchpad/rig/` at autogroup nice 10 and nice 19, one job at a time; the reference solver and `scratchpad/bsolv/` were not
touched; I read nothing under method/, drive/, extracted/ or recovered/. Labels: **computed** (floating point, mine, scripts in
`scratchpad/rig/`), **record** (G0w, S-RIG, P-RIG0 as drafted, chapter 87), **deduced** (an argument given here).

## In short

SECTION-SHORT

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
| `runL.sh`, `runcase.sh`, `qchain.sh`, `q2.sh`, `q3.sh`, `runlam.sh`, `plan.txt` | runners (autogroup nice 10, nice 19, sequential, resumable). |

SECTION-REST
