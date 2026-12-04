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
𝔰₁^v, its comparisons of constants with those they replace excepted.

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
[[lem:tl5-hfz-c1]] and of the theorems, never in a bound. So the bounds hold as written with 𝔰₁ in place of 𝔰₁^v. ∎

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
𝔩^ψ(𝔙) in all their forms, which become k₁^D (43n)^(1/2) 𝔵^ψ/(1 − 𝔵^ψ), (43n)^(1/2) 𝔵^ψ (k₁^p − k₁^D + 2)/(1 − 𝔵^ψ) and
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
η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ and 𝔰_*^Θ ≤ 𝔰_*^ψ, with equality when 𝔵^z is taken for 𝔵^ψ in X^Θ
([[eq:tl5-hftheta-rec]]); so the hypotheses of [[thm:tl5-hfpsi4]] imply these.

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
the form of [[lem:tl5-hftheta-quasi]] (c), with hypothesis (b); the bounds at a point and on the faces hold under 𝔰 ≤ 𝔰₁
on D^κ_s by [[lem:tl5-hftheta-small]], with the constants with index Θ, and the rest of these steps is formed from them
in the same way for all values of the constants.

*The persistence of regularity.* The proofs of [[lem:tl5-hf-persistence]] and [[lem:tl5-hf4-persistence]] use the a
priori estimate through |H| ≤ 1/8, which 𝔰 ≤ 𝔰₁ ≤ 𝔰_♭ ≤ 1/8 gives; through the bounds of the quasilinear term on each
family of faces, for which θ̂₁ |H| ≤ ϑ₁ and θ̂₂ |H| ≤ ϑ₂ serve, by [[lem:tl5-hftheta-quasi]] (a), with the rates of
hypothesis (b); and at level four through a bound of |D̂²Ψ_B|, |B| ≤ 3, at every point by a constant times 𝒥₁ + ϱ, which
[[lem:tl5-hfz-abs]] in the form of [[lem:tl5-hftheta-small]] gives, as 𝔰 ≤ 𝔰₁ on D^κ_s, μ ≤ 1 and 𝔵^z < 1. So (H2) holds
as there.

For the last claims, 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭, 𝔰₁^v ≤ c_* κ_m/2 and 𝔰₁^v ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ) by [[lem:tl5-hftheta-quasi]] (c),
and 𝔵^z ≤ 1/6 by [[lem:tl5-hfz-abs]]; so 𝔰₁^v satisfies [[eq:tl5-hftheta-s1]]. The cap 𝔰_(θ,Θ) enters only
[[eq:tl5-hftheta-s1]], so with 𝔰₁ = 𝔰₁^v the constants with index Θ differ from those with index ψ only by 𝔵^ψ in place
of 𝔵^z in the parts with 𝒟_g and 𝒥_g. As 𝔵^ψ ≤ 𝔵^z, and (k + 2x)/(1 − x) and 1/(1 − x) are increasing in x ∈ [0, 1),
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
which 𝔰₁ ≤ 𝔰_♭ keeps. A larger 𝔰₁ costs through 𝔵^z, 𝔵^ψ, 𝔵^ψ_q, 𝔨_♯, K_rec^r, the factors (1 − 𝔰₁)⁻¹ and the term with
ϱ of ε, all nondecreasing in 𝔰₁, which is why 𝔰₁ is left free in [[eq:tl5-hftheta-s1]]; the condition 𝔵^z < 1 takes the
place of 𝔵 ≤ 1/4. The denominators 1 − 𝔵^z of the bound of the second derivatives came from closing its induction with
one bound for all the lengths; with [[lem:tl5-hfpsi-nl]] as the step only the parts with ϱ need 𝔵^z there, as the
factors of their monomials keep it, and the larger 𝔵^z that a larger 𝔰₁ brings then enters only through the parts with ϱ
(P_ϱ, C_(1,ϱ), ς_t and the terms with ϱ of the products and of ε) and, with option (a) at N ≥ 6, through the factor in
front of the maxima of the bounds at a point. The counts, the weights, the forms and the rates are unchanged, and the
recovery constants are formed with 𝔰₁. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hftheta4]]
and [[thm:tl5-hftheta]] are established in this paper for no background at 10 l5.

### Placement

This part, the comparison and the crosswalk rows below are instructions and notes for merging; they are not chapter text.
Old texts are quoted exactly from chapters/87-ten-l5.md at HEAD 56924576, where sec:tl5-hfpsi is merged (Section 57.36,
the chapter 9,641 lines, md5 0061f4d3); proofs/P-GRD21.md (sec:tl5-hfchi) is not merged and is not used. Line numbers
serve only to find the place.

*1. Where the section goes.* The section above, from its heading (label sec:tl5-hftheta) through the last line of
[[rem:tl5-hftheta-what]], is inserted at the end of [[ch:ten-l5]], after the last line of [[rem:tl5-hfpsi-what]] (line
9642, as changed by item 2), with one blank line before it, as a sibling "###" section. No number already printed
changes.

*2. The last sentence of [[rem:tl5-hfpsi-what]] (lines 9640–9641).* Old:

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.

New (one line added, of 109 characters; the two old lines are unchanged):

unchanged. As for [[thm:tl5-hf]] and [[thm:tl5-hf4]], the hypotheses of [[thm:tl5-hfpsi4]] and [[thm:tl5-hfpsi]] are
established in this paper for no background at 10 l5.
[[sec:tl5-hftheta]] enlarges the smallness 𝔰₁^v of the bootstrap ([[thm:tl5-hftheta4]], [[thm:tl5-hftheta]]).

*3. Nothing else changes.* No earlier text is edited: the sites listed in the Comparison keep their texts, and the new
statements refer to them. Merged at HEAD 56924576 the section is Section 57.37, with Lemmas 57.291–57.293, Definition
57.294, Theorems 57.295 and 57.296, Remark 57.297 and the displays (57.209)–(57.215), and the chapter has 9,893 lines,
the section at 87:9644–9893; 0 of the 5,412 numbers already printed change. Nothing in this section refers to P-GRD21;
if that section is merged, only these numbers shift. P-RIG0 (sec:tl5-hfxi, adopted, not merged) is also placed after
[[rem:tl5-hfpsi-what]], and its Placement item 4 proposes this section first; the numbers above assume that order. If
P-RIG0 is merged first, this section goes between [[rem:tl5-hfpsi-what]] and sec:tl5-hfxi, item 2 applies as written,
P-RIG0's pointer line moves to the end of [[rem:tl5-hftheta-what]] as its item 4 states, and the numbers of sec:tl5-hfxi
shift by this section's counts.

### Comparison and the factors for the evaluation

Not chapter text. thm:tl5-hftheta4 acts at N = 4 on thm:tl5-hfpsi4 (route (𝔰)); thm:tl5-hftheta acts at N ≥ 6 on
thm:tl5-hfpsi (either route of eq:tl5-hff-routes, either option of def:tl5-hft-constants). Both keep every choice of
sec:tl5-hfpsi (υ, 𝔲₀, 𝔲₁, 𝔲_M, 𝔶, the two families of forms per face, 𝔫, the pair (ϑ₁, ϑ₂)) and add one, the number 𝔰₁,
which the earlier theorems fix as 𝔰₁^v = min(𝔰₀/2, c_* κ_m/2, 𝔰_(θ,v)); and they bound the second derivatives at the
orders of their factors.

**Containment.** With the same choices and 𝔰₁ = 𝔰₁^v, each new theorem is the one it extends, and through it contains
every earlier theorem at its levels in the range where that one contains it. Exactly where:
- 𝔰₁^v satisfies eq:tl5-hftheta-s1: 𝔰₁^v ≤ 𝔰₀/2 ≤ 𝔰_♭/2 (def:tl5-hfv-constants, 87:6386–6397, through
  def:tl5-hft-constants, 87:6085, and def:tl5-hfq-constants, 87:6260); 𝔰₁^v ≤ c_* κ_m/2; 𝔰₁^v ≤ 𝔰_(θ,v) ≤ 𝔰_(θ,Θ) by
  lem:tl5-hftheta-quasi (c); and 𝔵^z ≤ 1/6 < 1 by lem:tl5-hfz-abs (87:6647–6648);
- the cap 𝔰_(θ,Θ) enters only eq:tl5-hftheta-s1, so with 𝔰₁ = 𝔰₁^v the constants with index Θ differ from those with
  index ψ only by 𝔵^ψ in place of 𝔵^z in the parts with 𝒟_g and 𝒥_g of the bound of the second derivatives; 𝔵^ψ ≤ 𝔵^z
  (lem:tl5-hfpsi-nl), (k + 2x)/(1 − x) and 1/(1 − x) increase in x ∈ [0, 1), and every constant with index ψ is
  nondecreasing in 𝔨_A, λ_t^μ, λ_t^(μ,2) and the 𝔩 (through maxima, minima, sums, products, integrals and suprema with
  nonnegative coefficients, as P-GRD22's containment uses); so each constant with index Θ is at most the one it
  replaces, η_Θ ≥ η_ψ, A_Θ ≤ A_ψ, B_Θ ≤ B_ψ, Y_Θ ≤ Y_ψ and 𝔰_*^Θ ≤ 𝔰_*^ψ, with equality when 𝔵^z is taken for 𝔵^ψ in X^Θ
  (the last claim of thm:tl5-hftheta4 and the last paragraph of its proof).

The reduction is by inequality at 𝔰₁ = 𝔰₁^v, with equality when 𝔵^z is taken for 𝔵^ψ, which lem:tl5-hfpsi-nl allows as
an upper bound; the present closing conditions stay valid beside the new ones, as no earlier theorem is changed. Both
levels are kept, with the routes, the options and the υ ranges of sec:tl5-hfpsi. For other 𝔰₁ the new constants are not
compared with the old: each is nondecreasing in 𝔰₁ (through 𝔵^z, 𝔵^ψ, 𝔵^ψ_q, 𝔨_♯(𝔰₁), (1 − 𝔰₁)⁻¹ and the term with ϱ of
ε), while the condition 𝔰_*^Θ < 𝔰₁ gains with 𝔰₁; the theorem leaves 𝔰₁ free for that reason.

**The letter Θ.** Section letters taken are none, 4, g, s, t, q, v, w, x, y, z, p, u, d, e, c, f, k, n, r, a, j and ψ; χ
is reserved by P-GRD21 (unmerged) and Ξ by P-RIG0 (adopted, unmerged); l, h and ♯ are constant indices; b, i, m and o
are not free as indices (P-GRD22's note); ♭ and ♮ are taken. P-GRD22 found ψ the last lowercase Greek letter (χ and
omicron aside) absent after the heading of sec:tl5-hf (87:3650). The upper-case Θ occurs in 87 only before that heading,
at 87:969–3100: the numbers Θ_γ, Θ_n^(a) of the polynomial enclosure (87:969–1006), the maps Θ(c, λ, y) of the null
geodesics (87:1841–1857, 2395–2401, 2605–2633) and Θ := (A² + B²)^(1/2) (87:3077–3100), all more than 6,400 lines before
this section; it recalls θ_H, the subject of the first change. No 𝔰_(θ,Θ), η_Θ, A_Θ, B_Θ, Y_Θ, S_F^Θ, S_M^Θ, ε_M^Θ, 𝔯^Θ,
ε^Θ or 𝔰_*^Θ occurs, and no θ̂₁, θ̂₂, 𝒬₀, 𝒬₁, 𝔪₀, 𝔪₁, ℓ₊, ℓ₋ or t_M (checked by grep); 𝒫, 𝒬, ỹ and θ̂ occur only before
87:3650 (the set 𝒫 := 𝒪 ∖ D_s at 87:1623, 𝒬 := ℝ² × S³ at 87:1175, the coordinates (u, ỹ) at 87:1742 and the coframe
θ̂^A at 87:2027), and the new 𝒫, 𝒬₀, 𝒬₁, ỹ are local to the proof of lem:tl5-hftheta-quasi. The labels are ASCII, prefix
tl5-hftheta (as tl5-hfpsi for ψ). Near-clashes a reader may flag: θ (the option weight, ν = μ^θ) and θ_H, θ_H^(1),
θ_H^(2) beside the index Θ; ϑ₁, ϑ₂; the proof-local names of lem:tl5-hftheta-quasi: ℓ₊, ℓ₋ (ℓ_P, ℓ_E and ℓ_γ elsewhere
carry other subscripts), t_M (t is the face parameter elsewhere), y, ỹ, y_±, y′ and the basis (ξ_i) (ξ_K are families of
jets in def:tl5-hfz-constants); 𝔪₀, 𝔪₁ beside the function 𝔪(t) of lem:tl5-hfs-mixed; 𝒫 beside P_ϱ, P_C, P₁, P₂; θ̂₁,
θ̂₂ beside the coframe θ̂^A of 87:2027; the matrix B and its norm |B| of that proof beside the words B, their
lengths |B| (also in the proof of thm:tl5-hftheta4) and B_Θ.

**Both constraints.** 𝔰₁ enters the smallness condition 𝔰_*^Θ < 𝔰₁ and (a), η₀ < 𝔰₁, directly; and every constant
through 𝔵^z (the parts with ϱ of the bound of the second derivatives and their forms, P_ϱ, C_(1,ϱ), ς_t, the terms with
ϱ of the products, and with option (a) the factor in front of the maxima of the bounds at a point), through 𝔵^ψ and
𝔵^ψ_q (the parts with 𝒟_g and 𝒥_g of the bound of the second derivatives, hence 𝔨_A, λ_t^μ, λ_t^(μ,2) and the 𝔩 in all
their forms, numerators and denominators, by lem:tl5-hftheta-rec; and the factors in front of the maxima of the bounds
at a point with option (b) and at N = 4), through 𝔨_♯(𝔰₁) and (1 − 𝔰₁)⁻¹ (every recovery constant) and through the term
𝔰₁ (1 − 𝔵^z)⁻¹ 𝔤_ϱ k₂^z ϱ of ε with route (𝔰); so it enters 𝔰_*, S_F, S_M, 𝔯 and ε, and with them the closing condition.
The cap 𝔰_(θ,Θ) enters only the range of 𝔰₁; ϑ₁ and ϑ₂ enter η and the rates as before.

1. Scoped first as mathematics (sites at HEAD 56924576).
   - The threshold 1/(2 sup k₃), line by line. It enters through 𝔰₀ := min(𝔰_♭, 1/(2 sup k₃)) and 𝔰₁ := min(𝔰₀/2, c_*
     κ_m/2, 𝔰_θ) (def:tl5-hf-constants, 87:4624–4626), in its graded and weighted forms 𝔰₀^⋆ (87:5319, 5448), 𝔰₀^♮
     (87:5719–5720, 5825), 𝔰₀^μ (lem:tl5-hft-small (b), 87:6031–6032; option (b), 87:6085) and 𝔰₀^q (lem:tl5-hfq-theta,
     87:6191–6192; 87:6260), and 𝔰₁^v := 𝔰₁ with 𝔰_(θ,v) (def:tl5-hfv-constants, 87:6388–6389). It serves the
     absorptions of the bounds at a point and of the second derivatives, each closed with k₃𝔰 ≤ 1/2: lem:tl5-hf-linfty
     (87:4512–4514 for M₂, 87:4532 at low levels), lem:tl5-hfg-linfty (87:5331–5343, 5363–5366), the induction of
     eq:tl5-hfs-m2 in lem:tl5-hfs-linfty (87:5736–5746, 5762), lem:tl5-hft-small (a) and (b) (87:6052–6053, 6059–6062),
     the induction of eq:tl5-hfq-m2 and the argument with t in lem:tl5-hfq-theta (87:6207–6215, 6228–6230), and
     lem:tl5-hfv-rec (87:6384). Until thm:tl5-hfx these lemmas are applied in Step 1 under 𝔰 ≤ 𝔰₀ on D^κ_σ
     (prop:tl5-hf-bootstrap, 87:4641–4647), and 𝔰₁ ≤ 𝔰₀/2 keeps 𝔰 ≤ 𝔰_* < 𝔰₁ below that threshold.
   - Since thm:tl5-hfy (87:6550–6561) the set Σ_* of Step 1 is formed with 𝔰₁^v itself (87:6554–6558), and
     lem:tl5-hfy-abs (87:6528–6548) runs the same lemmas under 𝔰 ≤ 𝔰₁^v. Its proof lists the uses of the smallness: 𝔰 ≤
     𝔰_♭, |H| ≤ 1/8, 𝔰 ≤ 1, and k₃𝔰 ≤ 𝔵 in the absorptions (87:6541–6543); and each absorption, M ≤ k₁𝒥 + k₂ϱ + 𝔵 (2𝒥 +
     M), 𝔰_g ≤ m + 𝔵 𝔰_g and t ≤ 1 + 𝔵 t (87:6544–6548), closes with 1/(1 − 𝔵) for every 𝔵 < 1. lem:tl5-hfz-abs
     (87:6643–6661) repeats it with 𝔵^z := (5/8)(1 − 𝔰₁^v)⁻¹ 𝔵 and the recovery of lem:tl5-hfz-rec with 𝔥 := 𝔰₁^v, which
     holds for every 𝔥 ∈ [0, 1) (87:6582); lem:tl5-hfp-abs (b) closes its induction by the identity R = L + 𝔵^z (2X + R)
     (87:6881–6884); lem:tl5-hfpsi-nl and lem:tl5-hfpsi-point (87:9416–9510) put 𝔵^ψ ≤ 𝔵^z and 𝔵^ψ_q ≤ 𝔵^z in some of
     these factors. Every later use of 𝔰 ≤ 𝔰₁^v (sec:tl5-hfp to sec:tl5-hfpsi; the lemmas lem:tl5-hfp-words,
     lem:tl5-hfp-rec, lem:tl5-hfu-fam, lem:tl5-hfu-mixed, lem:tl5-hff-rho, lem:tl5-hfk-fam, lem:tl5-hfn-fam,
     lem:tl5-hfn-low, lem:tl5-hfr-face, lem:tl5-hfr-fam, lem:tl5-hfr-low and those that cite their settings) is through
     these lemmas, through |H| ≤ 𝔥 = 𝔰₁^v in lem:tl5-hfk-rec and lem:tl5-hfr-rec (𝔥 ∈ [0, 1)) or through 𝔰 ≤ 𝔰_♭
     (lem:tl5-hfc-h, 87:7729–7731). The other consequences of the threshold, 𝔵 ≤ 1/4 (87:6530), 𝔵^z ≤ 2𝔵/3 ≤ 1/6
     (87:6647–6648), 𝔨_♯ ≤ 𝔨_♯(1/16) < 2.45 and (1 − 𝔰₁^v)⁻¹ ≤ 16/15 (87:6660–6661), and 𝔨 ≤ 2(k₁^μ + 1)
     (lem:tl5-hfz-c1, 87:6723–6729), serve only the comparisons "each constant is at most the one it replaces"; the uses
     of 𝔰₁ ≤ 1/16 at 87:5545, 5567, 5903, 6123 and 6302 use only |H| ≤ 1/8, and those at 87:6468 and 87:6758 are in
     remarks. The persistence of regularity at level four uses, in P(4) (87:5064–5067), a pointwise bound
     of |D̂²Ψ_B|, |B| ≤ 3, by a constant times 𝒥₁ + ϱ, as the proof of thm:tl5-hfc records (87:7781–7784);
     lem:tl5-hfz-abs gives one under 𝔰 ≤ 𝔰₁ and 𝔵^z < 1. At N ≥ 6 the persistence absorbs nothing with k₃: the recovery
     proceeds in increasing |B|, the nonlinear part of the equation of a word containing second derivatives of shorter
     words only (87:4706–4710).
   - So the threshold 1/(2 sup k₃) serves only 𝔵 ≤ 1/4, and no absorption needs it: each needs 𝔵^z < 1, which replaces 𝔵
     ≤ 1/4 (lem:tl5-hftheta-small). The constant of the absorption need not be lowered for this; with k₃^ψ in place of
     k₃ in the threshold the condition would still be one on 𝔵^z, as the parts with ϱ of the absorptions keep 𝔵^z
     (lem:tl5-hfpsi-nl, eq:tl5-hfpsi-nl).
   - The absorption of the second derivatives at the orders of its factors (P-GRD22's report §1 (e), first item; its
     Comparison §4). Every second derivative in the nonlinear terms of the equation of a word C belongs to a shorter
     word (87:5338–5341, 87:5743), so the induction on |C| that bounds them can take lem:tl5-hfpsi-nl as its step: with
     X^Θ (eq:tl5-hftheta-rec) and P := k₂^z ϱ(p)/(1 − 𝔵^z), the hypothesis for the shorter words and the recovery of Ψ_C
     give the bound for C, as X^Θ (1 − 𝔵^ψ) and P (1 − 𝔵^z) are the linear parts. This is lem:tl5-hftheta-rec: 1 − 𝔵^ψ
     in place of 1 − 𝔵^z in the parts with 𝒟_g and 𝒥_g, so in 𝔨_A, λ_t^μ, λ_t^(μ,2) and the denominators of the 𝔩 in all
     their forms (the sites that lem:tl5-hfy-abs lists, 87:6534–6539, and their later forms), the parts with ϱ keeping
     𝔵^z. With the threshold in place it pays nothing (P-GRD22's price, +0.000 at 𝔵^z = 0.156); without it 𝔵^z reaches
     0.85–0.95 and it pays (§3).
   - The factor 1/2 of 𝔰₀/2, and so the cap 𝔰_♭/2 of 𝔰₁^v (87:5220–5221: 𝔰_♭ ∈ (0, 1/8]). The counts use 𝔰^(q−2) ≤ 𝔰_♭
     (87:5289, 87:7545) and 1 + |H| ≤ 𝔤₁ = 1 + 2𝔰_♭ (87:5620, 5691, 7725–7728), that is 𝔰 ≤ 𝔰_♭ at the points where they
     are used; nothing in the chain after thm:tl5-hfy uses 𝔰₁^v ≤ 𝔰_♭/2, so the cap becomes 𝔰_♭. 𝔰_♭ itself stays a
     parameter of the counts (𝔠^♮_n = 𝔠^(2♮)_n + 𝔰_♭ 𝔠^(3♮)_n, 𝔤₁, b^♮_g), and 𝔰₁ ≤ 𝔰_♭ is kept.
   - Where ϑ and the factor (√2 + 1/2) sup max(…) come from. lem:tl5-hf-quasilinear (b) (87:4546–4548, proof
     87:4559–4566) bounds dτ₁(𝔟) by |H| (|dτ₁| |T| + (c + κ′)/2) |D̂Ψ|² with |dτ₁| |T| ≤ √2 (c + κ′), which gives √2 +
     1/2, and the density e_o + κ′ e_i by 2 min(c, κ′) Ω̂² |D̂Ψ|²; likewise for τ₂ with (1 + κc) and κc. In Step 2 of
     prop:tl5-hf-bootstrap (87:4649–4663) θ_H ≤ ϑ gives the face densities at least (1 − ϑ) ε₁, (1 − ϑ) ε₂ and
     2Ω̂² |dφ(𝔟)| ≤ ϑ ((a_o + κ a_i) e_o + (a_i + κ′ a_o) e_i), which the admissibility for (1 − ϑ)⁻¹ 𝔅_N absorbs; and
     θ_H ≤ ϑ comes from |H| ≤ 𝔰 < 𝔰_θ in Step 1 (87:4647). lem:tl5-hfv-close (87:6328–6349) splits ϑ into ϑ₁, ϑ₂ ∈ (0,
     1), with η = 1 − max(ϑ₁, ϑ₂) − 𝔯 in place of ϑ ≤ 1/4, so ϑ is already as large as the energy inequality allows; the
     two bounds are separate there, and the cap is the infimum over D^κ of the two numbers min(c, κ′)/(c + κ′) and
     κc/(1 + κc).
   - The factor is not sharp. The flux and the density are both quadratic forms in D̂Ψ at the point, and the flux is
     linear in H; so the least factor at a point is the largest ratio over H and D̂Ψ, which lem:tl5-hftheta-quasi
     computes: (ℓ₊² + ℓ₋²)/(2ℓ₊ℓ₋), with (ℓ₊, ℓ₋) = (c, κ′) and (κc, 1). It is attained (the equality case of its
     proof), so no smaller factor holds with the same density. The pointwise form: the cap is formed with the supremum
     over D^κ of the factor because |H| ≤ 𝔰 is bounded by one number 𝔰₁; a pointwise ϑ_i(x) := 𝔰₁ θ̂_i(x) would move the
     cost into the rates (admissibility of (1 − ϑ₁(x)) a_o, (1 − ϑ₂(x)) a_i) and leave η with sup ϑ_i; not drafted (§4).

2. What is drafted.
   - lem:tl5-hftheta-quasi: (a) the flux of the quasilinear term through each family of faces, bounded by the density
     with the least factors θ̂₁, θ̂₂, attained; (b) θ̂_i ≤ (old factor)/(2√2 + 1); (c) the cap 𝔰_(θ,Θ) ≥ (2√2 + 1)
     𝔰_(θ,v), and lem:tl5-hfv-close with it.
   - lem:tl5-hftheta-small: the lemmas of sec:tl5-hfz to sec:tl5-hfpsi under 𝔰 ≤ 𝔰₁, for any 𝔰₁ ≤ 𝔰_♭ with 𝔵^z < 1.
   - lem:tl5-hftheta-rec: the bound of the second derivatives by induction on the length with lem:tl5-hfpsi-nl as the
     step, 𝔵^ψ in its parts with 𝒟_g and 𝒥_g.
   - def:tl5-hftheta-constants, thm:tl5-hftheta4 (N = 4, route (𝔰)) and thm:tl5-hftheta (N ≥ 6, either route and
     option), with 𝔰₁ free in 0 < 𝔰₁ ≤ min(𝔰_♭, c_* κ_m/2, 𝔰_(θ,Θ)), 𝔵^z < 1 (eq:tl5-hftheta-s1).

3. What it gives (computed). Assumptions:
   - every supremum at one point: each constant is the program's supremum over its grid points, at one of them, and each
     gain is that of a run at the parameters named; with other choices the supremum, the leading entry or the optimum
     may move, so the gains are figures of these runs and not bounds of the theorems at other choices; the deduced
     figures below are upper figures for the change of 𝔰₁ alone, at a fixed optimum, with every constant held;
   - the runs are mine: a copy of G0w's program (scratchpad/g0w/levelG.py) built into scratchpad/p23n/levelH.py by
     mkH.py with four switches, each off by default; with all of them off it gives G0w's headline record at level six
     seed 1 D_A in every numeric leaf (6,648 leaves, largest difference 0; computed), and the runs use G0w's headline
     settings (notes/reports/G0w.md §G0w.0: both changes of P-GRD22, one family of forms per face for each order of
     step, L and L₀ per face, the face density, 𝔫 by the rule w = ½, G0u's rules for 𝔲₀ and 𝔲₁) and its three-value μ
     grids (four at level four seed 2 D*), one job at a time (once, for about 12 seconds, two: a run started by a
     waiting script was stopped by its exact PID and its record discarded);
   - the first switch (P23TH) forms the caps of the pairs (ϑ₁, ϑ₂) with lem:tl5-hftheta-quasi (c): per unit ϑ₁ the
     infimum over the grid of 2cκ′/(c² + κ′²), per unit ϑ₂ that of 2κc/(1 + κ²c²), in place of those of eq:tl5-hfv-cap
     (the program's κ = κ′ = 0.01), the pairs and the program's upper bound for 𝔰₁ in 𝔨_♯ and (1 − 𝔰₁)⁻¹ being formed
     from them;
   - the second (P23FREE) drops the term 1/(2 sup k₃): for each grid level x of 𝔵^z below 1 it takes 𝔰₁ := min(cap,
     x/((5/8) sup k₃ + x)), for which 𝔵^z(𝔰₁) = x when the cap does not bind, uses the grid level at or above the true
     𝔵^z(𝔰₁) in every constant, and skips 𝔵^z ≥ 1; the x grid is G0w's extended by 0.2, 0.25, …, 0.95; the cap is
     min(𝔰_♭/2, c_* κ_m/2, the cap of the pair), and with the third switch (P23SB) 𝔰_♭ in place of 𝔰_♭/2; so the runs
     choose 𝔰₁ within eq:tl5-hftheta-s1, as the theorems allow;
   - the fourth (P23REC) is lem:tl5-hftheta-rec: 𝔵^ψ in place of 𝔵^z in the parts with 𝒥_g and 𝒟_g of the bound of the
     second derivatives (𝔨_A, λ_t^μ, λ_t^(μ,2) and the denominators of the 𝔩), the parts with ϱ keeping 𝔵^z;
   - the 𝔰_♭ grid: G0w's (10⁻⁴, 10⁻⁶, 10⁻⁸ at level six; 0.01, 10⁻⁴, 10⁻⁶ at level four), and, in the runs marked "𝔰_♭
     widened", with 10⁻³ and 3 × 10⁻⁴ added (and, at level six, 10⁻⁸ left out, where 𝔰₁ ≤ 𝔰_♭ = 10⁻⁸ cannot be optimal);
   - order: seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*; gains on G0w's headline (§G0w.0): level six −27.544 /
     −25.312 / −36.473 / −31.904, level four −20.749 / −19.566 / −27.812 / −24.632.
   - Each lever at level six seed 1 D_A, at G0w's 𝔰_♭ grid (computed): the term 1/(2 sup k₃) dropped alone (𝔰₁ ≤ 𝔰_♭/2,
     the old cap 𝔰_(θ,v)) −27.445, +0.099, 𝔰₁ = 𝔰_♭/2 = 5.0 × 10⁻⁵, 𝔵^z = 0.196; with the cap 𝔰_♭ in place of 𝔰_♭/2 as
     well −27.373, +0.171, 𝔰₁ = 𝔰_(θ,v) = 5.9 × 10⁻⁵, 𝔵^z = 0.232; with the cap 𝔰_(θ,Θ) as well −27.144, +0.400, 𝔰₁ =
     𝔰_♭ = 10⁻⁴, 𝔵^z = 0.393, and the same with lem:tl5-hftheta-rec (−27.144). These are G0w §G0w.3's "1/(2 sup k₃) × 2"
     (+0.099) and "× 2 and 𝔰_♭ freed" (+0.171), prices there because they changed the threshold itself, at x ≤ 1/4
     (0.196, 0.232; G0w flagged its figures elsewhere, where x reached 5/16, as needing 𝔵 ≤ 1/4 dropped); here they are
     theorem figures, and each is the deduced log₁₀(𝔰₁/𝔰₁^v) at G0w's optimum (𝔰₁^v = 3.98 × 10⁻⁵): log₁₀(5.0/3.98) =
     0.099, log₁₀(5.9/3.98) = 0.171, log₁₀(10/3.98) = 0.400. So at level six the larger 𝔰₁ costs nothing measurable
     there: the entries of 𝔰_* carry 𝔵^ψ, not 𝔵^z.
   - Through the theorems, 𝔰_♭ widened (computed). Level six, thm:tl5-hftheta (route (𝔯), option (b), as G0w's level-six
     optima): −26.790 / −24.598 / −35.891 / −31.132, gains +0.754 / +0.714 / +0.582 / +0.772. The optimum takes 𝔰_♭ = 3
     × 10⁻⁴ / 3 × 10⁻⁴ / 3 × 10⁻⁴ / 10⁻⁴, μ = 10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶ (G0w's), the pair (ϑ₁, ϑ₂) = (0.0056,
     0.03) / (0.0056, 0.03) / (0.0043, 0.1) / (0.0013, 0.03) and 𝔰₁ = 2.27 × 10⁻⁴ / 1.03 × 10⁻⁴ / 1.31 × 10⁻⁴ / 3.23 ×
     10⁻⁵, which is the cap 𝔰_(θ,Θ) of its pair at seed 1 D_A and elsewhere the end x = 0.95 of the program's grid of
     𝔵^z (the cap there 2.27 × 10⁻⁴ / 1.74 × 10⁻⁴ / 5.21 × 10⁻⁵); against G0w the pair grows in three cases, the larger
     cap now paying for the larger η and rates. 𝔰_* binds in all four, the closing 2.86 / 2.17 / 4.86 / 4.52 decades
     away; the lead of 𝔰_*'s θ-weighted supremum is C_P⁰ by 0.012 / 0.002 over the entry 𝔐^(2) in D_A and 𝔐^(2) by 0.048
     / 0.049 over C_P⁰ in D*. At seed 2 D_A and seed 2 D* these gains exceed the deduced upper figures at G0w's pair
     below (+0.640 and +0.583): the pair moves to (0.0056, 0.03) and (0.0013, 0.03), and 𝔰_♭ to 3 × 10⁻⁴ at seed 2 D_A.
   - lem:tl5-hftheta-rec priced (computed, the theorems without it, 𝔰_♭ widened): −26.884 / −24.711 / −35.894 / not run,
     so lem:tl5-hftheta-rec gives +0.094 / +0.113 / +0.003 / –. Without it the optimum takes 𝔰₁ = 2.08 × 10⁻⁴ (𝔵^z =
     0.85, below the cap: the free 𝔰₁ trades 𝔰_* < 𝔰₁ against the denominators 1 − 𝔵^z) / 7.56 × 10⁻⁵ (the cap of the
     pair (0.0019, 0.01), 𝔵^z = 0.68) / 5.21 × 10⁻⁵ (the cap of (0.0013, 0.03), 𝔵^z = 0.38); with it the denominators of
     the parts with 𝒟_g and 𝒥_g are 1 − 𝔵^ψ ≥ 0.99 (𝔵^ψ/𝔵^z = 0.001–0.006 at these μ, as in G0w §G0w.0), and the optimum
     goes to 𝔵^z = 0.92–0.95. With the threshold kept (𝔵^z ≤ 0.156) it pays +0.000, as P-GRD22's price found.
   - Level four, thm:tl5-hftheta4 (route (𝔰)): −20.588 / −19.544 / −27.251 / −24.096, gains +0.161 / +0.022 / +0.561 /
     +0.536. The optimum takes 𝔰₁ = 7.0 × 10⁻⁵ (𝔵^z = 0.12) / 1.42 × 10⁻⁵ (𝔵^z = 0.12) / 1.74 × 10⁻⁴ (the cap 𝔰_(θ,Θ) of
     its pair, 𝔵^z = 0.61) / 4.92 × 10⁻⁵ (𝔵^z = 0.80), the pair (0.0019, 0.01) / (0.00056, 0.003) / (0.0043, 0.1) /
     (0.0013, 0.03), 𝔰_♭ = 10⁻⁴ / 10⁻⁴ / 3 × 10⁻⁴ / 10⁻⁴, θ = 11/16 / 11/16 / 3/4 / 13/16, the split 0.99 / 0.999 / 0.95
     / 0.95 and μ = 10⁻⁵ / 3 × 10⁻⁵ / 10⁻⁶ / 3 × 10⁻⁶, μ inside each grid, the split 0.999 at the end of its grid as in
     G0w. In D_A the closing binds (𝔰_* 0.04 and 0.01 away; log₁₀ S_F = 14.57 and 13.55 against G0w's 14.62 and 13.57),
     and in D* 𝔰_* binds, the closing 0.01 and 0.16 away, 𝔨_rec leading its supremum by 0.025 / 0.047 over C_P⁰ (C_P⁰
     leads in D_A, by 0.061 / 0.056 over 𝔨_rec). f is the stricter in all four (ϱ −20.18 / −19.30 / −27.08 / −24.06).
     The level-four runs without lem:tl5-hftheta-rec were not run, by time.
   - Deduced upper figures for the change of 𝔰₁ alone, at G0w's optimum (§G0w.1's table of thresholds, every constant
     held): level six +0.756 / +0.640 / +0.583 / +0.583, being log₁₀ of min(𝔰_♭, 𝔰_(θ,Θ)) over 𝔰₁^v at G0w's pair with
     𝔰_♭ ≥ 𝔰_(θ,Θ): 2.27 × 10⁻⁴ / 7.56 × 10⁻⁵ / 5.21 × 10⁻⁵ / 1.74 × 10⁻⁵ against 3.98 × 10⁻⁵ / 1.73 × 10⁻⁵ / 1.36 ×
     10⁻⁵ / 4.53 × 10⁻⁶; the first change alone (the cap times at least 2√2 + 1 with the term 1/(2 sup k₃) kept) at most
     +0.215 and +0.069 in D* (to 1/(4 sup k₃) = 2.23 × 10⁻⁵ and 5.31 × 10⁻⁶; G0w's "𝔰_θ × 2" figures, +0.215 and +0.068,
     reach them) and 0 in D_A, where 1/(4 sup k₃) binds; the second and third changes alone at most +0.171 / +0.056 / 0
     / 0 (to the old cap 𝔰_(θ,v)). At level four the closing is 0.10 / binding / 0.60 / 0.49 away at G0w's optimum,
     which bounds what any 𝔰₁ can give there (deduced): at most +0.10 / 0 / +0.59 / +0.49 from 𝔰₁ alone with every
     constant held (the closing's distance, or log₁₀(1.74/0.446) = 0.59 at seed 1 D*, the new cap of G0w's pair over
     𝔰₁^v); the computed +0.161, +0.022 and +0.536 at seed 1 D_A, seed 2 D_A and seed 2 D* exceed it, the optimum moving
     (the pair, θ and the split) and S_F with it (log₁₀ S_F = 14.57 / 13.55 / 17.52 against G0w's 14.62 / 13.57 /
     17.83).
   - What binds afterwards: at level six 𝔰_* in all four, the closing 2.2–4.9 decades away; the next caps are the end
     0.95 of the program's grid of 𝔵^z at three cases (deduced: at most log₁₀(1/0.95) = +0.022 more as 𝔵^z → 1, 𝔰₁ being
     nearly proportional to 𝔵^z there), the cap 𝔰_(θ,Θ) through the pair, whose ϑ₁, ϑ₂ cost η and the rates, and the
     grid of 𝔰_♭; the two leading entries of 𝔰_*, C_P⁰ and 𝔐^(2), are within 0.05 of each other, so the entries pay only
     together, as G0w §G0w.3 found. At level four the closing binds in D_A and is within 0.01 / 0.16 in D*.

4. Found on the way, not drafted (what would be needed).
   - The pointwise form of the cap (§1): ϑ₁(x) := 𝔰₁ θ̂₁(x), ϑ₂(x) := 𝔰₁ θ̂₂(x) in the admissibility of the rates, η :=
     1 − sup max(ϑ₁, ϑ₂) − 𝔯, with lem:tl5-hfv-close in a form with functions ϑ_i. Not priced: it needs the rates of the
     program formed with functions ϑ_i, a new program part.
   - The condition 𝔵^z < 1 itself: an induction over the lengths with R_ℓ := L Σ_(i≤ℓ) (𝔵^z)^i for the words of length ℓ
     would remove it, at the cost of these sums; not drafted, as it pays at most log₁₀(1/0.95) = +0.022 at the three
     level-six cases where the end 0.95 of the program's grid of 𝔵^z binds (deduced; 𝔰₁ is nearly proportional to 𝔵^z
     there).
   - The parts with ϱ of the absorptions with option (b) and at level four: for them the non-exceptional second
     derivatives also gain ω^(1/2) (the proof of lem:tl5-hfpsi-nl bounds their sum by 𝔠^♮_n(ω), the jets contributing
     nothing to P), which would put a number formed like 𝔵^ψ, with ω, in place of 𝔵^z there. Not priced.

### Crosswalk rows

    sec:tl5-hftheta	paper/reader/proofs/P-GRD23.md@PENDING:1	P-GRD23, section	new; at the end of ch:ten-l5, after rem:tl5-hfpsi-what; the least factors (c^2 + k'^2)/(2 c k') and (1 + k^2 c^2)/(2 k c) of the flux of the quasilinear term, cap s_(theta,Theta) >= (2 sqrt2 + 1) s_(theta,v); a free s_1 <= min(s_flat, c_* k_m/2, s_(theta,Theta)) with x^z < 1 in place of s_1^v (the threshold 1/(2 sup k_3) and the factor 1/2 of s_0/2 dropped); x^psi in the parts with D_g and J_g of the bounds of the second derivatives
    lem:tl5-hftheta-quasi	paper/reader/proofs/P-GRD23.md@PENDING:25	P-GRD23, Lemma	(a) 2 Omega^2 |dtau_1(b)| <= theta_1 |H| (e_o + k' e_i) and 2 Omega^2 |dtau_2(b)| <= theta_2 |H| (e_i + k e_o), attained at a point; (b) (2 sqrt2 + 1) theta_i <= the factor of lem:tl5-hf-quasilinear (b); (c) the cap s_(theta,Theta) >= (2 sqrt2 + 1) s_(theta,v), and lem:tl5-hfv-close with it
    eq:tl5-hftheta-factors	paper/reader/proofs/P-GRD23.md@PENDING:28	P-GRD23, display	theta_1 = (c^2 + k'^2)/(2 c k'), theta_2 = (1 + k^2 c^2)/(2 k c)
    eq:tl5-hftheta-identity	paper/reader/proofs/P-GRD23.md@PENDING:65	P-GRD23, display	(l+^2 + l-^2)^2 P(y)^2 - 8 l+^2 l-^2 (|y~|^2 |y|^2 + (y~.y)^2) = (l+ - l-)^2 (l+ + l-)^4 |y'|^4 + 4 |y'|^2 Q_1 + 4 (l+ y+ - l- y-)^2 Q_0, with Q_0, Q_1 positive semidefinite binary forms
    lem:tl5-hftheta-small	paper/reader/proofs/P-GRD23.md@PENDING:84	P-GRD23, Lemma	the lemmas of sec:tl5-hfz to sec:tl5-hfpsi hold under s <= s_1 for every s_1 <= s_flat with x^z < 1: the hypothesis enters only through s <= s_flat, |H| <= 1/8, s <= 1, |H| <= h < 1 in the recoveries and x^z < 1 in the absorptions; x <= 1/4 serves only the comparisons
    lem:tl5-hftheta-rec	paper/reader/proofs/P-GRD23.md@PENDING:108	P-GRD23, Lemma	the bound of the second derivatives by induction on |C| with lem:tl5-hfpsi-nl as the step: x^psi in place of x^z in its parts with D_g and J_g, X^Theta = (k_1^D D_g + (k_1^(j,mu,p) - k_1^D + 2 x^psi) J_g)/(1 - x^psi), the part with rho keeping k_2^z rho/(1 - x^z); also with k_1^(D,r), k_1^r
    eq:tl5-hftheta-rec	paper/reader/proofs/P-GRD23.md@PENDING:113	P-GRD23, display	X^Theta = (k_1^D D_g + (k_1^(j,mu,p) - k_1^D + 2 x^psi) J_g)/(1 - x^psi)
    def:tl5-hftheta-constants	paper/reader/proofs/P-GRD23.md@PENDING:131	P-GRD23, Definition	constants with index Theta: those with index psi formed with s_1 in place of s_1^v (k_sharp and the numbers formed from h, the factors (1 - s_1)^-1, x^z, x^psi, x^psi_q, the term with rho of eps), and x^psi for x^z in the parts with D_g and J_g of the bounds of the second derivatives (k_A, lambda_t^mu, lambda_t^(mu,2), the denominators of l_D^psi, l_J^psi, l^psi in all forms); eta_Theta, A_Theta, B_Theta, Y_Theta, s_*^Theta
    eq:tl5-hftheta-s1	paper/reader/proofs/P-GRD23.md@PENDING:136	P-GRD23, display	0 < s_1 <= min(s_flat, c_* k_m/2, s_(theta,Theta)), s_1 sup (5/8)(1 - s_1)^-1 k_3 < 1 (that is x^z < 1)
    eq:tl5-hftheta-constants	paper/reader/proofs/P-GRD23.md@PENDING:152	P-GRD23, display	new
    thm:tl5-hftheta4	paper/reader/proofs/P-GRD23.md@PENDING:154	P-GRD23, Theorem	N = 4: thm:tl5-hfpsi4 (route s) with s_1 as in eq:tl5-hftheta-s1 and the constants with index Theta; Y_sigma <= Y_Theta; s_1^v satisfies eq:tl5-hftheta-s1 and then each constant is at most its index-psi counterpart, so the hypotheses of thm:tl5-hfpsi4 imply these
    eq:tl5-hftheta-closing4	paper/reader/proofs/P-GRD23.md@PENDING:161	P-GRD23, display	closing condition at N = 4: 4 eta_Theta^(-3/2)(delta_w + eta_Theta^(-1/2)(eps^Theta + eps_M^Theta))(S_F^Theta + S_M^Theta) < 1
    thm:tl5-hftheta	paper/reader/proofs/P-GRD23.md@PENDING:209	P-GRD23, Theorem	N >= 6: thm:tl5-hfpsi (either route, either option) with s_1 as in eq:tl5-hftheta-s1 and the constants with index Theta; Y_sigma <= Y_Theta; with s_1 = s_1^v each constant is at most its index-psi counterpart, so the hypotheses of thm:tl5-hfpsi imply these
    eq:tl5-hftheta-closing	paper/reader/proofs/P-GRD23.md@PENDING:216	P-GRD23, display	closing condition at N >= 6: 4 eta_Theta^(-3/2)(delta_w + eta_Theta^(-1/2) eps^Theta) S_F^Theta < 1
    rem:tl5-hftheta-what	paper/reader/proofs/P-GRD23.md@PENDING:230	P-GRD23, Remark	what changes
