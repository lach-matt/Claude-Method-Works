# RR05 — findings

**Unit.** RR05, Ch. 12: `P/chapters/21-s02-spectral-high.md`, lines 1–1991. The file has 1990 lines, so line 1991 does not exist. Every line was read.

**Files.**
- `21-s02-spectral-high.md`: md5 e45967d8ccbbdebe011df02980dae224. Read in full. A snapshot is in `checks/ch21.snapshot.md`.
- `20-s01-spectral-bounded.md`: md5 37499aa40d743710c92a3076922886c2. I read the statements this chapter cites:
  - (H1)–(H5), lines 68–116;
  - rem:i-a-hypotheses;
  - def:i-a-admissible and eq:i-a-1-5;
  - rem:i-a-1-1;
  - sec:i-a-2-1 (C6), (C8);
  - sec:i-a-2-2 and lem:i-a-2-1;
  - lem:i-a-2-4;
  - lem:i-a-4-4, eq:i-a-4-4 and eq:i-a-4-5;
  - lem:i-a-4-5;
  - lem:i-a-4-8 and rem:i-a-4-8-sign;
  - eq:i-a-4-11 and eq:i-a-4-12;
  - prop:i-a-4-9;
  - sec:i-a-6-1;
  - cor:i-a-6-5;
  - thm:i-a-7-2.
- `70-resolvent-bounds.md`: md5 23c461bb66c899dfdae79e4604659ac1. Lines 1548–1560 only, for how ν′ and Prop 8-1 are used there.
- `98-references.md`: md5 41ba2c4769ed902240c1cd372849abb1. Grep only, for the cited works.
- `STYLE.md`: md5 991a0b238a9ae05b937fe81a2a2d67a4.
- The other chapters were grepped only, for uses of thm:i-b-1-3 and prop:i-b-8-1.
- Literature: [Hin26c] is arXiv 2606.28008. I looked it up by its title and read the pages with Theorems 9.16 and 9.28, Lemma 9.33 and (3.35), through a paper-reading connector. I sent only the work's identifier and section numbers.

**Times.** Start: Fri Dec 18 06:03:26 UTC 2026. End: Fri Dec 18 06:39:21 UTC 2026 (both from `date -u`).

**Checked by computation.** Python 3.13 with sympy 1.14 (exact) and mpmath 1.3 (30–40 digits). Every script is in `checks/` and runs as it stands; each prints PASS/FAIL and exits 1 on a failure.
- **c01** checks Lemma i-b-1-1:
  - (b), (c): Re G_z, Im G_z and q_z, exactly;
  - Im_h(cA) and eq. i-b-1-3, exactly with rational matrices and a non-standard fibre inner product;
  - (d), on 578 sampled Lorentzian roots;
  - the Im z-dependence in Lemma i-b-6-0 (c), which gives n1.
- **c02** checks the boundary Hamilton field from eq. i-a-4-4:
  - ρ⁻¹𝖵ρ, 𝖵|η|², 𝖵g = 0, 𝖵_g̃(ξ²+|η|²) = −4|η|²;
  - the characteristic sphere, and that the face is elliptic away from R_out when Im z ≠ 0;
  - ⟨ζ⟩ = √5 and β_ϱ = 2ϵ_♭/√5 at R_in;
  - β_ϱ = −2ϵ_♭ at R_out;
  - the thresholds 𝒯 of Props 5-3 and 5-5, for P and for P*;
  - the inequality ξ² ≤ ½g² + ½φ.
- **c03** checks:
  - |y|+|η| ≤ 2⟨y⟩⟨η⟩ − 1 and ⟨x+y⟩ ≤ ⟨x⟩(1+|y|);
  - the choice of M in eq. i-b-8-absorb;
  - Remark i-b-comparison (b).
- **c04** checks:
  - Lemma 6-6: k is harmonic, k ≥ 1, and the chain of constants down to 3e^(−πL/4), plus the bound on a test function;
  - Prop 6-7: the rectangle, Λ, the exponent identity, and the consequence's range of ϵ, which gives m3.
- **c05** checks sec. 8-6:
  - the expansion of (σ∂_σ)^j P̂⁻¹ into products with integer coefficients, l ≤ j and Σi = j, against numerical derivatives of a random 3×3 family to 10⁻³⁹;
  - 𝒯_i = σT + 2^iσ²g_00;
  - the path through orders (a), (b), (c) and the final power −1 + (j+1)δ;
  - the norm equivalence after eq. i-b-5-9.
- **c06** checks:
  - that |z| ≤ 2 on z_0 + i[0, ν] holds exactly when ν ≤ √3, which gives m1;
  - the ν′ step in the proof of (3), with an exact counterexample at ν′ = 19/20, which gives m2.
- **make_patches.py** writes `patches.json`. It checks that each old string occurs exactly once, that the patches do not overlap, that new lines are at most 120 characters (the longest patched line is 117) and that there are no backticks.

**Counts.** M: 0. m: 4. n: 2.

---

### RR05-m1 (m) — the range of ν in Theorem (1) and Prop 8-1 (b) leaves the family |z| ≤ 2

`21-s02-spectral-high.md:196`
> (1) (High-energy estimates, I.) For ν ≥ 0 there are C, h_0 > 0 such that for z ∈ z_0 + i[0, ν] and h ∈ (0, h_0),

`21-s02-spectral-high.md:1790`
> (b) For ν ≥ ν_1, [[eq:i-b-8-1]] holds for z ∈ z_0 + i[ν_1, ν] with δ = 0.

The same holds at `:1031`:
> Let z_0 ∈ {1, −1}, ν_1 > 0 and Z_in := z_0 + i[0, ν_1].

*What is wrong.* The chapter only defines and analyses the family on the annulus |z| ∈ [½, 2]:
- Line 57 defines P_(h,z) only "for h ∈ (0, 1] and z ∈ ℂ, |z| ∈ [½, 2]".
- Line 624 sets the frame for secs. i-b-4 to i-b-7: "Throughout, Z ⊂ {z ∈ ℂ : |z| ∈ [½, 2], Im z ≥ 0} is compact".
- Props 5-2, 5-3, 5-5, 7-1, 7-2 and Cor 7-3, which Prop 8-1 calls on, are stated for such Z.

But |z_0 + iν|² = 1 + ν². So z_0 + i[0, ν] lies in the annulus only for ν ≤ √3. For ν > √3:
- the statements cover z at which P_(h,z) was never defined;
- the step "uniformly for Im z ∈ [ν_1, ν] by compactness" (line 1840) uses those results outside the range where they are stated.

So the case ν > √3 is not proved as written.

*Evidence.* `checks/c06_z_range.py` (1): |z| ≤ 2 holds exactly when ν ≤ √3, and at ν = 2, |z| = √5.

*Impact.* No proof breaks, because nothing needs ν > √3:
- In this chapter, parts (3)–(5) need part (1) only with ν = 2ν′ ≤ √3, once ν′ ≤ √3/2 (see m2).
- Other chapters cite parts (3) and (5) only (grep of every chapter for thm:i-b-1-3 and prop:i-b-8-1).
- The source has the same range: [Hin26c, Theorem 9.16 (1)] (arXiv 2606.28008, p. 174) is stated for every ν ≥ 0, while its semiclassical propositions take |z| ∈ [½, 2].

The estimate very likely holds for every ν, since the bound 2 is a normalisation, but this chapter does not show it.

*Repair* (in `patches.json`):
- :196: "For ν ≥ 0" → "For ν ∈ [0, √3] (so that |z| ≤ 2)", with the line rewrapped.
- :1790: "For ν ≥ ν_1" → "For ν ∈ [ν_1, √3]".
- :1031: "ν_1 > 0" → "ν_1 ∈ (0, √3]".

The alternative is to allow |z| ∈ [½, R] for any R in lines 57 and 624, and then recheck each use of the bound 2:
- ℓ ∈ [0, 2h⁻¹] (line 624);
- |c_z| ∈ [½, 2] (line 887);
- Re z ∈ [−2, 2] (line 1845);
- |L̂_1(z/h)u| ≤ C(|du| + h⁻¹|u|) in Prop 7-1.

Confidence in the restriction repair: high.

### RR05-m2 (m) — the proof of (3) needs ν′ ≤ √3/2, which is not stated

`21-s02-spectral-high.md:1872–1873`
> Otherwise |Re σ| ≥ |σ|√(1 − ν′²) and Im σ < ν′|σ| ≤ 2ν′|Re σ|; put h := |Re σ|⁻¹, z := hσ ∈ z_0 + i[0, 2ν′] with z_0 = sgn Re σ (part (1) with ν := 2ν′).

`21-s02-spectral-high.md:1926`
> so that ½|σ| ≤ h⁻¹ ≤ |σ|.

*What is wrong.* The step ν′|σ| ≤ 2ν′|Re σ| follows from |Re σ| ≥ |σ|√(1 − ν′²) only if √(1 − ν′²) ≥ ½, that is, ν′ ≤ √3/2. Part (2), where ν′ is introduced, only asks ν′ > 0, and nothing restricts it later.

*Counterexample* (exact): ν′ = 19/20 and σ = √1164 + 94i, so |σ| = 100.
- Im σ = 94 < 95 = ν′|σ|, so the case "Otherwise" applies.
- Im(hσ) = 94/√1164 ≈ 2.755, which exceeds 2ν′ = 1.9.
- |z| ≈ 2.93, which lies outside the family of line 57.
- The bound ½|σ| ≤ h⁻¹ at line 1926 fails the same way: |Re σ|/|σ| can be as small as √39/20 ≈ 0.31.

*Evidence.* `checks/c06_z_range.py` (2) and (2′).

*Impact.* Closed by one sentence, since ν′ can be fixed small. Note for the referee of ch. 70: `70-resolvent-bounds.md:1555` takes "ν′ ∈ (0, 1)" and C_0 := h_1⁻¹(1 − ν′²)^(−1/2), and so relies on this step for ν′ ∈ (√3/2, 1). That is outside this unit.

*Repair* (in `patches.json`): open the proof of (3) with "Fix ν′ ∈ (0, √3/2] in part (2), so that √(1 − ν′²) ≥ ½; the case split below and h in (5) use this ν′."

### RR05-m3 (m) — the consequence of Prop 6-7 is claimed for every ϵ > 0, but its proof needs ϵ < γ_+ − γ_−

`21-s02-spectral-high.md:1575–1576`
> Consequently, for every ϵ > 0 and z ∈ z_0 + i[h(γ_− + ϵ), h(γ_+ + ϵ)], ‖(P′_(h,z))⁻¹‖ ≤ C_ϵ h^(−1−δ_Γ(Im(z/h)−ϵ)).

`:1599–1600`
> For the consequence take β := γ_− + ϵ and β′ := γ_+ + ϵ; then (β′ − η)/(β′ − β) = δ_Γ(η − ϵ) for η ∈ [β, β′].

*What is wrong.* The proposition assumes γ_− < β < γ_+ < β′ (line 1570). With β = γ_− + ϵ, the condition β < γ_+ fails as soon as ϵ ≥ γ_+ − γ_−, so the proof does not cover those ϵ.

Theorem 6-8 inherits the gap. It is stated "for z ∈ z_0 + i[hβ, ν′], h < h_0, ϵ > 0", and its proof takes "Im z ∈ [h(γ_− + ϵ), h(γ_+ + ϵ)]" and bounds the first term by this consequence (lines 1612 and 1619).

The statement itself is true. δ_Γ is non-increasing, so for h < 1 the bound with a smaller ϵ′ implies the bound with ϵ:
- On [γ_− + ϵ, γ_+ + ϵ′], use the bound for ϵ′.
- On [γ_+ + ϵ′, γ_+ + ϵ], Prop 6-1 with γ := γ_+ + ϵ′, through part (a) and (b), gives h⁻¹.

*Evidence.* `checks/c04_three_lines_interp.py` (d):
- The identity (β′−η)/(β′−β) = δ_Γ(η − ϵ) holds exactly.
- The hypothesis β < γ_+ fails exactly when ϵ ≥ γ_+ − γ_−.
- δ_Γ is non-increasing.

[Hin26c, Lemma 9.33] takes any β > γ_−, β′ > γ_+ and lets them tend to γ_± instead.

*Repair* (in `patches.json`):
- :1575: "for every ϵ > 0" → "for every ϵ ∈ (0, γ_+ − γ_−)".
- The proof of Thm 6-8 opens with: "As δ_Γ is non-increasing, the estimate for some ϵ gives it for every larger ϵ, so we may take ϵ < γ_+ − γ_−."

### RR05-m4 (m) — Lemma 6-9 says "with forward replaced by backward" for the adjoint, but V is already the adjoint's own field

`21-s02-spectral-high.md:1642–1643`
> Let 𝐏″ be P′ − iz_0Q̃ (or its adjoint, with forward replaced by backward) with ‖(𝐏″)⁻¹‖ ≤ Ch⁻¹.

*What is wrong.* Sec. 6-1 (lines 1254 and 1263–1264) defines V := ςH as "the field along which estimates for 𝐏 propagate …: the future field z_0H for P, the past field for P*".

The proof of the lemma uses "the backward V-curve from ϖ reaches the elliptic set of the absorption without meeting K_X". That needs ϖ to lie off the forward V-flowout of K_X, for whichever operator 𝐏″ is. With the section's V, no replacement is needed for the adjoint. Replacing forward by backward reverses the direction a second time. Read with V from sec. 6-1, the adjoint case then asks ϖ to lie off the backward flowout along the past field. That is the wrong side: the adjoint inverse carries wavefront forward along its own V. So the statement fails in general in that case.

The one use is consistent with the correct reading. Thm 6-8 (ii), lines 1633–1635, says "The forward V-flowout of K_f ∩ Σ_(z_0) stays in {|φ_s^♮| ≥ 3c/4} … (as |φ_s^♮| increases forward)", in the ♮ notation that serves both P and P*. If V in the lemma were meant to be the fixed field z_0H, the parenthetical would be right, but then Thm 6-8 (ii) would be wrong for P*. Either way, one of the two places has to change. No proof breaks.

*Repair* (in `patches.json`): "P′ − iz_0Q̃ (or its adjoint, with forward replaced by backward)" → "P′ − iz_0Q̃ or its adjoint, V being the field of [[sec:i-b-6-1]] for 𝐏″ (the past field for the adjoint)", with lines 1642–1643 rewrapped.

### RR05-n1 (n) — "a scalar" in Lemma 6-0 (c) is only true up to O(Im z)

`21-s02-spectral-high.md:1209–1210`
> at z ∈ z_0 + i[0, ν′] the symbols of h⁻¹ Im P_Q and h⁻¹ Im P change by the same scalar and, for P_Q, by O(Im z) more.

`:1231–1232`
> For z ≠ z_0, h⁻¹ Im P changes by h⁻¹ Op_h(Im G_z), a scalar,

*What is wrong.* By eq. i-b-1-3 at Re z = z_0, the change is

−(Im z/h)𝒬 = (Im z)Re_h T + 2z_0h⁻¹(Im z)g_00 = h⁻¹Op_h(Im G_z) + (Im z)(Re_h T − h⁻¹Op_h(τ_1)).

The last term is of order 0 and is in general a matrix: the Re_h part of −2iρS is −iρ(S − S^(*h)). Only its size, O(Im z), is ever used; Prop 6-1 states the symbol "up to O(Im z)". So no conclusion changes.

*Evidence.* `checks/c01_lemma_1_1.py`, last check: the extra term is (Im z)Re_h(T_0), which is not a multiple of Id.

*Repair* (in `patches.json`):
- :1210: "by the same scalar up to O(Im z)".
- :1232: add "plus (Im z)(Re_h T − h⁻¹Op_h(τ_1)), which is O(Im z) and of order 0".

### RR05-n2 (n) — sec. i-b-9 counts two arguments by contradiction where there is one

`21-s02-spectral-high.md:1956–1957`
> The two arguments by contradiction ([[prop:i-b-6-4]] and the absorption in part (a) of the proof of [[prop:i-b-6-7]]) are run with sequences

*What is wrong.* The absorption in part (a) of the proof of Prop 6-7 is direct: "the last term is absorbed for h < h_0". Only Prop 6-4 argues by contradiction (line 1424). Part (a) gets its uniformity in b from Prop 6-4, so the conclusion is unchanged, but the sentence misdescribes the proof.

*Repair* (in `patches.json`): "The argument by contradiction of [[prop:i-b-6-4]], on which part (a) of the proof of [[prop:i-b-6-7]] rests, is run with sequences".

---

### Hardest steps checked and found right

**Sec. 1 (sets up the family).**
- Lemma 1-1 (b)–(e), including Im_h(cA), the signs of Re G_z and Im G_z, and the future-direction argument on lines 103–106.
- Under (H7), f is decreasing at rate 2β_Γ, γ_− < γ_+, and γ_− < 0 holds exactly when sup max spec p_1^Γ < ½ν_min.

**Sec. 2 (calculus).**
- Composition, with the Peetre-type bound L_h(x+y, ζ+η) ≤ 2L_h⟨y⟩⟨η⟩ and the variable-order step.
- Adjoints, the Schur test, and the L² bound by square roots.

**Sec. 3 (commutator scheme).**
- The commutator identity, the orders 𝐤 = 𝐨 − (½, −½, 0), and the chaining with J = 4M.

**Sec. 4 (propagation).**
- Lemma 4-1, with H_p ∈ μρ_∞^(2−k)𝒱_b and 𝖧^(2) ∈ ρ²ρ_∞²𝒱_b.
- Prop 4-5 in full: β, 2φ∂_tφ, κ_r, κ_b, c_b, ℓc_b, the class bookkeeping 2𝐨 − (1,1,2) → 2𝐨 − 𝟏, and Steps 2–3.
- Remark 4-7 (b): the sign ςϵ_W = 1.

**Sec. 5 (radial estimates).**
- Lemma 5-1: the c_δ constants, the decomposition of k_i, and β = −𝒯 on Λ.
- Props 5-2, 5-3 and 5-5, with their thresholds (c02), including the adjoint orders.
- Lemma 5-4: W*M̃W, (ρV_1)* = −ρV_1 + 3ρ, and μ⁻¹σ(𝒫̃_1) = −(S+S*) at R_out.
- Lemma 5-6 and Prop 5-7.

**Sec. 6 (trapping).**
- Lemma 6-0 (a), (b), (d): the self-adjointness of p_1^(h_Γ) term by term.
- Props 6-1 and 6-4: the shift p′^♮ = p^♮ − ν_u^♮, the threshold −½ν_min, the bound 𝗆(δ) ≤ C_2δ, and the conclusion 2κ′ < 1.
- Lemma 6-5, the Paley–Wiener bound for Υ, the three lines lemma (c04), and the interpolation exponent (c04).
- Thm 6-8: v satisfies P′v = −iz_0Q̃(P′ − iz_0Q̃)⁻¹f_u, and the factor z_0 in the absorbing term is needed.

**Sec. 7 (artificial boundary).**
- Prop 7-1:
  - the weight ^(wX)K = w ^(X)K + T(∇w, X);
  - the boundary fluxes, including E(1) = E(0);
  - the cancellation of e^(2 Im z t/h);
  - the bound ℓ⁻² after absorbing for ℓ large;
  - the h⁻¹ after rescaling.
- Prop 7-2: existence by duality, and regularity with Cor 4-6′.

**Sec. 8 (proof of the theorem).**
- The cover kinds (R), (A), (Γ), (U), (O) and the order in which they are used.
- The choice of M for the absorption (c03).
- The adjoint chain, including the orders −𝐨′ and its direction.
- Invertibility: Fredholm plus both kernels trivial, from thm:i-a-7-2 (3).
- b-regularity, steps (i)–(v).
- Regularity in σ: the expansion, the operator norms (a)–(c), and the power of |σ| (c05).

**Literature (Remark i-b-comparison).** Items (a), (c) and (e) agree with [Hin26c] (Theorem 9.28 (1) and (2), and (3.35) as recalled on p. 174). Items (b), (d) and (f) were not checked against the source.

**Lines not reached:** none.
