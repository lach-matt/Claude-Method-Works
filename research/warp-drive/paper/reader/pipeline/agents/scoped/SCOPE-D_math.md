## 1. What each part becomes

**(d) The direction-resolved first-order step: holds, as mathematics, in a stronger form than P-GRD21 §1 (d) stated;
not drafted; priced.** Column 1 does not have to keep 𝔨₂′: through the trace, its entries (1, 0) and (0, 0) combine into
one derivative along a second outgoing direction.

- **(i) holds as stated (deduced).**
  - It is lem:tl5-hfa-face (b) (87:8820–8821) and lem:tl5-hfj-forms (b) (87:9141–9143) for rank r in place of 2. As D̂
    is torsion free, ℒ_(∂_γ)B = D̂_(∂_γ)B + Σ_(i≤r) B(…, D̂∂_γ ·, …), so |ℒ_(∂_γ)B| ≤ |D̂_(∂_γ)B| + r |D̂∂_γ| |B|; then
    2|B| |D̂_(∂_γ)B| ≤ 𝔲 |B|² + 𝔲⁻¹ |D̂_(∂_γ)B|².
  - The face integrand of the first-order step becomes (𝔲₁ + 6|D̂∂_γ| + 6ℓ_γ) |ℒ^J A|² + 𝔲₁⁻¹ |D̂_(∂_γ) ℒ^J A|², in
    place of the same with 𝔲₁⁻¹ |∂_γ|² |D̂ℒ^J A|² (87:8795–8796, 87:9116). It contains the present one, as
    |D̂_(∂_γ)B| ≤ |∂_γ| |D̂B| (87:4375).
  - With A_B = D̂Ψ_B, ℒ^J A_B = D̂Ψ_(JB) + R′_(J,B) (87:6948), so
    D̂_(∂_γ) ℒ^J A_B = D̂²Ψ_(JB)(∂_γ, ·) + D̂_(∂_γ) R′_(J,B); the remainder keeps its bound |∂_γ| (2ϖ′)^(1/2) 𝒥_g.
    The first slot of D̂²Ψ is the outer derivative (87:4230).
- **(ii) holds, and column 1 needs no 𝔨₂′ (deduced; the identity spot-checked, computed).** At a point q of the face
  with |H(q)| ≤ 𝔥 = 𝔰₁^v, write u_Z := D̂Ψ_(ZC), w_Z(F_A) := 𝔷_(Z,A) and y := u − w, as in the proof of
  lem:tl5-hfr-rec (b) (87:8467–8469).
  - **The vector field.** ∂_γ = ê₄ − κ′ê₃ + κ′b̂ ∂_x (87:4362), so by eq:tl5-hf-null-pair (87:3688) its frame components
    are ∂_γ^0 = Ω̂ (c − κ′)/√c, ∂_γ^1 = Ω̂ (c + κ′)/√c and the leaf part ∂_γ^∥ = κ′b̂ ∂_x, of norm κ′|b̂|e^ζ.
  - **Columns 0 and j.** D̂²Ψ(∂_γ, 0) = |T|⁻¹ y_T(∂_γ) and D̂²Ψ(∂_γ, j) = Σ_(a<b) c^ab_j y_(K_ab)(∂_γ) (87:4233–4235).
    Here u_Z(∂_γ) = D̂_(∂_γ)Ψ_(ZC), so these are bounded through derivatives along ∂_γ alone. There is no factor
    |∂_γ| and no 𝔨_♯: the trace is not used.
  - **Column 1, through the commutator and the trace.** For A ≠ 1, D̂²Ψ(A, 1) = D̂²Ψ(1, A) + 𝒞_(A1)Ψ (87:4239). Take the
    identity of 87:4243 whole, with H^MN D̂²Ψ(M, N) summed over all (M, N), the entry (1, 1) included:
    D̂²Ψ(1, 1) = D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j) + 𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N). Then
    D̂²Ψ(∂_γ, 1) = |T|⁻¹ y_T(∂̃_γ) + Σ_(a<b) y_(K_ab)(v_ab) + 𝒞_(∂_γ^⊥,1)Ψ + ∂_γ^1 (𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N)), where
    - ∂̃_γ := ∂_γ^1 E₀ + ∂_γ^0 E₁ = ê₄ + κ′ê₃, because ∂_γ^0 D̂²Ψ(1, 0) + ∂_γ^1 D̂²Ψ(0, 0) = |T|⁻¹ y_T(∂̃_γ);
    - v_ab := Σ_j c^ab_j (∂_γ^j E₁ − ∂_γ^1 f_j), with Σ_(a<b) |v_ab|² = (∂_γ^∥)ᵀ M⁻¹ ∂_γ^∥ + (∂_γ^1)² tr M⁻¹.
  - **What is left with the full gradient.** Only the E₁-derivatives of the six rotation words, with the coefficient of
    the shift's leaf part, and the full gradients inside 𝔣 (the couplings 𝔄, the nonlinear part 𝔑′_C, the residual)
    and H·D̂²Ψ. These now carry |∂_γ^1| in place of |∂_γ|. The evaluator's bound of |∂_γ| is exactly √2 |∂_γ^1| when
    b̂ = 0 (computed: sup |∂_γ^1|/|∂_γ| = 0.7071 on all four grids).
  - **Correction to P-GRD21 §1 (d).** "Only column 1 (D̂²Ψ(1, 0), D̂²Ψ(1, 1) and the trace) keeps 𝔨₂′" is too
    pessimistic. D̂²Ψ(1, 0) and the T-part D̂²Ψ(0, 0) of the trace give the derivative of ℒ_TΨ along ê₄ + κ′ê₃. The
    rotation parts of the trace give leaf derivatives.
  - **Spot check (computed, scratchpad/scoped/spot.py).** On 3,000 random frames, M, c^ab_j, D̂²Ψ and ∂_γ the column-1
    identity holds to 1.6 × 10⁻¹³, and that for Σ |v_ab|² to 4 × 10⁻¹⁴.
- **The new constants (deduced).** By the Cauchy–Schwarz inequality with the weights of
  P₁ = cΩ̂²|w₊|² + κ′Ω̂²|w₋|² + (c + κ′)Ω̂²|∇̸Ψ|² (87:8824–8825), with D̂_(ê₄)Ψ = √cΩ̂ w₊ and D̂_(ê₃)Ψ = (Ω̂/√c) w₋
  (87:3764):
  - |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁, with 𝔨_γ := 1 + κ′/c + κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²);
  - |D̂_(∂̃_γ)Ψ|² ≤ (1 + κ′/c) P₁;
  - |D̂_(αE₁+ℓ)Ψ|² ≤ (α² 𝔨_(E₁) + |ℓ|² 𝔨_∥) P₁ for ℓ tangent to the leaf, with 𝔨_(E₁) := (1/c + 1/κ′)/(4Ω̂²) and
    𝔨_∥ := 1/((c + κ′)Ω̂²);
  - all three spot-checked on 30,000 random cases (largest ratio 1.000, 1.000 and 0.999; 𝔨_γ is attained).

  These are the constants of one family of words:
  - Over the family, 𝔬_J² ≤ μ^|ZJB| and the words ZJB are distinct (87:6920), so the leading part of
    (Σ_(J,B) 𝔬_J² |D̂²Ψ_(JB)(∂_γ, ·)|²)^(1/2) has square at most 𝔨_dir (1 − κκ′) ε_g.
  - Here 𝔨_dir := min_θ max(κ_T, κ_R), with 1/θ_T + 1/θ_R = 1, κ_T := |T|⁻² (𝔨_γ + θ_T (1 + κ′/c)) for the words that
    begin with T, and κ_R := λ_M⁻¹ 𝔨_γ + θ_R (λ_M⁻¹ |∂_γ^∥|² 𝔨_(E₁) + (1 + κ′/c) tr M⁻¹) for the rotation words. All are
    taken at q, with tr M⁻¹ = R⁻²(e^(2(P+Q)) + e^(−2P) + e^(−2Q)) from 87:4004.
  - 𝔨_dir takes the place of |∂_γ|² (k₁^(D,r))² 𝔨₂′ in the bracket. Against |∂_γ|² K_rec² 𝔨₂′ (computed, all
    points of the grids):
    - in D_A: 0.040–0.059, median 0.041;
    - in D\*: 0.040–0.33, median 0.058 and 90 % at 0.24; it is largest at the u\* end, where c is smallest.
    Against the K_rec^r actually used it is smaller still, as K_rec^r² ≥ 2|T|⁻² or ≥ 4λ_M⁻¹ (87:8742–8744).
  - The T-words carry it: at the balance θ_T ≈ 1.03 (median), so κ_T ≈ 2.1 |T|⁻².

  Per point, the bracket of C₁^ψ[𝔩_D, 𝔩_J] (eq:tl5-hfa-c1 in its forms with index j, ψ; 87:8837–8838, 87:9160–9162)
  takes 𝔲₁⁻¹ (𝔨_dir^(1/2) + 𝔩_D^γ 𝔨₂′^(1/2) + 𝔩_J^γ (𝔨₂^j)^(1/2))² in place of
  𝔲₁⁻¹ |∂_γ|² (𝔩_D^ψ 𝔨₂′^(1/2) + (𝔩_J^ψ + (2ϖ′)^(1/2)) (𝔨₂^j)^(1/2))², where:
  - 𝔩_D^γ := |∂_γ^1| k₁^(D,r) (43n)^(1/2) (𝔵^ψ + 𝔥)/(1 − 𝔵^z), the nonlinear and H parts through 𝒟_g;
  - 𝔩_J^γ := μ^(1/2) (𝔏_γ 𝔷′ + |∂_γ| (1 − 𝔰₁^v)⁻¹ 𝔯_♯) + |∂_γ^1| (1 − 𝔰₁^v)⁻¹ 𝔞_𝔄(𝔚)
    + |∂_γ^1| (43n)^(1/2) (𝔵^ψ (k₁^r − k₁^(D,r) + 2) + 𝔥 (k₁^r − k₁^(D,r) + 2𝔵^z))/(1 − 𝔵^z) + |∂_γ| (2ϖ′)^(1/2);
  - 𝔏_γ is the operator norm of y ↦ D̂²Ψ(∂_γ, ·) on the families (a 2 × 2 eigenvalue in |T|⁻¹|∂_γ|, λ_M^(−1/2)|∂_γ|,
    |T|⁻¹|∂̃_γ| and ((∂_γ^∥)ᵀM⁻¹∂_γ^∥ + (∂_γ^1)² tr M⁻¹)^(1/2)).

  The (1 − 𝔰₁^v)⁻¹ in 𝔩_J^γ is not needed, since H·D̂²Ψ is bounded by 𝔥 times the step's bound of |D̂²Ψ_C|
  (lem:tl5-hfr-face (a), 87:8509–8511) rather than moved to the left; it is kept, which is conservative.

  For C₁^(υ,ψ)(ΓB) the same holds inside K_♯^υ(p), with 43^(1/2) 𝔨_Γ^υ/K_♯^υ and 𝔞_𝔄^υ/K_♯^υ as now (lem:tl5-hfr-fam,
  87:8553–8555). C_(1,ϱ) takes |∂_γ^1|² in place of |∂_γ|².
- **(iii) holds (deduced).**
  - **lem:tl5-hfp-words in column form.** The column of ∂_γ of the second derivatives over a family is bounded by
    𝔇_γ + 𝔩_D^γ 𝒟_g + 𝔩_J^γ 𝒥_g + |∂_γ^1| (43n)^(1/2) 𝔗(𝔶) μ^((b+3)/2) P_ϱ, with 𝔇_γ² ≤ 𝔨_dir (1 − κκ′) ε_g.
  - **The couplings 𝔄** enter only through 𝔣 (87:6686), so only in column 1, with |∂_γ^1| and the same operator norm
    𝔞_𝔄(𝔚) on full jets (𝒥_g, 𝔨₂^j).
  - **The nonlinear part** is bounded by eq:tl5-hfpsi-nl (87:9434) without the factor (1 − 𝔰₁^v)⁻¹; its ϱ part stays
    inside P_C.
  - **The H term** 𝔥|D̂²Ψ_C| is taken from the step's bound for the words of length |C| (87:8509–8511). It is a term of
    the second kind of lem:tl5-hfr-fam (87:8572–8573), with the count (43n)^(1/2), or 43^(1/2) 𝔨_Γ^υ.
  - **The abstract step lem:tl5-hfa-c1 (a)** (87:8853–8856) needs a third energy beside 𝒟_g and 𝒥_g: the family of the
    directional leading terms. Its conversion uses 𝔨_dir in place of 𝔨₂′. Minkowski in L² of the face and then in ℝ³
    gives the bracket above.
  - **The ΓB family.** In lem:tl5-hfr-fam the directional leading terms are of the first kind (87:8571–8572) and take
    K_♯^υ(p) outside.
  - **Selection.** The pointwise smaller of the old and new bounds may be used, with the ϱ part of the bound chosen. In
    every evaluated constant the new one is the smaller at every point (computed): the largest new/old ratio of the
    bracket over all 2,427 calls per run is 0.40–0.45. So C_(1,ϱ) with |∂_γ^1| holds as stated.
- **(c) reduces to (d) (deduced).** In the column of ∂_γ the diagonal entries enter only as
  ∂_γ^1 (D̂²Ψ(0, 0) − Σ_j D̂²Ψ(j, j)). The first merges with ∂_γ^0 D̂²Ψ(1, 0) into the derivative along ∂̃_γ, and the
  others are leaf derivatives of the rotation words, so the separation (c) asked for is obtained inside (d) for the face
  step. At p, where 𝔨_rec bounds the whole of D̂²h through 𝒳_p^υ, (c) is untouched and the bound of 87:8481–8484 is
  attained as P-GRD19 and P-GRD21 found.

**(e) Found on the way: 𝔨₁ has a factor of about 3 of slack (deduced; spot-checked, computed).**
- 𝔨₁ := 3 max(1, κ′/c, κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²)) (87:4349–4350) comes from (x + y + z)² ≤ 3(x² + y² + z²) in
  87:4363.
- The Cauchy–Schwarz inequality with P₁'s own weights gives |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁ ≤ 𝔨_γ (e_o + κ′e_i), and 𝔨_γ is
  attained. 𝔨_γ/𝔨₁ = 0.340–0.342 on the D_A grids and 0.340–0.373 in D\* (computed).
- 𝔨₁ enters only as the constant of |D̂_(∂_γ)Ψ|² (49 lines of chapter 87, all such): in C_S and all its forms,
  C_S^f, C_S^h, C_S^a, C_S^(f,a), C_S^(h,a), C_S^j, C_S^(f,j), C_S^(h,j) (87:8913–8917, 87:9161–9162), so in C_P⁰.
- One lemma replaces it everywhere, with containment by monotonicity. The theoretical fall of a balanced C_S is
  (𝔨_γ/𝔨₁)^(1/4), at most 0.117 decade.
