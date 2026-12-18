# RR37: findings

## Header

- **Unit:** RR37, Ch 47, `chapters/66-harmonic-rate.md`, lines 1–1165. The UNITS.tsv row gives 1–1166, but the file has
  1165 lines (`wc -l`). md5 `56d081d38fec2ab7d4cc927bf57b85b0`. The file was read in full, and its md5 was the same at
  the start and at the end.
- **Other files read for cited statements.** For files read only through grep hits, the ranges are the hits.

  | File | md5 | Lines read |
  |---|---|---|
  | `chapters/65-harmonic-structure.md` | `d12c0fb06c1336a1f6df356dac138c75` | 29–1200 |
  | `chapters/64-rw-gauge.md` | `b113d33a2184cdc02c12231bb1ed0ec8` | 29–64, 283–330 |
  | `chapters/38-s19-forward-cone.md` | `98731dd841f9f16ad443bba00224aa8c` | 1505–1700 |
  | `chapters/39-s20-boost.md` | `88a5dd79d57c49dc11cd5a6132b57029` | 161–420 |
  | `chapters/29-s10-nash-moser.md` | `d032171d882683f9e46c0377c0d1adf0` | 495–520, 628–680, 790–830, 880–935 |
  | `chapters/32-s13-gauge-potential.md` | `b45d98ea75680b7a1b484a9bf4fabf87` | 590–640, 1004–1100 |
  | `chapters/30-s11-myers-perry.md` | `e3d05d7617c4551d2d517d571febb6bf` | 825–915 |
  | `chapters/28-s09-forward.md` | `745e5d3b1ba705eb2fbbaf8b89d56265` | 875–935 |
  | `chapters/26-s07-energy.md` | `2a1fb9ba24ca49141801283b0550ea60` | 770–790 |
  | `chapters/24-s05-dynamics.md` | `abecb1c6d11d31d3ab4355fc1457ef14` | 945–955 (statement of lem:ii-c-3-2) |
  | `chapters/46-s27-nonlinear.md` | `35edc8bbf16111bb0d3603cd38e71582` | 48–102, grep hits 1763–1968 |
  | `chapters/48-s29-linear-stability.md` | `30847a4051dcab40bbab19854b30d8bb` | 45–60 |
  | `STYLE.md` | `991a0b238a9ae05b937fe81a2a2d67a4` | whole |

- **Start:** Fri Dec 18 06:53:48 UTC 2026. **End:** Fri Dec 18 07:21:18 UTC 2026.
- **Checked by computation.** Every script in `checks/` runs as it stands. Tools: Python 3.13.18, sympy 1.14.0 (exact
  symbolic), and `fractions` (exact rationals). numpy and scipy were not used.
  - `checks/check_far_field.py` (sympy, on the full 5-dimensional Tangherlini metric with explicit S³ coordinates):
    - The T-chart: g = −f dT² − 2dTdr, W* = r⁻²dT + dr/(r(r − r_h)), and dψ = dT + 𝔭dr.
    - d δ + δ d equals −∇^α∇_α on spherically symmetric 1-forms.
    - The formulas for φ = δY, q, (□Y)_T and (□Y)_r.
    - φ and q of u_ex.
    - **eq:hr-far, both components, identically in χ(T) and 𝔞(T, r)**, and the leading χ_on′ coefficients −2m₀r⁻⁵
      and −3r_hr⁻⁴.
    - lem:hr-charges, both formulas. Also Q[W*] = 4π², Q[(∂_v)^♭] = 4π²m₀, and dψ = m₀W* − (∂_v)^♭.
    - Γ^v_vr = 0 and Γ^r_vr = −f′/2.
    - (ℒ_{W*}g)_vr = −2r⁻³ − f′/(r(r + r_h)), with the value **−7/24 r_h⁻³ at r = 2r_h**.
  - `checks/check_flat_kernel.py` (sympy):
    - The flat field a_0 solves the radial wave equation. b_0 = −s^(−3/2) and its derivatives.
    - The operator P in (w, r), g(0, r) = 2^(−1/2)r^(−3/2), 𝔟 = O(w^(1/2)), and Pa_0 = ∂_w𝔟 − (∂_r² + (3/r)∂_r)a_0.
    - eq:hr-kernel.
    - 𝔨_0 = ½ϱ⁻² − ϱ⁻³ + (15/8)ϱ⁻⁴ + O(ϱ⁻⁵), and c_0 = 1.
    - The three derivative formulas D_m𝔨 = r^(−d_m)𝔨_m(ϱ). The exponents (a_m) = (−3/2, −1/2, −1/2) and
      (b_m) = (3, 3, 4).
    - The leading powers p_m = 3, 3, 2 of every coefficient of eq:hr-far. The corner orders are 6, 9/2 and 3.
    - 𝔨 = ½w⁻² − rw⁻³ + O(w⁻⁴), ∂_w𝔨 = −w⁻³ + O(w⁻⁴) and ∂_r𝔨 = −w⁻³ + O(w⁻⁴).
    - a_0 = r⁻² + ½t⁻² + O(t⁻⁴), and the Green constant (4π²)⁻¹.
  - `checks/check_radial_systems.py` (sympy, 5-dimensional):
    - **eq:gd-r8-1, all three components, at l = 1, 2, 3** (zonal harmonics), together with the formula for δω.
    - The l = 0 system.
    - **The vector-type formula P̂(0)(ϖY) = −r⁻²[r(rfϖ′)′ − Λ_lϖ]Y** for a generic axial co-closed Y. The Killing
      eigenvalue is 4 = (l + 1)² at l = 1.
    - **The indicial roots** at m₀ = 0, from the factorised determinant −(s − l)(s − l + 1)(s − l − 1)(s + l + 1)
      (s + l + 2)(s + l + 3). These give the scalar roots {−l − 1, −l, 1 − l, l + 1, l + 2, l + 3} for l ≥ 1,
      {−1, 0, 2, 3} at l = 0, and the vector roots {−l, l + 2}.
  - `checks/check_fhat2.py` (sympy, noncommuting symbols): the three remainder identities
    P̃(σ)(χ_zf(…), …) = (f̂ − f̂_2, 0), in thm:gd-r6-4, thm:gd-r7-1 and thm:gd-r8-10, from the relations the text states.
    A negative control (one sign flipped) fails, as it should.
  - `checks/check_parameters.py` (exact rationals, 20,000 random admissible inputs per chain): every inequality stated
    in the parameter choices of cor:gd-r5-3, cor:gd-r7-6, cor:gd-r8-11, thm:gd-r6-4 (Steps 2–3.3 and the density step),
    thm:gd-r7-1 (Steps 2–3.4) and thm:gd-r8-10 (the density step).
- **Checked by reading against the cited statements, hypotheses included:**
  - prop:ii-g1-3-3 (1), prop:ii-g1-3-5 (1), def:ii-g1-2-1, def:ii-g1-2-7, prop:ii-g1-2-8.
  - lem:iii-i2-3-1, lem:iii-i2-4-1/2/3, lem:iii-i3-1-1/2/3, prop:iii-i3-2-1.
  - lem:iii-d1-2-1 and the (G) interval (0, 2) of sec:iii-d1-1.
  - prop:gd-r2-3, thm:gd-r2-4 and thm:gd-r2-5 (the window α + 2 ∈ (0, 1), the χ^H_K kernel supports).
  - prop:np-10-16 (V_1 > 0 for Λ ≥ 2, V_2 > 0 for κ ≥ 3), cor:ii-f1-1-2, prop:ii-e-3-4.
  - lem:ii-c-3-2 (b) (C′ ∈ (0, 1), so T̂ = 2/C_♭ > 2), sec:viii-0, sec:iii-k-0 (min Re ℰ_0 > 3/2 + 2γ_Υ, ℓ_0 > 3,
    0 < γ_Υ < ¼).
  - eq:iii-b-3-6, lem:iii-b-3-7, sec:iii-b-4, lem:gd-1-4, eq:np-10-2, and the cited Ch 46 results.
  - Every [[label]] in the unit resolves to exactly one definition, and every label the unit defines is defined only
    once. Every line has at most 121 characters.

## Counts by grade

| M | m | n |
|---|---|---|
| 0 | 0 | 2 |

## Findings

### RR37-n1 (n): the roots of the scalar type at degree 0

- **Where:** `chapters/66-harmonic-rate.md:791–792`.
- **Text:** "(b) (*The roots.*) In the Cartesian frame the indicial roots of the scalar type of degree l are
  {−l − 1, −l, 1 − l, l + 1, l + 2, l + 3}, and those of the vector type of degree l are {−l, l + 2}."
- **What is wrong:** Scalar types are defined for every l ≥ 0 (line 696, "S ∈ 𝒮_l, l ≥ 0"). At l = 0 there is no dS
  component, so the system has two components, not three. The stated set then contains 1, twice, but 1 is not a root
  of degree 0. The degree-0 roots are {−1, 0, 2, 3}. The proof gives this list (line 817, "those of type s0 are −1, 0,
  2, 3"), and so does (c) (line 824), which also lists the gaps (−1, 0), (0, 2) and (2, 3) on all 1-forms (line 798).
  Read at l = 0, statement (b) would contradict them.
- **Evidence:** `checks/check_radial_systems.py`.
  - At m₀ = 0 the three-component determinant factorises with the roots −s ∈ {−l − 1, −l, 1 − l, l + 1, l + 2, l + 3}.
  - The two-component system of degree 0 has the roots {−1, 0, 2, 3}.
  - The general list at l = 0 reads {−1, 0, 1, 1, 2, 3}.
- **Effect:** No conclusion changes. (c) uses only l ≥ 2, and it lists degree 0 separately.
- **Repair:** In patches.json:
  - old: "…indicial roots of the scalar type of degree l are {…}, and those of the vector type of degree l are {−l, l + 2}."
  - new: "…of degree l ≥ 1 are {…}, those of degree 0 are {−1, 0, 2, 3}, and those of the vector type of degree l are
    {−l, l + 2}."

### RR37-n2 (n): "At m₀ = 0 it is a dt" depends on how 𝔥 is chosen

- **Where:** `chapters/66-harmonic-rate.md:346`, in lem:gd-r7-2 (a). The proof repeats the point at line 386 ("At
  m₀ = 0, r_h = 0, v = t + r and T = t − r").
- **Text:** "(a) u_ex is smooth on {r ≥ r_♭}, spherically symmetric, and vanishes on {T < T_2}. At m₀ = 0 it is a dt, with
  a(T, r) := χ_on(T)r⁻² + 𝔞(T, r) = ∫χ_on′(s)a_0(t − s, r) ds".
- **What is wrong:** T := v + 𝔥(r), where 𝔥 is only required to equal −2r on r ≤ R_T and −2r_* on r ≥ 2R_T. Between
  R_T and 2R_T, 𝔥 is any smooth interpolation. At m₀ = 0, r_* = r, so T = t − r, and with it the identification
  u_ex = a dt with the flat field, holds only for the choice 𝔥 = −2r on [R_T, 2R_T]. For any other interpolation,
  T ≠ t − r on that band.
- **Effect:** No conclusion changes. The clause at m₀ = 0 is orientation only, and nothing uses it.
- **Repair:** In patches.json:
  - old: "At m₀ = 0 it is a dt, with"
  - new: "At m₀ = 0, with 𝔥 := −2r, it is a dt, with"
  - The two affected lines are reflowed.

## Hardest steps checked and found right

1. **eq:hr-far.** Both components were checked identically in χ_on and 𝔞. The decomposition f_ex = (Pa)dψ + R_T dT +
   R_r dr, with every remainder term carrying m₀ or r_h, was verified symbolically on the full metric. Together with
   eq:hr-flat (the integration by parts against 𝔟 = O(w^(1/2))), this gives f_ex = R_T dT + R_r dr far out.
2. **The order count of f_ex.** p_m + d_m = 6, p_m + d_m + a_m ≥ 9/2 and b_m ≥ 3. The (k − 2)(k − 3) cancellation
   that makes b_3 = 4 also holds. So f_ex lies in eq:gd-r7-1 for α_K < 3, γ_+ < 3 and w_I < 4, and in eq:gd-r6-1.
3. **The charge of u_ex.** lem:hr-charges gives Q[u_ex] = 4π² + O(t_*^(−3)), and hence total charge 4π². With
   𝔞 = ½T⁻² + O(T⁻³) this gives the exact coefficient (c_0/2)t_*^(−2)dψ in thm:gd-r7-3 and cor:gd-r7-4.
4. **thm:gd-r7-1 past the window.** Step 3.1′ inverts P̂(0) at the b-weight γ_+ − 1 ∈ (1, 2) without the column,
   inside the gap (0, 2) where the range is ker ℓ. Step 3.1″ applies P̃(0) at the weight γ_+ − 2 ∈ (0, 1), where the
   column f̂_*(0) ∈ 𝒜³ lies in 𝒴_0 since γ_+ < 3. The f̂_2 identity holds, and every term lies in its stated space under
   ϵ ≤ ϵ_1/3 < (3 − γ_+)/3. The two Taylor terms meet prop:ii-g1-3-5 (1) (v_1 = ⟨x⟩⁻¹û_1 ∈ H^(γ_+−1)). The polynomial
   part b_1σ of degree 1 < α_K − 1 gives ∫B = 0.
5. **The thm:gd-r6-4 singular part.** lem:iii-i2-3-1 is applied with β_K = β_ι − β_I, which the lemma allows ("≤").
   The (0, 0)-coefficient at K⁺ is c_0W*, and ∫B = c_0.
6. **c = c_∞.** The value (ℒ_{W*}g)_vr(2r_h) = −7/24 r_h⁻³ ≠ 0 was computed, and t_* − v is constant along r = 2r_h.
7. **lem:gd-r8-3 (a).** All three scalar equations and the vector equation were verified at l = 1, 2, 3 on the
   5-dimensional metric. The indicial roots and the gap (−1, 3) for l ≥ 2 follow.
8. **lem:gd-r8-4 and prop:gd-r8-5/6.**
   - The growth branches r^l, r^(l+1) and r^(l+2) are excluded at every β ∈ (−1, 0) for l ≥ 2.
   - The density argument for the cokernel at α + 2 ∈ (−1, 0) holds.
   - In (iii), q = 2 − β < 3 ≤ 2 + ℓ.
9. **The inside-horizon causality bound** in cor:gd-r7-4: X^r ≤ −½|f|X^v, so the increase of v is at most
   2(r_1 − r_♭)/|f(r_1)|.
10. **cor:gd-r7-7.**
    - The data orders (Y_0 below q − 1 with Killing multiple ζ_∞; W**_H = −dt/|x| + d|x|/(4|x|) + O(|x|⁻² log|x|)).
    - The splitting Z′_0 = ṁZ^(V) + Z_c + c″(∂_t)^♭, whose constant c is consistent with the Killing multiple c″.
    - ṁ = 0 for compactly supported data.
11. **The closing remark.** t_* − t = −ψ(|x|) and t_* − v are bounded on {r_♭ < r ≤ R′}, where t is the global time
    of sec:iii-b-3, so the rates transfer to v and t.

Lines not reached: none.
