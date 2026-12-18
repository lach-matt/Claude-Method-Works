## 8. Chained rectangles and the weighted norm (the coordinator's two additions)

Labels: §§8.1–8.3 are deduced; §8.4's numbers are computed; the abstract-model statements in §8.3 are deduced.

### 8.1 The single-domain closing and where its F² comes from

- (H1) in the report's form treats the nonlinearity N(h) as a source of the linear estimate:
  y ≤ F(δ + ε_r + ‖N(h)‖), with ‖N(h)‖ ≤ G y² (y the sup over the whole domain).
- The closing condition is therefore 4F²G(δ + ε_r) < 1, with F² = 2e^{A+B} from Lemma F0.4 and G = g·S, where g is the
  local quadratic constant and S the extent (§5).
- The second factor of F is a double count:
  - The nonlinear error made at a point p is quadratic in the local solution, of size ≈ G(F_p δ)², where
    F_p := e^{φ(p)/2} is the amplification from the data to p.
  - It is amplified from p to the end only by F_{p→end} = F/F_p.
  - Its effect is ≈ G F_p F δ², not G F² δ². Relative to the linear part Fδ this is G F_p δ ≤ G F δ, linear in F.

### 8.2 The weighted norm: exact form, faces, Sobolev, quasilinear term

**(1) The exact form in two characteristic variables.**
- Lemma F0.2 with φ = A(u) + B(v), where (a_o, a_i) are admissible rates (at level 3, for the level-3 system), absorbs
  the whole linear bulk pointwise. No Grönwall lemma is used.
- Define Y_σ as in Lemma F0.4, at level 3 and with the μ^{|I|} weights:
  Y_σ² := sup_{(u₁,v₁) ∈ [−10,u*]×[1/2,σ]} Σ_{|I|≤3} μ^{|I|}[∫_{C_{u₁}∩D_{v₁}} e^{−φ}e_o[Ψ_I] + ∫_{C̲_{v₁}∩{u≤u₁}} e^{−φ}e_i[Ψ_I]].
  It depends only on g|_{D_σ} and is continuous in σ.
- *The nonlinear terms as a rate perturbation.* This covers the semilinear terms Q(∇h, ∇h) and R̂·h·h after commutation
  (Leibniz), and the quasilinear term treated by the energy of □_g, whose deformation and commutator terms are again
  bilinear. They contribute to the bulk at p at most γ_NL(p)·(the level-3 energy densities), with
  γ_NL(p) ≤ c_NL C_S(p) y_loc(p), where y_loc(p) is the unweighted level-3 norm over the past of p.
- Since φ increases in u and in v, the past of p carries weight ≥ e^{−φ(p)}, so y_loc(p) ≤ e^{φ(p)/2}Y.
- Integrating:
  ∫∫ e^{−φ}γ_NL(e_o + e_i) ≤ c_NL Y·∫∫ e^{−φ/2}C_S(e_o + e_i) ≤ c_NL S_F^{NL} Y³,
  where S_F^{NL} := ∫du e^{φ(u,v*)/2} sup_v(C_SΩ/√c) + ∫dv e^{φ(u*,v)/2} sup_u(C_S√cΩ).
  The two sup factors convert a bulk rate per unit proper time of e₀ into coordinate rates, as for any isotropic bulk
  term in Lemma F0.3.
- With the residual source as in Lemma F0.4:
  Y² ≤ Y_d² + 2Yε_w + c_NL S_F^{NL} Y³,  hence  **Y ≤ A_w + B_w Y²,  A_w := Y_d + 2ε_w,  B_w := c_NL S_F^{NL}**.
  The step uses: if Y ≥ a then Y ≤ a²/Y + 2b + cY² ≤ a + 2b + cY².
  Here ε_w := ‖2Ric(ĝ)‖_{𝒩,φ} at level 3, and it is ≤ ε_r, since e^{−φ/2} ≤ 1.
- lem:tl5-continuation then applies **verbatim** with y_σ := Y_σ, A := A_w, B := B_w:
  - (H2) holds, because Y ≤ 2A_w gives y ≤ e^{φ*/2}·2A_w, hence C^{1,1} control (C_S).
  - The closing condition is **4A_w B_w = 4(δ_w + 2ε_w) c_NL S_F^{NL} < 1**.
- *The quasilinear term needs one more, very weak, condition:* the energy of □_g must stay equivalent to that of □_ĝ
  and the future boundaries must stay non-timelike for g (§9.3). Both hold if C_S y ≤ κ₀ for an explicit κ₀ ≈ 10⁻².
  Under the bootstrap this reads 2C_S e^{φ*/2}A_w ≤ κ₀, which is far weaker than the closing condition at the numbers
  of §6.
- The single-domain counterpart is the same computation with y_loc(p) ≤ y_max and the unweighted identity:
  4F²(δ + 2ε_r) c_NL S^{NL}, i.e. **M₁ := 4F²G**, with G := c_NL S^{NL}.
  The weighted multiplier is **M_w := 4√2 c_NL S_F^{NL}**; the √2 matches the report's data normalisation.
  Then S_F^{NL} ≤ (F/√2)S^{NL}, so M_w ≤ M₁/F.

**(2) The flux constant across a shared face is exactly 1.**
- For two characteristic rectangles sharing a null face (a piece of some C_u or C̲_v), the energy identity of each is
  exact (Lemma F0.2). The flux through the shared face is literally the same integral, ∫ e^{−φ}e_o (or e_i) over it.
  Its density involves only tangential derivatives of the field (T(X, L) involves ∇_L and ∇̸ only) and the field itself.
- At level 3 the fields are the same Ψ_I = Γ^I h on both sides. Transversal derivatives of h enter only through
  Γ ∋ T, and are part of Ψ_I, not data to be reconstructed.
- So no trace inequality is used and N faces cost nothing, provided the multiplier, k, Γ, the zeroth-order weights and φ
  are the same on both sides (if a weight jumps, the ratio of weights enters).
- For the weighted norm no faces are needed at all.

**(3) The Sobolev constant stays local.**
- C_S(p) bounds |h|, |∇h| and |∇²h| at p by the level-3 fluxes on the cone C_{u_p} ∩ {v ≤ v_p} (the v-trace starts
  from h = 0 on N₀) and on the leaf S_{u_p,v_p} (the S³ part), together with the equation at p (the recovery).
  All of these lie in the past of p.
- The weight there is ≥ e^{−φ(p)}, so the only change is the explicit factor e^{φ(p)/2}. C_S itself is unchanged.
- The Moser-type products at level 3 (one factor in L^∞, the other in the energy) are local in the same way.

### 8.3 Chains: the coordinator's model checked

**The model.** Pieces k = 1, …, N in causal order, each a characteristic rectangle or a band. For piece k:
- y_k ≤ F_k(a_{k−1} + ε_k) + F_kG_k y_k²;
- closing: 4F_k²G_k(a_{k−1} + ε_k) ≤ θ_k < 1;
- output: a_k ≤ y_k ≤ (1 + θ_k)F_k(a_{k−1} + ε_k), using y ≤ A + 4A²B = A(1 + θ_k), with flux constant 1 by (2).

The factor (1 + θ_k) is the "up to 2" (θ_k → 1 for a tight piece). What G_k is decides everything.

- **(a) G_k fixed (the coordinator's model).** Every piece is tight (θ = 1) when 4F_k²G·2^{k−1}F₁⋯F_{k−1}a₀ = 1 for all
  k. This gives F_k² = F_{k−1}/2, i.e. L_k := ln F_k + ln 2 halves: **confirmed**, with the factor 2 shifting the
  logarithm by ln 2.
  - The chain stops once ln F_k ≤ 0, after K ≈ log₂(L₁/ln 2) + 1 pieces.
  - The total reach is ln F_tot ≈ 2L₁ − (K + 1)ln 2. So F_tot ≈ F₁²·2^{2−K−1}, and since 4F₁²Ga₀ = 1, the condition to
    reach F_tot is **F_tot G a₀ ≲ 2^{−K}/2**: linear in F_tot, up to the factor 2^K ≈ ln F_tot/ln 2.
  - The coordinator's expectation is right, with a logarithmic loss from the face factors.
- **(b) Ratio 1/φ ≈ 0.618 in ln F (the golden partition).** Keep the first piece tight. Piece 2 has
  F₂ = F₁^{1/φ} and a₁ = 2F₁a₀, so its closing quantity is 4F₂²G·2F₁a₀ = 2F₁^{2/φ−1}·(4F₁²Ga₀) = 2F₁^{0.236} > 1:
  **piece 2 fails**, and later pieces fail by more. (The exponent at piece k tends to (1/(1−ρ))L₁ = 2.618L₁ against
  2L₁ for the first.)
  - Reducing F₁ until the worst piece closes gives back a condition linear in F_tot again, with no gain over (a).
  - **No geometric ratio is special.** For any partition the last piece already needs 4Ga₀F_tot ≤ θ_N/(e^{ψ_N}Π(1+θ_j)),
    and the optimum is set by the face factors Π(1 + θ_j) and by how G_k scales with the piece.
- **(c) G_k ∝ the piece's extent (thin pieces in the chain direction).** Take N equal pieces in ψ := ln F with uniform
  extent per unit ψ.
  - The chain condition is 4g(S/N)e^{2Ψ/N}e^{Ψ−Ψ/N}(1+θ)^{N−1}a₀ ≤ θ.
  - The weighted condition is 4ga₀(S/Ψ)(e^Ψ − 1).
  - Their ratio is (1+θ)^N Ψ/(Nθ)·(1 + o(1)), minimal at θ ≈ 1/N, where it is **e·Ψ = e·ln F**. Even the best chain
    is worse than the weighted norm by e ln F (≈ 20–50 here).
- **(d) Strips in one characteristic direction re-incur the other direction's amplification.**
  - A u-strip [u_{k−1}, u_k] × [1/2, v\*] has F_k² = 2e^{A_k+B_k}, where B_k is the ingoing amplification over the whole
    of [1/2, v\*] (the sup of a_i over the strip). Its G_k contains the full v-extent.
  - The product of the F_k therefore contains e^{ΣB_k/2} ≈ e^{NB/2} instead of e^{B/2}. A grid of rectangles counts
    both directions repeatedly along every staircase path.
  - Only bands between level sets of φ avoid this, but then the u-extent of each band is the whole u-range (a band is a
    diagonal strip and meets every outgoing cone), so G_k does not shrink.
  - The weighted norm is the only form without either loss.

### 8.4 Numbers (computed) — see the tables in §6.6
