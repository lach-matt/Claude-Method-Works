# RR19 — Chapter 24, constraint damping in dimension 4 + 1 (Sections iv5-0 to iv5-8)

## Header

- Unit: RR19 (printed Chapter 24).
- File read: P/chapters/33-s14-constraint-damping.md, md5 8c40a5e302ab2a442d800e2765028360 (4877 lines), unit lines
  1221–3044, read in full and in order. Context read in the same file: lines 1–160, 338–437, 1037–1220 (the operator,
  ℓ, S, eq:iv4-2-1, lem:iv4-1-4). Other files consulted only for cited statements: P/STYLE.md
  (md5 991a0b238a9ae05b937fe81a2a2d67a4); P/chapters/98-references.md (md5 41ba2c4769ed902240c1cd372849abb1, grep,
  entries Hin26, Hin26a, Hin26d); P/chapters/30-s11-myers-perry.md (md5 e3d05d7617c4551d2d517d571febb6bf, grep,
  lem:iii-b-3-5 (a) for rem:iv5-7-4). Brief: BRIEF-RR.md, md5 0d7c848d6551a8aee25fcf8b6b5d3a4c.
- Start: Fri Dec 18 06:23:57 UTC 2026. End: Fri Dec 18 06:54:02 UTC 2026 (by `date -u`).
- Not consulted: P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md, P/pipeline/, any earlier reading of the chapter.
  [Hin26a] itself was not fetched: the correspondences "this is [Hin26a, (5.xx)]" are taken as attributions and every
  step is checked from the text alone.
- Computations (Python 3.13.18; sympy 1.14.0 exact, mpmath 1.3.0, numpy 2.5.3 for orientation only), all in checks/:
  - tform_sos.py — lem:iv5-6-tform (b): the formula for b(ζ; ω, ω′), its B-self-adjointness, ½𝒬 as
    2Σ⟨η, f^μ⟩β(ξ_μ) − Σε_μ b(η; ξ_μ, ξ_μ), β, b(c; ω, ω), b(n; ω, ω), the printed ½𝒬_(G,c,ℓ) and ½𝒬_(G,n,ℓ), and the
    sum-of-squares identity; exact, for D = 3, 4, 5, 6: all hold.
  - ell_fibre.py — ℓ(ζ) is B-self-adjoint with real eigenvalues, so 1 + iCℓ(ζ) is invertible at every finite ζ; for
    ⟨c, ζ⟩ = 0, ζ ≠ 0, ℓ(ζ) has rank 2 on 1-forms in dimension 5 (evidence for RR19-m1).
  - star_cone.py — the claim (∗) in the proof of prop:iv5-6-1, its chain of inequalities exactly (worst case
    −(23/36)γq² ≤ −(5/8)γq²), a random test over 20 000 Lorentzian G, and the constants of the four applications
    (T_0 = ½, γ = 3/5 and ½, the bound 3|α_K| + 1).
  - saddle_chain.py — the cut-off of the text with α = 1, β = 3 is positive at 2.5 (evidence for RR19-m3), and the
    inequalities the two chains impose on the δ's of the corner and the sink are incompatible for fixed δ's
    (evidence for RR19-m4).
  - build_patches.py — writes patches.json, checks each old string occurs once in the file as read and every
    resulting line is at most 120 characters.

## Counts

M: 0. m: 4. n: 3.

## Findings

### RR19-m1 (m) — the factor 1 + iCL_h*ρ_sf⁻² is not elliptic at fibre infinity

33-s14-constraint-damping.md:2079–2080: "1 + iCL_h*ρ_sf⁻² is semiclassically elliptic everywhere, its principal symbol
1 + iCρ⁻²ℓ being invertible (ℓ self-adjoint)."

What is wrong. The operator is of first order (L_h ∈ hρ_sf²Diff¹_3b), so at fibre infinity its principal symbol is the
homogeneous part iCρ_sf⁻²ℓ(ζ), and ellipticity there needs ℓ(ζ) invertible for every ζ ≠ 0. It is not: for ⟨c, ζ⟩ = 0,
ℓ(ζ)ω = 2(⟨ζ, ω⟩c − e⟨ω, c⟩ζ) has rank at most 2, a 3-dimensional kernel on 1-forms in dimension 4 + 1 (the text itself
says at line 1977 that at fibre infinity ℓ is subprincipal for P_h). Self-adjointness of ℓ gives invertibility of
1 + iCρ⁻²ℓ(ζ) at every finite ζ, which is all the proofs use: at line 2135 the reduction is "near o", and the operator is
only composed with operators microsupported at finite frequencies.

Evidence. checks/ell_fibre.py: with c = (−3/2, 1/2, 0, 0, 0), ζ = (−1/3, 1, 1, 0, 0), ⟨c, ζ⟩ = 0 and ℓ(ζ) has rank 2; a
kernel vector w satisfies (1 + iCtℓ(ζ))w = w for all t, so the inverse does not decay at fibre infinity. ℓ(ζ) is
B-self-adjoint and has real eigenvalues at generic ζ, so the determinant of 1 + iCℓ(ζ) does not vanish.

Repair (patches.json RR19-m1). Old: "1 + iCL_h*ρ_sf⁻² is semiclassically elliptic everywhere, its principal symbol
1 + iCρ⁻²ℓ being invertible (ℓ self-adjoint)." New: "1 + iCL_h*ρ_sf⁻² is semiclassically elliptic at finite
frequencies, its principal symbol 1 + iCρ⁻²ℓ being invertible there (ℓ self-adjoint). It is not elliptic at fibre
infinity, where ℓ(ζ) is singular when ⟨c, ζ⟩ = 0, and only its ellipticity near o is used." (the rest of the paragraph
reflowed).

### RR19-m2 (m) — the passage from P_h* to 𝓛_h* in the adjoint estimates

33-s14-constraint-damping.md:2215: "(2) Replace P_h* by 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) = −L_h* + J + iQ and take", with
2227: "The iteration is the same." The same replacement is made in prop:iv5-3-1 (2) (line 2278, "the pairing with 𝓛_h*"),
prop:iv5-4-1 (2), and in the (2) parts of prop:iv5-5-1, prop:iv5-5-2 and prop:iv5-5-3, each by reference to this proof.

What is wrong. In (1) the factor stands on the left, 𝓛_h = −i(1 + iCL_h*ρ_sf⁻²)P_h, and the text bounds "B̃_0𝓛_hω by
B_1P_hω, B̃_0 being microsupported in Ell(B_1)" (line 2212); that is a boundedness statement. In (2) the factor stands on
the right of P_h*, so ‖B̃_0𝓛_h*ω‖ = ‖B̃_0P_h*(1 − iCρ_sf⁻²L_h)ω‖ is not bounded by ‖B_1P_h*ω‖: commuting the factor
through P_h* costs a term h·(second order), which after the factor h⁻¹ of the estimate is of the size of the left side.
"The iteration is the same" therefore does not give the stated estimate for P_h*. The missing step is routine: the
factor is elliptic at finite frequencies (RR19-m1), so one proves the 𝓛_h*-estimate for Zω with Z a microlocal
parametrix of 1 − iCρ_sf⁻²L_h near o. (Alternatively, i(1 − iCL_hρ_sf⁻²)P_h* has the same principal symbol as 𝓛_h*,
and the differences in its J- and Q-parts are of size O(h|ζ|) near o, absorbed for 𝔛 large.)

Evidence. The identity 𝓛_h* = iP_h*(1 − iCρ_sf⁻²L_h) (checked by hand: (−i(1 + iCL_h*ρ_sf⁻²)P_h)* = iP_h*(1 − iCρ_sf⁻²L_h)),
and the order count: [P_h*, ρ_sf⁻²L_h] ∈ hΨ²_(3b,ħ) with nonzero symbol, e.g. [L_h, ρ_sf⁻²]P_h* has principal part
(h/i)ℓ(dρ_sf⁻²)(G + iℓ).

Repair (patches.json RR19-m2), local, in prop:iv5-2-1 (2), which the other adjoint estimates follow: after the
definition of 𝓛_h* and of a, insert "As 1 − iCρ_sf⁻²L_h stands on the right of P_h*, the estimate is first proved for Zω,
where Z, with Schwartz kernel in K × K, inverts 1 − iCρ_sf⁻²L_h microlocally near o, where it is elliptic:
B̃_0𝓛_h*Zω = iB̃_0P_h*ω and B_0ω = B_0(1 − iCρ_sf⁻²L_h)Zω up to h^N‖χω‖_(ρ_K^(−α_K)H^(−N)_(3b,h)), and the quantisation
of e applied to Zω is bounded by ‖Eω‖ in the same way." Confident it closes (standard microlocal parametrix; Z can be
cut off to K × K because K avoids X_0 and Σ^♯).

### RR19-m3 (m) — the a priori set in prop:iv5-2-1 (2) is too small for the proof given

33-s14-constraint-damping.md:2128: "(2) If B_0, B_1 are as in (1) and Ell(E) ⊃ {|r − r_c| ∈ [(55/50)ε_c, (60/50)ε_c],
ρ_K ≤ 2δ, |ζ| < 1}, then"; proof 2223–2225: "where b_0, b_K and e are the b_0, e and b_R of (1) with ρ_K^(α_K) for
ρ_K^(−α_K)", with χ_K of (1) (2136) "equal to 1 on [0, 1] and supported in [0, 3)".

What is wrong. The a priori symbol of (2) is e = ρ_K^(α_K)χ_K(𝔛ρ_K)χ_0(𝔛|ζ|)(ψψ′(ℓ(dr) − H_jr))^(1/2), which is nonzero on
supp ψ′ × {𝔛ρ_K < 3}, i.e. up to ρ_K < 3δ (δ = 𝔛⁻¹). The statement asks E to be elliptic only on ρ_K ≤ 2δ, so the term
‖Op(e)ω‖ is not bounded by ‖Eω‖ on 2δ < ρ_K < 3δ. With the proof as written, (2) holds when Ell(E) contains the set with
ρ_K ≤ 3δ. (Equivalently, the statement as printed can be kept by taking in (2) χ_K supported in [0, 2 + ε) with ε so
small that Ell(E), which is open, contains supp e; B_0 lives on ρ_K ≤ 2δ, where such χ_K is still positive.) The only use,
prop:iv5-7-2 (vii) (line 2936), is covered once the δ of prop:iv5-2-1 is small (RR19-m4), so no result is affected.

Evidence. checks/saddle_chain.py: the cut-off of the text, χ(x) = φ(3 − x)/(φ(3 − x) + φ(x − 1)), φ(x) = e^(−1/x), has
χ(2.5) = 0.2086 > 0 and ψ′(1.15) = −200 ≠ 0, so e ≠ 0 at ρ_K = 2.5δ, |r − r_c| = 1.15ε_c. Compare (1), whose E is
asked on δ ≤ ρ_K ≤ 3δ, matching supp χ_K′(𝔛·) ⊂ [δ, 3δ), and prop:iv5-3-1 (2), whose E is asked on ρ_sf ≤ 2δ, matching
supp χ_sf(𝔛·) ⊂ [0, 2δ).

Repair (patches.json RR19-m3). Old: "(60/50)ε_c], ρ_K ≤ 2δ, |ζ| < 1}, then" (in line 2128). New: the same with
"ρ_K ≤ 3δ" (inside K = {ρ_K ≤ 4δ}).

### RR19-m4 (m) — the critical-set propositions are used with δ's smaller than the ones they assert

33-s14-constraint-damping.md:2118 "There is δ > 0 such that" (prop:iv5-2-1); 2234 "There is δ ∈ (0, δ_r] such that"
(prop:iv5-3-1); 2286 "There is δ ∈ (0, δ_r] such that" (prop:iv5-4-1). Uses: prop:iv5-7-1 (ix) 2881 "here 2δ′ ≤ δ_0"
and (x) 2883 "with its δ ≤ δ′/2"; prop:iv5-7-2 (ii) 2923–2924 "Here 2δ′ is at most the δ of the sink", (iii) 2926
"[[prop:iv5-3-1]] (2) at ∂K⁺; its E at ρ_K ∈ [(5/4)δ_r, 2δ_r] is covered by (ii).", (iv) 2929 "Here t_1 ≥ 2/(δ_0δ_r)",
(vii) 2936 "its E at |r − r_c| ∈ [55/50, 60/50]r_c e^(1/2)/v is covered by (iv) and (vi)."

What is wrong. Each proposition asserts one δ. The forward chain needs the sink's δ_s ≤ δ′/2 with 2δ′ ≤ δ_0, so
δ_s ≤ δ_0/4. In the adjoint chain the a priori set of (iii) lies at ρ_sf ≤ 2δ_0 and must lie where the B_0 of (ii) is,
ρ_sf ≤ δ′, while 2δ′ ≤ δ_s; so δ_0 ≤ δ_s/4, the opposite order, and this condition is not stated. In (vii) the a priori
set of prop:iv5-2-1 (2) (at ρ_K up to 2δ_c as printed, 3δ_c by RR19-m3) must lie where the B_0's of (iv) and (vi) are,
ρ_K ≤ t_2⁻¹ with t_2 > t_1 ≥ 2/(δ_0δ_r), so δ_c < δ_0δ_r/6 is needed, also unstated. With the δ's fixed once, the two
chains cannot both be run. The propositions do hold for every sufficiently small δ: each proof takes δ := 𝔛⁻¹ and only
needs 𝔛 large (b_0's positivity, the Q-term absorption (9C₂ + 2)𝔛⁻², the support of χ_0(𝔛|ζ|)), so a larger 𝔛 serves.
One sentence and the two orderings close the gap.

Evidence. checks/saddle_chain.py, Part 2: no pair (δ_0, δ_s) on a grid satisfies both δ_s ≤ δ_0/4 and δ_0 ≤ δ_s/4;
together they give δ_s ≤ δ_s/16.

Repair (patches.json RR19-m4a, m4b, m4c). (a) After "Fix (α_sf, α_K) as in [[lem:iv5-0-5]] and b ∈ U." add "The proofs of
[[prop:iv5-2-1]], [[prop:iv5-3-1]] and [[prop:iv5-4-1]] take δ := 𝔛⁻¹ and go through for every larger 𝔛, so each holds
for every sufficiently small δ; below, each δ is chosen after the quantities that bound it." (b) Adjoint (iii):
"(iii) [[prop:iv5-3-1]] (2) at ∂K⁺, with its δ less than δ′/2; its E at ρ_K ∈ [(5/4)δ_r, 2δ_r], ρ_sf ≤ 2δ, is covered
by (ii)." (c) Adjoint (vii): "(vii) [[prop:iv5-2-1]] (2) at r_c, with its δ less than 1/(3t_2) for the t_2 of (iv) and
of (vi); its E at |r − r_c| ∈ [55/50, 60/50]r_c e^(1/2)/v, ρ_K ≤ 3δ, is covered by (iv) and (vi)."

### RR19-n1 (n) — undefined C₀ in the proof of the Gårding-type lemma

33-s14-constraint-damping.md:1928: "(M + η)‖v‖² − Re⟨Tv, v⟩ = ‖C₀v‖² + ⟨Rv, v⟩ ≥ −Ch‖v‖²_(H^(−1/2)_(3b,h)),"

C₀ is not defined in the proof; by the definition R := (M + η)I − ½(T + T*) − Θ_η*Θ_η two lines above, the term is
‖Θ_ηv‖². Repair (RR19-n1): "‖C₀v‖² + ⟨Rv, v⟩" → "‖Θ_ηv‖² + ⟨Rv, v⟩".

### RR19-n2 (n) — the removed set in prop:iv5-4-1 (1) should be open

33-s14-constraint-damping.md:2291: "Ell(E) ⊃ {|s/v − 1| ≤ 2δ_sf, ρ_sf ≤ 2δ, |ζ| < 1} ∖ {|s/v − 1| ≤ (5/4)δ_sf,
ρ_sf ≤ (5/4)δ}"

The a priori symbols e₁, e₂ (lines 2308–2309) have closed supports reaching |s/v − 1| = (5/4)δ_sf (supp χ_R′) and
ρ_sf = (5/4)δ (supp χ_sf′(𝔛·)), points the printed set removes; an open set Ell(E) containing the printed set need not
contain them. The chain (prop:iv5-7-1 (x), line 2883) already uses the closed ranges [(5/4)δ_sf, 2δ_sf] and
ρ_sf ≥ (5/4)δ. Repair (RR19-n2): "∖ {|s/v − 1| ≤ (5/4)δ_sf, ρ_sf ≤ (5/4)δ}, then for" → "∖ {|s/v − 1| < (5/4)δ_sf,
ρ_sf < (5/4)δ}, then for".

### RR19-n3 (n) — the causal past of supp φ is compact only within {t ≥ 0}

33-s14-constraint-damping.md:2982–2983: "the backward solution ψ of P_h*ψ = φ is smooth, with support in the causal past
of supp φ. That set is compact, since t decreases and |dr/dt| is bounded along causal curves."

The causal past of supp φ in N contains points with t → −∞ and is not compact; what the pairing with the extension of ω
by zero needs, and what the reason given proves, is that its part in {t ≥ 0} is compact. Repair (RR19-n3, reflowed over
lines 2982–2984): "That set is compact" → "Its part in {t ≥ 0} is compact".

## Hardest steps checked and found right

- lem:iv5-6-tform (b) and the sum-of-squares identity for the energy quadratic form, exactly in D = 3, 4, 5, 6
  (tform_sos.py); lem:iv5-6-core with its explicit λ_*, C_* traced through core-1, core-2 and the conclusion (two
  constants, "4c₀⁻¹" and "4c₁⁻², 2C_ℓ/c₁", are larger than needed, on the safe side).
- prop:iv5-6-1: the claim (∗) exactly (star_cone.py), and in each of the four estimates the weight w, the covectors
  rη_0, rη_1 (−r dw/w and its shift by dr), the bounds m = |α_sf| + 2, |α_sf| + 1, 3|α_K| + 1, γ = 3/5 on
  τ⁻¹([0, ½]) from lem:iv5-0-3 (b) and γ = ½ on [r_♯, r̂] from (c), the thresholds on 𝔛, the weight comparisons
  (w²r⁻⁴ ≥ e^(−𝔛)ρ_sf^(−2α_sf) uses T_0 = ½), the commutators [P_h, χ] and [P_h*, χ] including the term
  −2h²Θ⁻¹(∇^μΘ)(∂_μχ), and the data identity ρ_sf^(α+½)H̄^k_b(r³) = ρ_sf^αH̄^k_b(r⁴).
- eq:iv5-2-1: the split 𝓛_h = −L_h + J − iQ with the stated J_0, J_1, Q_0, Q_1, the symbol −ℓ + j − i(G + Cρ⁻²ℓ²),
  the pairing 𝒞 and its adjoint 𝒞′; lem:iv5-2-symbols (the Leibniz identity, both signs).
- The sign of every term of every commutant in prop:iv5-2-1, 3-1, 4-1, 5-5-1, 5-5-2 (a)–(c) and 5-5-3, both directions
  (b_0, b_R, b_K, b_sf, e, e₁, e₂, e_R, e_T, the χ_⋆-terms), against lem:iv5-0-3 (d), lem:iv5-0-4 and lem:iv5-0-5
  (3)–(6), including the side-of-the-sink sign of −r²ℓ(d(r/t)) and r_♯ + ε_r ≤ ¾R₁ < r_c − ε_c.
- prop:iv5-1-3: the signs of e_T² and e_R² at future and past null covectors, the placement of the cut-offs χ_(τ,j),
  χ_(r,j), and the a priori sets in τ⁻¹([0, (2.75/10)T_0]) and near Σ^♯; prop:np-10-65-a (adjoint formula, (e) with
  J ≥ N + max(s, 0)), lem:iv5-calc-reg, lem:iv5-calc-d, lem:iv5-calc-dual, lem:iv5-calc-q0.
- The chains of prop:iv5-7-1 (i)–(x) and prop:iv5-7-2 (i)–(x), region by region (apart from the orderings of
  RR19-m4): e.g. adjoint (viii): on 𝒟′, s = r/t ≤ 9(1 + c₁/t) ≤ 9.9 for t ≥ 10c₁, r ≤ ε₁⁻¹ gives ρ_K ≤ ε₁ at
  t ≥ ε₁⁻², and τ ≥ ½T_0 gives t ≥ ½T_0r_♯ > 2t_1; forward: χ_(r,2) = 1 from r_♯ + 2.75ε_r = r_2, the start of
  [Hin26a, (5.68)].
- thm:iv5-7-3: the dual pairs H^(s−1,(α+2,α_K)) / H^(1−s,(−α−2,−α_K)) and H^(s,(α,α_K)) / H^(−s,(−α,−α_K)) behind the
  Hahn–Banach step; uniqueness for distributions by the backward solution (past causal curves keep r ≥ min(r_0, r̂));
  the smooth-data argument (S acausal, every past inextendible causal curve from Ω ∖ (K⁺ ∪ 𝗌𝖿) stays in N and meets
  S; finite speed with T_0 = ½ < 1); the density shift ½ between r³ and r⁴.
- lem:iv5-calc-structure: the cover, the transitions, ⟨x⟩/|x^i| ∈ [1, 11], ⟨x⟩ ≤ √17, the density (ln 2)2^k|x^i|⁴ and
  the coordinate formulas at 𝗌𝖿, K⁺ and the corner; lem:iv5-0-2 (b), lem:iv5-0-3 (a)–(c) at b₀ (g⁻¹(dr, dr) = −7/9 at
  r̂ = ¾R₁); rem:iv5-7-4 (Φ_m*dt = dt − T_m′dr, T_m′ ∈ r⁻²C^∞ from lem:iii-b-3-5 (a)).

Lines not reached: none; 1221–3044 read in full.

End time: Fri Dec 18 06:54:02 UTC 2026.
