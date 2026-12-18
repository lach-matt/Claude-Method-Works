## 4. The lower-order coupling: what was tried, what is rigorous, what it buys

Every improvement below is a choice made inside a rigorous inequality: a different but valid split of the same
pointwise bound, or an exact identity. None assumes anything about the solution. The decomposition is on the seed over
D\* (level 0, V norms; computed).

| bookkeeping | A + B | log₁₀F₀² |
|---|---|---|
| S-H123 E3: crude signless bound, global Young parameters, e^{2(A+B)} (record of S-H123 §2.3) | 41.2 | 35.7 |
| this report's bulk form, one global ratio a_i/a_o (the scoping style), e^{2(A+B)} | 25.0 | 21.7 |
| the same, with the weighted identity, 2e^{A+B} | 25.0 | 11.2 |
| pointwise allocation by LP, e^{2(A+B)} (Grönwall lemma) | 10.15 | 8.8 |
| **pointwise allocation by LP, weighted identity, 2e^{A+B}** | **10.15** | **4.71** |

1. **The weighted identity (Lemma F0.2, exact).** It halves the exponent against the two-variable Grönwall lemma.
   Rigorous because it is the divergence theorem for e^{−φ}J.
2. **Pointwise allocation (LP).**
   - The scoping bookkeeping used one ratio a_i/a_o for all points. In the near-horizon strip the n₊-requirement is
     ≈ 15 per unit u (Ω|a|/√c with c = f(1.1)/2 = 0.087). A global ratio then forces a_i ≈ 7.6 per unit v for every v,
     hence ∫a_i dv ≈ 22, which is S-H123's figure.
   - Pointwise, n₋ is paid only by a_i and n₊ only by a_o, and only the shared terms (n₂, n_c, n₀ and the cross terms)
     are split. Then ∫a_i dv ≈ 4.7.
   - Rigorous because the bound 2Ω² div J ≤ a_o e_o + a_i e_i is required pointwise, and any pointwise split of the
     same form satisfies it.
3. **The class subspace and exact operator norms.**
   - The curvature and commutator couplings enter through the k-norms of the combined operators 𝓡 ∓ ½𝓒_{10}, 𝓒_{20},
     𝓒_{30}, 𝓒_{40}, restricted to the 8-dimensional V (Sym² for commuted fields), instead of separate signless bounds.
   - On the seed m_± = 0.707·√72/R⁴, m₂ = 0.236·√72/R⁴, m_c = 0.333·√72/R⁴ (computed).
   - The tensor commutator term k(∇h, [∇, ∇_X]h), which E3 omitted, is included.
4. **Zeroth-order fluxes on each family, with integrating factors.**
   - z_L and z_L̲ are independent explicit functions of (u, v) (a 6-parameter family, optimised).
   - Their derivatives enter the bulk through div Z with a sign, which is the integrating-factor mechanism for the
     zeroth-order energy. This is equivalent to, and here no worse than, Hardy control from h = 0 on N₀.
5. **Signed principal part.** Q keeps its diagonal signs (a one-sided bound). On the seed with X = T it vanishes.
6. **Redshift and non-degenerate multipliers (tested).** c = f(−u)/2 + γ e^{−((u−u\*)/w)²} on the seed over D\*.
   - The best of eight choices gives log₁₀F₀² = 4.38 against 4.71 (γ = 0.05, w = 0.5).
   - Larger γ or negative γ is worse (5.52 at γ = 0.2; 5.69 at γ = −0.03).
   - **The redshift effect is weak at R ≥ 1.15 (W_v = 1/(2R³) ≈ 0.33) and buys at most 0.33 decades. Not used in the
     tables.**
7. **Splitting off the strip near u\*.** This is a special case of the pointwise allocation and of the non-separable φ
   (Lemma F0.4, remark). Neither gains beyond item 2 on the seed: the binding requirements line up along v = 1/2, then
   u = u\*.
8. **The k-symmetric part of the curvature moved into the energy (examined, not used).**
   - Because 2k(𝓡_s h, ∇_Xh) = div(k(𝓡_s h, h)X) − (zeroth order), the k-symmetric part 𝓡_s can be moved into an
     indefinite zeroth-order energy. The zeroth-order fluxes then dominate it, and only ∇_X𝓡_s, div X·𝓡_s and the
     antisymmetric part 𝓡_a remain as first-order couplings.
   - On the seed 𝓡 is exactly k-symmetric on V (computed), so there it would remove the curvature coupling.
   - **On the approximant, 𝓡_a is large: a median 67 % of ‖𝓡|_V‖, and 5.8 of 8.6 at the maximum** (computed,
     `symcheck.py`). This is the magnetic part of a wave-dominated curvature, which no choice of e₀ removes. The lever
     can buy at most a modest fraction of the exponent and was not pursued further.

**What remains, on the approximant (computed, `diag_terms.py`, D\*, level 0, seed weights).**

| bulk terms removed | log₁₀F₀² |
|---|---|
| none | 15.44 |
| principal (π^X) | 15.32 |
| shear K of e₀ | 14.63 |
| acceleration | 14.62 |
| **curvature couplings m_±, m₂, m_c** | **6.03** |

- The obstruction is the curvature coupling, as S-H123 said. More precisely it is the wave's own curvature near u\* at
  the envelope's peak: there ‖𝓡|_V‖ reaches 8.6 and |Riem| 18.4, against 2.8 and 4.7 on the seed.
- It costs about 9.4 decades at level 0 over D\*.

## 5. G (L5): the quadratic constant, explicitly

Labels: the formula is deduced; c_Q is a term count (deduced, crude); the numbers are computed.

- **The structure.** In the gauge Υ(g, ĝ) = 0 the reduced equation is L_ĝh = −2Ric(ĝ) + N(h), with
  N(h) = −(g^{αβ} − ĝ^{αβ})∇̂_α∇̂_βh + Q(g⁻¹, g⁻¹; ∇̂h, ∇̂h) + R̂·h·h + O(h³).
  - With Ric(g) = Ric(ĝ) + ∇̂C − ∇̂C + CC − CC and C = ½g⁻¹(∇̂h + ∇̂h − ∇̂h), |C| ≤ (3/2)|g⁻¹||∇̂h|.
  - So c_Q ≤ 9 in an orthonormal frame, with |g⁻¹| ≤ 1 + O(|h|): two CC terms at 9/4 each, the ∇̂g⁻¹·∇̂h terms of ∇̂C
    at 3/2, and the gauge term δ\*Υ.
  - After three commutations, Leibniz multiplies by Σ_k (3 choose k) = 8: **c_NL := 8c_Q = 72**.
  - The quasilinear term, handled by the energy of □_g, contributes deformation and commutator terms of the same form
    (rate × energy, with the rate linear in |h|_{W^{2,∞}}). It is included in c_NL.
- **Sobolev on the cones.**
  C_S(p) := √2 C_{S³}(R)(1 + K_rec + K_rec²)(1 + √3/λ_M) max(1, (2Ω²z_L̲)^{−1/2}), where:
  - C_{S³}(R)² = S(R)/(π²R³) and S(R) = Σ_n (2n+1)/(2(1 + 4n(n+1)/R²)²). This is H² → L^∞ on the round leaf for
    T²-invariant functions (Legendre modes), extended to tensors by Kato–Simon domination. C_{S³}(1.15) = 0.190.
  - The v-trace from h = 0 on N₀ gives √2.
  - (1 − Δ̸) and the recovery of ∇, ∇² from the Γ-fields give the factors in K_rec and λ_M.
  - The undifferentiated factor comes from the zeroth-order flux.
  - At level 3 with weights μ^{|I|}, C_S picks up μ^{−3/2} (|∇²h|_∞ needs the top level).
  - This is a conservative explicit product. A careful anisotropic Sobolev on the cones would lower it.
- **G.** A bulk rate γ per unit proper time of e₀ costs Ωγ/√c per unit u and √cΩγ per unit v (Lemma F0.3). Hence
  - G = c_NL S^{NL}, with S^{NL} := ∫du sup_v(C_SΩ/√c) + ∫dv sup_u(C_S√cΩ) (single domain),
  - and B_w = c_NL S_F^{NL} (weighted, §8).

| region | C_S max | S^{NL} | G (μ = 1) |
|---|---|---|---|
| seed, D_A (u\* = −2) | 4.1 | 36.7 | 2.6 × 10³ |
| seed, D\* | 14.3 | 23.7 | 1.7 × 10³ |
| seed on Π | 13.0 | 10.9 | 7.8 × 10² |
| Π approximant | 14.9 | 22.4 | 1.6 × 10³ |
| D\* approximant, D_A | 5.8 | 48.6 | 3.5 × 10³ |
| D\* approximant, D\* | {{CSD}} | {{SNLD}} | {{GD}} |

G is 10^{3.2}–10^{3.6} throughout (computed), and C_S is largest at u\* because K_rec² ∝ 1/(cΩ²) there. This lies inside
S-H123's range [10, 10³] up to the extent factor S^{NL}, which that report folded into its source norm. At level 3 the
evaluation multiplies G by μ^{−3/2} for the μ chosen in §6.
