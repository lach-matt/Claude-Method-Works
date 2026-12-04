# SCOPE-D: the direction-resolved first-order step, scoped and priced

Scope only. I edited no repository file and committed nothing. I read nothing under method/, drive/, extracted/ or
recovered/. g0w/ is untouched: I copied its program and printers into scratchpad/scoped/ and read its records in place.
- **Jobs.** One at a time, each under `nice -n 19`. After the coordinator's CPU message every job ran at autogroup
  nice 10:
  - the queue already running stayed in the autogroup the coordinator had set to 10, which I checked;
  - each later job ran in its own session that set `echo 10 > /proc/self/autogroup` first (`chain.sh`, `chainw.sh`).

  Before the message, the first three jobs and a five-second spot check (spot.py) ran at nice 19 alone.
- **Processes.** I touched no process but my own, and stopped none of my jobs. I stopped only my own launchers and
  schedulers, by TaskStop or by exact PID:
  - a pending launcher that would have started jobs outside the autogroup policy;
  - chain 16306, which would have lived past about 100 minutes;
  - chain 27287, whose wait could never fire;
  - chain 16133 and its scheduler 24762, to trim the plan; their running job (24764/24765) ran on to its end.

  No job was cut, and no record lost.
- **Chapter 87.** It changed under me (56924576, 9,641 lines, md5 0061f4d3; no text or label changed). I cite by label,
  with line numbers at 56924576. I measured the shifts as +54 for old lines in (1266, 3971] and +173 after, checking
  each cited line by its md5 (the message said +53 and +171). The evaluator does not read the chapter, and the records
  are unaffected.

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scoped/ (§5);
- **deduced**: an argument given here;
- **record**: G0w (notes/reports/G0w.md, records in g0w/), P-GRD19, P-GRD21 or chapter 87, cited.

**Summary.**
- **(i)–(iii) hold, and (ii) holds in a stronger form than P-GRD21 §1 (d) states (deduced).** Column 1 of D̂²Ψ(∂_γ, ·)
  does not keep 𝔨₂′. Through the commutator and the trace (lem:tl5-hf-recovery), its entries (1, 0) and (0, 0) combine
  into |T|⁻¹ D̂_(∂̃_γ) ℒ_TΨ, the derivative along ∂̃_γ := ê₄ + κ′ê₃. The trace's rotation entries are leaf derivatives.
  Only these keep full gradients:
  - the E₁-derivatives of the rotation words, with the coefficient κ′|b̂|e^ζ of the shift;
  - the couplings 𝔄, the nonlinear part and the residual inside 𝔣, and the term H·D̂²Ψ. These now carry |∂_γ^1| in place
    of |∂_γ|; |∂_γ^1| is 2^(−1/2) times the evaluator's bound of |∂_γ|.
- **The new constant (deduced; computed).** The leading part of the transport, |∂_γ|² (k₁^(D,r))² 𝔨₂′, becomes 𝔨_dir,
  formed from the directional constants of the face density at the point. 𝔨_dir/(|∂_γ|² K_rec² 𝔨₂′) is 0.04–0.06 in
  D_A and 0.04–0.33 in D\*. The root of the bracket falls by 0.30–0.80 decade (median 0.65–0.72), and the new bound is
  the smaller one at every point of every constant evaluated. So C₁^(υ,ψ)(ΓB) (the entry), 𝔨_rec and the one-word C₁
  fall by 0.18–0.33 decade at G0w's optimum.
- **Found on the way (deduced).** 𝔨₁ (lem:tl5-hf-sobolev) carries the 3 of (x + y + z)² ≤ 3(x² + y² + z²). The
  Cauchy–Schwarz inequality with the density's own weights gives 𝔨_γ = 1 + κ′/c + κ′²b̂²e^(2ζ)/((c + κ′)Ω̂²), which is
  0.34–0.37 times 𝔨₁ and attained. It lowers every C_S, and so C_P⁰, by 0.078–0.100 decade.
- **The price (computed).** D alone (the direction-resolved step) lifts nothing in D_A, where C_P⁰ leads afterwards.
  K alone (𝔨₁ → 𝔨_γ) lifts only where C_P⁰ was the ceiling. Together (DK) they give:

  | DK | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
  |---|---|---|---|---|
  | level 6 | +0.084 | +0.078 | +0.142 | +0.143 |
  | level 4 | +0.085 | +0.069 | +0.121 | +0.135 |

  Afterwards C_P⁰ leads 𝔰_\*'s supremum in all eight cases, by 0.04–0.29 decade over the entry (𝔨_rec at level 4). The
  closing binds at level 4 seed 2 D_A.
- **On top of round 23's lever (computed).** At level 6 DK adds to G0w's "1/(2 sup k₃) × 2" what it adds at H:
  - seed 2 D_A: +0.078 (−24.990 against that lever's −25.067; +0.323 on H);
  - seed 1 D\*: +0.145 (−36.212 against −36.357; +0.262 on H), where DK alone gives +0.142.

  The thresholds leave the order of the entries, so DK adds to them (§2.3).
- **Afterwards C_P⁰ is the ceiling, then the entry, then C₁ (computed).** C_P⁰ leads by 0.04–0.29. C_P⁰ ÷ 2 would pay
  at most those leads at level 6 (deduced). Its leading part is C_S^(h,j) (G0w, record).
- **Drafting (§3).** One section at both levels: five lemmas (the transport with D̂_(∂_γ); the directional constants of
  the density, which also give 𝔨_γ; the column of ∂_γ of the recovery; that column over a family; the first-order step
  with a third energy), a definition, two theorems and a remark. No earlier text is edited, and containment follows from
  taking the smaller bracket point by point. levelD.py is the evaluator.
- **Obstruction:** none in the mathematics. In practice C_P⁰ (§4).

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

## 2. Price (computed, except where marked deduced)

**Setting.** G0w's headline H (notes/reports/G0w.md §G0w.0, record):
- one family of forms per face for each order of step, L per face from {0, 0.3, 1, 2, 3, 5, 10, 30} and L₀ from
  {0, 0.1, 0.3, 1};
- the face density, 𝔫 by the rule w = ½, 𝔲₀ by G0u's rule at L₀ = 0.3, 𝔲₁ by G0u's rule re-formed on the bracket in use;
- both P-GRD22 changes on, P-GRD21 off;
- G0w's three-value μ grids (four at level 4 seed 2 D\*).

The base of every gain is G0w's record g0w/levelV_*_vH_w5.json:
- level 6: −27.544 / −25.312 / −36.473 / −31.904;
- level 4: −20.749 / −19.566 / −27.812 / −24.632.

The variants:
- **D**: the direction-resolved step of §1 (d), in every first-order constant (the one word, the families 𝔚_b, Γ,
  ΓB/𝒳_p^υ), with C_(1,ϱ) scaled by 2^(−1/2);
- **K**: 𝔨₁ → 𝔨_γ wherever 𝔨₁ enters;
- **DK**: both.

### 2.1 The gains, and what binds afterwards

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **level 6, DK** | **−27.460 (+0.084)** | **−25.235 (+0.078)** | **−36.331 (+0.142)** | **−31.760 (+0.143)** |
| level 6, D alone | 0.000 (deduced: C_P⁰ leads and D leaves it) | 0.000 (deduced, the same) | −36.430 (+0.043) | +0.046 (deduced: the entry's lead in H, 0.046, is below its fall, 0.18) |
| level 6, K alone | +0.025 (deduced: C_P⁰'s lead in H; check run §2.4) | +0.021 (deduced) | 0.000 (deduced: the entry leads) | 0.000 (deduced) |
| level 6, after DK: what binds | 𝔰_\*, closing 3.93 away | 𝔰_\*, 3.21 | 𝔰_\*, 6.01 | 𝔰_\*, 5.40 |
| the lead of 𝔰_\*'s supremum | C_P⁰ by 0.246 over the entry, C₁ 0.252 below | C_P⁰ by 0.173, C₁ 0.261 | C_P⁰ by 0.071, C₁ 0.307 | C_P⁰ by 0.037, C₁ 0.352 |
| (H: the lead, record) | (C_P⁰ by 0.025) | (C_P⁰ by 0.021) | (the entry by 0.043) | (the entry by 0.046) |
| **level 4, DK** | **−20.663 (+0.085)** | **−19.496 (+0.069)** | **−27.692 (+0.121)** | **−24.498 (+0.135)** |
| level 4, D alone | −20.749 (+0.000) | −19.513 (+0.052) | +0.021 (deduced: 𝔨_rec's lead in H; G0w's C₁^(υ) ÷ 2 price, record) | −24.523 (+0.109): the optimum moves (μ 10⁻⁵, x 0.10, θ 1, split 0.7), ϱ sets the target and 𝔨_rec leads C_P⁰ by 0.005 (G0w's C₁^(υ) ÷ 2 price there: +0.114, record) |
| level 4, K alone | +0.062 (deduced: C_P⁰'s lead, G0w's C_P⁰ ÷ 2 price, record) | +0.004 (deduced, the same; the closing binds) | 0.000 (deduced) | 0.000 (deduced) |
| level 4, after DK: what binds | 𝔰_\*, closing 0.06 away | **the closing**, 𝔰_\* 0.13 away | 𝔰_\*, closing 0.57 | 𝔰_\*, closing 0.47 |
| the lead of 𝔰_\*'s supremum | C_P⁰ by 0.292 over 𝔨_rec, C₁ 0.230 below | C_P⁰ by 0.211, C₁ 0.242 | C_P⁰ by 0.101, C₁ 0.293 | C_P⁰ by 0.052, C₁ 0.339 |
| (H, record) | (C_P⁰ by 0.062; closing 0.10) | (C_P⁰ by 0.055; the closing binds) | (𝔨_rec by 0.021) | (𝔨_rec by 0.037) |

- **The optimum** (μ, ϑ₁, ϑ₂, x, 𝔰_♭, θ, split) is G0w's in all eight DK cases, and so are 𝔰₁^v and what caps it. At
  level 6 these are 1/(4 sup k₃), 1/(4 sup k₃), 𝔰_θ, 𝔰_θ; at level 4 𝔰_♭/2, 1/(4 sup k₃), 1/(4 sup k₃), 𝔰_θ.
- **f is the target in every DK case** (in D alone at level 4 seed 2 D\* it is ϱ).
- **D and K do not add: each removes the other's ceiling.**
  - D lowers the entry by 0.18–0.33 decade but leaves C_P⁰, the next ceiling, which K lowers by 0.08–0.10.
  - So D alone pays only where the entry led in H (D\*) or through S_F (level 4 seed 2 D_A). At level 4 seed 2 D\* it
    also moves the optimum, to where ϱ sets the target (+0.109).
  - K alone pays only up to the entry (D_A).
  - DK pays K's fall of C_P⁰ in D_A, and the entry's lead plus K's fall in D\*.
- **At level 4 seed 2 D_A the closing binds** after D and after DK (S_F falls through 𝔨_rec in 𝔎, and with K through
  C_P⁰).

### 2.2 The entries at G0w's optimum (computed)

At H's own (μ, pair, x), log₁₀ of the entries of 𝔰_\*'s θ-weighted supremum, DK against H:

| | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
|---|---|---|---|---|
| level 6: C_P⁰; C₁ (one word); the entry 𝔐^(2) | −0.084; −0.319; −0.305 | −0.078; −0.241; −0.230 | −0.100; −0.227; −0.213 | −0.097; −0.194; −0.181 |
| level 4: C_P⁰; C₁; 𝔨_rec | −0.085; −0.331; −0.315 | −0.078; −0.245; −0.234 | −0.100; −0.230; −0.222 | −0.097; −0.193; −0.186 |
| the root of the bracket, new/old (log₁₀; min / median / max over the points; n = 7, x = 0.05) | −0.72 / −0.68 / −0.43 | −0.68 / −0.65 / −0.37 | −0.80 / −0.71 / −0.36 | −0.79 / −0.70 / −0.30 |
| its leading part 𝔨_dir^(1/2), of the new root (median) | 0.63 | 0.58 | 0.83 | 0.81 |

- **D gives the entries' falls (the C₁ and entry columns); K gives C_P⁰'s.** In D alone C_P⁰ is unchanged and the C₁
  and entry falls are those of DK to 0.001.
- **The falls are smaller in D\*,** where 𝔨_dir/(|∂_γ|² K_rec² 𝔨₂′) reaches 0.24–0.33 near u\* (c small), and where
  the supremum sits at those points.
- **After D the new root is 0.6–0.8 the leading term and 0.2–0.4 𝔩_J^γ** (the couplings, the 𝔷 terms with μ^(1/2) and
  𝔯_♯); 𝔩_D^γ's part is 0.01–0.03.

### 2.3 What would pay next (computed where marked)

- **The thresholds with DK.** G0w's lever "1/(2 sup k₃) × 2" (x on G0w's grid extended to 0.45) with DK on top, against
  G0w's record of that lever alone (g0w/_vp_k3_w5) and against H:

  | level 6 | seed 2, D_A | seed 1, D\* |
  |---|---|---|
  | G0w's lever alone (record, g0w/_vp_k3_w5) | −25.067 (+0.245 on H) | −36.357 (+0.116) |
  | **with DK** | **−24.990 (+0.323 on H; +0.078 on the lever)** | **−36.212 (+0.262; +0.145 on the lever)** |
  | DK at H (§2.1) | +0.078 | +0.142 |
  | after: what binds; the lead | 𝔰_\*, closing 2.88; C_P⁰ by 0.156 over the entry | 𝔰_\*, closing 5.47; C_P⁰ by 0.065 |

  - **DK adds to the lever** to 0.003, at the lever's own optimum (μ 3 × 10⁻⁵, x 0.35, pair 0.0057 / 0.03; μ 10⁻⁶,
    x 0.35, pair 0.00438 / 0.1).
  - **Caveat on x.** x = 0.35 > 1/4, so these figures drop 𝔵 ≤ 1/4 (lem:tl5-hfy-abs, 87:6530), as G0w's do.
  - **Not run:** seed 1 D_A and seed 2 D\* (deduced: the same addition, +0.084 / +0.143, to about 0.003).
  - **Level 4 not run.** There the threshold lever paid only at seed 2 D\* (+0.135, record); DK's own figures stand
    beside it.
- **C_P⁰ after DK (deduced, upper figures).** C_P⁰ ÷ 2 would pay up to the next ceiling:
  - at level 6 at most +0.246 / +0.173 / +0.071 / +0.037, the leads of C_P⁰ over the entry (closing 3–6 decades away);
  - at level 4 at most +0.06 / 0.000 / +0.101 / +0.052: at seed 1 D_A the closing is 0.06 away, at seed 2 D_A the
    closing binds, and in D\* the leads over 𝔨_rec.

  C_S^(h,j) leads C_P⁰ at every point (G0w §G0w.3, record), so the next lever on C_P⁰ is C_S^(h,j).
- **More of D alone would not pay** while C_P⁰ leads. The leading term removed altogether (an upper figure for any
  sharper directional constant) lowers the root further by at most the 0.6–0.8 share above; not run, as C_P⁰ caps it.

### 2.4 Checks (computed)

- **The H check.** levelD.py with every SD switch off, at level 4 seed 1 D_A, against g0w/levelV_s1_4_-2.0_vH_w5.json
  (cmpall.py): 7,645 common numeric leaves, 30 of which differ by at most 1.8 × 10⁻¹⁵ (rounding) and the rest by 0; no
  top-level key added or missing; target −20.7489 in both.
- **Selection.** In every DK run the new bracket is the smaller at every point of every first-order constant: the
  largest new/old ratio over all 2,427 calls per run is 0.40–0.45. So no point takes the old bound, and C_(1,ϱ) with
  |∂_γ^1| (scale 2^(−1/2)) holds as stated.
- **K alone at level 6 seed 1 D_A,** a check of the deduction from G0w's price: −27.519 (+0.025), the figure deduced;
  the entry then leads C_P⁰ by 0.059. At H's point C_P⁰ falls by 0.084 and the entry and C₁ are unchanged (0.000), so K
  moves C_P⁰ alone.
- **Spot checks of §1:** spot.py (the column identity to 1.6 × 10⁻¹³, the directional constants ≤ 1, 𝔨_γ attained).
- **Geometry assertions in every run:** 𝔨_γ ≤ 𝔨₁ at every point, and λ_M⁻¹ ≤ tr M⁻¹ ≤ 3λ_M⁻¹ with tr M⁻¹ from the
  eigenvalues of 87:4004.

## 3. What would be needed to draft it

One section after sec:tl5-hfpsi, at both levels (N = 4, route (𝔰); N ≥ 6, either route), with υ, 𝔲₀, 𝔲₁, the families of
forms and 𝔫 as in sec:tl5-hfj. The index letter must be chosen by the grep of P-GRD21's report header: the free Latin
letters are taken as indices, χ is P-GRD21's (held), ψ is P-GRD22's, and γ clashes with ∂_γ. Nothing earlier is
edited. Five lemmas, a definition, two theorems and a remark (deduced):

1. **The transport with the derivative along the curves, any rank.** eq:tl5-hfe-face with
   (𝔲 + 2r|D̂∂_γ| + 2rℓ_γ) |ℒ^J A|² + 𝔲⁻¹ |D̂_(∂_γ) ℒ^J A|²: lem:tl5-hfj-forms (b) with r in place of 2, the proof that
   of lem:tl5-hfa-face (b) (87:8820–8822).
2. **The directional constants of the face density.**
   - |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁ and |D̂_(∂̃_γ)Ψ|² ≤ (1 + κ′/c) P₁;
   - |D̂_(αE₁+ℓ)Ψ|² ≤ (α² 𝔨_(E₁) + |ℓ|² 𝔨_∥) P₁ for ℓ tangent to the leaf.

   The proof is the Cauchy–Schwarz inequality with the weights cΩ̂², κ′Ω̂², (c + κ′)Ω̂² of P₁, from
   D̂_(ê₄)Ψ = √cΩ̂ w₊ and D̂_(ê₃)Ψ = (Ω̂/√c) w₋ (lem:tl5-hf-densities, 87:3764) and ∂_γ = ê₄ − κ′ê₃ + κ′b̂∂_x
   (lem:tl5-hf-sobolev, 87:4362). With 𝔨_γ ≤ 𝔨₁ the lemma also gives lever K: 𝔨₁ replaced by 𝔨_γ in every C_S.
3. **The column of ∂_γ of the recovery at a point of the face.** The identity of §1 (d)(ii), with ∂̃_γ, v_ab and the
   term ∂_γ^1 (𝔣 − 2𝓡̂Ψ − H^MN D̂²Ψ(M, N)), from lem:tl5-hf-recovery (87:4233–4243) and lem:tl5-hf-fields (a)
   (87:3991–3992, 87:4004). This is the new step. It is linear and needs no 𝔨_♯, υ or K_rec^r.
4. **The column over a family of words.** lem:tl5-hfp-words in the form of §1 (d)(iii):
   - the directional leading terms as a third energy 𝔇_γ, with 𝔇_γ² ≤ 𝔨_dir (1 − κκ′) ε_g, counted over the distinct
     words ZJB;
   - the couplings, the nonlinear part (lem:tl5-hfpsi-nl), the residual and the H term (lem:tl5-hfr-face (a)) through
     𝔣, with |∂_γ^1|;
   - the terms with 𝔷 through 𝔏_γ;
   - for ΓB, the three kinds of lem:tl5-hfr-fam, the leading terms of the first kind.
5. **The first-order step.** lem:tl5-hfa-c1 (a) and (b) and lem:tl5-hfj-face (b) with the bracket
   𝔲₁⁻¹ (𝔨_dir^(1/2) + 𝔩_D^γ 𝔨₂′^(1/2) + 𝔩_J^γ (𝔨₂^j)^(1/2))², and C_(1,ϱ) with |∂_γ^1|² in place of |∂_γ|². The bracket
   may be taken at each point as the smaller of the old and the new, with the ϱ part of the one chosen. That gives the
   containment for every background (each new constant is at most the one with index ψ it replaces) and the last claims
   of the theorems.

**The evaluator.** scratchpad/scoped/levelD.py (built by mkD.py from g0w/levelG.py) implements exactly this bracket
(switch SD_DIR) and lever K (SD_K1). With every switch off it is levelG.py: the H check (§2.4).

**Not needed.** No new count, no change of the recovery at p (𝒳_p^υ, 𝔨_T, 𝔨_R), of the zeroth-order step's form, of the
thresholds or of the rates. The products with no factor at a point at level four (lem:tl5-hfe-face (c), 𝔜^l_(1,t)) could
take the same step but are kept, as the text keeps them; S_M leads nowhere (G0w §G0w.6, record).

## 4. Obstructions and caveats

- **No mathematical obstruction found (deduced).** Each step is an identity of the recovery or a Cauchy–Schwarz
  inequality. The identities and inequalities were spot-checked on random data (computed, §1).
- **The practical obstruction is C_P⁰.** After D alone the entry sits 0.17 decade (level 6 seed 1 D\*) to 0.38 decade
  (level 4 seed 1 D_A) below C_P⁰, so most of what D gives cannot be used until C_P⁰ falls. Lever K lowers C_P⁰ by only
  0.078–0.100, which is DK's gain in D_A. The further price of C_P⁰ is §2.3.
- **The thresholds.** Round 23's thresholds move 𝔰₁^v, not the order of the entries (G0w §G0w.3, record: after them C_P⁰
  leads in D_A, the entry in D\*). DK on top of them is §2.3.
- **Every supremum at one point.** As in G0w §G0w.6, each figure is that of a run at the parameters named, with G0w's
  rules for the forms, L, L₀, 𝔫, 𝔲₀ and υ. 𝔲₁ is G0u's rule re-formed on the new bracket, and 𝔲₀'s rule re-forms
  with 𝔨_γ.
- **θ_T is chosen per point by bisection** (κ_T = κ_R). The per-word constants use the sum form of the Cauchy–Schwarz
  bounds (the joint eigenvalue would add at most κ′/c relative, ≤ 0.01 decade in C₁, deduced).
- **The bracket's conservative choices.**
  - 𝔩_J^γ keeps the factor (1 − 𝔰₁^v)⁻¹ on 𝔞_𝔄 and 𝔯_♯, which the step does not need.
  - The nonlinear and H parts are counted as 𝔵^ψ + 𝔥, without the factor (1 − 𝔰₁^v) that the step allows on the
    first; 𝔥 is the program's HMAX ≥ 𝔰₁^v.
  - |∂_γ| is the program's upper bound |∂_v| + κ′|∂_u| = √2 |∂_γ^1| (at b̂ = 0) where it remains.
  - C_(1,ϱ) is scaled uniformly by sup |∂_γ^1|/|∂_γ| = 2^(−1/2).
- **Not priced.**
  - The joint eigenvalue form.
  - The products with no factor at a point.
  - DK at level 4 on top of the thresholds.
  - Any rule for 𝔲₁ but G0u's.

  Not run, and deduced in §2.1 instead: D alone at level 6 D_A and seed 2 D\* and at level 4 seed 1 D\*, and K alone
  except at level 6 seed 1 D_A.

## 5. Files

All under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scoped/`.

- **The program.**
  - `levelG_src.py` is a copy of g0w/levelG.py (md5 ee03a96b).
  - `mkD.py` builds `levelD.py` from it: switches SD_DIR, SD_K1, SD_KD, SD_LEAD, SD_U1, SD_RHO, atomically, ast-checked,
    with the source's md5 asserted. With every switch off it is levelG.py.
  - `ceq.py` is copied from g0w/ (G0m's).
- **The runners.**
  - `runD.sh SEED N U* VARIANT MU` takes the variants H, D, K, DK, D0, DK0, Dkd, Du, p_cp0 on G0w's headline settings.
    `runD2.sh` is the same with p_k3 and p_k3DK, which are G0w's p_k3 with and without DK.
  - `schedD.sh` and `schedD2.sh` run one job at a time. `chain.sh` and `chainw.sh` start a scheduler in its own session
    at autogroup nice 10.
  - The queues are `q1`, `q2` (DK × 8), `q3a` (stopped after its first job), `q5`. `q3b` and `q4` were written and
    replaced by q5.
- **The printers.**
  - `prD.py N TAG… [-base TAG DIR]`: gain on g0w/_vH_w5, what binds, the lead of 𝔰_\*, the thresholds, the optimum
    where it moved, and the SD record.
  - `entD.py N TAG…`: the entries at G0w's optimum.
  - `spot.py`: the spot checks of §1.
  - `relines.py`: the line numbers at 56924576.
  - `cmpall.py`, `prG.py`, `sumG.py`, `tabG.py`, `entG.py` and `mkqG.py` are copies of G0w's.
- **The records.** `levelV_s<seed>_<N>_<u*>_v<variant>_w5.json` (u\* −2.0 = D_A, −1.1 = D\*), each with an `sd` block
  (geometry, selection check, bracket quantiles), the logs `d_*.log`, `runs.done` and `sched_*.out`.
- **Notes and drafts.** `NOTES.md` (the running notes, with times) and the report's parts `SCOPE-D_*.md`.
