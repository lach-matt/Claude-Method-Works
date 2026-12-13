# RR54 — Chapter 56, "The threshold λ0 at a numerical point"

(Saved by the coordinator from the referee's hand-back; the referee's Write of this file was refused.)

Unit: 86-lambda0.md lines 1–318, md5 fa42b38f7b2a989579a8fc0a7782f6af. Cited statements checked in 02-setting.md
(4329a7b1…), 03-theorems.md (96b8f150…), 04-approximant.md (1550d945…), 06-uniform-existence.md (0a71c51e…),
07-data.md (9180c9f3…), 84-equality-layer.md (f4307748…). Started 08:03:46 UTC, ended 08:17 UTC, 2026-12-13.

What was computed, with which tool: sympy (exact) for the closed form of χ (F_2 reduction, transport solution,
zero-mean primitive), W_TT(X*, ψ) from the Cartesian formula of lem:waves (a), the sum of the four Frobenius squares,
ξᵀg0⁻¹ξ = −4m and det(g0 + tξξᵀ) = 4mt − 1; exact rationals and arb balls for every inequality of lem:lambda0-point,
sec:epsilon-one, the proof of prop:lambda0-norms ("The numbers"), the remarks, prop:lambda0 and rem:m22-value; arb and
mpmath for the 7 node values (each within 4.3e-13 of print), the tail, T_(1/8), the factors of M_(1/2), e^(8π), the
error bound 2.371e-7, I = 0.3119283379… (arb trapezoid at h = 1/64 and mpmath quadrature, agreeing to 1e-30) and
c_e = 1.3240872987…; thresholds: the figure 12.593309 holds down to c_e = 1.32405485, the three bounds down to
c_e = 1.32403780; numpy, for orientation only: the wave's operator norm (max 4/3) and Frobenius norm are largest on the
axes ζ = ±1, so X* is a point where the wave is largest.

Counts: M 0, m 0, n 3.

RR54-n1 (n), line 194: "nondegenerate, as [[lem:lorentz-margin]] requires of it". The lemma (02-setting.md:370) does
not require nondegeneracy; it gives it, in the operator norm, for every ε1 < s0. Repair → "nondegenerate (in the
operator norm, [[lem:lorentz-margin]] gives this for every ε1 < s0)", lines 194–195 reflowed.

RR54-n2 (n), line 224: "so it bounds both the operator norm and the largest absolute entry, and its supremum over ψ is
|M_22| + (4/3) α*". Backwards: the entry's absolute value is at most both norms, and |M_22| + (4/3)α* is the supremum
of the absolute value, not of the entry. Repair → "so its absolute value is at most both the operator norm and the
largest absolute entry, and the supremum of that absolute value over ψ is |M_22| + (4/3) α*."

RR54-n3 (n), lines 269–270: "for an approximant … built from any stage data". If "any" is read as "every", the
hypothesis asks for one λ0 and C uniform over all stage data, and the last sentence would not follow, since the proof of
thm:main (03-theorems.md:141–153) fixes the stage data of lem:stage-data. Repair: "gives them: for an approximant
g_app" → "gives them: for one approximant g_app".

Hardest steps, checked and found right: (1) lem:chi-closed-form in full and its value at X*; (2) W_TT at the axis
point (a, 0, 0, 0), D_22 = 0, |D|_F = 2; (3) the λ_n = v/(θ + 2πn) argument (it holds because the profiles are
λ-independent, 2π-periodic and bounded); (4) the Frobenius average over four phases; (5) the degenerate perturbations
bounding ε1 — s0eeᵀ in the operator and Frobenius norms, ξξᵀ/(4m*) at the corner for the largest-entry norm, the corner
in Ω with μ = μ_end there; (6) the trapezoidal bound — strip estimates and contour shift, the proof of the Poisson
summation form used, the enclosures containing the true I and c_e; (7) lem:lambda0-point (a)–(e): (a)–(d) use no
bound on c_e and (e) needs only c_e < 3, as the remarks say; (8) prop:lambda0's limit λ̄ → 0 and its description of
the proof of thm:main; (9) the numbers quoted in chapters 3, 2, 57 and 58 match this chapter.

Not settled: the value M_22 = 2.207738. No proof uses it, and the programs that would test it are excluded by the
brief; only its arithmetic consequences were checked.

Files: patches.json (3 patches; each old occurs once; new lines ≤ 111 characters); checks/algebra.py, domain.py,
envelope.py, norms.py, wavemax.py (all run and pass). Nothing in the repository was touched.
