### tf-admissibility at explicit gauge parameters {#sec:tf-explicit}

This section proves part (a) of [[lem:iii-d-7-1]]: for every gauge parameter with 0 ≤ e_Υ ≤ ½ and 0 < γ_Υ ≤ ¼, and
more generally wherever the number Λ_tf(γ_Υ, e_Υ) of [[eq:tf-lambda]] is less than 1, the family σ ↦ (□^Υ_b)^(σ) is
tf-admissible with every weight in its indicial gap. At (γ_Υ, e_Υ) = (1/100, 1/100), Λ_tf < 1.0111·10⁻⁴. The proof is
not a perturbation from γ_Υ = 0. By [[thm:i-c-4-3]] (5), an element of the kernel of the transition face operator
decays at sctf faster than r̂^(−3/2), by the margin γ_Υ(1 − e_Υ) that the modification gives the endomorphism S̄.
Conjugated by e^(iσ̂r̂), its components solve Helmholtz equations with damping terms −2iσ̂c r̂⁻¹, c > 0, coupled through
one first-order term of size γ_Υ and one of size γ_Υe_Υ ([[lem:tf-gauge-modes]]). Two inequalities with a sign
([[lem:tf-damped-helmholtz]]) bound each component by its coupling term, and the two couplings together carry the factor
Λ_tf. [[lem:tf-lin-reduction]] at the end of the section reduces the kernel of the transition face operator of the
linearised gauge-fixed operator L_b of [[ch:s15]] to that of □̄^Υ, which gives [[prop:iii-f1-3-3]] on the same set of
gauge parameters.

*Notation.* In this section x ∈ ℝ⁴ ∖ 0 is the variable x̂ of tf° ([[sec:i-c-4-1]]), r := |x|, x̂ := x/r on the unit
sphere, dx is Lebesgue measure, Δ := −Σ_(j=1)^4 ∂_j² is the Euclidean Laplacian of ℝ⁴, and γ := γ_Υ, e := e_Υ and
z := 4eγ² as in [[lem:iii-d-4-1]]. For functions on ℝ⁴ ∖ 0 put

    ‖v‖_+² := ∫ |v|² r⁻¹ dx,     ‖∇v‖_+² := ∫ |∇v|² r⁻¹ dx,     ‖f‖_−² := ∫ |f|² r dx,

the integrals over ℝ⁴ ∖ 0, possibly infinite. By the Cauchy–Schwarz inequality, |∫ f v̄ dx| ≤ ‖f‖_−‖v‖_+.

**Lemma {#lem:tf-damped-helmholtz}** (Damped Helmholtz inequalities.) Let θ ∈ [0, π], σ := e^(iθ) and c > 0. Let
v ∈ C^∞(ℝ⁴ ∖ 0), and suppose that there are C > 0, a > 0 and b ∈ [0, ½) with

    |v| + r|∇v| ≤ C r^(−b) on {0 < r ≤ 1},          |v| + |∇v| ≤ C r^(−3/2−a) on {r ≥ 1}.            {#eq:tf-dh-bounds}

Put f := (Δ − σ² − 2iσc r⁻¹)v. Then ‖v‖_+ and ‖∇v‖_+ are finite, and if ‖f‖_− is finite,

    2c‖v‖_+² ≤ |∫ f v̄ dx|,     hence     ‖v‖_+ ≤ ‖f‖_−/(2c);                                          {#eq:tf-dh-zero}

    ‖∇v‖_+² ≤ ‖v‖_+² + ½‖f‖_−² ≤ (1/(4c²) + ½)‖f‖_−².                                                {#eq:tf-dh-one}

*Proof.* As dx = r³ dr dω, [[eq:tf-dh-bounds]] gives |v|²r⁻¹ ≤ C²r^(−2b−1) and |∇v|²r⁻¹ ≤ C²r^(−2b−3) on
{r ≤ 1}, and the sum of the two is at most 2C²r^(−4−2a) on {r ≥ 1}, so ‖v‖_+ and ‖∇v‖_+ are finite. For
0 < ε < 1 < R let A := {ε < r < R}, and write ∫_A for integrals over A with respect to dx. The sphere {r = t} has area
2π²t³.

*The first inequality.* By Green's formula, with the outward normal ∂_r on {r = R} and −∂_r on {r = ε},

    ∫_A (Δv) v̄ = ∫_A |∇v|² − ∫_(r=R) (∂_r v) v̄ dS + ∫_(r=ε) (∂_r v) v̄ dS.

The boundary terms are at most 2π²C²R^(−2a) and 2π²C²ε^(2−2b) in modulus, and tend to 0. With
P_A := ∫_A |∇v|², Q_A := ∫_A |v|² and N_A := ∫_A |v|²r⁻¹ this reads ∫_A f v̄ = P_A − σ²Q_A − 2iσcN_A + o(1), o(1)
denoting terms that tend to 0 as ε → 0 and R → ∞. Multiply by σ̄. As |σ| = 1, σ̄σ² = σ, and Im σ̄ = Im(−σ) = −sin θ, so

    Im(σ̄ ∫_A f v̄) = −(sin θ)(P_A + Q_A) − 2cN_A + o(1).

As sin θ ≥ 0, 2cN_A ≤ |∫_A f v̄| + o(1). As ε → 0 and R → ∞, N_A increases to ‖v‖_+², and ∫_A f v̄ tends to ∫ f v̄,
since f v̄ is integrable when ‖f‖_− and ‖v‖_+ are finite. This gives the first part of [[eq:tf-dh-zero]], and the
second follows from |∫ f v̄| ≤ ‖f‖_−‖v‖_+.

*The second inequality.* Green's formula with v̄r⁻¹ in place of v̄ gives

    ∫_A (Δv) v̄ r⁻¹ = ∫_A ∇v · ∇(v̄ r⁻¹) − R⁻¹∫_(r=R) (∂_r v) v̄ dS + ε⁻¹∫_(r=ε) (∂_r v) v̄ dS,

with boundary terms at most 2π²C²R^(−1−2a) and 2π²C²ε^(1−2b) in modulus, which tend to 0 as b < ½. Next
∇(v̄ r⁻¹) = r⁻¹∇v̄ − r⁻²v̄ x̂, so ∇v · ∇(v̄ r⁻¹) = r⁻¹|∇v|² − r⁻² v̄ ∂_r v, and in polar coordinates

    Re ∫_A r⁻² v̄ ∂_r v = ½ ∫_(𝕊³) ∫_ε^R ∂_r(|v|²) r dr dω = ½ [t ∫_(𝕊³) |v(tω)|² dω]_(t=ε)^(t=R) − ½ ∫_A |v|² r⁻³.

The bracket is at most 2π²C²(R^(−2−2a) + ε^(1−2b)) in modulus and tends to 0. Put G_A := ∫_A |∇v|²r⁻¹ and
E_A := ∫_A |v|²r⁻³, finite for each A. As Re(−σ²) = −cos 2θ and Re(−2iσc) = 2c sin θ,

    Re ∫_A f v̄ r⁻¹ = G_A + ½E_A − (cos 2θ)N_A + 2c(sin θ) ∫_A |v|² r⁻² + o(1).

The fourth term on the right is non-negative and −cos 2θ ≥ −1. By the Cauchy–Schwarz inequality, as
f v̄ r⁻¹ = (f r^(1/2))(v̄ r^(−3/2)),

    G_A + ½E_A ≤ N_A + ‖f‖_− E_A^(1/2) + o(1) ≤ N_A + ½‖f‖_−² + ½E_A + o(1).

So G_A ≤ N_A + ½‖f‖_−² + o(1), and letting ε → 0 and R → ∞ gives the first inequality of [[eq:tf-dh-one]]. The
second follows from [[eq:tf-dh-zero]]. ∎

**Lemma {#lem:tf-gauge-modes}** (The transition face operator of the gauge potential operator, conjugated.) Let
σ̂ ∈ ℂ, let w be a section of E over tf° = ℝ⁴ ∖ 0, and write w = w_0 dt̄ + Σ_(i=1)^4 w_i dx^i in the frame
(dt̄, dx¹, …, dx⁴), t̄ = t_* + r. Put φ := e^(iσ̂r) w_0 and ω_i := e^(iσ̂r) w_i. Then the transition face operator of
(□^Υ_b)^(·) satisfies N_tf(σ̂)w = e^(−iσ̂r)(F_0 dt̄ + Σ_i F_i dx^i), where

    F_0 = (Δ − σ̂²)φ − 2iσ̂γ(2 − e) r⁻¹ φ + 2γe r⁻¹ Σ_(j=1)^4 ∂_j ω_j,
    F_i = (Δ − σ̂²)ω_i − 2iσ̂γ r⁻¹ ω_i + 2γ r⁻¹ ∂_i φ          (i = 1, …, 4).                           {#eq:tf-modes}

*Proof.* N_tf(σ̂) is built from the data S_0, N(P⁽⁰⁾) and H_0 at ρ = 0, which by [[lem:iii-d-2-1]] (3) are those of
the model □̄^Υ, independent of b and of the horizon modification. By [[lem:iii-d-2-1]] (2),
□̄^Υ = −2∂_(t_*)ρ(ρ∂_ρ − 3/2 − S̄) + (□̄^Υ)^(0) exactly on {|x| > 0}, and (□̄^Υ)^(0) ∈ ρ²Diff²_b is dilation
homogeneous, so it is ρ² times its normal operator. By [[eq:i-c-4-1]] and [[eq:i-c-4-2]] with ς = 1, N_tf(σ̂) is
therefore the spectral family of □̄^Υ written in x̂ = x: reading w as a stationary 1-form on the Minkowski model,
N_tf(σ̂)w = e^(iσ̂t_*) □̄^Υ(e^(−iσ̂t_*) w), as for L_b at the start of [[sec:iii-f1-3]]. The covector
dt̄ = dt_* + Σ_i x̂_i dx^i is stationary, so the components w_μ depend on x alone, and as t_* = t̄ − r,
e^(−iσ̂t_*)w = e^(−iσ̂t̄)u with u := φ dt̄ + Σ_i ω_i dx^i, whose components depend on x alone.

In the coordinates (t̄, x), in which ḡ = −dt̄² + Σ_i (dx^i)² and c̄ = r⁻¹dt̄, the coefficients of □̄^Υ do not depend
on t̄, so □̄^Υ(e^(−iσ̂t̄)u) is e^(−iσ̂t̄) times the result of applying □̄^Υ to u with ∂_t̄ replaced by −iσ̂. Write
x⁰ := t̄ and ω = ω_μ dx^μ for a 1-form. In the frame (dt̄, dx^i), □̄ = 2δ̄Ḡδ̄* acts on each component as ∂_t̄² + Δ
([[prop:np-10-20]] (i)). For the modification, ĒḠh = −γ(2ι_(ḡ⁻¹c̄)h − e c̄ tr h) (proof of [[lem:iii-d-3-1]]) with
ḡ⁻¹c̄ = −r⁻¹∂_t̄, and h := δ̄*ω has the components ½(∂_μω_ν + ∂_νω_μ) and the trace
ḡ^(μν)∂_μω_ν = −∂_t̄ω_0 + Σ_j ∂_jω_j. So

    2ĒḠδ̄*ω = 2γ r⁻¹ ((∂_t̄ω_ν + ∂_νω_0) dx^ν + e(Σ_j ∂_jω_j − ∂_t̄ω_0) dt̄),

whose dt̄-component is 2γr⁻¹((2 − e)∂_t̄ω_0 + e Σ_j ∂_jω_j) and whose dx^i-component is 2γr⁻¹(∂_t̄ω_i + ∂_iω_0).
Replacing ∂_t̄ by −iσ̂ in □̄^Υ = □̄ + 2ĒḠδ̄* and applying the result to u gives F_0 dt̄ + Σ_i F_i dx^i with
[[eq:tf-modes]]. Finally N_tf(σ̂)w = e^(iσ̂t_*) e^(−iσ̂t̄)(F_0 dt̄ + Σ_i F_i dx^i) = e^(−iσ̂r)(F_0 dt̄ + Σ_i F_i dx^i). ∎

**Proposition {#prop:tf-gauge-explicit}** (tf-admissibility of the gauge potential operator at explicit parameters.) Let
γ_Υ > 0 and 0 ≤ e_Υ < 1, with z = 4e_Υγ_Υ² ≤ ½ and

    Λ_tf(γ_Υ, e_Υ) := (1 + 2γ_Υ²)(4e_Υ²(2 − e_Υ)⁻² + 8γ_Υ²e_Υ²) < 1.                                    {#eq:tf-lambda}

Then for every γ_(Υ,H) and every b ∈ ℬ:

(a) for every θ ∈ [0, π], every weight in the indicial gap (0, ι^Υ_(s1,2)) of [[lem:iii-d-4-1]] (with (0, 2) when
z = 0) and the orders of [[def:i-c-5-1]], the operator N_tf(e^(iθ)) of (□^Υ_b)^(·) is injective on 𝒳_(tf,θ);

(b) the family σ ↦ (□^Υ_b)^(σ) is tf-admissible ([[def:i-c-5-1]]) with every weight in that gap.

The hypotheses hold whenever 0 ≤ e_Υ ≤ ½ and 0 < γ_Υ ≤ ¼; then z ≤ ⅛ and Λ_tf(γ_Υ, e_Υ) ≤ 41/64. At
(γ_Υ, e_Υ) = (1/100, 1/100),

    Λ_tf = (5001/5000)(4/39601 + 1/12500000) = 250248044601/2475062500000000 < 1.0111·10⁻⁴.         {#eq:tf-lambda-point}

*Proof.* By [[lem:iii-d-2-1]] (3), N_tf(e^(iθ)) is built from the data of the model □̄^Υ at ρ = 0, which do not
depend on b or on the horizon modification. Put λ := γ(1 − e) > 0.

*(a) The kernel element.* Let θ ∈ [0, π], σ̂ := e^(iθ), let the weight lie in the gap, and let w ∈ 𝒳_(tf,θ) satisfy
N_tf(σ̂)w = 0. By [[lem:iii-d-3-1]] the spectrum of S̄ is γ(1 − e), 2γ and γ, so the threshold S̄ of (H2) of
[[sec:i-a-1-3]] for (□^Υ_b)^(·), which is that of N_tf ([[sec:i-c-4-1]] (a)), is γ min(1 − e, 1) = λ. By
[[thm:i-c-4-3]] (5), w ∈ 𝒜^(3/2+λ−ϵ,−β′)(tf) for every ϵ > 0 and β′ ∈ (0, ι^Υ_(s1,2)); take ϵ := λ/2 and β′ := ¼.
Since r∂_j = x̂_j r∂_r + Σ_k x̂_k(x_k∂_j − x_j∂_k), every r∂_j is a combination, with coefficients homogeneous of degree
0, of the b-vector fields r∂_r and of the rotations of 𝕊³; and the frames (dt_*, dx^i) and (dt̄, dx^i) differ by a
matrix that is smooth and homogeneous of degree 0. So there is C with

    |w_μ| + r|∇w_μ| ≤ C r^(−1/4) on {0 < r ≤ 1},          |w_μ| + r|∇w_μ| ≤ C r^(−3/2−λ/2) on {r ≥ 1},

for the components w_μ of w in the frame (dt̄, dx^i). As |e^(iσ̂r)| = e^(−r sin θ) ≤ 1 and
∇e^(iσ̂r) = iσ̂ x̂ e^(iσ̂r), the functions φ and ω_i of [[lem:tf-gauge-modes]] are smooth on ℝ⁴ ∖ 0 and satisfy
[[eq:tf-dh-bounds]] with a := λ/2, b := ¼ and 2C in place of C. By [[lem:tf-gauge-modes]], F_0 = F_1 = ⋯ = F_4 = 0.

*(a) The two estimates.* By [[eq:tf-modes]], for i = 1, …, 4,

    (Δ − σ̂² − 2iσ̂γ r⁻¹)ω_i = f_i := −2γ r⁻¹ ∂_iφ,     (Δ − σ̂² − 2iσ̂γ(2 − e) r⁻¹)φ = f_0 := −2γe r⁻¹ Σ_j ∂_jω_j.

So ‖f_i‖_−² = 4γ²‖∂_iφ‖_+², and, as |Σ_j ∂_jω_j|² ≤ 4 Σ_j |∂_jω_j|² ≤ 4 Σ_j |∇ω_j|²,
‖f_0‖_−² ≤ 16γ²e² Σ_j ‖∇ω_j‖_+². These are finite by [[lem:tf-damped-helmholtz]]. Put Φ := ‖∇φ‖_+² and
Ω := Σ_j ‖∇ω_j‖_+². By [[eq:tf-dh-one]] for ω_i with c = γ, summed over i,

    Ω ≤ (1/(4γ²) + ½) · 4γ² Σ_i ‖∂_iφ‖_+² = (1 + 2γ²)Φ,

and by [[eq:tf-dh-one]] for φ with c = γ(2 − e) > 0,

    Φ ≤ (1/(4γ²(2 − e)²) + ½) · 16γ²e² Ω = (4e²(2 − e)⁻² + 8γ²e²) Ω.

Hence Φ ≤ Λ_tf(γ, e)Φ. As Φ is finite and Λ_tf < 1, Φ = 0: ∇φ = 0 on the connected set ℝ⁴ ∖ 0, and φ is a constant
that tends to 0 at infinity, so φ = 0. Then f_i = 0, and [[eq:tf-dh-zero]] gives ‖ω_i‖_+ = 0, so ω_i = 0. Hence every
w_μ = e^(−iσ̂r)·(φ or ω_i) vanishes, and w = 0.

*(b)* By [[cor:i-c-5-2]] (c) it suffices to prove tf-admissibility with the weight 1. (i) of [[def:i-c-5-1]] holds by
[[lem:iii-d-4-1]], as z ∈ [0, ½], and (ii) is (a). For (iii), let P̂_τ, τ ∈ [0, 1], be (□^Υ_b)^(·) with γ_Υ replaced by
τγ_Υ and the given e_Υ, γ_(Υ,H) and b. P̂_1 is the family of the statement. The model of P̂_0 is □̄, so P̂_0 is
tf-admissible with every weight in (0, 2) by [[prop:i-c-5-3]], as in the proof of [[lem:iii-d-7-1]]. Each P̂_τ satisfies
(H1)–(H2) by [[lem:iii-d-2-1]], whose proof uses no value of the parameters, and 1 lies in its indicial gap by
[[lem:iii-d-4-1]], as 4eτ²γ² ≤ ½. By [[lem:iii-f1-3-2]] fix s, α_+ and a decay order 𝗋_+ admissible with weight α_+ for
every σ_0 ∈ J_+ and for all P̂_τ at once, and put q := 1,

    H := H_(sc,b)^(s,(𝗋_++α_+,1)),     𝒴 := H_(sc,b)^(s−2,(𝗋_++α_++1,−1)).

By [[eq:iii-d-3-1]]–[[eq:iii-d-3-3]], S̄ and γM_E are linear in γ, so that N_τ := N_tf(P̂_τ, 1) = N_0 + τV with

    V := −2iρ̂S̄ + γρ̂²M_E(ρ̂∂_ρ̂, ∂_x̂),     S̄ and M_E taken at the given e_Υ and γ_Υ.

V is bounded from H into 𝒴: near sctf, ρ̂ times a bundle map gains one order of decay, and ρ̂²Diff¹_b = ρ̂Diff¹_sc
gains one order of decay for one sc-derivative; near ztf, where H and 𝒴 are H^s_(b,−1) and H^(s−2)_(b,−3)
([[def:i-c-4-1]]), multiplication by ρ̂ = r̂⁻¹ maps H^s_(b,−1) into H^s_(b,−2), and ρ̂²M_E maps it into H^(s−1)_(b,−3);
in between the coefficients are smooth. This is the boundedness used in the proof of [[lem:iii-d-7-1]]. Hence
𝒳 := {w ∈ H : N_τ w ∈ 𝒴} does not depend on τ, it is the space 𝒳_(tf,0) of every P̂_τ, the norms ‖w‖_H + ‖N_τw‖_𝒴 on
it are equivalent, and τ ↦ N_τ is continuous from [0, 1] into the bounded maps 𝒳 → 𝒴. Each N_τ is Fredholm
([[thm:i-c-4-3]] (3)), and the index of a continuous family of Fredholm operators is constant. N_0 is invertible
([[cor:i-c-5-2]] (a)), so ind N_1 = 0. N_1 is injective by (a), hence onto 𝒴, and by [[thm:i-c-4-3]] (3) the
annihilator of its range, which is therefore {0}, is ker_(𝒳*_(tf,0)) N_tf(1)^(*h). This is (iii).

*The last statements.* Let 0 ≤ e ≤ ½ and 0 < γ ≤ ¼. Then z = 4eγ² ≤ ⅛, 1 + 2γ² ≤ 9/8 and 8γ²e² ≤ ⅛; and since
e ↦ 4e²(2 − e)⁻² has the derivative 16e(2 − e)⁻³ ≥ 0 on [0, 2), 4e²(2 − e)⁻² ≤ 4/9. So
Λ_tf ≤ (9/8)(4/9 + 1/8) = (9/8)(41/72) = 41/64. At γ = e = 1/100: 1 + 2γ² = 5001/5000,
4e²(2 − e)⁻² = (4/10⁴)(100/199)² = 4/39601 and 8γ²e² = 8·10⁻⁸ = 1/12500000. As 4·12500000 + 39601 = 50039601 and
39601·12500000 = 495012500000, the sum is 50039601/495012500000, and the product with 5001/5000 is
250248044601/2475062500000000. Finally 2475062500000000·1.0111·10⁻⁴ = 24750625·10111 = 250253569375, which exceeds
250248044601. ∎

**Remark {#rem:tf-sign}** (Where the sign of γ_Υ enters.) The proof of [[prop:tf-gauge-explicit]] uses γ_Υ > 0 twice.
The threshold λ = γ_Υ(1 − e_Υ) of the model is positive, so that a kernel element decays at sctf faster than r̂^(−3/2)
and the boundary terms of [[lem:tf-damped-helmholtz]] vanish also at θ = 0 and θ = π, where the factor e^(iσ̂r̂) does not
decay. And the damping constants c = γ_Υ and c = γ_Υ(2 − e_Υ) of [[eq:tf-modes]] are positive. The coupling enters
only through Λ_tf, which vanishes at e_Υ = 0; there the system [[eq:tf-modes]] is triangular. For γ_Υ < 0 neither sign
holds, and [[lem:iii-d-7-1]] (b) rests on the perturbation from γ_Υ = 0.

### The linearised gauge-fixed operator at the transition face

**Lemma {#lem:tf-lin-reduction}** (The kernel at the transition face, reduced to the gauge potential operator.) Assume
(C1) and z = 4e_Υγ_Υ² ∈ (0, ½]. Let s ∈ ℤ and α_+ be given, and let the orders be admissible at once
([[lem:iii-f1-3-2]]) for (2L_b)^(·), for (□^Υ_b)^(·) at the given gauge parameters and at γ_Υ = 0, and for (2L_b)^(·)
with (γ_C, γ_Υ) replaced by (0, 0), whose model is □̄ on S²T*, componentwise in the Cartesian frame
([[sec:iii-f1-3]]). Let θ ∈ [0, π], σ̂ := e^(iθ) and β ∈ (0, ½), and let u_0 ∈ 𝒳(β) satisfy
N_tf((2L_b)^(·), σ̂)u_0 = 0 and (δ̄_(Ē_Υ)Ḡ)^(σ̂)u_0 = 0. Then u_0 = (δ̄*)^(σ̂)ω_0 for some ω_0 in the space 𝒳_(tf,θ)
of (□^Υ_b)^(·) at the weight ½ with N_tf((□^Υ_b)^(·), σ̂)ω_0 = 0.

*Proof.* *The decay of u_0 at ztf.* By [[prop:iii-f1-2-3]] (a) and (c), the indicial gap of L_b(0) that contains
(0, 1] is (0, β_+) with β_+ > 1. By [[thm:i-c-4-3]] (5), u_0 ∈ ρ_ztf^(−β′)C^∞_b near ztf for every β′ > 0, and so
u_0 ∈ H^∞_(b,−2β′) there ([[lem:i-c-2-2]] (f)).

*The equations.* N_tf((2L_b)^(·), σ̂) = (2L̄)^(σ̂) (the start of [[sec:iii-f1-3]]), and
2L̄ = 2D Ric + 2δ̄*_(Ē_C)δ̄_(Ē_Υ)Ḡ, D Ric the linearisation at ḡ. The operators are stationary, so their spectral
families compose. As (δ̄_(Ē_Υ)Ḡ)^(σ̂)u_0 = 0 and δ̄_(Ē_Υ) = δ̄ + Ē^Υ, where Ē^ΥḠ is a bundle map and equals its
spectral family,

    (D Ric)^(σ̂)u_0 = 0,     (δ̄Ḡ)^(σ̂)u_0 = −ξ_0,     ξ_0 := Ē^ΥḠ u_0.

As c̄_Υ = r⁻¹dt̄, Ē^ΥḠ = ρ̂B with B a bundle map homogeneous of degree 0.

*The flat gauge 1-form.* Let N_1 be the transition face operator at σ̂ of (□^Υ_b)^(·) at γ_Υ = 0. Its data at ρ = 0
are those of □̄ on 1-forms in the Cartesian frame, S_0 = 0, N(P⁽⁰⁾) = (−(ρ∂_ρ)² + 2ρ∂_ρ + Δ_𝕊)Id and H_0 = Id (proof of
[[lem:iii-d-7-1]] at γ_Υ = 0), so this family is tf-admissible with every weight in (0, 2) ([[prop:i-c-5-3]]), and by
[[cor:i-c-5-2]] (a) N_1 maps its space 𝒳_(tf,θ) at the weight ½, that is at q = 3/2, invertibly onto
𝒴_(tf,θ) = H_(sc,b)^(s−2,(𝗋+α_++1,−1/2)). ξ_0 lies in this space: near sctf, u_0 ∈ H_sc^(s,𝗋+α_+), which
multiplication by ρ̂B maps into H_sc^(s,𝗋+α_++1); near ztf, ξ_0 ∈ r̂^(−1−β′)C^∞_b ⊂ H^∞_(b,−1−2β′) for every β′ > 0,
which lies in H^(s−2)_(b,−5/2), the space of 𝒴_(tf,θ) there, once 2β′ < 3/2; in between, ξ_0 is smooth. Let
ω_0 := N_1⁻¹(−2ξ_0). On 1-forms of Minkowski space 2δ̄Ḡδ̄* = □̄ (proof of [[lem:iii-f1-2-1]]), so
N_1 = 2(δ̄Ḡ)^(σ̂)(δ̄*)^(σ̂), and (δ̄Ḡ)^(σ̂)(δ̄*)^(σ̂)ω_0 = −ξ_0.

*The tensor part vanishes.* Put h_0 := u_0 − (δ̄*)^(σ̂)ω_0. Then (δ̄Ḡ)^(σ̂)h_0 = −ξ_0 + ξ_0 = 0, and
(D Ric)^(σ̂)h_0 = −(D Ric δ̄*)^(σ̂)ω_0 = 0, as D Ric ∘ δ̄* = 0 on Minkowski space (proof of [[lem:iii-f1-2-1]]). On
symmetric 2-tensors of Minkowski space 2D Ric = □̄ − 2δ̄*δ̄Ḡ ([[eq:iii-f-1-2]] and the identity used there, the curvature
term being 0), so (□̄)^(σ̂)h_0 = 2(D Ric)^(σ̂)h_0 + 2(δ̄*)^(σ̂)(δ̄Ḡ)^(σ̂)h_0 = 0: h_0 lies in the kernel of the
transition face operator N_2 at σ̂ of (2L_b)^(·) with (γ_C, γ_Υ) replaced by (0, 0), whose model is □̄ on S²T*. On
stationary sections a Cartesian derivative acts as ∂_(x^i)|_(t_*), which lies in ρ𝒱_b and is homogeneous, plus
(dt_*)_μ∂_(t_*), and ∂_(t_*) acts as −iσ̂ in the spectral family; so (δ̄*)^(σ̂) = ρ̂B_1 + σ̂B_0 with
B_1 := ρ⁻¹(δ̄*)^(0) ∈ Diff¹_b and B_0 := −i dt_* ⊗_s ·, both homogeneous of degree 0. Hence, near ztf,
(δ̄*)^(σ̂)ω_0 ∈ r̂⁻¹H^(s−1)_(b,−1/2) = H^(s−1)_(b,−3/2), and u_0 ∈ H^∞_(b,−2β′) ⊂ H^(s−1)_(b,−3/2) once 2β′ < 3/2;
near sctf both lie in H_sc^(s−1,𝗋+α_+), as ρ̂B_1 ∈ Diff¹_sc and B_0 is bounded; in between both are in H^(s−1)_loc. So
h_0 ∈ H_(sc,b)^(s−1,(𝗋+α_+,1/2)), the space of N_2 at the regularity s − 1 and the weight 3/2 ∈ (0, 2), and as
N_2h_0 = 0, h_0 lies in its 𝒳_(tf,θ). By [[prop:i-c-5-3]] this family is tf-admissible with every
weight in (0, 2), and by [[thm:i-c-4-3]] (3) its kernel does not depend on the regularity. So h_0 = 0.

*The gauge potential operator.* So u_0 = (δ̄*)^(σ̂)ω_0. As □̄^Υ = □̄ + 2Ē^ΥḠδ̄* on 1-forms ([[sec:iii-d-2]]),

    N_tf((□^Υ_b)^(·), σ̂)ω_0 = N_1ω_0 + 2Ē^ΥḠ(δ̄*)^(σ̂)ω_0 = −2ξ_0 + 2Ē^ΥḠu_0 = 0.

ω_0 lies in H_(sc,b)^(s,(𝗋+α_+,3/2)), the orders are admissible for (□^Υ_b)^(·), and the weight ½ lies in its indicial
gap (0, ι^Υ_(s1,2)) ([[lem:iii-d-4-1]]). So ω_0 lies in the space 𝒳_(tf,θ) of (□^Υ_b)^(·) at the weight ½. ∎



**Lemma {#lem:iii-d-7-1}** (tf-admissibility; [Hin26, Lemma 6.8] in dimension 4 + 1.) (a) For e_Υ ∈ [0, ½],
γ_Υ ∈ [0, ¼], every γ_(Υ,H) and every b ∈ ℬ, the family σ ↦ (□^Υ_b)^(σ) is tf-admissible ([[def:i-c-5-1]]) with every
weight in the indicial gap (0, ι^Υ_(s1,2)) of [[lem:iii-d-4-1]] (with (0, 2) when e_Υγ_Υ² = 0). (b) There is ϵ > 0
such that the same holds for e_Υ ∈ [0, ϵ), |γ_Υ| < ϵ, every γ_(Υ,H) and every b ∈ ℬ.

*Proof.* The transition face operator N_tf(e^(iθ)) of [[sec:i-c-4]] is built from the data of the operator at ρ = 0
only: S_0, the normal operator N(P⁽⁰⁾) and H_0. By [[lem:iii-d-2-1]] (3) these are the model's, independent of b and
of the horizon modification; so it suffices to consider □̄^Υ. *At γ_Υ = 0.* The model is □̄, which in the Cartesian
frame has S_0 = 0, N(P⁽⁰⁾) = (−(ρ∂_ρ)² + 2ρ∂_ρ + Δ_𝕊) Id ([[lem:iii-d-2-1]] (3), [[prop:np-10-20]] (i)) and, with the
standard inner product, H_0 = Id: by [[prop:i-c-5-3]] it is tf-admissible with every weight in (0, 2).
*(a): γ_Υ > 0.* This is [[prop:tf-gauge-explicit]] (b): for e_Υ ∈ [0, ½] and γ_Υ ∈ (0, ¼], z = 4e_Υγ_Υ² ≤ ⅛ and
Λ_tf(γ_Υ, e_Υ) ≤ 41/64 < 1 ([[eq:tf-lambda]]). *(b): small |γ_Υ|.*
Fix the weight β = 1, which lies in the gap for all small parameters ([[lem:iii-d-4-1]]), q = 2 − β, and orders s, α_+,
𝗋_± as in [[thm:i-c-4-3]], admissible with margins at γ_Υ = 0; as S̄ = O(γ_Υ) ([[lem:iii-d-3-1]]) and the thresholds
of [[eq:i-a-1-5]] move continuously, they remain admissible for small parameters. The perturbation

    N^γ_tf − N^0_tf = −2ie^(iθ)ρ̂S̄ + γ_Υ ρ̂²M_E(ρ̂∂_ρ̂, ∂_x̂)

([Hin26, (6.18a)] with [[lem:iii-d-3-1]]) is bounded from the space H_(sc,b)^(s,(𝗋+α_+,q)) of 𝒳_(tf,θ) into that of
𝒴_(tf,θ) with norm O(|γ_Υ|), uniformly in θ: near the end ρ̂ → 0, ρ̂ · (order 0) gains one order of decay and
ρ̂² Diff_b¹ = ρ̂ Diff_sc¹ gains one order of decay for one sc-derivative; near ρ̂ → ∞ the weights q and q − 2 allow the
factors ρ̂ and ρ̂². So 𝒳_(tf,θ) is the same space for all small γ_Υ, and by [[cor:i-c-5-2]] (b) at γ_Υ = 0, uniformly
over the three sectors, ‖w‖ ≤ C‖N^0_tf w‖ ≤ C‖N^γ_tf w‖ + C′|γ_Υ|‖w‖; for C′|γ_Υ| ≤ ½ this gives injectivity of
N^γ_tf(e^(iθ)) for all θ ∈ [0, π], and the adjoint estimate [[eq:i-c-5-2]] gives that of N^γ_tf(1)^(*h) in the same
way. So the family of □̄^Υ is tf-admissible with weight 1, and by [[cor:i-c-5-2]] (c) with every weight in the gap.
The condition e_Υ ≥ 0 makes z ≥ 0, so that [[lem:iii-d-4-1]] describes the gap. ∎


**Proposition {#prop:iii-f1-3-3}** (tf-admissibility; [Hin26, Proposition 8.6] in dimension 4 + 1.) Assume (C1),
0 < e_Υ ≤ ½ and 0 < γ_Υ ≤ ¼ (so that z = 4e_Υγ_Υ² ∈ (0, ⅛]), or more generally (C1), 0 < e_Υ < 1, γ_Υ > 0, z ≤ ½
and Λ_tf(γ_Υ, e_Υ) < 1 ([[eq:tf-lambda]]). Then for every b near b_0, L_b^(·) is tf-admissible ([[def:i-c-5-1]]) with
every weight β ∈ (0, 1].

*Proof.* (i) of [[def:i-c-5-1]]: (0, 1] lies in an indicial gap, by [[prop:iii-f1-2-3]] (a), and the gap contains
(0, β_+) with β_+ > 1. As N_tf depends only on the model, b plays no role. Fix α_+, s ∈ ℤ large, and by
[[lem:iii-f1-3-2]] orders admissible at once for (2L_b)^(·), (□^C_b)^(·), (□^Υ_b)^(·) at the given gauge parameters and
at γ_Υ = 0, and the operators P̂_τ with parameters (τγ_C, τγ_Υ), uniformly for τ ∈ [0, 1]; by [[thm:i-c-4-3]] (3)
kernels, annihilators and indices do not depend on these choices or on q with 2 − q in the gap.

*(ii) The kernel.* Let θ ∈ [0, π], σ̂ := e^(iθ), β ∈ (0, ½) (by [[thm:i-c-4-3]] (3) this covers every weight in the
gap), and u_0 ∈ 𝒳(β) with N_tf((2L_b)^(·), σ̂)u_0 = 0.

*Step 1.* By [[thm:i-c-4-3]] (5), with the gap (0, β_+), u_0 ∈ ρ_ztf^(−β′)C^∞_b near ztf for every β′ > 0; and
(2L̄)^(σ̂)u_0 = 0 on ℝ⁴ ∖ 0 (the description above).

*Step 2: the gauge 1-form.* The linearised second Bianchi identity on Minkowski space, δ̄Ḡ D Ric = 0, gives
δ̄Ḡ(2L̄) = 2δ̄Ḡδ̄*_(Ē_C)δ̄_(Ē_Υ)Ḡ = □̄^C δ̄_(Ē_Υ)Ḡ; the operators are stationary, so their spectral families compose,
and η_0 := (δ̄_(Ē_Υ)Ḡ)^(σ̂)u_0 satisfies (□̄^C)^(σ̂)η_0 = (δ̄Ḡ)^(σ̂)(2L̄)^(σ̂)u_0 = 0, that is,
N_tf((□^C_b)^(·), σ̂)η_0 = 0.

*Step 3: η_0 ∈ 𝒳_(□^C)(β_C), β_C := 1 + 2β ∈ (1, 2).* (δ̄_(Ē_Υ)Ḡ)^(σ̂) = ρ̂A_1 + σ̂A_0 with
A_1 := ρ⁻¹(δ̄_(Ē_Υ))^(0)Ḡ ∈ Diff¹_b and A_0 a bundle map, both homogeneous of degree 0. Near ztf, ρ̂ = r̂⁻¹, so
η_0 ∈ ρ_ztf^(−1−β′)C^∞_b for every β′ > 0, hence η_0 ∈ H^∞_(b,−1−2β) there ([[lem:i-c-2-2]] (f)), which is the ztf part
of 𝒳(β_C). Near sctf, ρ̂A_1 ∈ Diff¹_sc and A_0 has order (0, 0), so η_0 ∈ H_sc^(s−1,𝗋+α_+) there, with the common
orders; in between η_0 is smooth. With N_tf η_0 = 0, η_0 ∈ 𝒳_(tf,θ) for (□^C_b)^(·) at the regularity s − 1 and the
weight β_C, which lies in the gap (−C_0, 2) of □^C_b (C1).

*Step 4.* By [[thm:iii-e-1-1]] (4), (□^C_b)^(·) is tf-admissible with the weight β_C ∈ [−C_0, 2), so η_0 = 0.

*Step 5: reduction to the gauge potential operator.* By Steps 1–4, u_0 ∈ 𝒳(β), N_tf((2L_b)^(·), σ̂)u_0 = 0 and
(δ̄_(Ē_Υ)Ḡ)^(σ̂)u_0 = η_0 = 0. By [[lem:tf-lin-reduction]], u_0 = (δ̄*)^(σ̂)ω_0 with ω_0 in the kernel of
N_tf((□^Υ_b)^(·), σ̂) on its space 𝒳_(tf,θ) at the weight ½. By [[prop:tf-gauge-explicit]] (a), whose hypotheses are
those of the statement, ω_0 = 0. So u_0 = 0, for every θ ∈ [0, π].

*(iii) The adjoint.* By [[thm:i-c-4-3]] (3) the annihilator of the range of
N_tf((2L_b)^(·), 1) : 𝒳(β) → 𝒴(β) is ker_(𝒳*) N_tf(1)^(*h); by (ii) the operator is injective, so it suffices that its
index is 0. Consider the family P̂_τ, τ ∈ [0, 1], at θ = 0 with the common orders. P̂_1 = (2L_b)^(·) and P̂_0 = □^(·) on
S²T*. 𝒳 does not depend on τ, and τ ↦ N_tf(P̂_τ, 1) is continuous in the norm of bounded maps 𝒳 → 𝒴: the differences
are −2iρ̂ times a bundle map plus ρ̂² times an operator in Diff¹_b, homogeneous of degree 0 and polynomial in τ, which
are bounded from the space of 𝒳 into that of 𝒴 as in the proof of [[lem:iii-d-7-1]]. Let I_τ be the indicial family
of P̂_τ(0), apply [[lem:iii-f1-2-4]] with X := 2 and 𝒯 = [0, 1], and for a β″ with |β″ − β| < 1 that is not the
real part of a root of I_τ, put

    G(τ) := ind_τ(β″) − Σ_π (n_π(τ, β″) − dim W_π),

n_π(τ, β″) the number of roots of I_τ on W_π with real part < β″, with multiplicity. The sum is finite: for d(π) ≥ d_0
no root on W_π has |Re ι| ≤ 2 for any τ, so by continuity n_π(τ, β″) is its value at τ = 0, where the roots on W_π are
those of □̄, dim W_π of them ≤ 0 and dim W_π of them ≥ 2 ([[lem:iii-a1-2-3]]: −d and d + 2), so the term is 0. G does
not depend on β″: by [[lem:iii-f1-3-1]] (through intermediate weights, finitely many roots lying between),
ind_τ(β_2) − ind_τ(β_1) is the number of roots with real part in (β_1, β_2), which is the change of the sum. G is
locally constant: near τ_0 choose β″ that no root of the finitely many components meeting the strip has as real part
for τ near τ_0 (the roots move continuously); then ind_τ(β″) is locally constant (a norm-continuous family of Fredholm
operators on fixed spaces) and so is the sum. So G(1) = G(0). At τ = 0 and β″ = β, ind = 0 (□^(0) is invertible,
[[prop:i-c-5-3]] and [[cor:i-c-5-2]] (a)) and the sum is 0 (the roots of □̄ split evenly about (0, 2)). At τ = 1 and
β″ = β the sum is 0 by [[prop:iii-f1-2-3]] (b) on every W_π (no root has real part in (0, 1], so n_π(1, β) counts the
roots with real part ≤ 0, dim W_π of them). Hence ind_1(β) = 0. ∎


**u3.** e_Υ ∈ (0, min(ε_1, ½)], with ε_1 of [[prop:iii-d1-4-1]]. With row u4 this gives the tf-admissibility of
[[lem:iii-d-7-1]] (a) and of [[prop:iii-f1-3-3]], whose conditions e_Υ ≤ ½ and γ_Υ ≤ ¼ are explicit
([[prop:tf-gauge-explicit]], [[lem:tf-lin-reduction]]). Threshold: ε_1 on u2.

**u4.** 0 < γ_Υ < min(ε_1, 3/8, ½s_C, ¼) ([[prop:iii-d1-4-1]], [[sec:iii-g2-1]], [[eq:iii-c-1-1]],
[[eq:iii-i9-1-1]]). With e_Υ ≤ ½ this gives z_Υ ≤ ⅛ and Λ_tf(γ_Υ, e_Υ) ≤ 41/64 ([[eq:tf-lambda]]). Threshold: ε_1 on
u2–u3.


(2) The gauge. ε_0 of [[prop:iii-d1-4-1]] is uniform. Choose γ_(Υ,H) ∈ (0, ε_0]; this fixes ε_1 and ℬ(γ_(Υ,H)).
Choose e_Υ ∈ (0, min(ε_1, ½)]. 𝖹_exc is fixed by step (1). Choose γ_Υ in the interval of row u4 with
4e_Υγ_Υ² ∉ 𝖹_exc. This is possible because the interval is nonempty and open, while {γ > 0 : 4e_Υγ² ∈ 𝖹_exc} is
countable. Then z_Υ ∈ (0, ⅛], as γ_Υ < ¼ and e_Υ ≤ ½, so that [[lem:iii-d-7-1]] (a) and [[prop:iii-f1-3-3]] hold
([[prop:tf-gauge-explicit]], [[lem:tf-lin-reduction]]). [[prop:iii-d-6-3]] (the invertibility of the spectral family

The proof of [[thm:vi-c-2-1]] stands: its sentence on step (2) concerns ε_0, ε_1 and ℬ(γ_(Υ,H)), which are unchanged.


**Remark {#rem:ec-point-outside}** (The computational point and the proved set.) [[thm:settling]] takes h in the set 𝖧
of [[eq:iv4-0-1]], whose supremum h_* = min(10⁻⁶, h_0, h_tf) is at most 10⁻⁶; so h = 10⁻⁶ is not in 𝖧
([[rem:s14-eps-ind-scope]]). Of the conditions that [[thm:vi-c-2-1]] places on γ_Υ and e_Υ, the tf-admissibility of
[[lem:iii-d-7-1]] and [[prop:iii-f1-3-3]] holds for every e_Υ ∈ (0, ½] and γ_Υ ∈ (0, ¼] and every h ∈ 𝖧
([[prop:tf-gauge-explicit]], [[lem:tf-lin-reduction]]; at (γ_Υ, e_Υ) = (1/100, 1/100) the factor of [[eq:tf-lambda]] is
below 1.0111·10⁻⁴), and the caps 3/8, ½s_C and ¼ of row u4 of [[sec:vi-c-1]] hold there. The threshold ε_1 of
[[prop:iii-d1-4-1]] depends on a horizon parameter γ_(Υ,H) ∈ (0, ε_0], which [[def:ec-point]] does not fix; ε_0 and ε_1
are proved to exist, their values are not determined, and whether e_Υ = γ_Υ = 1/100 lies below ε_1 for some such
γ_(Υ,H) is not decided. The exclusion z_Υ ∉ 𝖹_exc of row u5 is a separate condition. So the computational point is a
point at which the formulas of the proof can be evaluated, not one at which the hypotheses of [[thm:settling]] are shown
to hold. Every number of this chapter that depends on the point is stated at it. For h ∈ 𝖧 the theorems use only
0 < ε_ind(h) ≤ δ_50 ([[prop:np-10-52]] (iii)), and the lower bound of [[thm:loss-d]] uses besides only
ε_Υ < 1.46214·10⁻¹⁰, which holds at every h, ε_Υ being fixed by (γ_Υ, e_Υ) ([[lem:ec-gauge-gap]], [[prop:ec-rounds]]).


positive by the proof of [[thm:settling]]. Explicit values stop first upstream of every constant: the proof fixes the
gauge and damping parameters only below thresholds whose existence it proves ([[thm:vi-c-2-1]]; the conditions of
tf-admissibility on the gauge are explicit, [[prop:tf-gauge-explicit]]), and the cut-offs and orders of its function
spaces only up to admissibility, so explicit constants need those choices made with numbers, which


Explicit values stop upstream of every constant of [[thm:settling]]: the proof fixes the gauge and damping parameters
only below thresholds whose existence it proves (the conditions of tf-admissibility on the gauge are explicit: e_Υ ≤ ½
and γ_Υ ≤ ¼ suffice, [[prop:tf-gauge-explicit]]), and the cut-offs and orders of its function spaces only up to
