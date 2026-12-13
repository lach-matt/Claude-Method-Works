## 3. Validation

### 3.1 The independent float

`S/wpax/code/axfloat.py` (md5 42c53f8c4035d83e93a3c4a145162167; FLOAT) computes at a point (t, σ, x), from the text:
- the ℛ^V weights of lem:tl5-hf-recovery written out here (D̂²Ψ(A, 0) = |T|⁻¹ v_T(F_A), D̂²Ψ(A, 2+j) = Σ_ab c^ab_j v_ab(F_A),
  the exchange D̂²Ψ(A, 1) = D̂²Ψ(1, A), and D̂²Ψ(1, 1) = L + D̂²Ψ(0, 0) − Σ_j D̂²Ψ(2+j, 2+j)), with c^ab_j the least-norm solution
  of Σ_ab c^ab_j g(K_ab, f_k) = δ_jk over all six K_ab (not the phase-0 diagonal form the enclosure uses);
- for every real word K of length m + 1 ≤ 3: Σ_Z |w_(K,Z)| (ℳ′), |π_K^11| (ℋ′), and the largest singular value of the
  15 × 90 matrix of (D, Y) ↦ 𝔭²_K(ℛ^D D + ℛ^Y Y) + 𝔭¹_K D + 𝔭⁰_K Y (ℱ′), in orthonormal coordinates;
- the maxima over K, at phase 0 and over the torus: a word at the rotated point has the maps of the rotated word at the
  first point, multilinearly in the letters (and in the Z slot of ℛ^V), so the per-word data at phase 0 are rotated by
  O(α, β) = R(α) ⊗ R(β) on (K₁₃, K₁₄, K₂₃, K₂₄); the supremum is taken on a 12 × 12 (8 × 8 in §3.3) grid of [0, π)² with two
  local refinements;
- the family norms ℳ_m, ℋ_m, ℱ^D_m, ℱ^Y_m at the point, Route A at the point, and 𝒜^Ξ by the recursion from the true
  phase suprema;
- 𝔯₀ = (8/3)‖𝓡̂‖ + √2‖𝒞_(·1)‖ (not read by W; §1).

Arithmetic and route differ from the enclosures: plain float64 against TMK; RIG-S1's lie5 engine (exact trigonometric
polynomials on the half phase grid, jets in (u, v, x)) against che.py's jets on the cell; every word over the torus against
family norms at phase 0. It reuses WP-CPF's float `ffloat.py` (37a6b204, pinned) for 𝔭_K, ℛ^D and ℛ^Y; that is a float,
not WP-CPF's enclosure code, and none of it enters `axmod.py`.

**The rotation model, checked** (FLOAT): at (t, σ, x) = (−0.0387, 0.906, 0.84375), seed 1, the rotated per-word maxima at
α = β = π/6 against lie5 computed directly at that phase agree to 1.4·10⁻¹³, and the family norms to 4.5·10⁻¹⁴, while the
per-word maxima themselves move with the phase (ℳ′₀ 0.2206 → 0.2324, ℋ′₀ 0.0817 → 0.0613, ℋ′₂ 1.056 → 0.683). The
rotation taken the other way agrees too (1.8·10⁻¹⁴) at this point; the direction cannot matter for a supremum over the
whole torus. Cost 37 CPU-s and 245 MB for one point at m ≤ 2 with the check.

### 3.2 At the evaluator's nodes, against WPF's stub

`S/wpax/code/cmpax.py` (md5 deafc97c3167258347cc88ad75fd3d65) picks, per case, two nodes at the (t, σ) of WP-Z's W cell
(one at its x, one at a random x), one at v = ½ (σ = −1) and one at random, and compares the true values (axfloat, phase
supremum) and Route A at the point with the stub's `al` arrays there (`cmp/cmpax.jsonl`; 16 nodes, 35 CPU-s each).

FLOAT, every column a ratio to the stub at that node:

| case | node (i, j, k) | (t, σ, x) | v | true/stub, 𝒜^Ξ_10 _20 _21 _30 _31 _32 | Route A/stub, largest off-diagonal | ℳ^ℵ: true/stub, Route A/stub |
|---|---|---|---|---|---|---|
| (1, D_A) W | (23, 31, 12) | (-0.033, 0.906, 0.866) | 3.359 | 0.0832 0.143 0.0893 0.101 0.147 0.095 | 0.188 | 1.064, 1.064 |
| (1, D_A) W | (23, 31, 10) | (-0.033, 0.906, 0.588) | 3.359 | 0.0895 0.18 0.0962 0.124 0.183 0.103 | 0.273 | 1.054, 1.054 |
| (1, D_A) v12 | (23, 0, 4) | (-0.033, -1.000, -0.588) | 0.500 | 0.995 2.56 0.994 0.48 2.56 0.993 | 2.56 | 1.000, 1.000 |
| (1, D_A) rand | (5, 36, 2) | (-0.945, 1.000, -0.866) | 3.500 | 0.00784 0.517 0.0136 7.48 0.508 0.019 | 7.51 | 1.016, 1.016 |
| (2, D_A) W | (23, 29, 7) | (-0.033, 0.819, 0.000) | 3.229 | 0.327 0.685 0.331 0.85 0.688 0.335 | 1.23 | 1.311, 1.311 |
| (2, D_A) W | (23, 29, 6) | (-0.033, 0.819, -0.208) | 3.229 | 0.291 0.832 0.296 0.911 0.832 0.301 | 1.35 | 1.309, 1.309 |
| (2, D_A) v12 | (23, 0, 13) | (-0.033, -1.000, 0.951) | 0.500 | 0.975 63.4 0.974 128 60.6 0.973 | 128 | 1.000, 1.000 |
| (2, D_A) rand | (23, 10, 1) | (-0.033, -0.643, -0.951) | 1.036 | 0.504 0.181 0.51 0.676 0.185 0.515 | 0.712 | 1.008, 1.009 |
| (1, D*) W | (40, 33, 11) | (0.893, 0.966, 0.743) | 3.449 | 0.0495 0.117 0.0613 0.0934 0.124 0.0726 | 0.163 | 1.205, 1.260 |
| (1, D*) W | (40, 33, 10) | (0.893, 0.966, 0.588) | 3.449 | 0.0479 0.124 0.0604 0.112 0.13 0.0725 | 0.186 | 1.278, 1.311 |
| (1, D*) v12 | (40, 0, 4) | (0.893, -1.000, -0.588) | 0.500 | 0.997 3.73 0.997 1.47 3.73 0.996 | 3.74 | 1.000, 1.000 |
| (1, D*) rand | (11, 36, 2) | (-0.742, 1.000, -0.866) | 3.500 | 0.0131 0.262 0.0194 2.59 0.259 0.0254 | 2.6 | 1.025, 1.025 |
| (2, D*) W | (38, 32, 4) | (0.824, 0.940, -0.588) | 3.410 | 0.115 0.136 0.132 0.509 0.147 0.148 | 0.574 | 1.000, 1.182 |
| (2, D*) W | (38, 32, 6) | (0.824, 0.940, -0.208) | 3.410 | 0.0895 0.137 0.115 0.482 0.141 0.137 | 0.537 | 1.098, 1.099 |
| (2, D*) v12 | (38, 0, 13) | (0.824, -1.000, 0.951) | 0.500 | 0.996 18.6 0.996 7.33 18.4 0.995 | 18.6 | 1.000, 1.000 |
| (2, D*) rand | (46, 10, 1) | (0.998, -0.643, -0.951) | 1.036 | 0.425 0.287 0.431 0.837 0.29 0.437 | 0.909 | 1.007, 1.007 |

Every Route A bound is at least the true phase supremum at all 16 nodes (selftest `ineq`). Read against the stub:
- **At the W cells the stub's off-diagonal 𝒜^Ξ are pessimistic** for (1, D_A), (1, D*) and (2, D*): the true values are
  0.05–0.51 of the stub, Route A at the point 0.16–0.57. At (2, D_A) they are 0.29–0.91, and Route A reaches 1.23–1.35.
- **ℳ^ℵ is not**: the true ℳ^ℵ is 1.31 times the stub at (2, D_A)'s W cell, 1.21–1.28 at (1, D*)'s, 1.05–1.06 at
  (1, D_A)'s and 1.00–1.10 at (2, D*)'s. The stub reads ℳ^ℵ as max_i al[i][i]/(i√7), that is ℳ′₀/√7 of the evaluator's;
  the true per-letter maximum ℳ^ℵ is larger than that.
- **At v = ½ and at v = 3.5 the stub's ℱ′_1, ℱ′_2 are too small**: 𝒜^Ξ_20 = 2ℋ′₀ℱ′₀ + ℱ′₁ and 𝒜^Ξ_31, 𝒜^Ξ_30 (which carry ℱ′₁,
  ℱ′₂) are 2.6 to 128 times the stub while 𝒜^Ξ_10 = ℱ′₀ agrees to 0.3–2.5 %. §4 measures that at v = ½ this does not reach W.
