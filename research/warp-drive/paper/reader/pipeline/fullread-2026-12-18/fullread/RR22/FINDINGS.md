# RR22 — Chapter 26 (ι⁺-normal operator and formal solutions at K⁺)

- Unit: RR22, Ch 26.
- File: chapters/35-s16-iota-plus.md, md5 bfd248965b938c68023768592a952d6c, lines 1–1809 (the whole file; UNITS.tsv
  says 1–1810, the file has 1809 lines). Read in full.
- Start: Fri Dec 18 06:30:02 UTC 2026. End: Fri Dec 18 06:55:13 UTC 2026.
- Cited statements read and held against their use: ch:s01 (eq:i-a-4-1, lem:i-a-4-1, prop:i-a-4-2, lem:i-a-6-1,
  prop:i-a-6-3, prop:i-a-6-4, cor:i-a-6-5), ch:s02 (lem:i-b-5-1 with eq:i-b-5-2, prop:i-b-5-2), ch:s13
  (lem:iii-d-4-1, prop:np-10-30, prop:iii-d3-3-1), ch:s15 (lem:iii-f-2-1, lem:iii-f-3-1, prop:iii-f1-2-3), ch:s17
  (eq:iii-g3-0-1), ch:s20–s22 (the ℓ_K(ϰ_0) choices quoted at the window), ch:s21 (eq:iii-i9-1-1, δ_♯). Every [[label]]
  in the chapter resolves to an anchor.

## What was checked by computation

All in checks/ (run with python3; sympy 1.14.0, exact rational arithmetic with fractions; no numerics needed).

- checks/symbols.py (output checks/symbols.out), sympy, exact:
  - lem:iii-g-1-2 (g): ĝ in (T, v), det −1, the inverse, the symbol σ² + 2(v + 1)σξ + v(v + 2)ξ² + |η|².
  - rem:iii-g-1-scalar: ρ^(−2−ϰ)□ρ^ϰ = N_sf(ϰ) with S̄ = 0 and L̃(0)(x) = −x² + 2x + Δ, as an operator identity on
    functions of (t_*, r) with an arbitrary profile.
  - lem:iii-g-2-1 (b): 𝖧v, 𝖧ρ_∞, 𝖧|η̂|², the formula for 𝖧q̃ and 𝖧q̃ ≥ 2q̃ on |v| ≤ ½, for both signs.
  - lem:iii-g-2-2: the m|dv|-adjoint of the (v, ∂_v)-part of D (computed directly, not only by the coefficient
    formula); the thresholds s < 2 − δ − Re ϰ and s_0 > δ − 1 + Re ϰ.
  - lem:iii-g-4-1 (a)–(e): p_z, Re/Im p_z, H_pξ̃ = 2(v + 1)(|η|² − p), the Σ_− root and its limit (1 + L²)/2,
    H_pv on Σ_−, the turning-point value H_p²v = −4(v + 1)/(v(v + 2)), H_pv = ±2 on the two rays, G_(ι,1) = v²p,
    ξ̃ = (1 + 2R)ξ_cħ, and 𝖧ξ̃ = −2(1 + R)ξ_cħ(ξ̃ + 2) on {G_(ι,1) = 0}.
  - lem:iii-g-4-3: 𝒯 = 4(2 + Re_𝔥S̄ − Re ϰ − s) from eq:i-b-5-2 with the stated ς, ε_♭, β_ϱ, for P and P^(*𝔥);
    the symbol of −2iz(h∂_v).
  - lem:iii-g2-2-1 (a), (b): the tower identity and eq:iii-g2-2-2 for a model operator with stationary
    coefficients, k ≤ 4, generic a(t_*).
  - lem:iii-g2-2-4 (b): the exponents R^(−μ+j), R^(k−1−μ), and R^(k−2) (s1), R^(k−1) (v1).
  - thm:iii-g2-4-2: a_s1″ = a_v1′ = t_*^(−ϰ−1), also with −log t_* at ϰ = 1.
  - lem:iii-g1-4-3: vδ^(i) = −iδ^(i−1); the Mellin rule ℳ(χv^z) = −(ζ − z)⁻¹ + entire (spot value).
  - The counterexamples for m1 (below) and n1.
- checks/table.py (output checks/table.out), exact rationals: the ranges of the class roots in rows (8)–(11) of
  def:iii-g2-table-1-1; m_0 of rows (2), (5), (6), (8)–(11) against the ranges K of prop:np-10-30 (iv); m_0 of rows
  (1), (3), (4) against prop:iii-d3-3-1 (1)–(3) (read, k ≤ 3, 4, 3); k_μ ≥ 2 + μ and k_μ ≤ m_0 in every row;
  −μ + k_μ − 1 ≥ 1; the window arithmetic 4 + ε_K − ϰ_♯ < 3.
- checks/make_patches.py writes patches.json and checks that every old string occurs once and every new line has at
  most 120 characters; the coordinator's checker reports 8 patches, 0 bad.

## Counts

M: 0. m: 1. n: 4.

## Findings

### RR22-m1 (m) — 35-s16-iota-plus.md:750–751, 767, 776, 784–792 (lem:iii-g-4-2)

Text (statement): "ψ a smooth compactly supported function on the finite-frequency semiclassical phase space over sf
(including the faces of [[ch:s08]] over R = 0), with 0 ≤ ψ ≤ 1, equal to 1 on a neighbourhood of
𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)), which is compact". Proof: "Over {v ≤ 0}, f_1 ≠ 0 excludes Σ_+ (there a ≤ 0, so
ξ̃ ≥ 0), and on Σ_− with L ≤ 2L_0, [[lem:iii-g-4-1]] (c) bounds t."; "𝒞′ := Σ ∩ supp f_1′(ξ̃) ∩ supp f_2(|η|²), a
compact set: over {v < 4} by [[lem:iii-g-4-1]] (b)".

What is wrong. sf = ℝ_v × 𝕊³ (line 88), and Σ = {p = 0} over all of it. 𝒞 is not compact, so no compactly supported
ψ equal to 1 near 𝒞 exists, and 𝖻 is not defined as written:
- on Σ_− with |η| = L fixed, as v ↓ −2 the root t = [−w + (1 + L²(1 − w²))^(1/2)]/(1 − w²) (w = v + 1) tends to ∞
  while ξ̃ → −2, so f_1(ξ̃) = 1 and f_2 ≠ 0 there;
- the incoming ray {η = 0, ξ = −1/(v + 2)} lies in Σ with ξ̃ = −2 for every v ≠ −2; over v < −2 it has ξ > 0, so it
  lies in Σ_+, and the proof's "Over {v ≤ 0}, f_1 ≠ 0 excludes Σ_+" is false there (on Σ, ξ̃ + 2 = −v((v + 2)ξ + 1),
  and over v < −2 the points with a < 0 ≤ b have ξ̃ ∈ [−2, 0));
- lem:iii-g-4-1 (c), which the proof cites to bound t on Σ_−, covers only {−1 − δ_1 ≤ v ≤ 0}, and (b), cited for
  H_pξ̃ > 0 on 𝒞′, holds only over {v > −1}: over {v < −1}, H_pξ̃ = 2(v + 1)|η|² < 0.
Evidence: checks/symbols.py, lines marked "m1".

Why it is m and not M. Nothing outside {v > −½} is used: 𝖻 = b_in over {v ≤ −¼} whatever Φ is (g = 1 there), the
spaces are supported at v = −1, and every monotonicity claim of the lemma over {v ≤ −¼} holds because 𝖻 is constant
there. Restricting 𝒞, 𝒞′ and the sets in the proof to {v ≥ −½} makes the statement and proof correct as they stand
(over [−½, 0] the proof's facts hold: Σ_+ has a ≤ 0 by lem:iii-g-4-1 (c), Σ_− has t bounded by (c), and (b) gives
strict increase of ξ̃ off η = 0).

Repair (patches RR22-m1a to RR22-m1d):
- statement: "𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)), which is compact" → "𝒞 := Σ ∩ supp(f_1(ξ̃)f_2(|η|²)) ∩ {v ≥ −½},
  which is compact" (lines reflowed);
- compactness: "Over {v ≤ 0}, f_1 ≠ 0 excludes Σ_+" → "Over {−½ ≤ v ≤ 0}, f_1 ≠ 0 excludes Σ_+";
- the factor g: "Σ_+ ∩ {v ≤ 0}" → "Σ_+ ∩ {−½ ≤ v ≤ 0}", adding "and over {v < −½}, 𝖻 = b_in";
- monotonicity of Φ: open with "Only Σ over {v > −½} matters, as 𝖻 = b_in over {v ≤ −¼}", and intersect 𝒞′, the
  compact set and the neighbourhoods of Σ with {v ≥ −½} (resp. {v > −½}).

### RR22-n1 (n) — 35-s16-iota-plus.md:262 (lem:iii-g-2-1 (c), proof)

Text: "Forward, 𝖧v ≤ −c(v_0) < 0 on {v ≤ v_0}, v_0 < 0, so v reaches every value in (−2, v_0)."
What is wrong: on Σ_0 over (−2, 0), 𝖧v = 2v(v + 2) → 0 as v → −2, so there is no uniform negative bound on
{−2 < v ≤ v_0}. The conclusion is right: the bound holds on {v_1 ≤ v ≤ v_0} for each v_1 > −2, which is all the
argument uses. Evidence: checks/symbols.py ("n1").
Repair (patch RR22-n1): "𝖧v ≤ −c(v_0) < 0 on {v ≤ v_0}, v_0 < 0" → "𝖧v ≤ −c(v_1, v_0) < 0 on
{v_1 ≤ v ≤ v_0}, −2 < v_1 < v_0 < 0".

### RR22-n2 (n) — 35-s16-iota-plus.md:1273–1274 (thm:iii-g1-3-1, Step 3 (c))

Text: "Choose r ∈ (0, ½) smaller than the distance from ν_0 to 3/2 + σ_S + ℕ_0, and let |ν − ν_0| < r/2."
What is wrong: h(ν) = N_ι⁺(ν)⁻¹f and the joint holomorphy of (a)–(b) are available only on a disc disjoint from 𝒫; r is
restricted only by 3/2 + σ_S + ℕ_0, so the disc |ν − ν_0| < r/2 may contain a pole of N_sf(·)⁻¹. Λ_0, defined two
paragraphs earlier, is the set that has to be avoided. No conclusion changes (shrink r).
Repair (patch RR22-n2): "smaller than the distance from ν_0 to 3/2 + σ_S + ℕ_0" → "smaller than the distance from
ν_0 to Λ_0".

### RR22-n3 (n) — 35-s16-iota-plus.md:1547–1548 against 1559–1560 (sec:iii-g2-2-2, lem:iii-g2-2-2)

Text: "with ρ^(μ−i)-leading terms h̄̆^i, homogeneous of degree μ − i" (also "of degree −1" at 1550–1551, "degree 1 − k"
at 1587) and, eleven lines later, "Under the dilations (t_*, x) ↦ (st_*, sx), t_*^(k−i)h̆^i has leading degree k − μ
for every i".
What is wrong: two opposite conventions for "degree" in adjacent statements. At 1547 the degree is the exponent of ρ;
in the proof at 1559 it is the weight under the dilations acting on coefficients, for which ρ^(μ−i) has degree i − μ.
Read with the first convention, t_*^(k−i)h̆^i would have degree k + μ − 2i, not k − μ, and the proof's count looks
wrong; with the second it is right (checked: k − μ generically, k − 1 / k − 3 for s1, k / k − 3 for v1).
Repair (patch RR22-n3): state the convention where the second one is used: "*Proof.* Under the dilations
(t_*, x) ↦ (st_*, sx), acting on coefficients, a term t_*^jρ^aφ(ω) has degree j − a (the opposite sign to the degree
μ − i in ρ used above), so t_*^(k−i)h̆^i has leading degree k − μ for every i".

### RR22-n4 (n) — 35-s16-iota-plus.md:709 (lem:iii-g-4-1 (d), proof)

Text: "(the branch near t = 1/(v + 2) lies over v < 0 backwards, by the sign of H_pv there, and is the incoming part)".
What is wrong: for L > 0 the lower branch of Σ_− at v ↓ 0 is at t → (1 + L²)/2 (the root computed in (c)), not near
1/(v + 2) → ½, which is only the lower bound of Σ_− over v > 0 and is attained only on the ray (L = 0). The argument
(this branch crosses v = 0 with H_pv > 0, so it is the part the curve came from) is unaffected. Evidence:
checks/symbols.py (the limit (1 + L²)/2).
Repair (patch RR22-n4): "the branch near t = 1/(v + 2)" → "the branch through t = (1 + L²)/2 at v = 0" (lines
reflowed).

## Hardest steps checked and found right

- lem:iii-g-2-2: the subprincipal symbol at the light cone (the m|dv|-adjoint cancellation, −ξ(A + A^(*𝔥))), and the
  use of prop:i-a-4-2 (2) for N_𝔐^(*𝔥) to get the below-threshold estimate for N_𝔐 at s < 2 − δ − sup Re ϰ; it
  agrees with the indicial count from vN_sf(ϰ) and v_+^w ∈ H^(Re w + ½ − ε).
- lem:iii-g-2-3: the slab estimates, with the support conventions of ch:s01 ((•,−) supported at r = b) reversed by
  r = −v, prop:i-a-6-4 (i) for eq:iii-g-2-4 and (ii) for eq:iii-g-2-5.
- lem:iii-g-4-3: the threshold 𝒯 of lem:i-b-5-1 for P (sink, with control) and for P^(*𝔥) (source), including the
  contribution −2(Re ϰ)ξ of −2iz(h∂_v) to h⁻¹Im_𝔥P.
- lem:iii-g-4-1 (d)–(e): the classification of the bicharacteristics, the unique turning point, and the escape
  function identity 𝖧ξ̃ = −2(1 + R)ξ_cħ(ξ̃ + 2) ≥ 0 on {G_(ι,1) = 0} through the cone point.
- thm:iii-g-5-1: index 0 through the semiclassical invertibility and local constancy; the finite-meromorphic inverse
  through the analytic Fredholm theorem; agreement of the inverses for two admissible pairs.
- thm:iii-g1-3-1 Steps 3–4: the Mellin recursion eq:iii-g1-3-6, vanishing of the v^ν-coefficient by analytic
  continuation from Re ν < 3/2 − 2ε_0, and the no-extra-logarithm argument at 3/2 + σ_S + ℕ_0 by the limit of circle
  integrals eq:iii-g1-3-8.
- lem:iii-g1-4-3: kernels supported at the light cone force ϰ ∈ 5/2 + spec S̄ + ℕ_0.
- def:iii-g2-table-1-1 and its completeness against prop:iii-f1-2-3 and lem:iii-d-4-1; lem:iii-g2-1-2 (the
  injectivity of N(δ̄*(0), ·) on the types used).
- lem:iii-g2-2-1, lem:iii-g2-2-4, lem:iii-g2-4-1, thm:iii-g2-4-2 (the sign −½t_*^(−ϰ−4)v²Bu_+, the ι⁺-orders, the
  K⁺-orders via k_μ ≥ 2 + μ), cor:iii-g2-4-3 (the residue identity and the log power k + l_0), and the window
  arithmetic (ℓ_K(ϰ_0) < ℓ_K^max at every use in ch:s20–s22, ε_K < δ_♯).

## Lines not reached

None.
