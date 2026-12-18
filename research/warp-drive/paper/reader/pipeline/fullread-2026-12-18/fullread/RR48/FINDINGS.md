# RR48 — referee findings

**Unit.** RR48, Ch 53, `83-localised-data.md` lines 1695–3268 (P = research/warp-drive/paper/reader/).

**Files read.**
- `chapters/83-localised-data.md`, md5 68354adc351ffbe441295f0a5c702c6d. This was the md5 at both the start and the end.
  - The unit: lines 1695–3268, read in full and in order.
  - Context read only to check cited statements: 545–1185, 1186–1545 (sec:loc-cone-reduced, case (I), with lem:loc-cone-energy, -past, -support, -constraints, -gauge and -unique), 6848–6935, 7043–7075 and 7468–7480.
- `STYLE.md`, md5 991a0b238a9ae05b937fe81a2a2d67a4.
- Other chapters, read only at cited labels:
  - `80-two-dusts.md` 60–240;
  - `02-setting.md` 1–140;
  - `81-class-system.md` 145, 285–310, 382–600, 671–690, 1310–1335, 1359–1545, 1779–1800, 2229–2245 and 2337–2445;
  - `95-standard-results.md` 455–520 and 798–815;
  - `98-references.md` 26–28.

**Times (`date -u`).** Start: Fri Dec 18 07:03:10 UTC 2026. End: Fri Dec 18 07:30:28 UTC 2026.

**Checked by computation.** Python 3.13.18 with sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0 and exact Fractions. Every script is in `checks/` and runs as it stands.

- `frame_check.py` (sympy, symbolic, general α, β, b) covers sec:civp-large-frame:
  - the frame products and the commutators;
  - eq:civp-large-coefficients and the connection table eq:civp-large-table;
  - the frame Ricci components against the coordinate Ricci tensor;
  - (F1)–(F5) and (F1′)–(F5′);
  - eq:civp-large-box and its image;
  - both formulas of eq:civp-large-dust;
  - Ric_34 + Ric_11 = K/2.

  Every residual is 0.
- `rectangle_numbers.py` (exact Fractions, python-flint, mpmath) covers lem:civp-large-rectangle and thm:civp-large:
  - K = 1.20690032 against the bump-table bound 1.2069549;
  - 2.7K ≤ 3.25878, and 1.519357² ≥ 2.308;
  - 1.519357 + 3·0.264766 ≥ 2.3136, and λ ≥ 0.1236;
  - (25/2.308)·7.2/3 ≤ 25.997 < 26, the shell bound 0.9907 < 0.991 and the packet bound 0.98739 < 0.988;
  - the band inclusions, over 10⁴ random bands;
  - the δ bookkeeping of Step 3, symbolically.
- `principal_check.py` (sympy) linearises the 5D Ricci operator at a frozen double-null background. It covers:
  - eq:loc-axis-principal: the second-order parts of E(∂_a, ∂_b), E(L̲, ∂_v) and E(L̲, ∂_a), in both lists;
  - the cancellation of ∂_v²;
  - the inverse metric.
- `axis_checks.py` (sympy, mpmath) covers sec:loc-axis-reduced through lem:loc-axis-angle:
  - the arithmetic of s*, M, τ_c, τ_init and the regions, plus 20000 random parameter sets for (1)–(2) of the chart paragraph;
  - the support of Δ near Σ_init, with the counterexample for n3;
  - the disjointness in ψ_ax;
  - the inverse of eq:loc-double-null with three angles (b^a = g^{v a}/g^{u v}, γ^{ab} = g^{ab});
  - ∂_t and its causal character in lem:loc-axis-dependence;
  - 𝒜 not increasing the L² norm, on test functions;
  - the conormal of lem:loc-axis-angle and g_e⁻¹(ν, ν);
  - tangency only at u = v;
  - |χ|² = κ1² + ½(Θ − κ1)² + ½σ²;
  - the P_A(Δ_A) identity of lem:loc-axis-propagation.
- `mkpatches.py` builds `patches.json`. It checks that each old string occurs exactly once, that each new line has at most 120 characters, and that the patches compose.

**Literature.** The claim at 2094–2096 is that the first equations of CCTW16 (4.48) and (4.50) are misprinted. I checked it against the text of arXiv:1406.3009v2, looked up by its identifier. The printed equations are ℓ(ϕ0) = ψ0 and ω(ψ0) = ϕ0. With (4.47), ϕ0 = ψ0 = h, ϕ₊ = ω(h) and ψ₋ = ℓ(h), they must read ℓ(ϕ0) = ψ₋ and ω(ψ0) = ϕ₊, as the paper says. The equations are on p. 47, and A^u_ϕϕ = ℓ^u Id, A^v_ψψ = ω^v Id, so ℓ ↔ e3 and ω ↔ e4. **Confirmed.**

## Counts

**M: 0 m: 1 n: 4**

## Findings

### RR48m1 (m): lem:loc-axis-shear is stated for a class solution but used about Ů, which is not one on P

- **Where:** 83-localised-data.md:2783–2784.
- **Text:** "In a chart as above, let ů be a smooth class solution near Σ_s, and let δ, the balls 𝔅 ⊂ 𝔅′ and C_L be those of [[lem:class-leaf-differences]] and [[def:class-adapted]] for ů …"
- **What is wrong.** The lemma is applied with ů := Ů = (g_e, −dv, −du, div P̊_A, q̊_A) near every axis point of 𝒰_2. This happens:
  - when the balls are fixed (2901–2903);
  - in lem:loc-axis-past (3000–3002);
  - in lem:loc-axis-propagation (3034–3035);
  - in lem:loc-axis-angle (3193–3194).

  𝒰_2 includes points of P (u or v in (−δ_c, 0)). There g_e is only the smooth extension of the background: a background "solves [[eq:two-dust-limit]] on Q^♯ ∩ F" only (2464–2465). So the stated hypothesis fails at those points.
- **Evidence.** The proof never uses that ů solves anything:
  - lem:class-leaf-differences takes "a smooth state … for instance a smooth class solution" (81-class-system.md:1780).
  - def:class-adapted's C_L consists of constants of lem:class-volterra (81:2235).
  - Steps (1)–(4) use only the Volterra equations of the states of 𝔅′.

  The text records this itself, but only later and only for U_1, at 3088–3090: "their proofs use of ů only that it is a smooth G-invariant state whose p_A are minus the differentials of null phases and whose Θ_A are div P_A". Ů has these properties on all of Q^♯: v and u are null for g_e, and Θ̊_A = div P̊_A. No result changes.
- **Repair (local).**
  - old: "let ů be a smooth⏎class solution near Σ_s, and let δ,"
  - new: "let ů be a smooth⏎G-invariant state near Σ_s whose p_A are minus the differentials of null phases and whose Θ_A are div P_A,⏎for instance a class solution, and let δ,"

  The rest of line 2784 is unchanged; the full pair is in patches.json.

### RR48n1 (n): "corner circle" names a segment

- **Where:** 83-localised-data.md:2346.
- **Text:** "F is geometric to first order at the points of the corner circle {(u_c, v_c)} × (0, π/2)"
- **What is wrong.** The set named is an open interval in (u, v, ϑ), not a circle. At 2145, "corner circle" is right, because ϑ runs over Y = ℝ/πℤ there.
- **Repair.** old "of the corner circle {(u_c, v_c)} × (0, π/2)" → new "of the corner segment {(u_c, v_c)} × (0, π/2)".

### RR48n2 (n): Σ_init does not have 𝒰^♯ to its past

- **Where:** 83-localised-data.md:2886–2889.
- **Text:** "Its boundary consists of pieces of Σ_init, of Σ_(s*) and of the two far cuts, … so these pieces are spacelike, with 𝒰^♯ to their past."
- **What is wrong.** 𝒰^♯ ⊂ {τ ≥ τ_init}, so 𝒰^♯ lies to the **future** of Σ_init. Only Σ_(s*) and the far cuts have it to their past, and later only those are used as future faces.
- **Repair.** old "…, with 𝒰^♯ to their⏎past. (3) Every slice …" → new "…, with 𝒰^♯ to the⏎future of Σ_init and to the past of the other pieces. (3) Every slice …", rewrapped; see patches.json.
- **Outside this unit.** The same wording appears at 1210 and 1213 (RR47, case (I)) and at 3533 (RR49).

### RR48n3 (n): the support of Δ is quoted too coarsely for the conclusion drawn from it

- **Where:** 83-localised-data.md:2896–2897.
- **Text:** "as it vanishes outside {|u| ≤ 2δ_e} ∪ {|v| ≤ 2δ_e} and 2δ_e < δ_1, so that Δ vanishes near Σ_init, where (u + δ_c)(v + δ_c) ≤ δ_c²/4"
- **What is wrong.** The quoted set does not give the vanishing near Σ_init. For example, u = 0 and v = −0.9δ_c lies in {|u| ≤ 2δ_e}, yet (u + δ_c)(v + δ_c) = 0.1δ_c² ≤ δ_c²/4 (`axis_checks.py`, item 2). What is needed is the full support of prop:loc-cone-formal (a) (1153), {|u| ≤ 2δ_e, v ≥ −2δ_e} ∪ {|v| ≤ 2δ_e, u ≥ 0}. On that set (u + δ_c)(v + δ_c) ≥ (3δ_c/4)² > δ_c²/4. The conclusion is true.
- **Repair.** Replace the set with "{|u| ≤ 2δ_e, v ≥ −2δ_e} ∪ {|v| ≤ 2δ_e, u ≥ 0}", rewrapped; see patches.json.

### RR48n4 (n): "A^μ_♭ as there" cannot be taken literally

- **Where:** 83-localised-data.md:2899.
- **Text:** "and Ů, Û, 𝐔_c := 𝐔̊, ϒ and A^μ_♭ as there."
- **What is wrong.** In case (I), A^μ_♭ is built with χ_♭ "equal to 1 on supp χ_𝒰 and supported in the chart and in 𝒮" (1273–1274). Here supp χ_𝒰 = 𝒰_2 ⊃ Q1, and Q1 is not inside the collar 𝒮 = {min(u, v) ≤ δ_1}: the point (u_1, v_1) has min = min(u_1, v_1) ≥ 2δ_1. So no such χ_♭ exists. The intended change, χ_♭ supported in the chart and in Q^♯, where g_e and P̊_A are defined (2467–2468), is not among the "changes stated".
- **Repair.** old "… ϒ and A^μ_♭ as there. Let 𝒰_3 be a compact" → new "… ϒ and A^μ_♭ as there, with⏎χ_♭ supported in Q^♯ in place of 𝒮. Let 𝒰_3 be a compact".

## Hardest steps checked and found right

- **lem:civp-large-free (b): the comparison argument.**
  - (ρy′)′ + ρpy = 0 with ρ = Ω⁻² and w = z/ẙ, so that (ρẙ²w′)′ = −ρ(p − p̊)_+ẙ²w.
  - The exchange of integrals that gives I, the first-zero argument and the Wronskian identity W′ = ρ(p̃ − p)yz.
- **lem:civp-large-rectangle (a), (b).**
  - Every constant (see the computations above).
  - The lower bound e^{2σ} ≥ 1/2, from σ_uv > 0.
  - That G is a past set.
  - The cancellation in I with ẙ = R(sin ϑ cos ϑ)^{1/3}, ρ = 4 on 𝒞_in.
- **The whole frame calculus of sec:civp-large-frame**, against coordinate curvature (`frame_check.py`). Also each line of eq:civp-large-system against its identity; the count of 10 + 13 unknowns; the symmetry of the system and |Q| = e^{α−β}.
- **thm:civp-large.**
  - The change of angle Φ in the corner step: dϑ − b du = (dΦ − (∂_uΦ + b∂_ϑΦ)du)/∂_ϑΦ, with b on N_o becoming b − b(u_c, v_c, ·).
  - The continuation in u + v with s < L/8, the endpoint case, and uniqueness with η″ = min(η′, η0).
- **sec:loc-axis-reduced.**
  - The regions: τ ≥ s* + 1 off [0, l_u) × [0, l_v), Q1 ⊂ 𝔗(s* − 1), F ∩ 𝒰^♯ = 𝔗(s*), and compactness of 𝒰^♯ in the interior of Q^♯.
  - (Aug3) replaced near the axes by eq:loc-axis-closure, matching eq:class-x (σ = a − b).
  - lem:loc-axis-system (d): σ_A[Ů] = 0, and the Û-residual −E(P̂_A, P̂_A).
- **lem:loc-axis-shear.**
  - ξ ∈ [1/2, 2] and |∂_{z0}q_V| ≤ C.
  - The Gronwall step to |Δp| ≤ C(r𝒜w + ∫ρ𝒜w), then |Δq| and |Δh|.
  - That 𝒜 has L²-norm at most 1 on radial functions (half the Hardy constant 2).
  - That only U − U′ along the leaf of U enters, so leaves of U′ that leave O do no harm.
- **lem:loc-axis-propagation.**
  - The level sets of u_A are U′-leaves, with θ_S = □(−u_A).
  - The P_A(Δ_A) identity (verified symbolically).
  - That the slice of 𝔗(s*) is a union of arcs of U-leaves, between S_o(s) and S_i(s).
- **lem:loc-axis-dependence.**
  - The chart (∂_t ∝ ∂_ũ + μ∂_ṽ, timelike when 4μΩ² > γ(b, b)).
  - The Taylor and cut-off estimates (Cθ^{k+1} → Cθ).
  - O_s ⊂ 𝒩_{θ/4}.
  - The leaf of W stays in 𝒩_{θ/2}, so σ_A[W] = σ_A[U_2].
  - The signs of the boundary matrix on {ũ = a} and {ṽ = b}.
- **lem:loc-axis-unique.**
  - k ≥ 9 is exactly s = k − 5 > 3 for the wave map; the exponent 1/(4s) is admissible from Cauchy stability.
  - The extension X_c built from the LY22 operator.
  - The hypotheses of lem:loc-axis-dependence, with U_1 the state of g̃.
  - Ψ ∘ Φ = id.
- **lem:loc-axis-angle and the proof of thm:loc-axis.**
  - The face {ϑ = α}, with g_e⁻¹(ν, ν) = R_e⁻² − 2C_*²e^{−2σ_e} < 0.
  - Tangency of the face to the slices only at u = v.
  - ψ_ax = 0 near axis 1 on {ϑ ≤ π/4}.
  - 2p = 2m_0 + 6 = m_1, with m_0 − 4(k + 3) = 2(k + 3).
  - The C^{k−4} bookkeeping: g ∈ C^{k−2}, Ψ − id ∈ C^{k−3}.
- **cor:loc-axis-cones.** δ_1 = min(δ, v_1)/2 gives a background with margin, with Q^♯ ⊂ [−δ, 7.2 + δ] × [−δ, v_1 + δ]. The regularity count C^{m_1+3} → Y ∈ C^{m_1+2} → b ∈ C^{m_1}.

No lines were left unread.
