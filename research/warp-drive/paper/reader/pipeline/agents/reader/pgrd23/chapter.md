### The thresholds of the smallness, and the least factors of the quasilinear term {#sec:tl5-hftheta}

This section enlarges the smallness 𝔰₁^v of the bootstrap, at level four and at the levels N ≥ 6, in two ways, and
lowers the cost of a larger one. First, the flux 2Ω̂² dτ₁(𝔟) of the quasilinear term through the faces Σ₁ is bounded
by |H| (e_o + κ′ e_i) times θ̂₁ := (c² + κ′²)/(2cκ′) in place of (√2 + 1/2)(c + κ′)/min(c, κ′), and the flux 2Ω̂² dτ₂(𝔟)
through the faces Σ₂ by |H| (e_i + κ e_o) times θ̂₂ := (1 + κ²c²)/(2κc) in place of (√2 + 1/2)(1 + κc)/(κc): the flux
and the density are quadratic forms in the same derivatives of Ψ, and the bound of the one by the other reduces, by
Minkowski's inequality, to derivatives that are all multiples of one symmetric 2-tensor, where it follows from a
polynomial identity. These factors cannot be lowered, each is at most 1/(2√2 + 1) times the one it replaces, and the cap
𝔰_(θ,v) of [[lem:tl5-hfv-close]] becomes 𝔰_(θ,Θ) ≥ (2√2 + 1) 𝔰_(θ,v) ([[lem:tl5-hftheta-quasi]]). Second, since
[[thm:tl5-hfy]] the bounds at a point are formed under 𝔰 ≤ 𝔰₁^v after Step 1 of the bootstrap, and in [[sec:tl5-hfz]] to
[[sec:tl5-hfpsi]] the number 𝔰₁^v enters their proofs only through 𝔰₁^v ≤ 𝔰_♭, through 𝔰₁^v < 1 in the recoveries and
through 𝔵^z < 1 in the absorptions, which close with the factor 1/(1 − 𝔵^z) for every 𝔵^z < 1; the bound 𝔵 ≤ 1/4 that
the term 1/(2 sup k₃) of 𝔰₀ gives, and the factor 1/2 of 𝔰₀/2, serve only the comparisons of each set of constants with
the one it replaces ([[lem:tl5-hftheta-small]]). So 𝔰₁^v may be replaced by any number 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ))
with 𝔵^z < 1, every constant being formed with it. Third, every second derivative in the nonlinear terms of a word
belongs to a shorter word, so the bound of the second derivatives is proved by induction on the length with
[[lem:tl5-hfpsi-nl]] as the step, which puts 𝔵^ψ in place of 𝔵^z in its parts with 𝒟_g and 𝒥_g, in their denominators
1 − 𝔵^z among them, the parts with ϱ keeping 𝔵^z ([[lem:tl5-hftheta-rec]]). These enter the constants with index Θ
([[def:tl5-hftheta-constants]], [[thm:tl5-hftheta4]], [[thm:tl5-hftheta]]). The closing conditions are
[[eq:tl5-hftheta-closing4]] and [[eq:tl5-hftheta-closing]]; with 𝔰₁ = 𝔰₁^v every new constant is at most the one of
[[sec:tl5-hfpsi]] it replaces, and the earlier closing conditions remain valid. The notation is that of
[[sec:tl5-hfpsi]].

**Lemma {#lem:tl5-hftheta-quasi}** (The quasilinear term with its least factors.) Let H, Ψ and 𝔟 := 𝔟[Ψ] be as in
[[lem:tl5-hf-quasilinear]], and put

    θ̂₁ := (c² + κ′²)/(2cκ′),      θ̂₂ := (1 + κ²c²)/(2κc).                                    {#eq:tl5-hftheta-factors}

(a) At every point, 2Ω̂² |dτ₁(𝔟)| ≤ θ̂₁ |H| (e_o[Ψ] + κ′ e_i[Ψ]) and 2Ω̂² |dτ₂(𝔟)| ≤ θ̂₂ |H| (e_i[Ψ] + κ e_o[Ψ]). At a
given point equality holds in each for suitable H ≠ 0 and Ψ, so θ̂₁ and θ̂₂ cannot be replaced by smaller numbers.

(b) (2√2 + 1) θ̂₁ ≤ (√2 + 1/2)(c + κ′)/min(c, κ′) and (2√2 + 1) θ̂₂ ≤ (√2 + 1/2)(1 + κc)/(κc); so θ̂₁ |H| ≤
θ_H^(1)/(2√2 + 1) and θ̂₂ |H| ≤ θ_H^(2)/(2√2 + 1), with θ_H^(1) and θ_H^(2) of [[lem:tl5-hfv-close]].

(c) For ϑ₁, ϑ₂ ∈ (0, 1) put 𝔰_(θ,Θ) := min(ϑ₁ inf_(D^κ) 2cκ′/(c² + κ′²), ϑ₂ inf_(D^κ) 2κc/(1 + κ²c²)). Then 𝔰_(θ,Θ) ≥
(2√2 + 1) 𝔰_(θ,v), and [[lem:tl5-hfv-close]] holds with 𝔰_(θ,Θ), θ̂₁ |H| and θ̂₂ |H| in place of 𝔰_(θ,v), θ_H^(1) and
θ_H^(2).

*Proof.* (a) Write V_M := D̂_(F_M)Ψ and H^MN for the frame components of H, so that |H|² = Σ_(M,N) (H^MN)², |∇̸Ψ|² =
Σ_j |V_j|², w_± = V₀ ± V₁ and D̂_TΨ = |T| V₀. Let τ be τ₁ or τ₂, and put (ℓ₊, ℓ₋) := (c, κ′) for τ₁ and (ℓ₊, ℓ₋) := (κc,
1) for τ₂. By the values of du and dv on the frame given in the proof of [[lem:tl5-hf-quasilinear]] (b), and as dτ₁ =
du + κ′ dv and dτ₂ = dv + κ du, the numbers t_M := |T| dτ(F_M) are t₀ = ℓ₊ + ℓ₋, t₁ = ℓ₋ − ℓ₊ and t_j = 0, and dτ(T) =
ℓ₊ + ℓ₋. So, H being symmetric,

    dτ(𝔟) = Σ_(M,N) H^MN B_MN,      B_MN := (t_M ⟨V_N, V₀⟩ + t_N ⟨V_M, V₀⟩)/2 − (ℓ₊ + ℓ₋) ⟨V_M, V_N⟩/2,

and |dτ(𝔟)| ≤ |H| |B| by the Cauchy–Schwarz inequality, with |B|² := Σ_(M,N) B_MN². By [[lem:tl5-hf-densities]], the
density of the faces of τ, e_o + κ′ e_i for τ₁ and e_i + κ e_o for τ₂, is at least Ω̂² 𝒫 with 𝒫 := ℓ₊ |w₊|² + ℓ₋ |w₋|² +
(ℓ₊ + ℓ₋) |∇̸Ψ|², and equal to it where Ψ = 0. Put θ̂ := (ℓ₊² + ℓ₋²)/(2ℓ₊ℓ₋), which is θ̂₁ for τ₁ and θ̂₂ for τ₂; it
suffices to show |B| ≤ (θ̂/2) 𝒫.

Let (ξ_i) be an orthonormal basis of the symmetric 2-tensors at the point, and y^(i) ∈ ℝ⁵ the vector of components
y^(i)_M := ⟨V_M, ξ_i⟩. Then ⟨V_M, V_N⟩ = Σ_i y^(i)_M y^(i)_N, so B = Σ_i B(y^(i)) and 𝒫 = Σ_i 𝒫(y^(i)), where for y ∈
ℝ⁵, with t := (t_M) and ỹ := y₀ t − ((ℓ₊ + ℓ₋)/2) y, B(y)_MN := (ỹ_M y_N + y_M ỹ_N)/2 and 𝒫(y) := ℓ₊ (y₀ + y₁)² + ℓ₋
(y₀ − y₁)² + (ℓ₊ + ℓ₋) |y′|², y′ := (y₂, y₃, y₄). By Minkowski's inequality it suffices to show |B(y)| ≤ (θ̂/2) 𝒫(y) for
every y, and |B(y)|² = (|ỹ|² |y|² + (ỹ · y)²)/2 in the Euclidean norm. Put y_± := (y₀ ± y₁)/√2, and likewise ỹ_±. Then
𝒫(y) = 2ℓ₊ y₊² + 2ℓ₋ y₋² + (ℓ₊ + ℓ₋) |y′|², |y|² = y₊² + y₋² + |y′|², ỹ₊ = ((ℓ₋ − ℓ₊)/2) y₊ + ℓ₋ y₋, ỹ₋ = ℓ₊ y₊ − ((ℓ₋ −
ℓ₊)/2) y₋, (ỹ₂, ỹ₃, ỹ₄) = −((ℓ₊ + ℓ₋)/2) y′, |ỹ|² = ỹ₊² + ỹ₋² + ((ℓ₊ + ℓ₋)²/4) |y′|² and ỹ · y = ỹ₊ y₊ + ỹ₋ y₋ − ((ℓ₊ +
ℓ₋)/2) |y′|². Expanding,

    (ℓ₊² + ℓ₋²)² 𝒫(y)² − 8ℓ₊²ℓ₋² (|ỹ|² |y|² + (ỹ · y)²)
        = (ℓ₊ − ℓ₋)² (ℓ₊ + ℓ₋)⁴ |y′|⁴ + 4 |y′|² 𝒬₁ + 4 (ℓ₊ y₊ − ℓ₋ y₋)² 𝒬₀,
    𝒬₀ := ℓ₊ 𝔪₀(ℓ₊, ℓ₋) y₊² + 2ℓ₊ℓ₋ (ℓ₊² + ℓ₋²) y₊ y₋ + ℓ₋ 𝔪₀(ℓ₋, ℓ₊) y₋²,
    𝒬₁ := ℓ₊ 𝔪₁(ℓ₊, ℓ₋) y₊² + 8ℓ₊³ℓ₋³ y₊ y₋ + ℓ₋ 𝔪₁(ℓ₋, ℓ₊) y₋²,                              {#eq:tl5-hftheta-identity}

with 𝔪₀(x, z) := x³ − xz² + 2z³ = (x + 2z)(x − z)² + 2xz² and 𝔪₁(x, z) := x⁵ + x⁴z − 2x³z² + 2x²z³ + xz⁴ + z⁵ = x²z(x −
z)² + x⁵ + x²z³ + xz⁴ + z⁵, both positive for x, z > 0. The binary forms 𝒬₀ and 𝒬₁ have positive diagonal coefficients
and 4ℓ₊ℓ₋ 𝔪₀(ℓ₊, ℓ₋) 𝔪₀(ℓ₋, ℓ₊) − 4ℓ₊²ℓ₋² (ℓ₊² + ℓ₋²)² = 8ℓ₊ℓ₋ (ℓ₊ − ℓ₋)² (ℓ₊ + ℓ₋)² (ℓ₊² − ℓ₊ℓ₋ + ℓ₋²) ≥ 0, 4ℓ₊ℓ₋
𝔪₁(ℓ₊, ℓ₋) 𝔪₁(ℓ₋, ℓ₊) − 64ℓ₊⁶ℓ₋⁶ = 4ℓ₊ℓ₋ (ℓ₊ − ℓ₋)² (ℓ₊ + ℓ₋)⁴ (ℓ₊² + ℓ₋²)² ≥ 0; so 𝒬₀, 𝒬₁ ≥ 0, the right side of
[[eq:tl5-hftheta-identity]] is nonnegative, and |B(y)|² ≤ ((ℓ₊² + ℓ₋²)/(4ℓ₊ℓ₋))² 𝒫(y)², which is |B(y)| ≤ (θ̂/2) 𝒫(y).
For equality take y with y′ = 0 and ℓ₊ y₊ = ℓ₋ y₋ ≠ 0, for which the right side vanishes and |B(y)| = (θ̂/2) 𝒫(y) > 0; Ψ
with Ψ = 0 and V_M = y_M ξ₁ at the point; and H := B(y), for which the Cauchy–Schwarz inequality is an equality.

(b) With m := min(ℓ₊, ℓ₋) and m′ := max(ℓ₊, ℓ₋), (m² + m′²) m ≤ m m′ (m + m′), as m² ≤ m m′; so (2√2 + 1) θ̂ = (√2 +
1/2)(ℓ₊² + ℓ₋²)/(ℓ₊ℓ₋) ≤ (√2 + 1/2)(ℓ₊ + ℓ₋)/m, which is the claim for τ₁ and, as min(κc, 1) = κc, for τ₂.

(c) By (b), 2cκ′/(c² + κ′²) = 1/θ̂₁ ≥ (2√2 + 1)(√2 + 1/2)⁻¹ min(c, κ′)/(c + κ′) and 2κc/(1 + κ²c²) = 1/θ̂₂ ≥ (2√2 +
1)(√2 + 1/2)⁻¹ κc/(1 + κc) at every point, which gives 𝔰_(θ,Θ) ≥ (2√2 + 1) 𝔰_(θ,v) by [[eq:tl5-hfv-cap]]. If |H| ≤
𝔰_(θ,Θ) at a point, then θ̂₁ |H| ≤ ϑ₁ and θ̂₂ |H| ≤ ϑ₂ there. The proof of [[lem:tl5-hfv-close]] uses
[[lem:tl5-hf-quasilinear]] (b) only through the two bounds of 2Ω̂² |dτ₁(𝔟)| and 2Ω̂² |dτ₂(𝔟)|, which (a) gives with
θ̂₁ |H| and θ̂₂ |H| in place of θ_H^(1) and θ_H^(2); its other steps hold as written. ∎

**Lemma {#lem:tl5-hftheta-small}** (The smallness of the bootstrap without the threshold of the absorption.) Let 𝔰₁ be a
number with 0 < 𝔰₁ ≤ 𝔰_♭, let 𝔨_♯, k₁^(j,·,z), k₂^z, 𝔵^z, 𝔵^ψ, 𝔵^ψ_q and every other constant of [[sec:tl5-hfz]] to
[[sec:tl5-hfpsi]] that contains 𝔰₁^v be formed with 𝔰₁ in place of 𝔰₁^v, and suppose that 𝔵^z < 1. If 𝔰 ≤ 𝔰₁ on Q(a, b),
or on Q(t, b) in the lemmas on the products of level four, then each lemma of [[sec:tl5-hfz]] to [[sec:tl5-hfpsi]] whose
hypothesis is 𝔰 ≤ 𝔰₁^v on that set, directly or through the setting of another such lemma, holds with 𝔰₁ in place of
𝔰₁^v.

*Proof.* The hypothesis 𝔰 ≤ 𝔰₁^v enters these lemmas, and the lemmas of [[sec:tl5-hfs]] to [[sec:tl5-hfy]] whose proofs
they repeat, in three ways only. (i) Through 𝔰 ≤ 𝔰_♭, |H| ≤ 1/8 and 𝔰 ≤ 1: in the proof of [[lem:tl5-hfy-abs]], which
states these uses, and through it in those of [[lem:tl5-hfz-abs]] and [[lem:tl5-hfp-abs]] (b), in [[lem:tl5-hfc-h]] and
in the proof of [[lem:tl5-hfpsi-nl]]. As |H| ≤ 𝔰 and 𝔰_♭ ≤ 1/8, 𝔰 ≤ 𝔰₁ ≤ 𝔰_♭ gives all three. (ii) Through |H| ≤ 𝔥 :=
𝔰₁^v at the points where the second derivatives are recovered, by [[lem:tl5-hfz-rec]], [[lem:tl5-hfk-rec]] and
[[lem:tl5-hfr-rec]]; these hold for every 𝔥 ∈ [0, 1), with the numbers they form from 𝔥, and 𝔰₁ ≤ 1/8 < 1. (iii) Through
the absorptions, in which the product of 𝔰 with a constant of absorption is at most 𝔵^z, or at most 𝔵^ψ or 𝔵^ψ_q, both
at most 𝔵^z ([[lem:tl5-hfz-abs]], [[lem:tl5-hfpsi-nl]], [[lem:tl5-hfpsi-point]]). The inductions that bound the second
derivatives close with R := (L + 2𝔵^z X)/(1 − 𝔵^z), L the linear part and X the weighted 𝒥_g, since L + 𝔵^z (2X + R) = R
(the proof of [[lem:tl5-hfy-abs]], which [[lem:tl5-hfz-abs]] repeats with 𝔵^z, and that of [[lem:tl5-hfp-abs]] (b)), and
R is a nonnegative number as 𝔵^z < 1. The bounds at a point pass from 𝔰_g ≤ m + 𝔵 𝔰_g to 𝔰_g ≤ m/(1 − 𝔵), with 𝔵 = 𝔵^z
or 𝔵^ψ, and the argument with t of [[lem:tl5-hfq-theta]] from t ≤ 1 + 𝔵 t to t ≤ 1/(1 − 𝔵), with 𝔵 = 𝔵^z or 𝔵^ψ_q, the
numbers 𝔰_g(p) and t being finite; these steps need only 𝔵 < 1. No other property of 𝔵^z, 𝔵^ψ or 𝔵^ψ_q enters the proofs
of the bounds. The further properties 𝔰₁^v ≤ 1/16, 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6 that the definition of 𝔰₁^v gives are used only
in the comparisons of each set of constants with the one it replaces: in the last claims of [[lem:tl5-hfz-abs]] and
[[lem:tl5-hfz-c1]] and of the theorems, never in a bound. So the proofs hold as written with 𝔰₁ in place of 𝔰₁^v. ∎

**Lemma {#lem:tl5-hftheta-rec}** (The second derivatives at the orders of their factors.) In the setting of
[[lem:tl5-hftheta-small]], with 𝔰 ≤ 𝔰₁ on Q(a, b), let 𝔵^ψ be formed with 𝔰₁ as there. Then the bound of the second
derivatives that [[lem:tl5-hfp-abs]] (b) gives at the points of Q(a, b), in each of its forms ([[eq:tl5-hfs-m2]], the
bound of M_g^(j) of [[lem:tl5-hft-small]] (b) and [[eq:tl5-hfq-m2]]), holds with

    X^Θ := (k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D + 2𝔵^ψ) 𝒥_g)/(1 − 𝔵^ψ)                                   {#eq:tl5-hftheta-rec}

in place of (k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D + 2𝔵^z) 𝒥_g)/(1 − 𝔵^z) as the factor of μ^(−(|C|+1)/2), its part with ϱ(p)
being unchanged; and so does its form with k₁^(D,r) and k₁^r of [[lem:tl5-hfr-face]] (a), with these numbers in X^Θ.

*Proof.* Fix a point q of Q(a, b) and j ≤ N − 1, and let w_C be the weight of the part with ϱ(p) of the bound in the
form in use, so that this part is w_C P with P := k₂^z ϱ(p)/(1 − 𝔵^z): w_C = 1 for [[eq:tl5-hfs-m2]], w_C =
μ^(−(|C|+1)/2) for [[lem:tl5-hft-small]] (b) and w_C = ν^(−(|C|+1)/2) for [[eq:tl5-hfq-m2]]; then w_(C′) =
ω^((|C|−|C′|)/2) w_C for |C′| < |C|, with ω = 1, μ and ν as in [[lem:tl5-hfpsi-nl]]. We show |D̂²Ψ_C| ≤ μ^(−(|C|+1)/2)
X^Θ + w_C P at q by induction on |C| ≤ j. Let C be a word and suppose the bound for the words C′ with |C′| < |C|
(for |C| = 0 there are none). As in the proof of [[lem:tl5-hfp-abs]] (b), [[lem:tl5-hfz-rec]] with 𝔥 = 𝔰₁
bounds |D̂²Ψ_C| at q by its linear part, at most μ^(−(|C|+1)/2) (k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D) 𝒥_g) + w_C k₂^z ϱ(p),
plus the nonlinear terms (1 − 𝔰₁)⁻¹ |𝔑′_C|. By the induction hypothesis, [[lem:tl5-hfpsi-nl]] applies with X := X^Θ and
with w_C P in place of its number P, and gives (1 − 𝔰₁)⁻¹ |𝔑′_C| ≤ 𝔵^ψ μ^(−(|C|+1)/2) (2𝒥_g + X^Θ) + 𝔵^z w_C P. As X^Θ =
k₁^D 𝒟_g + (k₁^(j,μ,p) − k₁^D + 2𝔵^ψ) 𝒥_g + 𝔵^ψ X^Θ and P = k₂^z ϱ(p) + 𝔵^z P, the sum is μ^(−(|C|+1)/2) X^Θ + w_C P,
which is the bound for C; here 𝔵^ψ ≤ 𝔵^z < 1. For the form of [[lem:tl5-hfr-face]] (a) the same induction holds with
k₁^(D,r) and k₁^r, as the linear part of the recovery there is formed with them. ∎

**Definition {#def:tl5-hftheta-constants}** (The constants with index Θ.) Let N = 4 or N ≥ 6, let υ, 𝔲₀, 𝔲₁, the
families of forms, 𝔫, the setting, ϑ₁, ϑ₂ ∈ (0, 1) and the constants with index ψ be as in [[def:tl5-hfpsi-constants]],
let 𝔰_(θ,Θ) be as in [[lem:tl5-hftheta-quasi]] (c) and k₃ the constant of the absorption in the chosen set, as in
[[lem:tl5-hfy-abs]]. Let 𝔰₁ be a number with

    0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)),      𝔰₁ sup_(D^κ) (5/8) (1 − 𝔰₁)⁻¹ k₃ < 1,               {#eq:tl5-hftheta-s1}

the second condition being 𝔵^z < 1 for 𝔵^z formed with 𝔰₁. The constants with index Θ are the constants with index ψ
formed with 𝔰₁ in place of 𝔰₁^v wherever 𝔰₁^v enters them: in 𝔨_♯ and the numbers formed from 𝔥 = 𝔰₁^v in
[[lem:tl5-hfk-rec]] and [[lem:tl5-hfr-rec]], in the factors (1 − 𝔰₁^v)⁻¹, in 𝔵^z, 𝔵^ψ and 𝔵^ψ_q, in the term with ϱ of
ε, and in every constant formed from these; and with 1 − 𝔵^ψ and 2𝔵^ψ in place of 1 − 𝔵^z and 2𝔵^z in the parts with 𝒟_g
and 𝒥_g of the bounds of the second derivatives, as in [[lem:tl5-hftheta-rec]], and so in every constant formed from
these parts: in 𝔨_A, λ_t^μ and λ_t^(μ,2), and in the denominators of the nonlinear parts of 𝔩_D^ψ(𝔚), 𝔩_J^ψ(𝔚) and
𝔩^ψ(𝔙) in all their forms, which become (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^ψ), (43n)^(1/2) 𝔵^ψ (k₁^p − k₁^D + 2)/(1 − 𝔵^ψ) and
n^(1/2) 𝔵^ψ (k₁^(j,μ,p) + 2)/(1 − 𝔵^ψ), the parts with ϱ keeping 𝔵^z. Let S_F^Θ, S_M^Θ, ε_M^Θ, 𝔯^Θ and ε^Θ be S_F^ψ,
S_M^ψ, ε_M^ψ, 𝔯^ψ and ε^ψ so formed, and put

    η_Θ := 1 − max(ϑ₁, ϑ₂) − 𝔯^Θ,      A_Θ := η_Θ^(−1/2) δ_w + η_Θ⁻¹ (ε^Θ + ε_M^Θ),      B_Θ := η_Θ⁻¹ (S_F^Θ + S_M^Θ).

For a number 𝔜 ≥ 0 let 𝔰_*^Θ[𝔜] be 𝔰_*^ψ[𝔜] formed with the constants with index Θ, and, when 4A_Θ B_Θ < 1, put

    Y_Θ := 2A_Θ/(1 + (1 − 4A_Θ B_Θ)^(1/2)),      𝔰_*^Θ := 𝔰_*^Θ[Y_Θ].                        {#eq:tl5-hftheta-constants}

**Theorem {#thm:tl5-hftheta4}** (Level four, without the threshold of the absorption and with the least factors of the
quasilinear term.) Let N = 4. In the setting of [[thm:tl5-hfpsi4]], with route (𝔰), a continuous function υ > 0 on D̄,
positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of forms along the curves for each face, a continuous
function 𝔫 on D̄ with values in [0, 1], numbers ϑ₁, ϑ₂ ∈ (0, 1), a number 𝔰₁ as in [[eq:tl5-hftheta-s1]] and the
constants with index Θ of [[def:tl5-hftheta-constants]], suppose: (a) η₀ < 𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i
are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Θ > 0, the closing condition

    4 A_Θ B_Θ = 4 η_Θ^(−3/2) (δ_w + η_Θ^(−1/2) (ε^Θ + ε_M^Θ)) (S_F^Θ + S_M^Θ) < 1,            {#eq:tl5-hftheta-closing4}

and 𝔰_*^Θ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Θ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf4]] hold with 𝔰_*^Θ in place of 𝔰_*. The number 𝔰₁^v of [[def:tl5-hfv-constants]]
satisfies [[eq:tl5-hftheta-s1]]; with 𝔰₁ = 𝔰₁^v each constant with index Θ is at most the one with index ψ it replaces,
η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ and 𝔰_*^Θ ≤ 𝔰_*^ψ, with equality when 𝔵^z is taken for 𝔵^ψ in the parts with
𝒟_g and 𝒥_g; so the hypotheses of [[thm:tl5-hfpsi4]] imply these.

*Proof.* The proof of [[thm:tl5-hfpsi4]] applies with 𝔰₁ in place of 𝔰₁^v and with the constants with index Θ, ε^Θ, 𝔯^Θ,
η_Θ, A_Θ, B_Θ, Y_Θ, 𝔰_*^Θ[𝔜] and [[eq:tl5-hftheta-closing4]] in place of those with index ψ, the number 𝔜 being chosen
as in the proof of [[thm:tl5-hfc]] with 𝔰_*^Θ < 𝔰₁, with four changes.

*Step 1.* Let Σ_* be the set of σ ∈ [1/2, s] with 𝔰 ≤ 𝔰₁ on D^κ_σ. It contains 1/2, as 𝔰 ≤ η₀ < 𝔰₁ on N₀, and it is
closed. For σ ∈ Σ_* and p ∈ D^κ_σ, Q(τ₁(p), τ₂(p)) ⊂ D^κ_σ, so [[lem:tl5-hftheta-small]] gives the bounds at p that the
proof forms, with the constants with index Θ, and they give 𝔰(p) ≤ 𝔰_*^Θ[𝔜] < 𝔰₁; by the uniform continuity of 𝔰, Σ_* is
open in [1/2, s], so Σ_* = [1/2, s]. Then |h| ≤ 𝔰 < c_* κ_m/2 gives |h|_k̂ < κ_m/2 by [[lem:tl5-hf-conversions]] (a),
and |H| ≤ 𝔰 < 𝔰_(θ,Θ) gives θ̂₁ |H| ≤ ϑ₁ and θ̂₂ |H| ≤ ϑ₂ on D^κ_s.

*The second derivatives.* Under 𝔰 ≤ 𝔰₁ on Q(a, b), [[lem:tl5-hftheta-rec]] gives the bounds of the second derivatives
with X^Θ in their parts with 𝒟_g and 𝒥_g. Where the proof of [[thm:tl5-hfpsi4]] uses these bounds, in the products
through 𝔨_A, on the faces through λ_t^μ and λ_t^(μ,2), and in the proofs of [[lem:tl5-hfp-words]], of
[[lem:tl5-hfu-fam]] and of [[lem:tl5-hfr-face]] (b) as the bound of the words of length at most |C| (its X), which gives
𝔵^ψ (2𝒥_g + X^Θ) = 𝔵^ψ (k₁^D 𝒟_g + (k₁^p − k₁^D + 2) 𝒥_g)/(1 − 𝔵^ψ) for the nonlinear terms of one pair, as 2(1 − 𝔵^ψ) +
2𝔵^ψ = 2, it forms its constants from them in the same way for all their values; so the bounds hold with the constants
with index Θ.

*Steps 2 and 3.* The face densities of J̃ and the linear bulk with the weight are bounded by [[lem:tl5-hfv-close]] in
the form of [[lem:tl5-hftheta-quasi]] (c), with (b); the bounds at a point and on the faces hold under 𝔰 ≤ 𝔰₁ on D^κ_s
by [[lem:tl5-hftheta-small]], with the constants with index Θ, and the rest of these steps is formed from them in the
same way for all values of the constants.

*The persistence of regularity.* The proofs of [[lem:tl5-hf-persistence]] and [[lem:tl5-hf4-persistence]] use the a
priori estimate through |H| ≤ 1/8, which 𝔰 ≤ 𝔰₁ ≤ 𝔰_♭ ≤ 1/8 gives; through the bounds of the quasilinear term on each
family of faces, for which θ̂₁ |H| ≤ ϑ₁ and θ̂₂ |H| ≤ ϑ₂ serve, by [[lem:tl5-hftheta-quasi]] (a), with the rates of (b);
and at level four through a bound of |D̂²Ψ_B|, |B| ≤ 3, at every point by a constant times 𝒥₁ + ϱ, which
[[lem:tl5-hfz-abs]] in the form of [[lem:tl5-hftheta-small]] gives, as 𝔰 ≤ 𝔰₁ on D^κ_s, μ ≤ 1 and 𝔵^z < 1. So (H2) holds
as there.

For the last claims, 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭, 𝔰₁^v ≤ c_* κ_m/2 and 𝔰₁^v ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ) by [[lem:tl5-hftheta-quasi]] (c),
and 𝔵^z ≤ 1/6 by [[lem:tl5-hfz-abs]]; so 𝔰₁^v satisfies [[eq:tl5-hftheta-s1]]. The cap 𝔰_(θ,Θ) enters only
[[eq:tl5-hftheta-s1]], so with 𝔰₁ = 𝔰₁^v the constants with index Θ differ from those with index ψ only by 𝔵^ψ in place
of 𝔵^z in the parts with 𝒟_g and 𝒥_g. As 𝔵^ψ ≤ 𝔵^z, and (k + 2x)/(1 − x) and x/(1 − x) are increasing in x ∈ [0, 1),
each replaced number is at most the one it replaces, and equal to it with 𝔵^z for 𝔵^ψ; every constant with index ψ is
nondecreasing in these numbers, through maxima, minima, sums, products, integrals and suprema with nonnegative
coefficients, so each constant with index Θ is at most the one it replaces. Then η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤
Y_ψ, as Y = 2A/(1 + (1 − 4AB)^(1/2)) is nondecreasing in A and B, and 𝔰_*^Θ ≤ 𝔰_*^ψ, as 𝔰_*^ψ[𝔜] is nondecreasing in 𝔜
and in the constants; and (a)–(c) of [[thm:tl5-hfpsi4]] give (a)–(c) here. ∎

**Theorem {#thm:tl5-hftheta}** (The levels N ≥ 6, without the threshold of the absorption and with the least factors of
the quasilinear term.) Let N ≥ 6. In the setting of [[thm:tl5-hfpsi]], with either route of [[eq:tl5-hff-routes]], a
continuous function υ on D̄ with values in [1/7, 7], positive continuous functions 𝔲₀ and 𝔲₁ on D̄, two families of
forms along the curves for each face, a continuous function 𝔫 on D̄ with values in [0, 1], numbers ϑ₁, ϑ₂ ∈ (0, 1), a
number 𝔰₁ as in [[eq:tl5-hftheta-s1]] and the constants with index Θ of [[def:tl5-hftheta-constants]], suppose: (a) η₀ <
𝔰₁; (b) the rates (1 − ϑ₁) a_o, (1 − ϑ₂) a_i are admissible for (𝔅_N, E_o^N, E_i^N); (c) η_Θ > 0, the closing condition

    4 A_Θ B_Θ = 4 η_Θ^(−3/2) (δ_w + η_Θ^(−1/2) ε^Θ) S_F^Θ < 1,                                 {#eq:tl5-hftheta-closing}

and 𝔰_*^Θ < 𝔰₁. Then there is a solution g of the reduced problem on D^κ with Y_σ(g) ≤ Y_Θ for every σ ∈ [1/2, v*], and
the other conclusions of [[thm:tl5-hf]] hold with 𝔰_*^Θ in place of 𝔰_*. The number 𝔰₁^v satisfies
[[eq:tl5-hftheta-s1]]; with 𝔰₁ = 𝔰₁^v each constant with index Θ is at most the one with index ψ it replaces, η_Θ ≥ η_ψ,
A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ and 𝔰_*^Θ ≤ 𝔰_*^ψ; so the hypotheses of [[thm:tl5-hfpsi]] imply these.

*Proof.* The proof of [[thm:tl5-hfpsi]] with the chosen route applies with 𝔰₁ in place of 𝔰₁^v and with the constants
with index Θ, ε^Θ, 𝔯^Θ, η_Θ, A_Θ, B_Θ, Y_Θ, 𝔰_*^Θ[𝔜] and [[eq:tl5-hftheta-closing]] in place of those with index ψ, S_M
and ε_M being 0 at N ≥ 6, with the changes of the proof of [[thm:tl5-hftheta4]] in Step 1, in the second derivatives (in
[[lem:tl5-hfp-words]], [[lem:tl5-hfn-fam]] and [[lem:tl5-hfr-face]] (b), at every level and for each option), in Steps 2
and 3 and in the persistence of regularity, where the bound of |D̂²Ψ_B| at level four is not needed. The last claims
follow as in the proof of [[thm:tl5-hftheta4]]. ∎

**Remark {#rem:tl5-hftheta-what}** (What changes.) The factor (√2 + 1/2)(c + κ′)/min(c, κ′) of
[[lem:tl5-hf-quasilinear]] (b) bounds the two terms of dτ₁(𝔟) apart, by |H| |dτ₁| |T| |D̂Ψ|² and (1/2)(c +
κ′) |H| |D̂Ψ|², and the density by 2 min(c, κ′) Ω̂² |D̂Ψ|²; [[lem:tl5-hftheta-quasi]] bounds the flux by the density at
once. With ℓ₊ and ℓ₋ the coefficients of |w₊|² and |w₋|² in the density and ℓ := max(ℓ₊, ℓ₋)/min(ℓ₊, ℓ₋), the least
factor is (ℓ₊² + ℓ₋²)/(2ℓ₊ℓ₋) = (ℓ + 1/ℓ)/2, against (√2 + 1/2)(ℓ + 1): 1 against 2√2 + 1 for ℓ = 1, and about ℓ/2
against (√2 + 1/2) ℓ for large ℓ, as on the faces Σ₂, where ℓ₊ = κc and ℓ₋ = 1. Larger ϑ₁, ϑ₂ raise 𝔰_(θ,Θ) at the cost
of η and of the rates, as they raise 𝔰_(θ,v). The term 1/(2 sup k₃) of 𝔰₀ comes from [[lem:tl5-hf-linfty]], whose bounds
are formed under 𝔰 ≤ 𝔰₀ and absorb the nonlinear terms with k₃ 𝔰 ≤ 1/2; since [[thm:tl5-hfy]] the bounds at a point are
formed under 𝔰 ≤ 𝔰₁^v and the absorptions cost 1/(1 − 𝔵), since [[thm:tl5-hfz]] 1/(1 − 𝔵^z), which are finite for all
values below 1, so that term only kept 𝔵 ≤ 1/4 and 𝔵^z ≤ 1/6. Likewise the factor 1/2 of 𝔰₀/2 kept 𝔰 ≤ 𝔰_* < 𝔰₁ below
the threshold 𝔰₀ of [[lem:tl5-hf-linfty]] in Step 1 of [[prop:tl5-hf-bootstrap]], whereas the set Σ_* of the proof of
[[thm:tl5-hfy]] is formed with 𝔰₁^v itself, and the smallness enters the bounds through 𝔰 ≤ 𝔰_♭, |H| ≤ 1/8 and 𝔰 ≤ 1,
which 𝔰₁ ≤ 𝔰_♭ keeps. A larger 𝔰₁ costs through 𝔵^z, 𝔵^ψ, 𝔵^ψ_q, 𝔨_♯, the factors (1 − 𝔰₁)⁻¹ and the term with ϱ of ε,
all nondecreasing in 𝔰₁, which is why 𝔰₁ is left free in [[eq:tl5-hftheta-s1]]; the condition 𝔵^z < 1 takes the place of
𝔵 ≤ 1/4. The denominators 1 − 𝔵^z of the bound of the second derivatives came from closing its induction with one bound
for all the lengths; with [[lem:tl5-hfpsi-nl]] as the step only the parts with ϱ need 𝔵^z there, as the factors of their
monomials keep it, and the larger 𝔵^z that a larger 𝔰₁ brings then enters only through the parts with ϱ (P_ϱ, C_(1,ϱ),
ς_t and the terms with ϱ of the products and of ε) and, with option (a) at N ≥ 6, through the factor in front of the
maxima of the bounds at a point. The counts, the recovery constants, the weights, the forms and the rates are unchanged.
As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hftheta4]] and [[thm:tl5-hftheta]] are
established in this paper for no background at 10 l5.
