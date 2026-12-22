RR01 summary. Counts by grade: M 0, m 1, n 1.

No M findings.

- RR01-m1 (m), 03-theorems.md:35–37. Item 6 of thm:main claims exactly one zero "on the columns that reach across it". The proposition it cites, prop:one-zero (line 84), proves this only on columns with √μ(v) ≤ v − τ0 − δ1, and its proof in 08:267 needs that margin. Patched to state the condition.
- RR01-n1 (n). The symbol λ1 stands for two different thresholds. In Chs 5, 6, 09 and 85 it is min(1, δ0)/10. In Chs 1 and 3 (and 61–63, 71, 90) it is the settling threshold, which Ch 1 says is "not evaluated". Patched to rename the Ch 5/6/09/85 symbol λ_Ω, the name thm:main already uses at 03:42. Four of these patches fall outside the unit (09, 85). The meaning at 82:1438 is unclear and is left to whoever holds Ch 82.

All seven checks run clean (ALL OK): c0 references, c1 reduction, c2 Vaidya curvature, c3 numbers, c4 commutator, c5 waves and flux mean, c6 stage zero, c7 Bondi rates. The c6 check does the whole two-scale computation of Ric^H, gauge term included, with general angular functions.

Paths written:
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR01/patches.json (10 patches, each checked: old text occurs once, lines ≤120)
- /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR01/checks/ (scripts and .out files)

FINDINGS.md was not written: the harness refuses report files from a subagent. Its full content follows for you to save as RR01/FINDINGS.md.

=== FINDINGS.md ===
# RR01 — referee findings
Unit RR01. Every line of each file was read in full; the ranges in UNITS.tsv run one line past each file's end.
- 00-front.md, lines 1–39, md5 8f5404b6082410860348d94f214d23f8
- 01-introduction.md, lines 1–200, md5 4e6e04811fbff3a08f48bec349c51434
- 02-setting.md, lines 1–603, md5 4329a7b16263b6ee023f64bba4456002
- 03-theorems.md, lines 1–406, md5 96b8f1503762381ac56b273b9ce5a9e6
- 04-approximant.md, lines 1–499, md5 1550d9450c161b300ca0799a790f5547
- 05-inequalities.md, lines 1–174, md5 62263e62b4a501ec3c15a33babd9bf6d
- 06-uniform-existence.md, lines 1–453, md5 0a71c51e583ddcac225bdc83ea5cc7a3

Start: Sun Dec 13 08:03:50 UTC 2026. End: Sun Dec 13 08:30:56 UTC 2026 (both from `date -u`).

Consulted read-only:
- 71-explicit-constants.md, for the quoted constants.
- 95-standard-results.md: BGP, DS23 (A1)–(A4) and the extension/embedding theorems.
- 08-horizon-mass.md lines 255–275.
- The uses of λ1 in 09, 61, 62, 63, 71, 82, 85 and 90.

Not read: notes/, proofs/, STATUS.md, OPEN-WORK.md or earlier readings. No program under pipeline/ was used.

## Computations
Each script is in checks/, prints ALL OK, and has its output in a .out file beside it. Tools: sympy 1.14.0, python-flint 0.9.0 (arb, 200 bits), mpmath 1.3.0, and Python fractions.
- c0_refs: all 213 [[refs]] resolve to exactly one label.
- c1: lem:warped-ricci, lem:conformal (m = 3) and prop:reduction, on a non-diagonal orbit metric with general functions.
- c2: lem:vr-curvature for general f.
  - Vaidya: Ric = (3μ'/(2r³)) dv² and 𝒦 = 72μ²/r⁸.
  - Hawking mass of g0 is μ (g0(n⁺,n⁻) = −1, Θ = −9f/r²); normalised θ⁺; eq:boundary-margin.
  - Angles handled exactly with ϑ = 2 arctan t.
- c3: the quoted numbers.
  - q0⁸ = 9/1250; μ_end = 227/192; q_end⁸ < 0.5628⁸.
  - The s0 bracket; 105/128; 8π⁴/27; c ∈ (1.3240867, 1.3240879).
  - The ramp; 1/20; 22 D_NM + 349 < 3.13622·10³⁹; D_NM < 1.42556·10³⁸; 4.76·10⁻¹¹.
- c4: in Cartesian coordinates, g0 g0⁻¹ = I and det = −1; eq:commutator and H0 at two rational points with general μ; the contractions of lem:domain and lem:eigen.
- c5: lem:waves (a)–(c); the means in prop:limit; μ' = (2/9)A² env².
  - eq:flux-mean checked exactly, and by mpmath quadrature to 10⁻²⁹.
  - sympy's one-call integral dropped an arctan term, so the script integrates term by term.
- c6: a direct two-scale Ric^H(g0 + λW), with D relative to g0 and S, for W = W_TT + χ dv², general Y1, Y2 and general χ.
  - Gives R^(−1) = 0, D = O(λ) and R^(0) = eq:stage-zero in all 15 components.
  - So lem:leading-coefficient and lem:stage-zero (b) are confirmed independently of their proofs.
- c7: lem:bondi-rates for general β, W, U, P1, P2. The inverse metric is as stated. The Hessian in the rates is −[[4,2],[2,4]] in vv and 0 elsewhere, with no cubic part.
- make_patches.py: writes patches.json and checks that each old text occurs once and every changed line is ≤120 characters.

## Counts
M 0, m 1, n 1.

## RR01-m1 (m), 03-theorems.md:35–37
Quoted: "exactly one within C λ of √μ(v) on the columns that reach across it".

Wrong: prop:one-zero (03:84) proves existence only "on the columns with √μ(v) ≤ v − τ0 − δ1". Its proof (08:267) uses this margin to get the sign change at √μ ± δ, with δ1 := δ. A column ends at r = v − τ0. One that ends at √μ + C′λ/2 does reach across √μ, but the zero is only located to within C′λ, so it may lie beyond the column's end.

Repair: patches.json replaces "columns that reach across it, … ([[prop:one-zero]])." with "columns with √μ(v) ≤ v − τ0 − δ1, δ1 > 0 as in [[prop:one-zero]], the spheres … being trapped and those … untrapped: no inner zero, and the zero converges to √μ at O(λ) ([[prop:one-zero]])." The lines are rewrapped.

## RR01-n1 (n), 05-inequalities.md:17, 70, 86, 88; 06-uniform-existence.md:23–24
Quoted: "0 < λ ≤ λ1 := min(1, δ0)/10. {#eq:lambda-one}".

Wrong: λ1 is also the settling threshold in 01:149–151 ("λ0, λ1 and δ exist by the proofs and are not evaluated") and in 03:290–291 and 369–370. 03:42 already calls the domain threshold λ_Ω. No proof is affected, since each definition is stated where it is used.

Repair: rename the symbol λ_Ω at 05:17, 70, 86, 88 and 06:23. Outside the unit, apply the same rename at 09:72–73 and 100 and at 85:2099 and 2125; the holders of those files should check these against their own patches. The meaning at 82:1438 is unclear and is not patched.

## Hardest steps, checked and found right
- The λ⁻¹ cancellation and gauge term in lem:leading-coefficient (also confirmed by c6).
- The transport identity and χ-transport in stage zero.
- The (1 − π/2) factor in eq:flux-mean, from ⟨h²c²s²⟩ = (π − 2)/4, and its integrated O(λ) and O(λ³) statements.
- lem:eigen, lem:lorentz-margin and lem:domain (a)–(f).
- Mollifier properties (M1)–(M6) and the shift-map bounds 3/10 and 2/5.
- lem:gauge-propagation: G(N,·) = (1/2) g⁻¹(n,n) Y.
- thm:approximant: K = N − 1, (E1)–(E3) and the phase-shift Taylor remainder.
- lem:stage-system and lem:linear-wave.
- Ch 6, Steps 1–8:
  - 2K − 5 ≥ K + 1 exactly when K ≥ 6; Gronwall.
  - The lapse bounds 1/(2Θ⁴) ≤ ν² ≤ 16Θ⁵, the eigenvalues and the restarts, checked against DS23.
  - Uniqueness, and the Sobolev exponents of rem:ue-every-order.
- Every constant quoted from Ch 49 matches its source.

Lines not reached: none.
